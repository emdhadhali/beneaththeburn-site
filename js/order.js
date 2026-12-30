import { MENU, ITEMS, MAX_PER_LINE, MAX_ITEMS, gbp, priceLine } from './menu.js';

const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private browsing: the basket just won't be remembered */ } },
};
const dayName = d => new Date(d + 'T12:00:00Z').toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' });
const clock = t => { const [h, m] = t.split(':').map(Number); return `${h % 12 || 12}:${String(m).padStart(2, '0')}pm`; };

let conf = null, basket = (store.get('btb-basket') || []).filter(l => priceLine(l)), night = null, slot = null;
const count = () => basket.reduce((a, l) => a + l.q, 0);
const total = () => basket.reduce((a, l) => { const p = priceLine(l); return a + p.p * p.q; }, 0);

// ---------- menu ----------
function drawMenu() {
  $('o-menu').innerHTML = MENU.map(s => `<div><h3 class="label">${esc(s.section)}</h3><div class="o-grid">${s.items.map(i => {
    const out = conf.soldOut.includes(i.id);
    return `<button type="button" class="o-item" data-add="${i.id}"${out ? ' disabled' : ''}><b>${esc(i.name)}</b><i>${out ? 'Sold out' : gbp(i.price)}</i>${i.desc ? `<span>${esc(i.desc)}</span>` : ''}</button>`;
  }).join('')}</div></div>`).join('');
}

// ---------- choices for one item ----------
let pick = null;
function openItem(id) {
  const item = ITEMS[id];
  pick = { id, q: 1, picks: {}, extras: [], leave: [] };
  const radio = g => `<fieldset><legend>${esc(g.label)}</legend>${g.choices.map(([n, p], i) =>
    `<label class="o-opt"><input type="radio" name="g-${g.key}" value="${i}" required><span>${esc(n)}${p ? ` <em>+${gbp(p)}</em>` : ''}</span></label>`).join('')}</fieldset>`;
  const checks = (key, label, list) => list ? `<fieldset><legend>${label}</legend>${list.map((x, i) =>
    `<label class="o-opt"><input type="checkbox" name="${key}" value="${i}"><span>${esc(Array.isArray(x) ? x[0] : x)}${Array.isArray(x) ? ` <em>+${gbp(x[1])}</em>` : ''}</span></label>`).join('')}</fieldset>` : '';
  $('o-item-body').innerHTML = `<h2 id="o-item-title">${esc(item.name)}</h2>${item.desc ? `<p class="note">${esc(item.desc)}</p>` : ''}
    ${(item.groups || []).map(radio).join('')}${checks('extras', 'Extras', item.extras)}${checks('leave', 'Leave off', item.leave)}
    <div class="o-qty"><button type="button" data-q="-1" aria-label="One fewer">−</button><output id="o-q" aria-live="polite">1</output><button type="button" data-q="1" aria-label="One more">+</button></div>`;
  readItem();
  $('o-item').showModal();
}
function readItem() {
  const f = new FormData($('o-item-form')), item = ITEMS[pick.id];
  pick.picks = {};
  for (const g of item.groups || []) if (f.get('g-' + g.key) !== null) pick.picks[g.key] = +f.get('g-' + g.key);
  pick.extras = f.getAll('extras').map(Number);
  pick.leave = f.getAll('leave').map(Number);
  $('o-q').textContent = pick.q;
  const l = priceLine(pick);
  $('o-item-add').textContent = l ? `Add ${gbp(l.p * l.q)}` : 'Add to order';
}
$('o-item-form').addEventListener('change', readItem);
$('o-item-form').addEventListener('click', e => {
  const q = e.target.closest('[data-q]');
  if (q) { pick.q = Math.min(MAX_PER_LINE, Math.max(1, pick.q + +q.dataset.q)); readItem(); }
  if (e.target.closest('[data-close]')) $('o-item').close();
});
$('o-item-form').addEventListener('submit', e => {
  e.preventDefault();
  readItem();
  if (!priceLine(pick)) return;
  const same = l => JSON.stringify([l.id, l.picks, l.extras, l.leave]) === JSON.stringify([pick.id, pick.picks, pick.extras, pick.leave]);
  const old = basket.find(same);
  if (old) old.q = Math.min(MAX_PER_LINE, old.q + pick.q); else basket.push(pick);
  $('o-item').close();
  drawBasket();
  $('o-live').textContent = `${ITEMS[pick.id].name} added. Total ${gbp(total())}.`;
});

// ---------- basket ----------
function drawBasket() {
  store.set('btb-basket', basket);
  $('o-lines').innerHTML = basket.length ? basket.map((l, i) => {
    const p = priceLine(l), gone = conf.soldOut.includes(l.id);
    return `<li><b>${esc(p.n)}</b><i>${gbp(p.p * p.q)}</i>${p.o ? `<span>${esc(p.o)}</span>` : ''}${gone ? '<span class="o-err">Sold out. Please remove it.</span>' : ''}
      <div class="o-qty"><button type="button" data-i="${i}" data-d="-1" aria-label="${p.q > 1 ? 'One fewer' : 'Remove'} ${esc(p.n)}">−</button><output>${p.q}</output><button type="button" data-i="${i}" data-d="1" aria-label="One more ${esc(p.n)}"${p.q >= MAX_PER_LINE ? ' disabled' : ''}>+</button></div></li>`;
  }).join('') : '<li class="o-empty">Nothing here yet. Tap something on the menu to start.</li>';
  $('o-total').textContent = gbp(total());
  $('o-pay').textContent = basket.length ? `Pay ${gbp(total())}` : 'Pay';
  $('o-bar').hidden = !basket.length;
  $('o-bar-text').textContent = `${count()} item${count() === 1 ? '' : 's'} · ${gbp(total())}`;
}
$('o-lines').addEventListener('click', e => {
  const b = e.target.closest('[data-i]');
  if (!b) return;
  const l = basket[+b.dataset.i];
  l.q += +b.dataset.d;
  if (l.q < 1) basket.splice(+b.dataset.i, 1);
  drawBasket();
  ($('o-lines').querySelector(`[data-i="${b.dataset.i}"][data-d="${b.dataset.d}"]:not(:disabled)`) || $('o-lines').querySelector('button'))?.focus();
});
$('o-menu').addEventListener('click', e => { const b = e.target.closest('[data-add]'); if (b) openItem(b.dataset.add); });

// ---------- time, and collection or kerbside ----------
function drawTimes() {
  if (!conf.nights.some(n => n.night === night)) { night = conf.nights[0].night; slot = null; }
  const n = conf.nights.find(x => x.night === night);
  if (!n.slots.some(s => s.t === slot && !s.full)) slot = null;
  $('o-nights').innerHTML = conf.nights.map(x => `<label class="o-opt"><input type="radio" name="night" value="${x.night}"${x.night === night ? ' checked' : ''}><span>${esc(dayName(x.night))}</span></label>`).join('');
  $('o-slots').innerHTML = n.slots.map(s => `<label class="o-opt"><input type="radio" name="slot" value="${s.t}" required${s.t === slot ? ' checked' : ''}${s.full ? ' disabled' : ''}><span>${clock(s.t)}${s.full ? ' <em>full</em>' : ''}</span></label>`).join('');
}
$('o-form').addEventListener('change', e => {
  if (e.target.name === 'night') { night = e.target.value; slot = null; drawTimes(); $('o-nights').querySelector(':checked')?.focus(); }
  if (e.target.name === 'slot') slot = e.target.value;
  if (e.target.name === 'method') setMethod(e.target.value);
});
function setMethod(m) {
  const k = m === 'kerbside';
  $('o-car').hidden = !k;
  $('o-car').disabled = !k; // a disabled fieldset is neither checked nor sent
}

// ---------- pay ----------
function fail(msg) { $('o-error').textContent = msg; $('o-error').hidden = !msg; if (msg) $('o-error').focus(); }
let sending = false;
$('o-form').addEventListener('submit', async e => {
  e.preventDefault();
  if (sending) return;
  fail('');
  if (!basket.length) return fail('Your order is empty. Add something from the menu first.');
  if (count() > MAX_ITEMS) return fail(`Online orders can have up to ${MAX_ITEMS} items. For a bigger order, please message us.`);
  const f = Object.fromEntries(new FormData($('o-form')));
  sending = true; $('o-pay').disabled = true; $('o-pay').textContent = 'Opening the payment page…';
  try {
    const res = await fetch('/api/orders', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({
      ...f, night, slot, items: basket, allergensRead: f.allergensRead === 'on', previous: store.get('btb-order') || undefined,
    }) });
    const out = await res.json();
    if (out.paid) { location.href = '/order-status?o=' + out.paid; return; }
    if (!res.ok) {
      if (res.status === 409) await load();
      throw new Error(out.error);
    }
    store.set('btb-order', out.token);
    location.href = out.pay;
  } catch (err) {
    fail(err instanceof TypeError || err instanceof SyntaxError ? "We couldn't reach the kitchen. Check your connection and try again." : err.message);
    sending = false; $('o-pay').disabled = false; if (conf.open) drawBasket();
  }
});
// Coming back from the payment page with the Back button shows this page as it was left.
addEventListener('pageshow', e => { if (e.persisted) { sending = false; $('o-pay').disabled = false; load(); } });

async function load() {
  try {
    const res = await fetch('/api/config');
    if (!res.ok) throw 0;
    conf = await res.json();
  } catch { conf = { open: false }; }
  $('o-loading').hidden = true;
  $('o-closed').hidden = conf.open;
  $('o-app').hidden = !conf.open;
  if (!conf.open) { $('o-bar').hidden = true; return; }
  drawMenu(); drawTimes(); drawBasket();
  setMethod(new FormData($('o-form')).get('method'));
}
load();
// The bar is a shortcut to the order, so it goes away once the order is on screen.
new IntersectionObserver(([x]) => $('o-bar').classList.toggle('o-off', x.isIntersecting)).observe($('o-basket'));
