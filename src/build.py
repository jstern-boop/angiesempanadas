"""Builds basic/index.html (3-page plan) and full/index.html (5-page plan)."""
import pathlib
from partials import (HEAD, img, intro, topbar, header, awards, flavors, reviews,
                      contact, footer, VIDEO, VIDEO_POSTER, PHONE, PHONE_HREF)

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ BASIC (3 pages)
B_LINKS = [("Home", "Home"), ("Menu &amp; Catering", "Menu & Catering"), ("Contact", "Contact")]

basic = HEAD.format(title="Angie's Empanadas of Long Island | Award-winning empanada food truck",
                    logo_small=img("logo", 64, fit=True))
basic += f"""<body class="basic">
<a class="sr-only" href="#main">Skip to content</a>
{intro()}
{topbar()}
{header(B_LINKS, "Order now", "Contact")}
<main id="main">
<section class="hero">
  <div class="hero__media"><img src="{img('pile', 1800, 1100)}" alt=""></div>
  <div class="wrap">
    <div>
      <p class="eyebrow">Long Island's empanada truck</p>
      <h1>You'll fall in love <em>at first bite.</em></h1>
      <p class="hero__lede">Hand-folded empanadas, Cuban sandwiches and Puerto Rican catering trays, made with <i>our secret sofrito</i> since 2021.</p>
      <div class="hero__cta">
        <a class="btn btn--sun" href="#" data-page="Menu & Catering"><span>See the menu</span></a>
        <a class="btn btn--ghost" href="{PHONE_HREF}"><span>Call {PHONE}</span></a>
      </div>
    </div>
    <div class="hands" aria-hidden="true">
      <figure><img src="{img('hand_market', 520, 650)}" alt=""></figure>
      <figure><img src="{img('hand_cut', 520, 650)}" alt=""></figure>
      <figure><img src="{img('hands_open', 520, 650)}" alt=""></figure>
      <img class="sticker" src="{img('badge', 300, fit=True)}" alt="">
    </div>
  </div>
</section>

{awards(compact=True)}

{flavors()}

<section class="section section--paper2" aria-labelledby="cater-h">
  <div class="wrap cater">
    <div class="reveal">
      <p class="eyebrow h2-red">Catering</p>
      <h2 id="cater-h" class="h2-lg">Feed the<br>whole party.</h2>
      <p class="lead mt-22">Half trays serve 10 to 15, full trays serve 20 to 35. Every order comes with our sauces.</p>
      <div class="mt-22">
        <div class="trays__head"><span>Tray</span><span>Half</span><span>Full</span></div>
        <ul class="trays">
          <li class="tray"><b>Shoulder Pork (Pernil)</b><span>$85</span><span>$170</span></li>
          <li class="tray"><b>Steak with Onions &amp; Peppers</b><span>$105</span><span>$190</span></li>
          <li class="tray"><b>Arroz con Gandules</b><span>$40</span><span>$75</span></li>
          <li class="tray"><b>Fried Empanadas, per dozen</b><span>$72</span><span>$145</span></li>
        </ul>
      </div>
      <div class="deal"><b>10% off</b><span>your first order over $350</span><a class="btn btn--sun" href="#" data-page="Menu & Catering"><span>Full catering menu</span></a></div>
    </div>
    <div class="cater__media reveal">
      <img src="{img('tent_setup', 1100, 690)}" alt="Catering trays set out under a tent at an event" loading="lazy">
      <img src="{img('pernil_tray', 600, 600)}" alt="A full tray of pernil" loading="lazy">
      <img src="{img('rice_tray', 600, 600)}" alt="A tray of yellow rice" loading="lazy">
    </div>
  </div>
</section>

{reviews()}

{contact("Contact")}
</main>
{footer(B_LINKS)}
</body>
</html>
"""

# ------------------------------------------------------------------ FULL (5 pages)
F_LINKS = [("Home", "Home"), ("Menu &amp; Schedule", "Menu & Schedule"), ("Catering &amp; Events", "Catering & Events"),
           ("Our Story", "Our Story"), ("Contact", "Contact")]

TICKER = ["Chicken &amp; Cheese", "Beef", "Buffalo Chicken", "Bacon Cheeseburger", "Mac &amp; Cheese",
          "Vegan Mushroom", "Guava &amp; Cheese", "Rainbow Cookie", "Moe's Cubano", "Mango Habanero"]
tick = "".join(f"<li>{t}</li>" for t in TICKER)

full = HEAD.format(title="Angie's Empanadas of Long Island | Food truck, catering & private events",
                   logo_small=img("logo", 64, fit=True))
full += f"""<body class="full">
<a class="sr-only" href="#main">Skip to content</a>
{intro()}
{topbar()}
{header(F_LINKS, "Book the truck", "Catering & Events")}
<main id="main">
<section class="hero">
  <div class="hero__media"><video autoplay muted loop playsinline preload="metadata" poster="{VIDEO_POSTER}"><source src="{VIDEO}" type="video/mp4"></video></div>
  <div class="wrap">
    <div>
      <p class="eyebrow">Food truck · Catering · Private events</p>
      <h1>You'll fall in love <em>at first bite.</em></h1>
      <p class="hero__lede">Hand-folded empanadas, Cuban sandwiches and Puerto Rican catering trays, made with <i>our secret sofrito</i> and rolling all over Long Island since 2021.</p>
      <div class="hero__cta">
        <a class="btn btn--sun" href="#" data-page="Menu & Schedule"><span>Find the truck</span></a>
        <a class="btn btn--ghost" href="#" data-page="Catering & Events"><span>Book us for your event</span></a>
      </div>
      <p class="hero__note">No storefront. Catch us outside, or have us come to you.</p>
    </div>
    <div class="hands" aria-hidden="true">
      <figure><img src="{img('hand_market', 520, 650)}" alt=""></figure>
      <figure><img src="{img('hand_cut', 520, 650)}" alt=""></figure>
      <figure><img src="{img('hands_open', 520, 650)}" alt=""></figure>
      <img class="sticker" src="{img('badge', 300, fit=True)}" alt="">
    </div>
  </div>
</section>

<div class="ticker" aria-hidden="true"><div class="ticker__track"><ul>{tick}</ul><ul>{tick}</ul></div></div>

{awards()}

<section class="section" aria-labelledby="ways-h">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 id="ways-h">Three ways<br><span class="h2-red">to get Angie's.</span></h2>
      <p>Grab one at the truck, feed a crowd with catering trays, or bring the whole truck to your party.</p>
    </div>
    <div class="ways">
      <a class="way reveal" href="#" data-page="Menu & Schedule"><img src="{img('truck_side', 1000, 900)}" alt="" loading="lazy"><span class="num">01</span><h3>Find the truck</h3><p>See where we're parked this week and what's on the menu.</p><span class="arrow">See the schedule →</span></a>
      <a class="way reveal" href="#" data-page="Catering & Events"><img src="{img('chicken_tray', 800, 900)}" alt="" loading="lazy"><span class="num">02</span><h3>Catering trays</h3><p>Pernil, rice, beans, empanadas by the dozen and flan.</p><span class="arrow">Catering menu →</span></a>
      <a class="way reveal" href="#" data-page="Catering & Events"><img src="{img('moe_window', 800, 900)}" alt="" loading="lazy"><span class="num">03</span><h3>Book the truck</h3><p>Birthdays, block parties, offices and weddings.</p><span class="arrow">Book a date →</span></a>
    </div>
  </div>
</section>

<section class="section section--dark torn-top" aria-labelledby="sched-h">
  <div class="wrap sched">
    <div class="sched__copy reveal">
      <h2 id="sched-h">Catch us outside</h2>
      <span class="script">picture us rollin' up to your block.</span>
      <p>We pop up at farmers markets, breweries, offices and festivals all over Long Island. Here's where we'll be next.</p>
      <a class="btn btn--red" href="#" data-page="Catering & Events"><span>Want us in your town?</span></a>
    </div>
    <div class="reveal">
      <ol class="stops">
        <li class="stop"><div class="day">Fri<small>Next stop</small></div><div><b>Office lunch pop-up</b><span>Town, NY</span></div><time>11a–2p</time></li>
        <li class="stop"><div class="day">Sat<small>Weekend</small></div><div><b>Farmers market</b><span>Town, NY</span></div><time>9a–1p</time></li>
        <li class="stop"><div class="day">Sat<small>Evening</small></div><div><b>Brewery night</b><span>Town, NY</span></div><time>5p–9p</time></li>
        <li class="stop"><div class="day">Sun<small>Weekend</small></div><div><b>Private event</b><span>Booked</span></div><time>All day</time></li>
      </ol>
      <span class="demo-tag">Sample stops. Your real schedule goes here.</span>
    </div>
  </div>
</section>

{flavors()}

<section class="cubano" aria-labelledby="cubano-h">
  <div class="wrap">
    <img src="{img('cubano_badge', 340, fit=True)}" alt="Moe's Flavors Cuban sandwich" loading="lazy">
    <div>
      <h2 id="cubano-h">Meet Moe's Cubano.</h2>
      <p>Moe's take on the classic Cuban sandwich, pressed hot on the truck. Nominated for Best Cubano on Long Island in 2026.</p>
    </div>
    <a class="btn btn--ink" href="#" data-page="Menu & Schedule"><span>See the full menu</span></a>
  </div>
</section>

<section class="section section--paper2" aria-labelledby="cater-h">
  <div class="wrap cater">
    <div class="reveal">
      <p class="eyebrow h2-red">Catering</p>
      <h2 id="cater-h" class="h2-lg">Feed the<br>whole party.</h2>
      <p class="lead mt-22">Half trays serve 10 to 15, full trays serve 20 to 35. Every order comes with garlic &amp; lemon, chimichurri and mango habanero sauce.</p>
      <div class="mt-22">
        <div class="trays__head"><span>Tray</span><span>Half</span><span>Full</span></div>
        <ul class="trays">
          <li class="tray"><b>Shoulder Pork (Pernil)</b><span>$85</span><span>$170</span></li>
          <li class="tray"><b>Rotisserie Chicken (Pollo al Horno)</b><span>$95</span><span>$130</span></li>
          <li class="tray"><b>Chicken Stew (Pollo Guisado)</b><span>$75</span><span>$140</span></li>
          <li class="tray"><b>Steak with Onions &amp; Peppers</b><span>$105</span><span>$190</span></li>
          <li class="tray"><b>Arroz con Gandules</b><span>$40</span><span>$75</span></li>
          <li class="tray"><b>Fried Empanadas, per dozen</b><span>$72</span><span>$145</span></li>
          <li class="tray"><b>Frozen Empanadas, per dozen</b><span>$48</span><span>$96</span></li>
        </ul>
        <p class="fine">Plus rice, beans, sides, flan, cookie platters and charcuterie boards. Minis, gluten-free and Moe's specialties need two weeks' notice.</p>
      </div>
      <div class="deal"><b>10% off</b><span>your first order over $350</span><a class="btn btn--sun" href="#" data-page="Catering & Events"><span>Full catering menu</span></a></div>
    </div>
    <div class="cater__media reveal">
      <img src="{img('tent_setup', 1100, 690)}" alt="Catering trays set out under a tent at an event" loading="lazy">
      <img src="{img('pernil_tray', 600, 600)}" alt="A full tray of pernil" loading="lazy">
      <img src="{img('mac_tray', 600, 600)}" alt="A tray of baked mac and cheese" loading="lazy">
    </div>
  </div>
</section>

<section class="section" aria-labelledby="truck-h">
  <div class="wrap truck">
    <img class="reveal" src="{img('truck_vegan', 1200, 900)}" alt="The Angie's Empanadas truck: catering, vegan and gluten-free" loading="lazy">
    <div class="reveal">
      <p class="eyebrow h2-red">Private events</p>
      <h2 class="h2-lg">Bring the truck<br>to your party.</h2>
      <ul class="checks">
        <li>Birthdays, graduations, showers, block parties and office lunches</li>
        <li>Choose your empanadas and plates ahead of time</li>
        <li>Vegan and gluten-free options for every guest</li>
      </ul>
      <div class="miles">
        <div><b>Free</b><span>within 10 miles</span></div>
        <div><b>$99</b><span>10 to 20 miles</span></div>
        <div><b>$149.99</b><span>20 to 30 miles</span></div>
      </div>
      <p class="fine">Further out? Travel up to 50 miles is available. Ask us for a quote.</p>
      <p class="mt-22"><a class="btn btn--red" href="#" data-page="Catering & Events"><span>Check your date</span></a></p>
    </div>
  </div>
</section>

<section class="section section--paper2" aria-labelledby="story-h">
  <div class="wrap story">
    <div class="story__photo reveal">
      <img src="{img('duo', 900, 1125)}" alt="The Angie's Empanadas team at a market tent" loading="lazy">
      <div class="since"><small>Rolling since</small>2021</div>
    </div>
    <div class="reveal">
      <p class="eyebrow h2-red">Our story</p>
      <h2 id="story-h">Started at a farmers market.<br><span class="h2-red">Now all over Long Island.</span></h2>
      <p>Angie and Moe started Angie's Empanadas in 2021, in the middle of the pandemic, with a table at local farmers markets and a family sofrito recipe they still keep secret. Today it's a full food truck, catering trays and private events.</p>
      <p>Moe makes every sauce himself, including a mango habanero with peppers he grows at home. And we buy local when we can, from the mushrooms in our vegan empanadas to the bakery behind our rainbow cookie empanada.</p>
      <span class="script">From our family to your table.</span>
      <p class="mt-22"><a class="btn btn--ink" href="#" data-page="Our Story"><span>Read our story</span></a></p>
    </div>
  </div>
</section>

{reviews()}

<section class="section" aria-labelledby="ig-h">
  <div class="wrap">
    <div class="strip-head reveal"><h2 id="ig-h">Fresh off the truck</h2><a href="https://www.instagram.com/angiesempanadasoflillc/" target="_blank" rel="noopener noreferrer">@angiesempanadasoflillc →</a></div>
    <div class="strip reveal">
      <img src="{img('tray_fried', 400, 400)}" alt="A tray of fried empanadas" loading="lazy">
      <img src="{img('cubano_fries', 400, 400)}" alt="Cuban sandwich with fries" loading="lazy">
      <img src="{img('in_truck', 400, 400)}" alt="Cooking inside the truck" loading="lazy">
      <img src="{img('halves', 400, 400)}" alt="An empanada cut in half" loading="lazy">
      <img src="{img('mushrooms', 400, 400)}" alt="Local oyster mushrooms for the vegan empanadas" loading="lazy">
      <img src="{img('plate', 400, 400)}" alt="Chicken, rice and salad plate" loading="lazy">
    </div>
  </div>
</section>

{contact("Contact")}
</main>
{footer(F_LINKS)}
</body>
</html>
"""

# ------------------------------------------------------------------ chooser at the repo root
chooser = HEAD.replace("../assets/", "assets/").format(
    title="Angie's Empanadas | Two homepage previews", logo_small=img("logo", 64, fit=True))
chooser += f"""<body>
<main class="section">
  <div class="wrap">
    <p class="eyebrow h2-red">Island Pixel Studios · Previews</p>
    <h1 class="h2-lg mt-22">Angie's Empanadas<br>homepage previews</h1>
    <div class="ways mt-22">
      <a class="way" href="basic/"><img src="{img('pile', 900, 900)}" alt=""><span class="num">Option 1</span><h3>Essentials</h3><p>3 pages: Home, Menu &amp; Catering, Contact.</p><span class="arrow">Open preview →</span></a>
      <a class="way" href="full/"><img src="{img('truck_side', 900, 900)}" alt=""><span class="num">Option 2</span><h3>The full truck</h3><p>5 pages: Home, Menu &amp; Schedule, Catering &amp; Events, Our Story, Contact.</p><span class="arrow">Open preview →</span></a>
    </div>
  </div>
</main>
</body>
</html>
"""

(ROOT / "basic").mkdir(exist_ok=True)
(ROOT / "full").mkdir(exist_ok=True)
(ROOT / "basic" / "index.html").write_text(basic)
(ROOT / "full" / "index.html").write_text(full)
(ROOT / "index.html").write_text(chooser)
print("built", len(basic), len(full), len(chooser))
