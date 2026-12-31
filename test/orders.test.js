import { test, before, after, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { start } from './helpers.js';
import { MENU, priceLine } from '../js/menu.js';

let t, conf;
before(async () => { t = await start(); });
after(() => t.mf.dispose());
beforeEach(async () => {
  await t.kitchen('/settings', { accepting: true, cap: 3, gap: 15, soldOut: [], closed: [] });
  const db = await t.mf.getD1Database('DB');
  await db.batch([db.prepare('DELETE FROM orders'), db.prepare('DELETE FROM hits')]);
  t.sumup.down = false;
  conf = await t.call('/config');
});
const last = () => conf.nights.at(-1);
const order = (over = {}) => ({
  items: [{ id: 'double', q: 1, picks: { sauce: 4 }, extras: [1], leave: [] }], method: 'kerbside', make: 'Toyota', model: 'Yaris', reg: 'ab12 cde',
  name: 'Test', phone: '07000 000000', allergensRead: true, night: last().night, slot: last().slots[0].t, ...over,
});
const pay = async token => {
  const c = [...t.sumup.checkouts.values()].find(c => c.checkout_reference === token);
  c.status = 'PAID';
  return t.call('/sumup', { event_type: 'CHECKOUT_STATUS_CHANGED', id: c.id });
};

test('menu prices match the menu page', () => {
  const html = readFileSync(new URL('../menu.html', import.meta.url), 'utf8').replaceAll('&amp;', '&');
  for (const i of MENU.flatMap(s => s.items)) {
    const price = '£' + (i.price % 100 ? (i.price / 100).toFixed(2) : i.price / 100);
    assert.ok(html.includes(`<b>${i.name}</b><i>${price}</i>`), i.name);
  }
});

test('prices are worked out from the menu, and bad choices are refused', () => {
  assert.equal(priceLine({ id: 'meal', q: 2, picks: { fries: 2, drink: 0, sauce: 4 }, extras: [0], leave: [] }).p, 1400 + 700 + 200 + 250);
  assert.equal(priceLine({ id: 'single', q: 1, picks: { sauce: 0 }, extras: [5, 6], leave: [] }).p, 750 + 500 + 500);
  assert.equal(priceLine({ id: 'chicken', q: 1, picks: { sauce: 0 }, extras: [4], leave: [] }).o, 'House Sauce · Pulled beef (+£5.00)');
  assert.deepEqual(priceLine({ id: 'sigchicken', q: 1, extras: [5], leave: [3] }), { id: 'sigchicken', n: 'Signature Chicken', o: 'Confit chicken (+£5.00) · No mayonnaise', p: 1050 + 500, q: 1 });
  for (const bad of [null, {}, { id: 'constructor', q: 1 }, { id: 'fries', q: 0 }, { id: 'fries', q: 1.5 }, { id: 'single', q: 1 }, { id: 'single', q: 1, picks: { sauce: 9 } },
    { id: 'single', q: 1, picks: { sauce: 0 }, extras: [0, 0] }, { id: 'fries', q: 1, extras: [0] }]) assert.equal(priceLine(bad), null);
});

test('kerbside order: pay, show in the kitchen, arrive, hand over', async () => {
  const o = await t.call('/orders', order());
  assert.equal(o.status, 200, o.error);
  const c = [...t.sumup.checkouts.values()].at(-1);
  assert.equal(c.amount, 12.5);
  assert.equal((await t.kitchen('?night=' + last().night)).orders.length, 0, 'unpaid orders stay out of the kitchen');
  assert.equal((await t.call(`/orders/${o.token}/arrived`, {})).status, 409);
  await pay(o.token);
  await pay(o.token);
  const k = (await t.kitchen('?night=' + last().night)).orders;
  assert.equal(k.length, 1);
  assert.deepEqual(k[0].car, { make: 'Toyota', model: 'Yaris', reg: 'AB12CDE' });
  assert.equal(k[0].no, 1);
  assert.equal((await t.kitchen('/orders/' + o.token, { status: 'done' })).ok, true);
  assert.equal((await t.call('/orders/' + o.token)).status, 'done');
});

test('a notification without a real payment does not confirm an order', async () => {
  const o = await t.call('/orders', order());
  const c = [...t.sumup.checkouts.values()].at(-1);
  await t.call('/sumup', { id: c.id });
  assert.equal((await t.call('/orders/' + o.token)).status, 'pending');
  c.amount = 0.01;
  await pay(o.token);
  assert.equal((await t.call('/orders/' + o.token)).status, 'pending');
});

test('missing details are refused', async () => {
  for (const [over, part] of [[{ reg: '' }, 'registration'], [{ make: '' }, 'make'], [{ model: ' ' }, 'model'], [{ name: '' }, 'name'], [{ phone: 'x' }, 'mobile'], [{ allergensRead: false }, 'allergen'],
    [{ items: [] }, 'empty'], [{ slot: '18:00' }, 'time'], [{ night: '2027-01-09' }, 'time'], [{ method: 'delivery' }, 'collection']]) {
    const r = await t.call('/orders', order(over));
    assert.ok(r.status >= 400 && r.error.includes(part), part + ': ' + r.error);
  }
  assert.equal((await t.call('/orders', order({ method: 'collect', make: '', model: '', reg: '' }))).status, 200);
});

test('a time fills up, even when everyone orders at once', async () => {
  const r = await Promise.all(Array.from({ length: 6 }, () => t.call('/orders', order())));
  assert.equal(r.filter(x => x.status === 200).length, 3);
  const c = await t.call('/config');
  assert.equal(c.nights.at(-1).slots[0].full, true);
});

test('coming back to change an order frees its place and stops a second charge', async () => {
  await t.kitchen('/settings', { cap: 1 });
  const a = await t.call('/orders', order());
  const b = await t.call('/orders', order({ previous: a.token }));
  assert.equal(b.status, 200, b.error);
  [...t.sumup.checkouts.values()].find(c => c.checkout_reference === b.token).status = 'PAID';
  assert.equal((await t.call('/orders', order({ previous: b.token }))).paid, b.token);
});

test('if SumUp is down, nothing is kept', async () => {
  t.sumup.down = true;
  assert.equal((await t.call('/orders', order())).status, 502);
  assert.equal((await t.call('/config')).nights.at(-1).slots[0].full, false);
});

test('sold out items, closed nights and the off switch', async () => {
  await t.kitchen('/settings', { soldOut: ['double'] });
  assert.match((await t.call('/orders', order())).error, /sold out/);
  await t.kitchen('/settings', { soldOut: [], closed: [last().night] });
  assert.equal((await t.call('/orders', order())).status, 409);
  await t.kitchen('/settings', { accepting: false });
  assert.deepEqual(await t.call('/config'), { status: 200, open: false });
  assert.equal((await t.call('/orders', order())).status, 409);
});

test('the kitchen needs the passcode', async () => {
  for (let i = 0; i < 10; i++) assert.equal((await t.call('/kitchen', null, { authorization: 'Bearer nope' })).status, 401);
  assert.equal((await t.kitchen()).status, 429);
});

test('customer details are erased after 30 days and the sale is kept', async () => {
  const o = await t.call('/orders', order());
  await pay(o.token);
  const db = await t.mf.getD1Database('DB');
  await db.prepare("UPDATE orders SET night = '2026-01-02'").run();
  await (await t.mf.getWorker()).scheduled({ cron: '7 * * * *' });
  const row = await db.prepare('SELECT * FROM orders').first();
  assert.deepEqual([row.name, row.phone, row.car_reg, row.total], [null, null, null, 1250]);
});
