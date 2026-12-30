import os
OUT=os.path.dirname(os.path.abspath(__file__))
IG='https://www.instagram.com/beneaththeburn/'
# Company name and number are shown on every page (Trading Disclosures Regulations 2015).
# TRADING_ADDRESS is where we trade. It is not the registered office, so never label it as that.
COMPANY='Ali Management Limited'
COMPANY_NO='12861820'
TRADING_ADDRESS='Roll With It Café, Pump Lane, Hayes UB3 3NB'
# Business email. Required by the E-Commerce Regulations 2002, reg 6. Every page picks it up from here.
EMAIL='beneaththeburn00@gmail.com'
UPDATED='28 December 2026'
NAV=[('index.html','Home'),('menu.html','Menu'),('about.html','About'),('allergens.html','Allergens'),('contact.html','Contact')]
def page(fn,title,desc,body,head=''):
    nav=''.join(f'<li><a href="{h}"{" aria-current=page" if h==fn else ""}>{t}</a></li>' for h,t in NAV)
    nav+=f'<li><a class="cta" href="order.html"{" aria-current=page" if fn=="order.html" else ""}>Order</a></li>'
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:search" content="Beneath the Burn website, {desc} Multi-page site for a halal smash burger and smoked meats kitchen in Hayes: home, menu with prices, order and collect, about, allergens and contact pages. Dark charcoal pages with an ivory serif wordmark and copper accents.">
<link rel="stylesheet" href="css/site.css">
{head}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<nav aria-label="Main"><div class="wrap"><a class="mark" href="index.html">BENEATH THE BURN</a><ul>{nav}</ul></div></nav>
<main id="main" tabindex="-1">
{body}
</main>
<footer><div class="wrap"><span class="mark">BENEATH THE BURN</span><span>Look closer. Taste deeper.</span><span>Roll With It Café, Pump Lane, Hayes UB3 3NB</span><span><a href="{IG}">@beneaththeburn on Instagram</a></span></div>
<div class="wrap legal"><ul><li><a href="terms.html">Terms</a></li><li><a href="refunds.html">Refunds</a></li><li><a href="privacy.html">Privacy and cookies</a></li><li><a href="accessibility.html">Accessibility</a></li></ul>
<p>Beneath the Burn is a trading name of {COMPANY}, registered in England and Wales, company number {COMPANY_NO}. Trading address: {TRADING_ADDRESS}.{f' Email: <a href="mailto:{EMAIL}">{EMAIL}</a>.' if EMAIL else ''}</p></div></footer>
</body>
</html>
'''
    open(os.path.join(OUT,fn),'w').write(html)

def script(name): return f'<link rel="stylesheet" href="css/order.css">\n<script type="module" src="js/{name}.js"></script>\n'

# HOME
page('index.html','Beneath the Burn','Halal smash burgers and smoked beef, Friday and Saturday evenings in Hayes.',f'''
<header class="hero">
 <div class="lock">
  <h1 style="margin:0"><img src="img/wordmark.svg" alt="Beneath the Burn"></h1>
  <p class="tag">Look closer. Taste deeper.</p>
  <p class="lede">Halal smash burgers, smoked beef and spice-led sauces. Friday and Saturday evenings in Hayes, from January 2027.</p>
  <div class="btns"><a class="btn solid" href="order.html">Order ahead</a><a class="btn" href="menu.html">See the menu</a></div>
 </div>
</header>
<section><div class="wrap cards">
 <div><h2 class="label">What we cook</h2><p class="big">Smash burgers &amp; smoked beef</p><p style="color:var(--mute)">British beef smashed thin on the plate, and chuck smoked slowly for pulled beef and burnt ends. Every piece of meat is halal.</p><p><a href="menu.html">The menu</a></p></div>
 <div><h2 class="label">When</h2><p class="big">Friday &amp; Saturday</p><p>7pm to 11pm</p><p style="color:var(--mute)">Opening January 2027. Dates go up on Instagram first.</p></div>
 <div><h2 class="label">How</h2><p class="big">Walk in or order ahead</p><p style="color:var(--mute)">Order at the counter, or order online, pay, and pick a time. Collect from the café, or wait in your car and we'll bring it out.</p><p><a href="order.html">How ordering works</a></p></div>
</div></section>
''')

def item(name,price,desc=''):
    return f'<div class="item"><b>{name}</b><i>{price}</i>{f"<p>{desc}</p>" if desc else ""}</div>'

page('menu.html','Menu · Beneath the Burn','Smash burgers, a meal deal, chicken and smoked beef loaded fries, sides, sauces, shakes and smoked chai, with prices.',f'''
<section class="page-head"><div class="wrap"><h1>Menu</h1><div class="rule"></div><p class="intro">All our meat is halal. Please tell us about any allergies before you order, and see our <a href="allergens.html">allergen guide</a>.</p></div></section>
<section style="border-top:0;padding-top:48px"><div class="wrap cols">
 <div><h2 class="label">Burgers</h2>
  {item("Single Smash","£7.50","A smashed British beef patty with American cheese and pickled onions in a soft brioche bun, with your choice of sauce.")}
  {item("Double Smash","£10","Two smashed patties, double American cheese and pickled onions, with your choice of sauce.")}
  {item("Signature Chicken","£10.50","A crisp buttermilk chicken fillet with a hash brown, mozzarella, lettuce and mayonnaise. Comes with a pot of Golden Dip, our peppery gravy.")}
  {item("Crispy Buttermilk Chicken","£8.50","A crisp buttermilk chicken fillet with lettuce, American cheese and your choice of sauce.")}
 </div>
 <div><h2 class="label">Meal deal</h2>
  {item("Double Smash Meal","£14","A Double Smash, fries and an ICE soft drink. Swap the fries for Crispy Chicken Loaded Fries for £5 more, or any smoked loaded fries for £7 more.")}
 </div>
 <div><h2 class="label">Make it yours</h2>
  {item("Extra patty","£2.50","On a Single or Double Smash.")}
  {item("Extra cheese","£0.50")}
  {item("Turkey bacon","£1.50")}
  {item("Jalapeños","£0.75")}
  {item("Caramelised onions","£1","Swap the pickled onions for caramelised onions.")}
  {item("Pulled beef","£5","Slow-smoked pulled beef chuck, added to any burger.")}
  {item("Confit chicken","£5","A piece of smoked chicken thigh slow-cooked in ghee, added to any burger.")}
  <p class="note">Want something left off? Ask for no pickled onions, no cheese or no bun.</p>
 </div>
 <div><h2 class="label">Loaded fries</h2>
  <p class="note" style="margin:0 0 20px">Every loaded fries comes with mozzarella, crispy onions and parsley, plus your choice of sauce.</p>
  {item("Crispy Chicken Loaded Fries","£8","Crispy buttermilk chicken over fries.")}
  {item("Pulled Beef Loaded Fries","£10","Slow-smoked pulled beef chuck over fries.")}
  {item("Burnt Ends Loaded Fries","£10","Smoked, caramelised beef burnt ends over fries.")}
  {item("Chicken Confit Loaded Fries","£10","Smoked chicken thigh slow-cooked in ghee, over fries.")}
  <p class="note">Ask about this weekend's smoked specials.</p>
 </div>
 <div><h2 class="label">Sides</h2>
  {item("Fries","£3")}
  {item("Naga Mac Pie","£4.50","Baked macaroni pie with three cheeses and a gentle chilli warmth.")}
  {item("House Slaw","£3","Creamy Texas-style slaw: cabbage, carrot, spring onion and radish in a cumin, cayenne and lime dressing, topped with crispy onions.")}
 </div>
 <div><h2 class="label">Sauces</h2>
  <ul class="chips"><li>House Sauce</li><li>Signature Chilli</li><li>Extra Hot Chilli</li><li>Golden Dip</li><li>Spiced BBQ</li></ul>
  <p class="note" style="margin:0 0 20px">One sauce comes with every burger and loaded fries: House Sauce, Signature Chilli, Extra Hot Chilli or Spiced BBQ. Golden Dip is £2 extra. The Signature Chicken comes with Golden Dip instead of a choice of sauce.</p>
  {item("Extra Golden Dip","£2","A rich, peppery southern-style gravy for dipping.")}
  {item("Extra Extra Hot Chilli","£1")}
  {item("Any other extra sauce","£0.75")}
 </div>
 <div><h2 class="label">Drinks</h2>
  {item("Milkshakes","£6","Vanilla · Peanut Butter")}
  {item("Smoked Chai","£3.50","Spiced chai poured through a coal-heated clay pot.")}
  {item("ICE soft drinks","£2","Cola · Cola No Sugar")}
 </div>
 <div><h2 class="label">Kids</h2>
  {item("Kids Meal","£9","Chicken nuggets and small fries, or a single patty burger and small fries.")}
 </div>
</div></section>
''')

page('order.html','Order · Beneath the Burn','Order online, pick a time, and collect from the café or have it brought to your car.',f'''
<section class="page-head"><div class="wrap"><h1>Order</h1><div class="rule"></div><p class="intro">Cooked for your time at Roll With It Café in Hayes, Friday and Saturday, 7pm to 11pm. Collect it inside, or wait in your car and we'll bring it out.</p></div></section>
<section style="border-top:0;padding-top:40px">
 <div class="wrap">
  <p id="o-loading">Loading the menu…</p>
  <noscript><p>Online ordering needs JavaScript. You can also order at the counter when we're open.</p></noscript>
  <div id="o-closed" hidden><div class="split">
   <div><h2>Online ordering isn't open right now</h2><div class="rule"></div><div class="prose"><p>When it opens, you'll choose your food here, pick a time, pay, and choose collection or kerbside pickup.</p><p>Dates go up on <a href="{IG}">Instagram</a> first.</p></div></div>
   <div><h2>Walk in</h2><div class="rule"></div><div class="prose"><p>You can order at the counter when we're open. Card and contactless are accepted.</p><p>Got an allergy? Tell us before you order, and read our <a href="allergens.html">allergen guide</a>.</p></div></div>
  </div></div>
  <div id="o-app" class="o-layout" hidden>
   <div>
    <p class="note warn">Got an allergy? Read our <a href="allergens.html">allergen guide</a> before you choose. If you're not sure about anything, message us before you order.</p>
    <div id="o-menu" class="o-menu"></div>
   </div>
   <div class="o-side" id="o-basket">
    <h2>Your order</h2>
    <ul class="o-lines" id="o-lines"></ul>
    <p class="o-total"><span>Total</span><b id="o-total">£0.00</b></p>
    <form id="o-form">
     <fieldset><legend>How would you like it?</legend><div class="o-opts">
      <label class="o-opt"><input type="radio" name="method" value="collect" required><span>Collection</span></label>
      <label class="o-opt"><input type="radio" name="method" value="kerbside"><span>Kerbside, to my car</span></label></div></fieldset>
     <fieldset id="o-car" hidden disabled><legend>Your car</legend>
      <div class="o-field"><label for="f-make">Make</label><input id="f-make" name="make" maxlength="30" autocomplete="off" required placeholder="Toyota"></div>
      <div class="o-field"><label for="f-model">Model</label><input id="f-model" name="model" maxlength="30" autocomplete="off" required placeholder="Yaris"></div>
      <div class="o-field"><label for="f-reg">Registration</label><input id="f-reg" name="reg" maxlength="12" autocomplete="off" autocapitalize="characters" spellcheck="false" required placeholder="AB12 CDE"></div>
      <p class="note">When you're parked outside, tap "I'm here" on your order page and we'll bring your food out.</p></fieldset>
     <fieldset><legend>Which night?</legend><div class="o-opts" id="o-nights"></div></fieldset>
     <fieldset><legend>What time?</legend><div class="o-opts" id="o-slots"></div></fieldset>
     <fieldset><legend>Your details</legend>
      <div class="o-field"><label for="f-name">Name</label><input id="f-name" name="name" maxlength="60" autocomplete="name" required></div>
      <div class="o-field"><label for="f-phone">Mobile number</label><input id="f-phone" name="phone" type="tel" maxlength="20" autocomplete="tel" required aria-describedby="h-phone"><small id="h-phone">Only used if there's a question about your order.</small></div>
      <div class="o-field"><label for="f-allergy">Allergies (optional)</label><textarea id="f-allergy" name="allergy" rows="2" maxlength="300" aria-describedby="h-allergy"></textarea><small id="h-allergy">By filling this in, you agree that we can use it to prepare your order safely.</small></div></fieldset>
     <label class="o-check"><input type="checkbox" name="allergensRead" required><span>I've read the <a href="allergens.html" target="_blank" rel="noopener">allergen guide (opens in a new tab)</a>.</span></label>
     <p class="o-error" id="o-error" role="alert" tabindex="-1" hidden></p>
     <button class="btn solid" id="o-pay" type="submit">Pay</button>
     <p class="note">You'll pay by card on SumUp's secure page. By paying you agree to our <a href="terms.html">terms</a> and <a href="refunds.html">refund policy</a>. Our <a href="privacy.html">privacy page</a> explains how we use your details.</p>
    </form>
   </div>
  </div>
 </div>
</section>
<a class="o-bar" id="o-bar" href="#o-basket" hidden><span id="o-bar-text"></span><span>View order</span></a>
<div class="o-live" id="o-live" aria-live="polite"></div>
<dialog class="o-dialog" id="o-item" aria-labelledby="o-item-title"><form id="o-item-form"><div class="in" id="o-item-body"></div><div class="acts"><button type="button" class="btn" data-close>Back</button><button type="submit" class="btn solid" id="o-item-add">Add to order</button></div></form></dialog>
''',script('order'))

page('order-status.html','Your order · Beneath the Burn','Your order details and kerbside check-in.',f'''
<section class="page-head"><div class="wrap"><h1 id="s-title" aria-live="polite">Your order</h1><div class="rule"></div><p class="intro" id="s-intro">Loading your order…</p></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap split" id="s-body" hidden>
 <div>
  <p class="s-no" id="s-no" hidden></p>
  <p id="s-payrow" hidden><a class="btn solid" id="s-pay" href="order.html">Finish paying</a></p>
  <p id="s-again" hidden><a class="btn solid" href="order.html">Order again</a></p>
  <form class="s-box" id="s-here" hidden><div class="o-field"><label for="s-parked">Where are you parked? (optional)</label><input id="s-parked" maxlength="80" autocomplete="off" placeholder="Right outside the café"></div>
   <button class="btn solid" type="submit">I'm here</button><p class="o-err" id="s-error" role="alert"></p></form>
  <p class="s-box" id="s-thanks" tabindex="-1" hidden>Thanks, we know you're here. Stay in your car and we'll bring your food out.</p>
  <dl id="s-facts"></dl>
 </div>
 <div><h2 class="label">What you ordered</h2><ul class="o-lines" id="s-lines"></ul><p class="o-total"><span>Total</span><b id="s-total"></b></p>
  <p style="margin-top:26px"><button class="btn" type="button" id="s-save" hidden>Save my receipt</button></p>
  <p class="note">Keep this page open or bookmark it, because it's how you get back to your order. Something wrong? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or message us on <a href="{IG}">Instagram</a>. See our <a href="terms.html">terms</a> and <a href="refunds.html">refund policy</a>.</p>
  <p class="note" id="s-legal">Sold by {COMPANY}, trading as Beneath the Burn, company number {COMPANY_NO}, {TRADING_ADDRESS}. {EMAIL}</p></div>
</div></section>
''',script('status')+'<meta name="robots" content="noindex">\n<meta name="referrer" content="no-referrer">\n')

page('kitchen.html','Kitchen · Beneath the Burn','Online orders for the kitchen.','''
<section style="border-top:0;padding-top:36px"><div class="wrap">
 <form id="k-login" class="k-login" hidden><h1>Kitchen</h1><div class="rule"></div><div class="o-field"><label for="k-code">Passcode</label><input id="k-code" type="password" autocomplete="current-password" required></div><p class="o-err" id="k-msg" role="alert"></p><button class="btn solid">Open</button></form>
 <div id="k-app" hidden>
  <div class="k-top"><h1>Online orders</h1><label>Night <select id="k-night"></select></label><button class="btn" type="button" id="k-sound">Turn on sound</button></div>
  <p><b id="k-counts"></b><br><span class="note" id="k-net" role="status"></span></p>
  <p class="o-error" id="k-alert" role="alert" hidden></p>
  <h2 class="label">To cook</h2><div class="k-cards" id="k-new"></div>
  <h2 class="label">Ready</h2><div class="k-cards" id="k-ready"></div>
  <div class="k-top"><b id="k-state"></b><button class="btn" type="button" id="k-toggle"></button></div>
  <details class="k-set" id="k-settings"><summary>Times, nights and sold out items</summary><form id="k-set">
   <div class="k-row"><div class="o-field"><label for="k-cap">Orders per time</label><input id="k-cap" name="cap" type="number" min="1" max="50" required></div>
   <div class="o-field"><label for="k-gap">Minutes between times</label><select id="k-gap" name="gap"><option>15</option><option>30</option><option>60</option></select></div>
   <div class="o-field"><label for="k-notice">Shortest notice, in minutes</label><input id="k-notice" name="notice" type="number" min="0" max="180" required></div></div>
   <fieldset><legend>Nights open for online orders</legend><div id="k-nights"></div></fieldset>
   <fieldset><legend>Sold out</legend><div id="k-sold"></div></fieldset>
   <p><button class="btn solid">Save</button></p></form></details>
  <h2 class="label">Handed over or cancelled</h2><div class="k-cards" id="k-done"></div>
  <p><button class="btn" type="button" id="k-out">Sign out</button></p>
 </div>
</div></section>
''',script('kitchen')+'<meta name="robots" content="noindex">\n')

page('about.html','About · Beneath the Burn','The story behind Beneath the Burn.',f'''
<section class="page-head"><div class="wrap"><h1>About</h1><div class="rule"></div></div></section>
<section style="border-top:0;padding-top:32px"><div class="wrap split">
 <div><blockquote>Understated on the outside. <span>Unmistakable</span> when you get closer.</blockquote></div>
 <div class="prose">
  <p>A fire can look as if it has gone quiet. The flames disappear, the surface turns black, and everything looks spent. Move the coals and the glow is still there.</p>
  <p>That is the idea behind Beneath the Burn: dark bark on slow-smoked beef, a modest café kitchen, and food that rewards anyone who looks a little closer.</p>
  <p>We use American smoking and smash-burger techniques with South Asian flavour, and every piece of meat is halal.</p>
 </div>
</div></section>
''')

page('allergens.html','Allergens · Beneath the Burn','Allergen information for our menu.',f'''
<section class="page-head"><div class="wrap"><h1>Allergens</h1><div class="rule"></div><p class="intro">Please tell us about any allergy before you order, even if you've eaten with us before. We cook in a shared café kitchen that handles gluten, milk, egg, mustard and peanuts, so we can't guarantee any dish is free from traces.</p></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap"><h2 class="label">Where the 14 allergens are</h2>
<p class="note warn"><b>This guide isn't finished.</b> We're still checking some product labels. If an item is listed under "checking", treat it as if it contains that allergen. We'll complete this guide before we take paid orders.</p>
<div class="tablewrap" role="region" aria-label="Allergen table" tabindex="0"><table role="table">
<thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col">Allergen</th><th role="columnheader" scope="col">Contains</th><th role="columnheader" scope="col">May contain, or still checking</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th role="rowheader" scope="row">Peanuts</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>Peanut Butter milkshake</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>May contain, from the naga pickle we use: Signature Chilli, Naga Mac Pie</td></tr>
<tr role="row"><th role="rowheader" scope="row">Nuts</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None in our recipes</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>May contain, from the naga pickle we use: Signature Chilli, Naga Mac Pie</td></tr>
<tr role="row"><th role="rowheader" scope="row">Milk</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>All burgers with cheese, extra cheese, Signature Chicken, Crispy Buttermilk Chicken, all loaded fries (mozzarella), Chicken Confit (ghee), Naga Mac Pie, both milkshakes, Smoked Chai</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: chicken nuggets, Pulled Beef</td></tr>
<tr role="row"><th role="rowheader" scope="row">Cereals containing gluten</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>Burger buns (all burgers), Signature Chicken, Crispy Buttermilk Chicken, all loaded fries and House Slaw (crispy onions), chicken nuggets, Naga Mac Pie, Peanut Butter milkshake, Signature Chilli</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: Spiced BBQ, Pulled Beef, Burnt Ends, fries, turkey bacon, soft drinks</td></tr>
<tr role="row"><th role="rowheader" scope="row">Egg</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>House Sauce, Signature Chicken (mayonnaise), Naga Mac Pie, House Slaw</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: burger buns, crispy chicken, chicken nuggets, Pulled Beef</td></tr>
<tr role="row"><th role="rowheader" scope="row">Mustard</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>House Sauce, Signature Chilli, Naga Mac Pie, Spiced BBQ, Pulled Beef, Burnt Ends</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: House Slaw and Signature Chicken (mayo label)</td></tr>
<tr role="row"><th role="rowheader" scope="row">Sesame</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: burger buns</td></tr>
<tr role="row"><th role="rowheader" scope="row">Soya</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>May contain: chicken nuggets. Checking: burger buns, cheese slices, crispy chicken, hash brown (Signature Chicken), Pulled Beef, turkey bacon, both milkshakes</td></tr>
<tr role="row"><th role="rowheader" scope="row">Celery</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: House Sauce, Extra Hot Chilli, Golden Dip (also served with the Signature Chicken), Pulled Beef, turkey bacon</td></tr>
<tr role="row"><th role="rowheader" scope="row">Sulphites</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: pickled onions (Single and Double Smash), jalapeños, turkey bacon, Naga Mac Pie, House Slaw, House Sauce, Signature Chilli, Extra Hot Chilli, Golden Dip (also served with the Signature Chicken), hash brown (Signature Chicken), crispy onions (all loaded fries and House Slaw), soft drinks</td></tr>
<tr role="row"><th role="rowheader" scope="row">Fish, crustaceans, molluscs, lupin</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None in our current recipes</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Not used in our recipes, but we cook in a shared kitchen</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:24px">Burgers and loaded fries come with a sauce, so check the sauce as well as the dish. If you add an extra, such as pulled beef or confit chicken, check its line too. The Kids Meal is either nuggets or a single patty burger, so check those lines. Recipes and suppliers can change, so always ask us when you order. We'll also give you allergen information when you collect.</p>
</div></section>
''')

page('contact.html','Contact · Beneath the Burn','Find us and get in touch.',f'''
<section class="page-head"><div class="wrap"><h1>Contact</h1><div class="rule"></div></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap cards">
 <div><h2 class="label">Find us</h2><p class="big">Roll With It Café</p><p>Pump Lane, Hayes UB3 3NB</p><p style="color:var(--mute)">Collection and kerbside pickup only.</p></div>
 <div><h2 class="label">Opening</h2><p class="big">Friday &amp; Saturday</p><p>7pm to 11pm</p><p style="color:var(--mute)">From January 2027.</p></div>
 <div><h2 class="label">Message us</h2><p class="big">Instagram or email</p><p><a href="{IG}">@beneaththeburn</a></p><p style="color:var(--mute)">For questions, events and dates.</p>{f'<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>' if EMAIL else ''}</div>
 <div><h2 class="label">Company details</h2><p class="big">{COMPANY}</p><p>Trading as Beneath the Burn. Registered in England and Wales, company number {COMPANY_NO}.</p><p style="color:var(--mute)">Trading address: {TRADING_ADDRESS}.</p></div>
</div></section>
''')
def legal(fn,title,desc,intro,body):
    page(fn,f'{title} · Beneath the Burn',desc,f'''
<section class="page-head"><div class="wrap"><h1>{title}</h1><div class="rule"></div><p class="intro">{intro}</p></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap legaltext">{body}<p class="note">Last updated {UPDATED}.</p></div></section>
''')

contact = f'message us on <a href="{IG}">Instagram</a>'+(f', email <a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else '')+f' or write to {COMPANY}, {TRADING_ADDRESS}'

legal('privacy.html','Privacy and cookies','What personal data we use, why, and your rights.',f"{COMPANY}, trading as Beneath the Burn, decides how your personal data is used. We collect as little as we can.",f'''
<h2>What this website collects</h2>
<p>You can read this website without telling us anything. It has no accounts, analytics, advertising or tracking. We only collect your details if you place an order. Our web hosts, GitHub and Cloudflare, handle visitors' IP addresses to deliver the website and keep it secure, under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a> and <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare's privacy policy</a>.</p>
<h2 id="cookies">Cookies</h2>
<p>We don't set cookies. If you start an order, your browser remembers what's in it and which order is yours, so you don't lose it if you leave the page. That's needed for ordering to work, so there is no cookie banner to accept. You can clear it in your browser settings. The fonts are served from this website, not from Google. Links to SumUp and Instagram open their own websites, which set their own cookies and have their own policies.</p>
<h2>When you order online</h2>
<p>We ask for what we need to make and hand over your order: your name, mobile number, what you ordered, your time and any allergy you tell us about. For kerbside pickup we also ask for your car's make, model and registration, and where you're parked if you choose to say, so we bring the food to the right car. We don't look your car up or use its registration for anything else. SumUp handles your card payment on its own page. We never see your full card number. See <a href="https://www.sumup.com/en-gb/privacy/">SumUp's privacy policy</a>.</p>
<p>We use this data because we need it to carry out your order (contract). We keep sales records because tax and company law requires it (legal obligation). To stop misuse, we also keep a scrambled version of your IP address for up to two hours when you order (our legitimate interest in keeping ordering working).</p>
<h2>Allergies</h2>
<p>If you tell us about an allergy, that can be health information. We use it only to prepare your order safely, and only with your agreement, which you give by choosing to tell us. You can also order in person and tell us without it being written down online.</p>
<h2>When you message us</h2>
<p>If you email us, message us on Instagram or write to us, we use your details to reply. Our reason is our legitimate interest in answering you. We don't have a mailing list and don't send marketing messages.</p>
<h2>How long we keep it</h2>
<p>We erase your name, mobile number, car details and allergy note about 30 days after your order. If you don't finish paying, we delete the whole order after about a day. We keep sales and accounting records, such as what was sold and for how much, for six years from the end of the financial year they relate to. We delete messages when we no longer need them to deal with your question or a complaint.</p>
<h2>Who we share it with</h2>
<p>We don't sell your data. We share it only with the services that help us run the business, such as Cloudflare (which stores online orders), SumUp, Google (for email) and our accountant, and with authorities where the law requires it. Cloudflare, SumUp, GitHub, Google and Instagram may handle data outside the UK, under the safeguards described in their own policies.</p>
<h2>Your rights</h2>
<p>You can ask us for a copy of your data, or ask us to correct it, delete it, limit how we use it or move it to another service. You can object to our using it, and take back any consent at any time. It's free, and we'll reply within one month.</p>
<h2>Questions and complaints</h2>
<p>To use your rights or complain about how we've used your data, {contact}. We'll acknowledge a complaint within 30 days, look into it and tell you the outcome. You can also complain to the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner's Office</a>.</p>
''')

legal('terms.html','Terms','The terms that apply to this website and to orders for collection or kerbside pickup.',f"These terms apply when you use this website or order food from us. You're dealing with {COMPANY}, trading as Beneath the Burn.",f'''
<h2>Ordering</h2>
<p>You can order at the counter or on this website, with payment through SumUp. We accept your online order, and a contract is made between you and us, when your order page says "Order confirmed". If we can't make your order, we'll tell you and refund you in full.</p>
<h2>Prices and payment</h2>
<p>Prices are in pounds sterling. The price shown is the full price, including any tax that applies. You pay when you order. If a price is wrong because of an obvious mistake, we'll contact you before we make your food, and you can go ahead at the right price or have a full refund.</p>
<h2>Collection and kerbside pickup</h2>
<p>Orders are for collection or kerbside pickup only, from Roll With It Café, Pump Lane, Hayes UB3 3NB, at the time you choose. If we're running very late, you can cancel for a full refund. If you're running late, message us. For food safety, we can't keep food after we close.</p>
<p>For kerbside pickup, give us the right make, model and registration, park legally and safely near the café, and tap "I'm here" on your order page. We'll bring your food to that car. We can't bring food to a moving car or one that's blocking the road. If you can't park, come inside to collect.</p>
<h2>Allergies</h2>
<p>Read our <a href="allergens.html">allergen guide</a> and tell us about any allergy before you order. Our kitchen is shared, so we can't guarantee that any dish is free from traces.</p>
<h2>Our food</h2>
<p>Portions can vary a little in size and look. Menus, prices and opening times can change, but a change never affects an order we've already accepted.</p>
<h2>Cancelling and refunds</h2>
<p>See our <a href="refunds.html">refund policy</a>.</p>
<h2>Our responsibility to you</h2>
<p>We're responsible for loss you suffer that is a foreseeable result of our breaking these terms or not using reasonable care. Nothing in these terms limits our responsibility for death or personal injury caused by our negligence, for fraud, or for anything else the law doesn't let us limit. Nothing here affects your legal rights as a consumer.</p>
<h2>This website</h2>
<p>The Beneath the Burn name, wordmark, words and design on this website belong to us or are used with permission. Please don't copy them for business use without asking. We aren't responsible for other websites we link to.</p>
<h2>Law and complaints</h2>
<p>If something is wrong, tell us first so we can put it right: {contact}. These terms are governed by the law of England and Wales. If you live in Scotland or Northern Ireland, you can also bring a claim in your local courts and keep the protection of local consumer law.</p>
''')

legal('refunds.html','Refunds','When you can cancel an order and how refunds work.',"If something is wrong with your food, tell us and we'll put it right.",f'''
<h2>If your food is wrong</h2>
<p>By law, our food must be of satisfactory quality, fit to eat and as described. If it isn't, or something is missing, tell us as soon as you can, at the counter if possible. Depending on the problem, we'll remake it, replace the missing item, or refund all or part of the price. A photo helps us, but you don't have to send one.</p>
<h2>If you change your mind</h2>
<p>The 14-day right to cancel most online purchases doesn't apply to fresh food that spoils quickly. If you message us before we've started making your order, we'll still cancel it and refund you in full. Once we've started, we can't normally refund a change of mind.</p>
<h2>If you don't collect</h2>
<p>If your order is made and you don't collect it, or arrive for kerbside pickup, before we close, we can't normally refund it. If something went wrong on the way, message us and we'll look at it fairly.</p>
<h2>If we cancel</h2>
<p>If we can't make your order, or we have to close, you'll get a full refund.</p>
<h2>How refunds are paid</h2>
<p>We refund the way you paid, without undue delay and within 14 days of agreeing the refund. Your bank may take a few more days to show it.</p>
<h2>How to ask</h2>
<p>Tell us at the counter, {contact}. Please include your order number and time.</p>
<p>This policy doesn't affect your legal rights. Citizens Advice can explain them.</p>
''')

legal('accessibility.html','Accessibility','How accessible this website is and how to tell us about a problem.',"We want everyone to be able to read our menu and order from us.",f'''
<h2>How we've built this website</h2>
<p>We aim to meet level AA of the Web Content Accessibility Guidelines (WCAG) 2.2. You can use every page with a keyboard, zoom in without losing content, and read it with a screen reader. Text and buttons are checked for colour contrast.</p>
<h2>What we don't control</h2>
<p>The card payment page is on SumUp's website, so we can't change how it works. If you have trouble using it, you can order at the counter or message us for help.</p>
<h2>Tell us about a problem</h2>
<p>If something is hard to use, or you need the menu or allergen guide another way, {contact}.</p>
''')
print('ok')
