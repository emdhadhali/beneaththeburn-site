import { gbp } from './menu.js';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const token = new URLSearchParams(location.search).get('o') || '';
const dayName = d => new Date(d + 'T12:00:00Z').toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' });
const clock = t => { const [h, m] = t.split(':').map(Number); return `${h % 12 || 12}:${String(m).padStart(2, '0')}pm`; };
const api = '/api/orders/' + encodeURIComponent(token);
let order = null, timer, tries = 0;

const HEAD = {
  pending: ['Checking your payment', "This usually takes a few seconds. If you haven't paid yet, you can still finish below."],
  paid: ['Order confirmed', ''],
  ready: ['Your order is ready', ''],
  done: ['Order handed over', 'Thank you. Enjoy your food.'],
  void: ['Order cancelled', 'This order was cancelled. Please message us if you have a question about your refund.'],
  expired: ["This order wasn't paid", "Your payment didn't go through, so we haven't made this order."],
  cancelled: ["This order wasn't paid", 'You started a new order instead, so this one was closed.'],
};
function draw() {
  const o = order, live = ['paid', 'ready'].includes(o.status), kerb = o.method === 'kerbside';
  const [h, p] = HEAD[o.status];
  if ($('s-title').textContent !== h) $('s-title').textContent = h;
  $('s-intro').textContent = p || (kerb ? "Park near the café, then tap the button below and we'll bring your food to the car." : 'Come to the café at your time and give your order number.');
  $('s-body').hidden = false;
  $('s-no').hidden = !o.no; $('s-no').textContent = o.no ? 'Web ' + o.no : '';
  $('s-facts').innerHTML = `<dt>When</dt><dd>${esc(dayName(o.night))}, ${clock(o.slot)}</dd><dt>How</dt><dd>${kerb ? 'Kerbside pickup' : 'Collection'}, Roll With It Café, Pump Lane, Hayes UB3 3NB</dd>
    ${o.name ? `<dt>Name</dt><dd>${esc(o.name)}</dd>` : ''}${o.car?.reg ? `<dt>Car</dt><dd>${esc(o.car.make)} ${esc(o.car.model)}, ${esc(o.car.reg)}</dd>` : ''}${o.allergy ? `<dt>Allergy note</dt><dd>${esc(o.allergy)}</dd>` : ''}`;
  $('s-lines').innerHTML = o.lines.map(l => `<li><b>${l.q} × ${esc(l.n)}</b><i>${gbp(l.p * l.q)}</i>${l.o ? `<span>${esc(l.o)}</span>` : ''}</li>`).join('');
  $('s-total').textContent = gbp(o.total);
  $('s-payrow').hidden = !o.pay; if (o.pay) $('s-pay').href = o.pay;
  $('s-again').hidden = !['expired', 'cancelled'].includes(o.status);
  $('s-save').hidden = !live;
  $('s-here').hidden = !(live && kerb && !o.arrived);
  $('s-thanks').hidden = !(live && kerb && o.arrived);
}
async function load() {
  clearTimeout(timer);
  try {
    const res = await fetch(api), out = await res.json();
    if (res.status === 404) { $('s-title').textContent = 'Order not found'; $('s-intro').textContent = out.error; return; }
    if (!res.ok) throw 0;
    const was = order?.status;
    order = out; draw();
    if (order.status === 'paid' && was !== 'paid') try { localStorage.removeItem('btb-basket'); localStorage.removeItem('btb-order'); } catch { /* nothing saved */ }
    if (['done', 'void', 'expired', 'cancelled'].includes(order.status)) return;
  } catch { if (!order) $('s-intro').textContent = "We can't load your order. Check your connection. This page will keep trying."; }
  tries++;
  timer = setTimeout(load, order?.status === 'pending' && tries < 30 ? 5000 : 30000);
}
$('s-here').addEventListener('submit', async e => {
  e.preventDefault();
  const b = $('s-here').querySelector('button');
  b.disabled = true; $('s-error').textContent = '';
  try {
    const res = await fetch(api + '/arrived', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ parked: $('s-parked').value }) });
    const out = await res.json();
    if (!res.ok) throw new Error(out.error);
    order = out; draw(); $('s-thanks').focus();
  } catch (err) { $('s-error').textContent = err instanceof TypeError || err instanceof SyntaxError ? "That didn't send. Check your connection and try again." : err.message; }
  b.disabled = false;
});
$('s-save').addEventListener('click', () => {
  const o = order, lines = [
    'BENEATH THE BURN', 'Order Web ' + o.no, '',
    `${dayName(o.night)}, ${clock(o.slot)}`, o.method === 'kerbside' ? 'Kerbside pickup' : 'Collection', 'Roll With It Café, Pump Lane, Hayes UB3 3NB',
    o.car ? `Car: ${o.car.make} ${o.car.model}, ${o.car.reg}` : null, o.allergy ? 'Allergy note: ' + o.allergy : null, '',
    ...o.lines.flatMap(l => [`${l.q} x ${l.n}  ${gbp(l.p * l.q)}`, l.o ? '   ' + l.o : null]), '', 'Total paid: ' + gbp(o.total), '',
    'Your order page: ' + location.href, '', $('s-legal').textContent.replace(/\s+/g, ' ').trim(),
  ].filter(x => x !== null);
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob(['\ufeff' + lines.join('\r\n')], { type: 'text/plain;charset=utf-8' }));
  a.download = `beneath-the-burn-web-${o.no}.txt`;
  a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
});
addEventListener('visibilitychange', () => { if (!document.hidden && order) load(); });
load();
