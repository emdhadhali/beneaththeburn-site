import os
OUT='/home/user/site2'
IG='https://www.instagram.com/beneaththeburn/'
ORDER_LINK='https://beneaththeburn.sumupstore.com/'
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<nav aria-label="Main"><div class="wrap"><a class="mark" href="index.html">BENEATH THE BURN</a><ul>{nav}</ul></div></nav>
<main>
{body}
</main>
<footer><div class="wrap"><span class="mark">BENEATH THE BURN</span><span>Look closer. Taste deeper.</span><span>Roll With It Café, Pump Lane, Hayes UB3 3NB</span><span><a href="{IG}">@beneaththeburn</a></span></div></footer>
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
 <div><h3>What we cook</h3><p class="big">Smash burgers &amp; smoked beef</p><p style="color:var(--mute)">British beef smashed thin on the plate, and chuck smoked slowly for pulled beef and burnt ends. Every piece of meat is halal.</p><p><a href="menu.html">The menu</a></p></div>
 <div><h3>When</h3><p class="big">Friday &amp; Saturday</p><p>7pm to 11pm</p><p style="color:var(--mute)">Opening January 2027. Dates go up on Instagram first.</p></div>
 <div><h3>How</h3><p class="big">Walk in or order ahead</p><p style="color:var(--mute)">Order at the counter, or order online, pay, and pick a collection time.</p><p><a href="order.html">How ordering works</a></p></div>
</div></section>
''')

def item(name,price,desc=''):
    return f'<div class="item"><b>{name}</b><i>{price}</i>{f"<p>{desc}</p>" if desc else ""}</div>'

page('menu.html','Menu · Beneath the Burn','Smash burgers, a meal deal, chicken and smoked beef loaded fries, sides, sauces, shakes and smoked chai, with prices.',f'''
<section class="page-head"><div class="wrap"><h1>Menu</h1><div class="rule"></div><p class="intro">All our meat is halal. Please tell us about any allergies before you order, and see our <a href="allergens.html">allergen guide</a>.</p></div></section>
<section style="border-top:0;padding-top:48px"><div class="wrap cols">
 <div><h3>Burgers</h3>
  {item("Single Smash","£7.50","A smashed British beef patty with American cheese and pickled onions in a soft brioche bun, with your choice of sauce.")}
  {item("Double Smash","£10","Two smashed patties, double American cheese and pickled onions, with your choice of sauce.")}
  {item("Crispy Buttermilk Chicken","£8.50","A crisp buttermilk chicken fillet with lettuce, cheese and your choice of sauce.")}
 </div>
 <div><h3>Meal deal</h3>
  {item("Double Smash Meal","£14","A Double Smash, fries and an ICE soft drink. Swap the fries for Crispy Chicken Loaded Fries for £5 more, or any smoked loaded fries for £7 more.")}
 </div>
 <div><h3>Make it yours</h3>
  {item("Extra patty","£2.50","On a Single or Double Smash.")}
  {item("Extra cheese","£0.50")}
  {item("Turkey bacon","£1.50")}
  {item("Jalapeños","£0.75")}
  {item("Caramelised onions","£1","Swap the pickled onions for caramelised onions.")}
  <p class="note">Want something left off? Ask for no pickled onions, no cheese or no bun.</p>
 </div>
 <div><h3>Loaded fries</h3>
  {item("Crispy Chicken Loaded Fries","£8","Crispy buttermilk chicken over fries, with your choice of sauce.")}
  {item("Pulled Beef Loaded Fries","£10","Slow-smoked pulled beef chuck over fries, finished with Spiced BBQ.")}
  {item("Burnt Ends Loaded Fries","£10","Smoked, caramelised beef burnt ends over fries.")}
  {item("Chicken Confit Loaded Fries","£10","Smoked chicken thigh slow-cooked in ghee, over fries.")}
  <p class="note">Ask about this weekend's smoked specials.</p>
 </div>
 <div><h3>Sides</h3>
  {item("Fries","£3")}
  {item("Naga Mac Pie","£4.50","Baked macaroni pie with three cheeses and a gentle chilli warmth.")}
  {item("House Slaw","£3","Our fresh take on coleslaw: raw mango, pomegranate, herbs and a tangy lime dressing. No mayo.")}
 </div>
 <div><h3>Sauces</h3>
  <ul class="chips"><li>House Sauce</li><li>Signature Chilli</li><li>Extra Hot Chilli</li><li>Golden Dip</li><li>Spiced BBQ</li></ul>
  <p class="note" style="margin:0 0 20px">One sauce comes with every burger and loaded fries: House Sauce, Signature Chilli, Extra Hot Chilli or Spiced BBQ. Golden Dip is always £2 extra.</p>
  {item("Extra Golden Dip","£2")}
  {item("Extra Extra Hot Chilli","£1")}
  {item("Any other extra sauce","£0.75")}
 </div>
 <div><h3>Drinks</h3>
  {item("Milkshakes","£6","Vanilla · Peanut Butter")}
  {item("Smoked Chai","£3.50","Spiced chai poured through a coal-heated clay pot.")}
  {item("ICE soft drinks","£2","Cola · Cola No Sugar")}
 </div>
 <div><h3>Kids</h3>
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
 </div>
 <div><h2>Walk in</h2><div class="rule"></div>
  <div class="prose"><p>You can also order at the counter when we're open. Card and contactless are accepted.</p><p>On busy nights, online orders with a time slot are cooked in slot order, so ordering ahead is the quickest way to get your food.</p><p>Got an allergy? Tell us before you order, and read our <a href="allergens.html">allergen guide</a>.</p></div>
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
<section class="page-head"><div class="wrap"><h1>Allergens</h1><div class="rule"></div><p class="intro">Please tell us about any allergy before you order. Our kitchen handles all 14 major allergens, so we can't guarantee any dish is free from traces. Our full allergen chart for every dish will be here before we open, and you can always ask us in person.</p></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap"><h3>Allergens to know about</h3>
<div class="tablewrap"><table>
<tr><th scope="col">Allergen</th><th scope="col">Found in</th></tr>
<tr><td>Peanuts</td><td>Peanut Butter milkshake. May contain: Signature Chilli, Naga Mac Pie and House Slaw (from the naga pickle we use), so also any burger or loaded fries served with Signature Chilli</td></tr>
<tr><td>Nuts</td><td>May contain: Signature Chilli, Naga Mac Pie and House Slaw (from the naga pickle we use), so also any burger or loaded fries served with Signature Chilli</td></tr>
<tr><td>Milk</td><td>Cheese, Chicken Confit (ghee), Naga Mac Pie, milkshakes, Smoked Chai</td></tr>
<tr><td>Cereals containing gluten</td><td>Buns, Naga Mac Pie, House Slaw, Peanut Butter milkshake, Signature Chilli</td></tr>
<tr><td>Egg</td><td>House Sauce, Golden Dip, Naga Mac Pie</td></tr>
<tr><td>Celery</td><td>Ketchup-based sauces such as House Sauce (to be confirmed against final brands)</td></tr>
<tr><td>Mustard</td><td>House Sauce, Signature Chilli, Naga Mac Pie, House Slaw, Spiced BBQ</td></tr>
</table></div>
<p class="note" style="margin-top:24px">We are still checking the labels of the beef stock and BBQ sauce in Spiced BBQ, Pulled Beef and Burnt Ends, so ask us about those dishes. This is a summary, not the full list. Recipes and suppliers can change, so always check with us when you order.</p>
</div></section>
''')

page('contact.html','Contact · Beneath the Burn','Find us and get in touch.',f'''
<section class="page-head"><div class="wrap"><h1>Contact</h1><div class="rule"></div></div></section>
<section style="border-top:0;padding-top:40px"><div class="wrap cards">
 <div><h3>Find us</h3><p class="big">Roll With It Café</p><p>Pump Lane, Hayes UB3 3NB</p><p style="color:var(--mute)">Collection only.</p></div>
 <div><h3>Opening</h3><p class="big">Friday &amp; Saturday</p><p>7pm to 11pm</p><p style="color:var(--mute)">From January 2027.</p></div>
 <div><h3>Message us</h3><p class="big">Instagram</p><p><a href="{IG}">@beneaththeburn</a></p><p style="color:var(--mute)">For questions, events and dates.</p></div>
</div></section>
''')
print('ok')
