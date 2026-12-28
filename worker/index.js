// Online ordering for beneaththeburn.com. Serves /api/*; every other path is a page of the site.
// Set-up steps are in ORDERING.md.
import { ITEMS, MAX_ITEMS, priceLine } from '../js/menu.js';

const FIRST_NIGHT = '2027-01-15'; // first paid night
const OPEN_DAYS = [5, 6];         // Friday, Saturday
const OPENS = 19 * 60, CLOSES = 23 * 60;
const HOLD_MS = 35 * 60e3;        // an unpaid order keeps its time; SumUp's payment page lasts 30 minutes
const KEEP_DAYS = 30;             // then customer details are erased and only the sale is kept
const DEFAULTS = { accepting: false, cap: 3, gap: 15, notice: 30, closed: [], soldOut: [] };

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS orders (
    token TEXT PRIMARY KEY, status TEXT NOT NULL, no INTEGER, night TEXT NOT NULL, slot TEXT NOT NULL,
    method TEXT NOT NULL, name TEXT, phone TEXT, car_make TEXT, car_model TEXT, car_reg TEXT, allergy TEXT,
    lines TEXT NOT NULL, total INTEGER NOT NULL, checkout_id TEXT, checkout_url TEXT,
    created INTEGER NOT NULL, checked INTEGER NOT NULL DEFAULT 0, paid_at INTEGER, arrived_at INTEGER, parked TEXT)`,
  'CREATE INDEX IF NOT EXISTS orders_night ON orders (night, slot, status)',
  'CREATE INDEX IF NOT EXISTS orders_checkout ON orders (checkout_id)',
  'CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY, json TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS hits (k TEXT NOT NULL, at INTEGER NOT NULL)',
  'CREATE INDEX IF NOT EXISTS hits_k ON hits (k, at)',
];
let ready;
const setup = env => ready ??= env.DB.batch(SCHEMA.map(s => env.DB.prepare(s))).catch(e => { ready = null; throw e; });

class Refuse extends Error { constructor(status, message) { super(message); this.status = status; } }
const json = (data, status = 200) => Response.json(data, { status, headers: { 'cache-control': 'no-store' } });

// ---------- times ----------
const pad = n => String(n).padStart(2, '0');
const hhmm = m => pad(Math.floor(m / 60)) + ':' + pad(m % 60);
function london(ms) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/London', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
    .formatToParts(ms).map(x => [x.type, x.value]));
  return { date: `${p.year}-${p.month}-${p.day}`, mins: +p.hour * 60 + +p.minute };
}
const addDays = (date, n) => new Date(Date.parse(date + 'T12:00:00Z') + n * 864e5).toISOString().slice(0, 10);
function nights(now, count) {
  const today = london(now).date, out = [];
  for (let d = today < FIRST_NIGHT ? FIRST_NIGHT : today; out.length < count; d = addDays(d, 1)) {
    if (OPEN_DAYS.includes(new Date(d + 'T12:00:00Z').getUTCDay())) out.push(d);
  }
  return out;
}
function slotsFor(night, s, now) {
  const n = london(now), out = [];
  if (s.closed.includes(night)) return out;
  for (let m = OPENS; m < CLOSES; m += s.gap) {
    if (night > n.date || m >= n.mins + s.notice) out.push(hhmm(m));
  }
  return out;
}

// ---------- storage ----------
async function getSettings(env) {
  const row = await env.DB.prepare('SELECT json FROM settings WHERE id = 1').first();
  return { ...DEFAULTS, ...(row ? JSON.parse(row.json) : {}) };
}
const canPay = env => Boolean(env.SUMUP_API_KEY && env.SUMUP_MERCHANT_CODE);
// Orders that use up a place: paid ones, and unpaid ones still inside their hold.
const HOLDING = "(status IN ('paid','ready','done') OR (status = 'pending' AND created > ?))";

async function tooMany(env, request, kind, limit, windowMs) {
  const ip = request.headers.get('cf-connecting-ip') || 'local';
  const k = kind + ':' + await sha(ip + (env.KITCHEN_PASSCODE || ''));
  const row = await env.DB.prepare('SELECT COUNT(*) AS c FROM hits WHERE k = ? AND at > ?').bind(k, Date.now() - windowMs).first();
  return { over: row.c >= limit, add: () => env.DB.prepare('INSERT INTO hits (k, at) VALUES (?, ?)').bind(k, Date.now()).run() };
}
async function sha(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

// ---------- SumUp ----------
const sumup = (env, path, init = {}) => fetch('https://api.sumup.com/v0.1/checkouts' + path, {
  ...init, signal: AbortSignal.timeout(10000),
  headers: { authorization: 'Bearer ' + env.SUMUP_API_KEY, 'content-type': 'application/json' },
});

// Asks SumUp whether an unpaid order has been paid. SumUp's answer is the only thing that marks an order paid.
async function refresh(env, order) {
  if (order.status !== 'pending' || !order.checkout_id) return order;
  await env.DB.prepare('UPDATE orders SET checked = ? WHERE token = ?').bind(Date.now(), order.token).run();
  const res = await sumup(env, '/' + encodeURIComponent(order.checkout_id));
  if (!res.ok) throw new Error('SumUp lookup failed: ' + res.status);
  const c = await res.json();
  if (c.status === 'PAID') {
    if (c.checkout_reference !== order.token || Math.round(c.amount * 100) !== order.total || c.currency !== 'GBP') {
      throw new Error('SumUp payment does not match order ' + order.token);
    }
    await env.DB.prepare(`UPDATE orders SET status = 'paid', paid_at = ?1,
      no = (SELECT COALESCE(MAX(no), 0) + 1 FROM orders WHERE night = ?2) WHERE token = ?3 AND status = 'pending'`)
      .bind(Date.now(), order.night, order.token).run();
  } else if (c.status === 'EXPIRED') {
    await env.DB.prepare("UPDATE orders SET status = 'expired' WHERE token = ? AND status = 'pending'").bind(order.token).run();
  }
  return byToken(env, order.token);
}
const byToken = (env, token) => env.DB.prepare('SELECT * FROM orders WHERE token = ?').bind(token).first();

// Catches payments whose notification from SumUp never arrived.
async function reconcile(env) {
  if (!canPay(env)) return;
  const now = Date.now();
  const { results } = await env.DB.prepare(`SELECT * FROM orders WHERE status = 'pending' AND checkout_id IS NOT NULL
    AND created > ? AND checked < ? ORDER BY checked LIMIT 5`).bind(now - 3 * 36e5, now - 60e3).all();
  await Promise.all(results.map(o => refresh(env, o).catch(e => console.error(e.message))));
}

// ---------- customer ----------
async function config(env) {
  const s = await getSettings(env), now = Date.now();
  if (!s.accepting || !canPay(env)) return json({ open: false });
  const list = nights(now, 2);
  const { results } = await env.DB.prepare(`SELECT night, slot, COUNT(*) AS c FROM orders WHERE night IN (?, ?) AND ${HOLDING} GROUP BY night, slot`)
    .bind(...list, now - HOLD_MS).all();
  const used = Object.fromEntries(results.map(r => [r.night + r.slot, r.c]));
  const out = list.map(night => ({ night, slots: slotsFor(night, s, now).map(t => ({ t, full: (used[night + t] || 0) >= s.cap })) }))
    .filter(n => n.slots.length);
  return json({ open: out.length > 0, nights: out, gap: s.gap, soldOut: s.soldOut });
}

function text(v, label, max, required) {
  const t = typeof v === 'string' ? v.normalize('NFC').replace(/\s+/g, ' ').trim() : '';
  if (required && !t) throw new Refuse(400, `Please enter ${label}.`);
  if (t.length > max) throw new Refuse(400, `Please shorten ${label}.`);
  return t;
}

async function createOrder(env, request) {
  const body = await request.json().catch(() => null);
  if (!body || typeof body !== 'object') throw new Refuse(400, 'Something went wrong. Please try again.');
  const s = await getSettings(env), now = Date.now();
  if (!s.accepting || !canPay(env)) throw new Refuse(409, "Online ordering isn't open right now.");

  const items = Array.isArray(body.items) ? body.items : [];
  if (!items.length) throw new Refuse(400, 'Your order is empty.');
  if (items.length > MAX_ITEMS) throw new Refuse(400, 'That is a big order. Please message us first.');
  const lines = items.map(priceLine);
  if (lines.includes(null)) throw new Refuse(400, 'Something in your order has changed. Please remove it and add it again.');
  if (lines.reduce((a, l) => a + l.q, 0) > MAX_ITEMS) throw new Refuse(400, 'That is a big order. Please message us first.');
  const gone = lines.find(l => s.soldOut.includes(l.id));
  if (gone) throw new Refuse(409, `Sorry, ${ITEMS[gone.id].name} has sold out. Please remove it.`);
  const total = lines.reduce((a, l) => a + l.p * l.q, 0);

  const method = body.method;
  if (method !== 'collect' && method !== 'kerbside') throw new Refuse(400, 'Please choose collection or kerbside.');
  const name = text(body.name, 'your name', 60, true);
  const phone = text(body.phone, 'your mobile number', 20, true);
  if (!/^\+?[\d ()-]+$/.test(phone) || phone.replace(/\D/g, '').length < 10) throw new Refuse(400, 'Please check your mobile number.');
  const allergy = text(body.allergy, 'the allergy note', 300, false);
  const car = { make: '', model: '', reg: '' };
  if (method === 'kerbside') {
    car.make = text(body.make, "your car's make", 30, true);
    car.model = text(body.model, "your car's model", 30, true);
    car.reg = text(body.reg, "your car's registration", 12, true).toUpperCase().replace(/[\s-]/g, '');
    if (!/^[A-Z0-9]{2,8}$/.test(car.reg)) throw new Refuse(400, "Please check your car's registration.");
  }
  if (body.allergensRead !== true) throw new Refuse(400, 'Please read the allergen guide and tick the box.');

  const { night, slot } = body;
  if (!nights(now, 2).includes(night) || !slotsFor(night, s, now).includes(slot)) throw new Refuse(409, 'That time has gone. Please pick another.');

  const rate = await tooMany(env, request, 'order', 8, HOLD_MS);
  if (rate.over) throw new Refuse(429, 'Too many tries. Please wait half an hour, or message us.');

  // Someone who came back from the payment page: close the first payment so they can't pay twice.
  if (typeof body.previous === 'string') {
    let old = await byToken(env, body.previous);
    if (old?.status === 'pending' && old.checkout_id) {
      const del = await sumup(env, '/' + encodeURIComponent(old.checkout_id), { method: 'DELETE' });
      if (!del.ok) old = await refresh(env, old);
      if (old.status === 'paid') return json({ paid: old.token });
      if (!del.ok && old.status === 'pending' && del.status !== 404) throw new Refuse(409, 'Your first payment is still open. Please finish it, or try again in a few minutes.');
    }
    if (old?.status === 'pending') await env.DB.prepare("UPDATE orders SET status = 'cancelled' WHERE token = ? AND status = 'pending'").bind(old.token).run();
  }

  await rate.add();
  const token = crypto.randomUUID();
  // One statement, so two people can't both take the last place.
  const put = await env.DB.prepare(`INSERT INTO orders (token, status, night, slot, method, name, phone, car_make, car_model, car_reg, allergy, lines, total, created)
    SELECT ?, 'pending', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ? WHERE (SELECT COUNT(*) FROM orders WHERE night = ? AND slot = ? AND ${HOLDING}) < ?`)
    .bind(token, night, slot, method, name, phone, car.make, car.model, car.reg, allergy, JSON.stringify(lines), total, now, night, slot, now - HOLD_MS, s.cap).run();
  if (!put.meta.changes) throw new Refuse(409, 'That time has just filled up. Please pick another.');

  const origin = new URL(request.url).origin;
  let checkout;
  try {
    const res = await sumup(env, '', { method: 'POST', body: JSON.stringify({
      merchant_code: env.SUMUP_MERCHANT_CODE, amount: total / 100, currency: 'GBP', checkout_reference: token,
      description: 'Beneath the Burn order', redirect_url: `${origin}/order-status?o=${token}`, return_url: `${origin}/api/sumup`,
      hosted_checkout: { enabled: true },
    }) });
    if (!res.ok) throw new Error(`SumUp create failed: ${res.status} ${(await res.text()).slice(0, 300)}`);
    checkout = await res.json();
    if (!checkout.id || !checkout.hosted_checkout_url) throw new Error('SumUp gave no payment page');
  } catch (e) {
    console.error(e.message);
    await env.DB.prepare('DELETE FROM orders WHERE token = ?').bind(token).run();
    throw new Refuse(502, "We couldn't open the payment page. You haven't been charged. Please try again.");
  }
  await env.DB.prepare('UPDATE orders SET checkout_id = ?, checkout_url = ? WHERE token = ?').bind(checkout.id, checkout.hosted_checkout_url, token).run();
  return json({ token, pay: checkout.hosted_checkout_url });
}

const publicView = o => ({
  status: o.status, no: o.no, night: o.night, slot: o.slot, method: o.method, name: o.name,
  car: o.method === 'kerbside' ? { make: o.car_make, model: o.car_model, reg: o.car_reg } : null,
  allergy: o.allergy, lines: JSON.parse(o.lines), total: o.total, arrived: Boolean(o.arrived_at), pay: o.status === 'pending' ? o.checkout_url : null,
});
async function readOrder(env, token) {
  let o = await byToken(env, token);
  if (!o) throw new Refuse(404, "We can't find that order.");
  if (o.status === 'pending' && Date.now() - o.checked > 4000) o = await refresh(env, o).catch(e => { console.error(e.message); return o; });
  return json(publicView(o));
}
async function arrived(env, token, request) {
  const body = await request.json().catch(() => ({}));
  const parked = text(body?.parked, 'where you are parked', 80, false);
  const o = await byToken(env, token);
  if (!o) throw new Refuse(404, "We can't find that order.");
  if (o.method !== 'kerbside' || !['paid', 'ready'].includes(o.status)) throw new Refuse(409, "This order isn't waiting for kerbside pickup.");
  if (o.night !== london(Date.now()).date) throw new Refuse(409, "Your order isn't due today. Tap this when you're parked outside.");
  await env.DB.prepare('UPDATE orders SET arrived_at = COALESCE(arrived_at, ?), parked = ? WHERE token = ?').bind(Date.now(), parked, token).run();
  return json(publicView(await byToken(env, token)));
}

// ---------- kitchen ----------
async function kitchenAuth(env, request) {
  const code = env.KITCHEN_PASSCODE || '';
  if (code.length < 8) throw new Refuse(503, 'Set KITCHEN_PASSCODE (at least 8 characters) in Cloudflare first.');
  const rate = await tooMany(env, request, 'pass', 10, 15 * 60e3);
  if (rate.over) throw new Refuse(429, 'Too many wrong passcodes. Wait 15 minutes.');
  const given = (request.headers.get('authorization') || '').replace(/^Bearer /, '');
  let sent = ''; try { sent = decodeURIComponent(given); } catch { /* treated as wrong */ }
  if (await sha(sent) !== await sha(code)) { await rate.add(); throw new Refuse(401, 'Wrong passcode.'); }
}
async function kitchenView(env, url) {
  await reconcile(env);
  const now = Date.now(), list = nights(now, 4), asked = url.searchParams.get('night');
  const night = /^\d{4}-\d\d-\d\d$/.test(asked || '') ? asked : list[0];
  const { results } = await env.DB.prepare("SELECT * FROM orders WHERE night = ? AND status IN ('paid','ready','done','void') ORDER BY slot, no").bind(night).all();
  return json({
    now, night, nights: list, canPay: canPay(env), settings: await getSettings(env),
    orders: results.map(o => ({ ...publicView(o), token: o.token, phone: o.phone, parked: o.parked, arrivedAt: o.arrived_at })),
  });
}
async function kitchenStatus(env, token, request) {
  const { status } = await request.json().catch(() => ({}));
  if (!['paid', 'ready', 'done', 'void'].includes(status)) throw new Refuse(400, 'Unknown status.');
  const r = await env.DB.prepare("UPDATE orders SET status = ? WHERE token = ? AND status IN ('paid','ready','done','void')").bind(status, token).run();
  if (!r.meta.changes) throw new Refuse(404, 'Order not found.');
  return json({ ok: true });
}
async function saveSettings(env, request) {
  const b = await request.json().catch(() => ({}));
  const s = await getSettings(env);
  const whole = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi;
  if (typeof b.accepting === 'boolean') s.accepting = b.accepting;
  if (whole(b.cap, 1, 50)) s.cap = b.cap;
  if ([15, 30, 60].includes(b.gap)) s.gap = b.gap;
  if (whole(b.notice, 0, 180)) s.notice = b.notice;
  if (Array.isArray(b.closed)) s.closed = b.closed.filter(d => /^\d{4}-\d\d-\d\d$/.test(d)).slice(0, 60);
  if (Array.isArray(b.soldOut)) s.soldOut = b.soldOut.filter(i => typeof i === 'string' && Object.hasOwn(ITEMS, i));
  await env.DB.prepare('INSERT INTO settings (id, json) VALUES (1, ?1) ON CONFLICT (id) DO UPDATE SET json = ?1').bind(JSON.stringify(s)).run();
  return json(s);
}

// ---------- routes ----------
async function route(request, env) {
  const url = new URL(request.url), [, , a, b, c] = url.pathname.split('/'), m = request.method;
  await setup(env);
  if (m === 'GET' && a === 'config' && !b) return config(env);
  if (m === 'POST' && a === 'orders' && !b) return createOrder(env, request);
  if (m === 'GET' && a === 'orders' && b && !c) return readOrder(env, b);
  if (m === 'POST' && a === 'orders' && c === 'arrived') return arrived(env, b, request);
  if (m === 'POST' && a === 'sumup' && !b) {
    // The notification only says "something changed"; refresh() asks SumUp what. An error makes SumUp send it again.
    const { id } = await request.json().catch(() => ({}));
    const o = typeof id === 'string' && await env.DB.prepare('SELECT * FROM orders WHERE checkout_id = ?').bind(id).first();
    if (o) await refresh(env, o);
    return json({ ok: true });
  }
  if (a === 'kitchen') {
    await kitchenAuth(env, request);
    if (m === 'GET' && !b) return kitchenView(env, url);
    if (m === 'POST' && b === 'settings') return saveSettings(env, request);
    if (m === 'POST' && b === 'orders' && c) return kitchenStatus(env, c, request);
  }
  throw new Refuse(404, 'Not found.');
}

export default {
  async fetch(request, env) {
    if (!new URL(request.url).pathname.startsWith('/api/')) return env.ASSETS.fetch(request);
    try {
      return await route(request, env);
    } catch (e) {
      if (e instanceof Refuse) return json({ error: e.message }, e.status);
      console.error(e.stack || e.message);
      return json({ error: 'Something went wrong on our side. Please try again.' }, 500);
    }
  },
  // Every hour: catch missed payments, and erase customer details that are no longer needed.
  async scheduled(event, env) {
    await setup(env);
    await reconcile(env);
    const now = Date.now(), cut = addDays(london(now).date, -KEEP_DAYS);
    await env.DB.batch([
      env.DB.prepare(`UPDATE orders SET name = NULL, phone = NULL, car_make = NULL, car_model = NULL, car_reg = NULL, allergy = NULL, parked = NULL
        WHERE night < ? AND name IS NOT NULL`).bind(cut),
      env.DB.prepare("DELETE FROM orders WHERE status IN ('pending','expired','cancelled') AND created < ?").bind(now - 864e5),
      env.DB.prepare('DELETE FROM hits WHERE at < ?').bind(now - 36e5),
    ]);
  },
};
