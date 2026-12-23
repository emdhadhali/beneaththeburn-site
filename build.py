import os
OUT=os.path.dirname(os.path.abspath(__file__))
IG='https://www.instagram.com/beneaththeburn/'
ORDER_LINK='https://beneaththeburn.sumupstore.com/'
# Company name and number are shown on every page (Trading Disclosures Regulations 2015).
# TRADING_ADDRESS is where we trade. It is not the registered office, so never label it as that.
COMPANY='Ali Management Limited'
COMPANY_NO='12861820'
TRADING_ADDRESS='Roll With It Café, Pump Lane, Hayes UB3 3NB'
# Business email. Required by the E-Commerce Regulations 2002, reg 6. Every page picks it up from here.
EMAIL='beneaththeburn00@gmail.com'
UPDATED='23 December 2026'
NAV=[('index.html','Home'),('menu.html','Menu'),('about.html','About'),('allergens.html','Allergens'),('contact.html','Contact')]
def page(fn,title,desc,body):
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
</head>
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

order_btn = (f'<a class="btn solid" href="{ORDER_LINK}" rel="noopener">Order online</a>' if ORDER_LINK
             else '<a class="btn" aria-disabled="true" role="link">Online ordering opens soon</a>')

# HOME
page('index.html','Beneath the Burn','Halal smash burgers and smoked beef, Friday and Saturday evenings in Hayes.',f'''
<header class="hero">
 <div class="lock">
  <h1 style="margin:0"><img src="img/wordmark.svg" alt="Beneath the Burn"></h1>
  <p class="tag">Look closer. Taste deeper.</p>
  <p class="lede">Halal smash burgers, smoked beef and spice-led sauces. Friday and Saturday evenings in Hayes, from January 2027.</p>
  <div class="btns"><a class="btn solid" href="order.html">Order for collection</a><a class="btn" href="menu.html">See the menu</a></div>
 </div>
</header>
<section><div class="wrap cards">
 <div><h2 class="label">What we cook</h2><p class="big">Smash burgers &amp; smoked beef</p><p style="color:var(--mute)">British beef smashed thin on the plate, and chuck smoked slowly for pulled beef and burnt ends. Every piece of meat is halal.</p><p><a href="menu.html">The menu</a></p></div>
 <div><h2 class="label">When</h2><p class="big">Friday &amp; Saturday</p><p>7pm to 11pm</p><p style="color:var(--mute)">Opening January 2027. Dates go up on Instagram first.</p></div>
 <div><h2 class="label">How</h2><p class="big">Walk in or order ahead</p><p style="color:var(--mute)">Order at the counter, or order online, pay, and pick a collection time.</p><p><a href="order.html">How ordering works</a></p></div>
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
  {item("Crispy Buttermilk Chicken","£8.50","A crisp buttermilk chicken fillet with lettuce, cheese and your choice of sauce.")}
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
  <p class="note">Want something left off? Ask for no pickled onions, no cheese or no bun.</p>
 </div>
 <div><h2 class="label">Loaded fries</h2>
  {item("Crispy Chicken Loaded Fries","£8","Crispy buttermilk chicken over fries, with your choice of sauce.")}
  {item("Pulled Beef Loaded Fries","£10","Slow-smoked pulled beef chuck over fries, finished with Spiced BBQ.")}
  {item("Burnt Ends Loaded Fries","£10","Smoked, caramelised beef burnt ends over fries.")}
  {item("Chicken Confit Loaded Fries","£10","Smoked chicken thigh slow-cooked in ghee, over fries.")}
  <p class="note">Ask about this weekend's smoked specials.</p>
 </div>
 <div><h2 class="label">Sides</h2>
  {item("Fries","£3")}
  {item("Naga Mac Pie","£4.50","Baked macaroni pie with three cheeses and a gentle chilli warmth.")}
  {item("House Slaw","£3","Our fresh take on coleslaw: raw mango, pomegranate, herbs and a tangy lime dressing. No mayo.")}
 </div>
 <div><h2 class="label">Sauces</h2>
  <ul class="chips"><li>House Sauce</li><li>Signature Chilli</li><li>Extra Hot Chilli</li><li>Golden Dip</li><li>Spiced BBQ</li></ul>
  <p class="note" style="margin:0 0 20px">One sauce comes with every burger and loaded fries: House Sauce, Signature Chilli, Extra Hot Chilli or Spiced BBQ. Golden Dip is always £2 extra.</p>
  {item("Extra Golden Dip","£2")}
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

page('order.html','Order · Beneath the Burn','Order at the counter, or order online, pay, and collect at a time you choose.',f'''
<section class="page-head"><div class="wrap"><h1>Order</h1><div class="rule"></div><p class="intro">Everything is cooked for collection at Roll With It Café in Hayes, Friday and Saturday, 7pm to 11pm.</p></div></section>
<section style="border-top:0;padding-top:48px"><div class="wrap split">
 <div><h2>Order ahead</h2><div class="rule"></div>
  <ol class="steps">
   <li><div><b>Choose your food</b><span>Pick from the full menu online.</span></div></li>
   <li><div><b>Pick a collection time</b><span>Choose a slot that suits you. Slots are limited so every order gets cooked properly.</span></div></li>
   <li><div><b>Pay online</b><span>Pay by card when you order.</span></div></li>
   <li><div><b>Collect</b><span>Come to the café at your time and give your name.</span></div></li>
  </ol>
  <div class="btns" style="justify-content:flex-start">{order_btn}</div>
  <p class="note" style="margin-top:20px">Online orders are placed and paid for on our SumUp store. If the store shows as closed, online ordering isn't open yet. Please read our <a href="allergens.html">allergen guide</a>, <a href="terms.html">terms</a> and <a href="refunds.html">refund policy</a> before you pay.</p>
 </div>
 <div><h2>Walk in</h2><div class="rule"></div>
  <div class="prose"><p>You can also order at the counter when we're open. Card and contactless are accepted.</p><p>On busy nights, online orders with a time slot are cooked in slot order, so it helps to order ahead.</p><p>Got an allergy? Tell us before you order, and read our <a href="allergens.html">allergen guide</a>.</p></div>
 </div>
</div></section>
''')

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
<tr role="row"><th role="rowheader" scope="row">Peanuts</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>Peanut Butter milkshake</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>May contain, from the naga pickle we use: Signature Chilli, Naga Mac Pie, House Slaw</td></tr>
<tr role="row"><th role="rowheader" scope="row">Nuts</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None in our recipes</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>May contain, from the naga pickle we use: Signature Chilli, Naga Mac Pie, House Slaw</td></tr>
<tr role="row"><th role="rowheader" scope="row">Milk</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>All burgers with cheese, extra cheese, Crispy Buttermilk Chicken, Crispy Chicken Loaded Fries, Chicken Confit (ghee), Naga Mac Pie, both milkshakes, Smoked Chai</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: chicken nuggets, Pulled Beef</td></tr>
<tr role="row"><th role="rowheader" scope="row">Cereals containing gluten</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>Burger buns (all burgers), Crispy Buttermilk Chicken, Crispy Chicken Loaded Fries, chicken nuggets, Naga Mac Pie, House Slaw, Peanut Butter milkshake, Signature Chilli</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: Spiced BBQ, Pulled Beef, Burnt Ends, fries, turkey bacon, soft drinks</td></tr>
<tr role="row"><th role="rowheader" scope="row">Egg</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>House Sauce, Golden Dip, Naga Mac Pie</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: burger buns, crispy chicken, chicken nuggets, Pulled Beef</td></tr>
<tr role="row"><th role="rowheader" scope="row">Mustard</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>House Sauce, Signature Chilli, Naga Mac Pie, House Slaw, Spiced BBQ, Pulled Beef, Burnt Ends</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: Golden Dip</td></tr>
<tr role="row"><th role="rowheader" scope="row">Sesame</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: burger buns</td></tr>
<tr role="row"><th role="rowheader" scope="row">Soya</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>May contain: chicken nuggets. Checking: burger buns, cheese slices, crispy chicken, Pulled Beef, turkey bacon, both milkshakes</td></tr>
<tr role="row"><th role="rowheader" scope="row">Celery</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: House Sauce, Extra Hot Chilli, Pulled Beef, turkey bacon</td></tr>
<tr role="row"><th role="rowheader" scope="row">Sulphites</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None confirmed yet</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Checking: pickled onions (Single and Double Smash), jalapeños, turkey bacon, Naga Mac Pie, House Slaw, House Sauce, Signature Chilli, Extra Hot Chilli, soft drinks</td></tr>
<tr role="row"><th role="rowheader" scope="row">Fish, crustaceans, molluscs, lupin</th><td role="cell"><span class="cell-label" aria-hidden="true">Contains</span>None in our current recipes</td><td role="cell"><span class="cell-label" aria-hidden="true">May contain, or still checking</span>Not used in our recipes, but we cook in a shared kitchen</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:24px">Burgers and loaded fries come with a sauce, so check the sauce as well as the dish. The Kids Meal is either nuggets or a single patty burger, so check those lines. Recipes and suppliers can change, so always ask us when you order. We'll also give you allergen information when you collect.</p>
</div></section>
''')

page('contact.html','Contact · Beneath the Burn','Find us and get in touch.',f'''
<section class="page-head"><div class="wrap"><h1>Contact</h1><div class="rule"></div></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap cards">
 <div><h2 class="label">Find us</h2><p class="big">Roll With It Café</p><p>Pump Lane, Hayes UB3 3NB</p><p style="color:var(--mute)">Collection only.</p></div>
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
<p>This website has no forms, accounts, analytics, advertising or tracking. We don't collect your name or contact details through it. Our web host, GitHub, logs visitors' IP addresses for security. GitHub handles that under its own <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">privacy statement</a>.</p>
<h2 id="cookies">Cookies</h2>
<p>We don't set cookies or store anything on your device, so there is no cookie banner to accept. The fonts are served from this website, not from Google. Links to SumUp and Instagram open their own websites, which set their own cookies and have their own policies.</p>
<h2>When you order online</h2>
<p>Online orders go through our store on SumUp. We receive what we need to make and hand over your order: your name, the contact details you enter, what you ordered, your collection time and anything you tell us in a note. SumUp handles your card payment. We never see your full card number. See <a href="https://www.sumup.com/en-gb/privacy/">SumUp's privacy policy</a>.</p>
<p>We use this data because we need it to carry out your order (contract). We keep sales records because tax and company law requires it (legal obligation).</p>
<h2>Allergies</h2>
<p>If you tell us about an allergy, that can be health information. We use it only to prepare your order safely, and only with your agreement, which you give by choosing to tell us. You can also tell us in person without it being written down online.</p>
<h2>When you message us</h2>
<p>If you email us, message us on Instagram or write to us, we use your details to reply. Our reason is our legitimate interest in answering you. We don't have a mailing list and don't send marketing messages.</p>
<h2>How long we keep it</h2>
<p>We keep sales and accounting records for six years from the end of the financial year they relate to. We delete messages when we no longer need them to deal with your question or a complaint.</p>
<h2>Who we share it with</h2>
<p>We don't sell your data. We share it only with the services that help us run the business, such as SumUp, Google (for email) and our accountant, and with authorities where the law requires it. SumUp, GitHub, Google and Instagram may handle data outside the UK, under the safeguards described in their own policies.</p>
<h2>Your rights</h2>
<p>You can ask us for a copy of your data, or ask us to correct it, delete it, limit how we use it or move it to another service. You can object to our using it, and take back any consent at any time. It's free, and we'll reply within one month.</p>
<h2>Questions and complaints</h2>
<p>To use your rights or complain about how we've used your data, {contact}. We'll acknowledge a complaint within 30 days, look into it and tell you the outcome. You can also complain to the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner's Office</a>.</p>
''')

legal('terms.html','Terms','The terms that apply to this website and to orders for collection.',f"These terms apply when you use this website or order food from us. You're dealing with {COMPANY}, trading as Beneath the Burn.",f'''
<h2>Ordering</h2>
<p>You can order at the counter or through our online store, which is run on SumUp. We accept your online order, and a contract is made between you and us, when you receive the order confirmation. If we can't make your order, we'll tell you and refund you in full.</p>
<h2>Prices and payment</h2>
<p>Prices are in pounds sterling. The price shown is the full price, including any tax that applies. You pay when you order. If a price is wrong because of an obvious mistake, we'll contact you before we make your food, and you can go ahead at the right price or have a full refund.</p>
<h2>Collection</h2>
<p>Orders are for collection only, from Roll With It Café, Pump Lane, Hayes UB3 3NB, at the time you choose. If we're running very late, you can cancel for a full refund. If you're running late, message us. For food safety, we can't keep food after we close.</p>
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
<p>If your order is made and you don't collect it before we close, we can't normally refund it. If something went wrong on the way, message us and we'll look at it fairly.</p>
<h2>If we cancel</h2>
<p>If we can't make your order, or we have to close, you'll get a full refund.</p>
<h2>How refunds are paid</h2>
<p>We refund the way you paid, without undue delay and within 14 days of agreeing the refund. Your bank may take a few more days to show it.</p>
<h2>How to ask</h2>
<p>Tell us at the counter, {contact}. Please include your name and collection time.</p>
<p>This policy doesn't affect your legal rights. Citizens Advice can explain them.</p>
''')

legal('accessibility.html','Accessibility','How accessible this website is and how to tell us about a problem.',"We want everyone to be able to read our menu and order from us.",f'''
<h2>How we've built this website</h2>
<p>We aim to meet level AA of the Web Content Accessibility Guidelines (WCAG) 2.2. You can use every page with a keyboard, zoom in without losing content, and read it with a screen reader. Text and buttons are checked for colour contrast.</p>
<h2>What we don't control</h2>
<p>Online ordering is on SumUp's website, so we can't change how it works. If you have trouble using it, you can order at the counter or message us for help.</p>
<h2>Tell us about a problem</h2>
<p>If something is hard to use, or you need the menu or allergen guide another way, {contact}.</p>
''')
print('ok')
