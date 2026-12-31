// Menu for online ordering. Prices in pence, and the same as the menu page (npm test checks that).
// Used by the order page and by the Worker, which works out every total again itself.
export const FREE_SAUCES = ['House Sauce', 'Signature Chilli', 'Extra Hot Chilli', 'Spiced BBQ'];
const SAUCE = { key: 'sauce', label: 'Sauce (one included)', choices: [...FREE_SAUCES.map(n => [n, 0]), ['Golden Dip', 200], ['No sauce', 0]] };
const DRINK = { key: 'drink', label: 'Drink', choices: [['ICE Cola', 0], ['ICE Cola No Sugar', 0]] };
const FRIES = { key: 'fries', label: 'Fries', choices: [['Fries', 0], ['Crispy Chicken Loaded Fries', 500], ['Pulled Beef Loaded Fries', 700], ['Burnt Ends Loaded Fries', 700], ['Chicken Confit Loaded Fries', 700]] };
// New extras go at the end: saved baskets remember extras by position.
const SMOKED = [['Pulled beef', 500], ['Confit chicken', 500]];
const BEEF = {
  extras: [['Extra patty', 250], ['Extra cheese', 50], ['Turkey bacon', 150], ['Jalapeños', 75], ['Swap to caramelised onions', 100], ...SMOKED],
  leave: ['No pickled onions', 'No cheese', 'No bun'],
};
const CHICKEN = {
  extras: [['Extra cheese', 50], ['Turkey bacon', 150], ['Jalapeños', 75], ['Caramelised onions', 100], ...SMOKED],
  leave: ['No lettuce', 'No cheese', 'No bun'],
};

export const MENU = [
  { section: 'Burgers', items: [
    { id: 'single', name: 'Single Smash', price: 750, desc: 'Beef patty, American cheese and pickled onions in a brioche bun.', groups: [SAUCE], ...BEEF },
    { id: 'double', name: 'Double Smash', price: 1000, desc: 'Two patties, double American cheese and pickled onions.', groups: [SAUCE], ...BEEF },
    { id: 'sigchicken', name: 'Signature Chicken', price: 1050, desc: 'Crisp chicken fillet, hash brown, mozzarella, lettuce and mayonnaise, with a pot of Golden Dip.', extras: CHICKEN.extras, leave: ['No lettuce', 'No cheese', 'No hash brown', 'No mayonnaise', 'No Golden Dip', 'No bun'] },
    { id: 'chicken', name: 'Crispy Buttermilk Chicken', price: 850, desc: 'Crisp chicken fillet with lettuce and American cheese.', groups: [SAUCE], ...CHICKEN },
  ] },
  { section: 'Meal deal', items: [
    { id: 'meal', name: 'Double Smash Meal', price: 1400, desc: 'A Double Smash, fries and an ICE soft drink.', groups: [FRIES, DRINK, SAUCE], ...BEEF },
  ] },
  { section: 'Loaded fries', items: [
    { id: 'chickenlf', name: 'Crispy Chicken Loaded Fries', price: 800, desc: 'Crispy buttermilk chicken over fries, with mozzarella, crispy onions and parsley.', groups: [SAUCE] },
    { id: 'pulled', name: 'Pulled Beef Loaded Fries', price: 1000, desc: 'Slow-smoked pulled beef over fries, with mozzarella, crispy onions and parsley.', groups: [SAUCE] },
    { id: 'burnt', name: 'Burnt Ends Loaded Fries', price: 1000, desc: 'Smoked, caramelised beef burnt ends over fries, with mozzarella, crispy onions and parsley.', groups: [SAUCE] },
    { id: 'confit', name: 'Chicken Confit Loaded Fries', price: 1000, desc: 'Smoked chicken thigh slow-cooked in ghee, over fries, with mozzarella, crispy onions and parsley.', groups: [SAUCE] },
  ] },
  { section: 'Sides', items: [
    { id: 'fries', name: 'Fries', price: 300 },
    { id: 'mac', name: 'Naga Mac Pie', price: 450, desc: 'Baked macaroni pie with three cheeses and gentle chilli.' },
    { id: 'slaw', name: 'House Slaw', price: 300, desc: 'Creamy Texas-style slaw: cabbage, carrot, spring onion and radish in a cumin, cayenne and lime dressing, topped with crispy onions.' },
  ] },
  { section: 'Extra sauces', items: [
    { id: 'xgold', name: 'Extra Golden Dip', price: 200, desc: 'A rich, peppery southern-style gravy for dipping.' },
    { id: 'xhot', name: 'Extra Extra Hot Chilli', price: 100 },
    { id: 'xother', name: 'Any other extra sauce', price: 75, groups: [{ key: 'pot', label: 'Which sauce', choices: [['House Sauce', 0], ['Signature Chilli', 0], ['Spiced BBQ', 0]] }] },
  ] },
  { section: 'Drinks', items: [
    { id: 'shake', name: 'Milkshakes', price: 600, groups: [{ key: 'flavour', label: 'Flavour', choices: [['Vanilla', 0], ['Peanut Butter', 0]] }] },
    { id: 'chai', name: 'Smoked Chai', price: 350, desc: 'Spiced chai poured through a coal-heated clay pot.' },
    { id: 'soda', name: 'ICE soft drinks', price: 200, groups: [DRINK] },
  ] },
  { section: 'Kids', items: [
    { id: 'kids', name: 'Kids Meal', price: 900, desc: 'Served with small fries.', groups: [{ key: 'main', label: 'Main', choices: [['Chicken nuggets', 0], ['Single patty burger', 0]] }] },
  ] },
];

export const ITEMS = Object.fromEntries(MENU.flatMap(s => s.items).map(i => [i.id, i]));
export const MAX_PER_LINE = 10;
export const MAX_ITEMS = 30;
export const gbp = p => '£' + (p / 100).toFixed(2);

// Turns a choice of { id, q, picks: {group: index}, extras: [index], leave: [index] } into a priced line.
// Returns null if the choice isn't valid.
export function priceLine(raw) {
  const item = raw && typeof raw.id === 'string' && Object.hasOwn(ITEMS, raw.id) ? ITEMS[raw.id] : null;
  const q = raw?.q;
  if (!item || !Number.isInteger(q) || q < 1 || q > MAX_PER_LINE) return null;
  let price = item.price;
  const parts = [];
  for (const g of item.groups || []) {
    const i = raw.picks?.[g.key];
    if (!Number.isInteger(i) || !g.choices[i]) return null;
    const [name, add] = g.choices[i];
    price += add;
    parts.push(name + (add ? ` (+${gbp(add)})` : ''));
  }
  for (const [field, list] of [['extras', item.extras], ['leave', item.leave]]) {
    const chosen = raw[field] ?? [];
    if (!Array.isArray(chosen) || new Set(chosen).size !== chosen.length) return null;
    for (const i of [...chosen].sort()) {
      const c = Number.isInteger(i) ? list?.[i] : undefined;
      if (!c) return null;
      if (field === 'extras') { price += c[1]; parts.push(`${c[0]} (+${gbp(c[1])})`); } else parts.push(c);
    }
  }
  return { id: item.id, n: item.name, o: parts.join(' · '), p: price, q };
}
