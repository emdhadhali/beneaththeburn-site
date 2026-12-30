import { MENU, gbp } from './menu.js';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const day = d => new Date(d + 'T12:00:00Z').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' });
let code = '', data = null, night = '', timer, seen = null, ctx = null;
try { code = localStorage.getItem('btb-kitchen') || ''; } catch { /* ask each time */ }

async function call(path, body) {
  const res = await fetch('/api/kitchen' + path, { method: body ? 'POST' : 'GET', headers: { authorization: 'Bearer ' + encodeURIComponent(code), 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
  const out = await res.json();
  if (!res.ok) throw Object.assign(new Error(out.error), { status: res.status });
  return out;
}
function chime() {
  if (!ctx) return;
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.frequency.value = 880; o.connect(g); g.connect(ctx.destination);
  g.gain.setValueAtTime(.3, ctx.currentTime); g.gain.exponentialRampToValueAtTime(.001, ctx.currentTime + .8);
  o.start(); o.stop(ctx.currentTime + .8);
}
async function load() {
  clearTimeout(timer);
  try {
    data = await call(night ? '?night=' + night : '');
    $('k-login').hidden = true; $('k-app').hidden = false;
    const now = new Set(data.orders.flatMap(o => ['paid', 'ready'].includes(o.status) ? [data.night + o.token, ...(o.arrived ? [data.night + o.token + 'here'] : [])] : []));
    if (seen && [...now].some(x => !seen.has(x) && x.startsWith(data.night))) chime();
    seen = new Set([...(seen || []), ...now]);
    draw();
    $('k-net').textContent = 'Up to date at ' + new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });
    $('k-net').classList.remove('o-err');
  } catch (e) {
    if ([401, 429, 503].includes(e.status)) { $('k-app').hidden = true; $('k-login').hidden = false; $('k-msg').textContent = code ? e.message : ''; return; }
    $('k-net').textContent = 'No connection. New orders are not showing. Trying again.'; $('k-net').classList.add('o-err');
  }
  timer = setTimeout(load, 8000);
}
const card = o => {
  const late = o.status === 'paid' && o.arrived;
  return `<article class="k-card${late ? ' k-now' : ''}"><header><b>${esc(o.slot)}</b><span>Web ${o.no}</span></header>
  <p class="k-how">${o.method === 'kerbside' ? `<strong>Kerbside</strong> ${esc(o.car.make)} ${esc(o.car.model)} <mark>${esc(o.car.reg)}</mark>` : '<strong>Collection</strong>'}</p>
  ${o.arrived ? `<p class="k-here">Customer is outside${o.parked ? ': ' + esc(o.parked) : ''}</p>` : ''}
  <p>${esc(o.name)} · <a href="tel:${esc((o.phone || '').replace(/[^\d+]/g, ''))}">${esc(o.phone)}</a></p>
  ${o.allergy ? `<p class="k-allergy">Allergy: ${esc(o.allergy)}</p>` : ''}
  <ul>${o.lines.map(l => `<li><b>${l.q}× ${esc(l.n)}</b>${l.o ? `<span>${esc(l.o)}</span>` : ''}</li>`).join('')}</ul>
  <footer>${gbp(o.total)} paid</footer>
  <div class="btns">${{
    paid: `<button class="btn solid" data-s="ready" data-t="${o.token}">Ready</button><button class="btn" data-s="void" data-t="${o.token}">Cancel</button>`,
    ready: `<button class="btn solid" data-s="done" data-t="${o.token}">Handed over</button><button class="btn" data-s="paid" data-t="${o.token}">Not ready</button>`,
    done: `<button class="btn" data-s="ready" data-t="${o.token}">Undo</button>`,
    void: `<button class="btn" data-s="paid" data-t="${o.token}">Undo cancel</button>`,
  }[o.status]}</div></article>`;
};
function draw() {
  const s = data.settings, by = st => data.orders.filter(o => o.status === st);
  // Drawing again would drop keyboard focus, so put it back on the same button.
  const f = document.activeElement?.dataset?.t && [document.activeElement.dataset.t, document.activeElement.dataset.s];
  for (const [id, list, none] of [['k-new', by('paid'), 'No orders to cook.'], ['k-ready', by('ready'), 'Nothing waiting.'], ['k-done', [...by('done'), ...by('void')], 'None yet.']]) {
    $(id).innerHTML = list.map(card).join('') || `<p class="note">${none}</p>`;
  }
  if (f) document.querySelector(`[data-t="${f[0]}"][data-s="${f[1]}"]`)?.focus();
  $('k-counts').textContent = `${by('paid').length} to cook · ${by('ready').length} ready · ${gbp(data.orders.filter(o => o.status !== 'void').reduce((a, o) => a + o.total, 0))} online`;
  $('k-state').textContent = !data.canPay ? 'Payments not set up' : s.accepting ? 'Online ordering is on' : 'Online ordering is off';
  $('k-toggle').textContent = s.accepting ? 'Stop online orders' : 'Start online orders';
  if (document.activeElement !== $('k-night')) $('k-night').innerHTML = data.nights.map(n => `<option value="${n}"${n === data.night ? ' selected' : ''}>${day(n)}</option>`).join('');
  if (!$('k-settings').open) {
    $('k-cap').value = s.cap; $('k-gap').value = s.gap; $('k-notice').value = s.notice;
    $('k-nights').innerHTML = data.nights.map(n => `<label class="o-opt"><input type="checkbox" name="open" value="${n}"${s.closed.includes(n) ? '' : ' checked'}><span>${day(n)}</span></label>`).join('');
    $('k-sold').innerHTML = MENU.flatMap(x => x.items).map(i => `<label class="o-opt"><input type="checkbox" name="sold" value="${i.id}"${s.soldOut.includes(i.id) ? ' checked' : ''}><span>${esc(i.name)}</span></label>`).join('');
  }
}
$('k-login').addEventListener('submit', e => { e.preventDefault(); code = $('k-code').value; try { localStorage.setItem('btb-kitchen', code); } catch { /* not remembered */ } load(); });
$('k-out').addEventListener('click', () => { try { localStorage.removeItem('btb-kitchen'); } catch { /* nothing saved */ } location.reload(); });
$('k-sound').addEventListener('click', () => { ctx ??= new AudioContext(); ctx.resume(); chime(); $('k-sound').textContent = 'Sound on'; });
$('k-night').addEventListener('change', e => { night = e.target.value; load(); });
const act = async fn => { try { await fn(); } catch (e) { alertBar(e.message || 'That did not save. Try again.'); } load(); };
function alertBar(t) { $('k-alert').textContent = t; $('k-alert').hidden = !t; }
let armed = null;
$('k-app').addEventListener('click', e => {
  const b = e.target.closest('[data-s]');
  if (!b) return;
  if (b.dataset.s === 'void' && armed !== b.dataset.t) {
    armed = b.dataset.t; alertBar('Tap Cancel again to cancel this order. Then refund it in the SumUp app, because this page does not refund.'); return;
  }
  armed = null; alertBar('');
  act(() => call('/orders/' + b.dataset.t, { status: b.dataset.s }));
});
$('k-toggle').addEventListener('click', () => act(() => call('/settings', { accepting: !data.settings.accepting })));
$('k-set').addEventListener('submit', e => {
  e.preventDefault();
  const f = new FormData(e.target), open = f.getAll('open');
  $('k-settings').open = false;
  act(() => call('/settings', { cap: +f.get('cap'), gap: +f.get('gap'), notice: +f.get('notice'), soldOut: f.getAll('sold'),
    closed: [...data.settings.closed.filter(n => !data.nights.includes(n)), ...data.nights.filter(n => !open.includes(n))] }));
});
load();
