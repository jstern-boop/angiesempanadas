"""Shared pieces for the two Angie's Empanadas demo homepages.

Photos and video are Angie's own, copied from their current site into /assets.
P keeps the original Wix media IDs so they can be downloaded again if needed.
"""

WIX = "https://static.wixstatic.com/media/"

P = {
    "badge": "a9a5fb_9729e700350f4621b22c747e42fb696e~mv2.png",
    "logo": "b1fd83_d641154033b04e99a41117e448f449af~mv2.png",
    "cubano_badge": "b1fd83_5a163708e9774604899efe2bcb35ab1c~mv2.png",
    "tray_fried": "b1fd83_0bb55dfe7fb14b51896f720d3a4b5c17~mv2.png",
    "pile": "b1fd83_44a3da0d56c242909f26ec150697c80f~mv2.jpg",
    "moe_window": "b1fd83_a1c9358bd31a438d809fd904de7c6f77~mv2.png",
    "on_paper": "b1fd83_5ee674ab21fe4575a7d75b564cb78244~mv2.png",
    "hands_open": "b1fd83_cef83cb245274169bb8342cc7abb7e31~mv2.jpg",
    "hand_market": "b1fd83_2f7bb216fd814983bd9d29d57d16f41c~mv2.jpg",
    "box": "b1fd83_18d0c1dc8f1b46978b792cacb25e3ab6~mv2.png",
    "halves": "b1fd83_4f98309192c3464bb5c0ac4aa9a5df05~mv2.png",
    "hand_cut": "b1fd83_49eb02d13cc2493e9af782c49a8510cf~mv2.png",
    "truck_side": "b1fd83_0c40d7fbeb2a49ef9fe4b8dabab29f7b~mv2.jpg",
    "in_truck": "b1fd83_29ed6ea1a4304d3d86fad9744817820f~mv2.png",
    "cab": "b1fd83_612abf0570e64711826a97a002d8c97a~mv2.png",
    "truck_vegan": "b1fd83_482b9c412363436a8331733effbfd22e~mv2.png",
    "tent_setup": "b1fd83_b23edea0e11a432da1cb9ba55d6dbe49~mv2.jpg",
    "tent_banner": "b1fd83_d14b3cb742a94473b89c2eb53e677d8a~mv2.jpg",
    "duo": "b1fd83_f5e89a13cebc41c4adb5bad422068c88~mv2.png",
    "mushrooms": "b1fd83_4c9f17701e684a40a321cdd3dea91d9f~mv2.jpg",
    "cubano_fries": "b1fd83_fed6e303187d4abd89239d4f43d3ca39~mv2.jpg",
    "plate": "b1fd83_10d8a03c22014d2e8a74d411a2fc1ef3~mv2.png",
    "rice_tray": "b1fd83_d6d4f1e0def147d7ab47820d0f20d8c8~mv2.jpg",
    "chicken_tray": "b1fd83_da1f00ff52ae434ba31a673ec8f1ef4b~mv2.jpg",
    "pernil_tray": "b1fd83_a3eafa68c41b4f1dbbd71033e1607d13~mv2.jpg",
    "with_sauces": "b1fd83_5c904c19b9884527bf666c933a8622c7~mv2.png",
    "mac_tray": "b1fd83_d83ae8f4c78347e28b577be11a620548~mv2.png",
}

VIDEO = "../assets/video/folding-720.mp4"
VIDEO_POSTER = "../assets/img/video-poster.webp"


def img(key, w, h=None, fit=False):
    """Local copy of the photo: small (600px) or large (1400px) version."""
    return f"../assets/img/{key}-{600 if max(w, h or 0) <= 600 else 1600}.webp"


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; media-src 'self'; connect-src 'self'; base-uri 'self'; form-action 'self'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="Hand-folded empanadas, Cuban sandwiches and Puerto Rican catering trays from Angie's Empanadas, Long Island's award-winning empanada food truck.">
<link rel="icon" href="{logo_small}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Figtree:wght@400;600;700;800&family=Fraunces:ital,opsz,wght@1,9..144,600&display=swap">
<link rel="stylesheet" href="../assets/css/site.css?v=5">
<script src="../assets/js/site.js?v=2" defer></script>
</head>
"""

LAUREL = """<svg viewBox="0 0 150 58" aria-hidden="true" fill="currentColor"><g><path d="M22 52c-9-6-15-17-14-30 3 9 8 16 16 21z"/><ellipse cx="9" cy="34" rx="4" ry="8" transform="rotate(-30 9 34)"/><ellipse cx="7" cy="22" rx="3.5" ry="7.5" transform="rotate(-10 7 22)"/><ellipse cx="9" cy="11" rx="3" ry="6.5" transform="rotate(15 9 11)"/><ellipse cx="15" cy="44" rx="4" ry="8" transform="rotate(-55 15 44)"/><ellipse cx="25" cy="50" rx="3.5" ry="7" transform="rotate(-80 25 50)"/></g><g transform="translate(150 0) scale(-1 1)"><path d="M22 52c-9-6-15-17-14-30 3 9 8 16 16 21z"/><ellipse cx="9" cy="34" rx="4" ry="8" transform="rotate(-30 9 34)"/><ellipse cx="7" cy="22" rx="3.5" ry="7.5" transform="rotate(-10 7 22)"/><ellipse cx="9" cy="11" rx="3" ry="6.5" transform="rotate(15 9 11)"/><ellipse cx="15" cy="44" rx="4" ry="8" transform="rotate(-55 15 44)"/><ellipse cx="25" cy="50" rx="3.5" ry="7" transform="rotate(-80 25 50)"/></g><path d="M75 6l3.2 6.6 7.3 1-5.3 5.1 1.3 7.2L75 22.5l-6.5 3.4 1.3-7.2-5.3-5.1 7.3-1z"/></svg>"""

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'

IG_URL = "https://www.instagram.com/angiesempanadasoflillc/"
PHONE = "(347) 992-7734"
PHONE_HREF = "tel:+13479927734"
EMAIL = "angiesempanadasli@gmail.com"


EMPANADA = '<svg viewBox="0 0 30 18" aria-hidden="true" fill="currentColor"><path d="M2 16C2 8 8 2 15 2s13 6 13 14z"/><path d="M2 16h26" stroke="currentColor" stroke-width="2.4" stroke-dasharray="2.4 2.2" fill="none"/></svg>'

EVENTS = ["Book Angie's for your event", "Catering trays", "Private events", "Food truck rental",
          "Family parties", "Office lunches", "Frozen empanadas by the dozen", "Vegan &amp; gluten-free"]
FLAVORS = ["Chicken &amp; Cheese", "Beef", "Buffalo Chicken", "Bacon Cheeseburger", "Mac &amp; Cheese",
           "Vegan Mushroom", "Guava &amp; Cheese", "Rainbow Cookie", "Moe's Cubano", "Mango Habanero"]


def bands():
    def row(items):
        li = "".join(f"<li>{x}{EMPANADA}</li>" for x in items)
        return f"<ul>{li}</ul><ul>{li}</ul>"
    return f"""<div class="bands" aria-hidden="true">
  <div class="band band--red"><div class="band__track">{row(EVENTS)}</div></div>
  <div class="band band--sun"><div class="band__track">{row(FLAVORS)}</div></div>
</div>"""


def intro():
    return f"""<div class="intro" aria-hidden="true">
  <button class="intro__skip" type="button" tabindex="-1">Skip</button>
  <img class="intro__logo" src="{img('logo', 300, fit=True)}" alt="">
  <p class="intro__line">Fall in love at first bite</p>
  <div class="intro__hands">
    <figure><img src="{img('hand_market', 500, 625)}" alt=""></figure>
    <figure><img src="{img('hand_cut', 500, 625)}" alt=""></figure>
    <figure><img src="{img('hands_open', 500, 625)}" alt=""></figure>
  </div>
</div>
"""


def topbar():
    return f"""<div class="topbar">
  <div class="wrap">
    <p><span class="flags" aria-hidden="true"><i class="flag-pr"></i><i class="flag-dr"></i></span><strong>10% off</strong> your first catering order over $350</p>
    <a class="ig" href="{IG_URL}" target="_blank" rel="noopener noreferrer">{ICON_IG}<span>@angiesempanadasoflillc</span></a>
  </div>
</div>
"""


def header(links, cta_label, cta_page):
    items = []
    for i, (label, page) in enumerate(links):
        if i == 0:
            items.append(f'<a href="./" aria-current="page">{label}</a>')
        else:
            items.append(f'<a href="#" data-page="{page}">{label}</a>')
    nav = "\n      ".join(items)
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="./">
      <img src="{img('logo', 160, fit=True)}" alt="" width="58" height="58">
      <b>Angie's Empanadas<small>of Long Island</small></b>
    </a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span><b class="sr-only">Menu</b></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {nav}
      <a class="btn btn--red" href="#" data-page="{cta_page}"><span>{cta_label}</span></a>
    </nav>
  </div>
</header>
"""


WREATH = open(__import__("pathlib").Path(__file__).with_name("wreath.svg")).read()


def wreath(text, year, source, nom=False):
    cls = "wreath-item wreath-item--nom" if nom else "wreath-item"
    return f"""<li class="{cls}"><div class="wreath-ring">{WREATH}<span>{text}</span></div><b>{year}</b><small>{source}</small></li>"""


def awards(compact=False):
    head = "Long Island's <span>best empanadas.</span>" if not compact else "Voted Long Island's <span>best.</span>"
    return f"""<section class="awards section" aria-labelledby="awards-h">
  <div class="wrap">
    <div class="awards__top reveal">
      <img class="awards__seal" src="{img('badge', 360, fit=True)}" alt="Best of Long Island winner badge, 2024 and 2025, Angie's Empanadas" width="150" height="150">
      <div>
        <p class="eyebrow">Best of Long Island</p>
        <h2 id="awards-h">{head}</h2>
        <p class="awards__intro">Long Islanders voted Angie's the winner two years running, and this year we're nominated in two categories.</p>
      </div>
    </div>
    <ul class="wreaths reveal">
      {wreath("Best Empanadas on Long Island", "2024 Winner", "Best of LI")}
      {wreath("Best Empanadas on Long Island", "2025 Winner", "Best of LI")}
      {wreath("Best Empanadas", "2026 Nominee", "Best of LI", nom=True)}
      {wreath("Best Cubano Sandwich", "2026 Nominee", "Best of LI", nom=True)}
    </ul>
    <div class="awards__vote reveal"><a class="btn btn--sun" href="#" data-page="Vote for us"><span>Vote for us in 2026</span></a><span>Voting is open now. Thank you, Long Island!</span></div>
  </div>
</section>
"""


def flavors():
    return f"""<section class="section" aria-labelledby="flav-h">
  <div class="wrap flavors">
    <div class="flavors__photo reveal">
      <img src="{img('with_sauces', 900, 1080)}" alt="Fried empanadas with cups of Moe's homemade sauces" loading="lazy">
      <div class="price"><small>Empanadas</small><b>$6</b><small>Vegan &amp; GF $7</small></div>
    </div>
    <div class="reveal">
      <p class="eyebrow h2-red">The menu</p>
      <h2 class="h2-lg">Folded by hand.<br>Fried golden.</h2>
      <p class="lead">Every empanada starts with our secret sofrito and comes with Moe's homemade sauces: garlic &amp; lemon, chimichurri (mild or spicy) and a mango habanero made with homegrown peppers.</p>
      <div class="flav-group"><h3>Classics</h3>
        <ul class="chips"><li>Chicken</li><li>Chicken &amp; Cheese</li><li>Beef</li><li>Beef &amp; Cheese</li><li>Buffalo Chicken</li><li>Bacon Cheeseburger</li><li>Cheese</li><li class="tag">Moe's Mac &amp; Cheese</li></ul>
      </div>
      <div class="flav-group"><h3>Vegan &amp; gluten-free</h3>
        <ul class="chips"><li>Mushroom<em>VEGAN</em></li><li>Eggplant<em>VEGAN</em></li><li>Jackfruit<em>VEGAN</em></li><li>Chicken<em>GF</em></li><li>Beef<em>GF</em></li><li>Buffalo Chicken<em>GF</em></li></ul>
      </div>
      <div class="flav-group"><h3>Something sweet</h3>
        <ul class="chips"><li>Guava &amp; Cheese</li><li>Rainbow Cookie</li><li>Sweet Jackfruit &amp; Peach<em>VEGAN</em></li></ul>
      </div>
    </div>
  </div>
</section>
"""


def reviews():
    return """<section class="section section--paper2" aria-labelledby="rev-h">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 id="rev-h">Don't take<br><span class="h2-red">our word for it.</span></h2>
      <p>A few of the kind words customers have left for us.</p>
    </div>
    <div class="reviews">
      <figure class="review reveal"><div class="stars" aria-label="5 stars">★★★★★</div><blockquote>"Best empanadas, period! So many delicious varieties."</blockquote><figcaption>Laurie E.</figcaption></figure>
      <figure class="review reveal"><div class="stars" aria-label="5 stars">★★★★★</div><blockquote>"The food here will make you cry. The memories of being a kid will come back."</blockquote><figcaption>Jose C.</figcaption></figure>
      <figure class="review reveal"><div class="stars" aria-label="5 stars">★★★★★</div><blockquote>"Amazing and authentic! We had an amazing private catering experience."</blockquote><figcaption>Private catering guest</figcaption></figure>
    </div>
  </div>
</section>
"""


def contact(page_label):
    return f"""<section class="contact section" aria-labelledby="contact-h">
  <div class="wrap">
    <div class="reveal">
      <h2 id="contact-h">Hungry yet?</h2>
      <p>Order at the truck, or reach out for catering trays, frozen empanadas by the dozen and private events.</p>
      <p class="mt-22"><a class="btn btn--ink" href="#" data-page="{page_label}"><span>Send us your order</span></a></p>
    </div>
    <div class="contact__lines reveal">
      <a href="{PHONE_HREF}"><div><small>Call or text</small><b>{PHONE}</b></div>{ICON_PHONE}</a>
      <a href="mailto:{EMAIL}"><div><small>Email</small><b>{EMAIL}</b></div>{ICON_MAIL}</a>
      <a href="{IG_URL}" target="_blank" rel="noopener noreferrer"><div><small>Follow the truck</small><b>@angiesempanadasoflillc</b></div>{ICON_IG}</a>
    </div>
  </div>
</section>
"""


def footer(links):
    items = "\n        ".join(
        [f'<li><a href="./">{links[0][0]}</a></li>'] +
        [f'<li><a href="#" data-page="{p}">{l}</a></li>' for l, p in links[1:]]
    )
    return f"""<footer class="footer">
  <div class="wrap">
    <div>
      <a class="brand" href="./"><img src="{img('logo', 160, fit=True)}" alt="" width="58" height="58" loading="lazy"><b>Angie's Empanadas<small>of Long Island</small></b></a>
      <p class="tagline">Puerto Rican and Dominican flavors, folded by hand on Long Island since 2021. No storefront: follow the truck or book us for your event.</p>
    </div>
    <div>
      <h3>Explore</h3>
      <ul>
        {items}
      </ul>
    </div>
    <div>
      <h3>Get in touch</h3>
      <ul>
        <li><a href="{PHONE_HREF}">{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{IG_URL}" target="_blank" rel="noopener noreferrer">Instagram</a></li>
      </ul>
    </div>
    <div class="footer__base">
      <span>&copy; <span id="year">2026</span> Angie's Empanadas of Long Island, LLC</span>
      <span>Site by Island Pixel Studios</span>
    </div>
  </div>
</footer>
"""
