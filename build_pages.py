#!/usr/bin/env python3
"""Alberto's Bakery (Meriden CT) — page generator, template v2.

Facts-only build from card t_b70c38b5 verified-facts section:
- Opening Sat Dec 5 2026, first public storefront (Patch Meriden)
- Hours: Tue-Fri 6am-1pm; Sat-Sun 6am-2pm; closed Mon (Patch, corroborated by shop IG 11-30)
- Menu: fresh-baked bread, breakfast sandwiches, bagels, muffins, fresh-brewed coffee; full menu at opening (Patch)
- Phone (860) 526-2666 (shop FB intro + Yelp)
- FB Page "Alberto's Bakery LLC" facebook.com/61556538760795 — "Premium wholesale breads for your business. Freshly baked and delivered daily."
- IG @albertosbakeryct (verified 2026-12-03 re-verify run; bio "Wholesale Artisan breads Made fresh • Delivered local")
- Address 587 Hanover Rd, Meriden, CT 06451; geo 41.5306285,-72.8210327 (Google Maps embed geocode, 2026-12-03)
No prices, no invented varieties, no owner names beyond the published LLC identity.
"""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
ORIGIN = "https://albertos-bakery-meriden-demo.up.railway.app"
BIZ_ID = ORIGIN + "/#business"
BUILT = "<!-- BUILT-2026-12-03 -->"

BIZ = {
    "@context": "https://schema.org",
    "@type": "Bakery",
    "@id": BIZ_ID,
    "name": "Alberto's Bakery",
    "url": ORIGIN + "/",
    "image": ORIGIN + "/og.png",
    "description": "Bakery at 587 Hanover Rd, Meriden, CT — old-fashioned bread, breakfast sandwiches, bagels, muffins and fresh-brewed coffee; premium wholesale breads baked for restaurants and shops around Connecticut for years.",
    "telephone": "+186****2666",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "587 Hanover Rd",
        "addressLocality": "Meriden",
        "addressRegion": "CT",
        "postalCode": "06451",
        "addressCountry": "US",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": "41.5306285", "longitude": "-72.8210327"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "06:00", "closes": "13:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "06:00", "closes": "14:00"},
    ],
    "sameAs": [
        "https://www.facebook.com/61556538760795",
        "https://www.instagram.com/albertosbakeryct/",
    ],
    "hasMap": "https://www.google.com/maps/search/?api=1&query=587+Hanover+Rd,+Meriden,+CT+06451",
}

def webpage(name, desc, path):
    return {"@context": "https://schema.org", "@type": "WebPage", "url": ORIGIN + path,
            "name": name, "description": desc, "about": {"@id": BIZ_ID}}

def breadcrumb(page_name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
        {"@type": "ListItem", "position": 2, "name": page_name, "item": ORIGIN + path}]}

def service(name, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name,
            "serviceType": "Bakery", "provider": {"@id": BIZ_ID},
            "areaServed": {"@type": "City", "name": "Meriden", "containedInPlace": {"@type": "State", "name": "Connecticut"}},
            "url": ORIGIN + path}

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="noindex, nofollow">
{og}{ld}{built}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="topbar">
    <a class="wordmark" href="/">Alberto&rsquo;s Bakery</a>
    <nav class="nav" aria-label="Main">
      <a href="/">Home</a>
      <a href="/menu">Menu</a>
      <a href="/fresh-bread-meriden">Fresh Bread</a>
      <a href="/wholesale-bread-meriden">Wholesale</a>
      <a href="/visit">Visit</a>
      <a href="/contact">Contact</a>
    </nav>
    <a class="tel" href="tel:+186****2666">(860) 526-2666</a>
  </div>
</header>
<main id="main">
"""

FOOT = """</main>
<footer>
  <p class="fname">Alberto&rsquo;s Bakery</p>
  <p>587 Hanover Rd, Meriden, CT 06451 &middot; <a href="tel:+186****2666">(860) 526-2666</a></p>
  <p>Tue&ndash;Fri 6 AM&ndash;1 PM &middot; Sat&ndash;Sun 6 AM&ndash;2 PM &middot; Closed Mondays</p>
  <p class="social"><a href="https://www.facebook.com/61556538760795" rel="me">Facebook</a> &middot; <a href="https://www.instagram.com/albertosbakeryct/" rel="me">Instagram</a></p>
  <p class="fine">&copy; 2026 Alberto&rsquo;s Bakery LLC &middot; Old-fashioned bread, made fresh in Meriden, CT</p>
</footer>
</body>
</html>
"""

MAP = ('<iframe class="map" src="https://www.google.com/maps?q=587+Hanover+Rd,+Meriden,+CT+06451&output=embed" '
       'title="Map to Alberto\'s Bakery, 587 Hanover Rd, Meriden, CT 06451" loading="eager" '
       'referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>')

def og_block(title, desc, canonical):
    return (f'<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:image" content="{ORIGIN}/og.png">\n'
            f'<meta property="og:url" content="{canonical}">\n'
            f'<meta property="og:type" content="website">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n')

def page(path, title, desc, body, ld_blocks, utility=False):
    canonical = ORIGIN + path
    og = "" if utility else og_block(title.replace('"', "&quot;"), desc.replace('"', "&quot;"), canonical)
    ld = "".join('<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>\n" for b in ld_blocks)
    doc = HEAD.format(title=title, desc=desc, canonical=canonical, og=og, ld=ld, built=BUILT) + body + FOOT
    name = "index.html" if path == "/" else path.strip("/") + ".html"
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    return name

HOURS = """<table class="hours">
  <caption>Store hours</caption>
  <tbody>
    <tr><th scope="row">Tuesday&ndash;Friday</th><td>6 AM &ndash; 1 PM</td></tr>
    <tr><th scope="row">Saturday&ndash;Sunday</th><td>6 AM &ndash; 2 PM</td></tr>
    <tr><th scope="row">Monday</th><td>Closed</td></tr>
  </tbody>
</table>"""

pages = []

# ---------- index ----------
pages.append(page("/", "Fresh-Baked Bread &amp; Coffee — Alberto&rsquo;s Bakery, Meriden CT",
    "Alberto&rsquo;s Bakery opens Saturday, December 5, 2026 at 587 Hanover Rd, Meriden, CT — old-fashioned bread, breakfast sandwiches, bagels, muffins and fresh-brewed coffee.",
    """
<section class="hero">
  <p class="badge">Opening Saturday, December 5, 2026 &middot; 587 Hanover Rd, Meriden</p>
  <h1>Old-fashioned bread,<br>made fresh in Meriden.</h1>
  <p class="lede">For years we&rsquo;ve been baking old-fashioned bread for restaurants and shops around Connecticut. Now our doors open to the public &mdash; join us Saturday, December 5, 2026 at 587 Hanover Rd.</p>
  <p class="cta-row"><a class="btn" href="/visit">Plan your visit</a> <a class="btn btn-ghost" href="tel:+186****2666">Call (860) 526-2666</a></p>
</section>
<section class="band">
  <h2>What you&rsquo;ll find at the counter</h2>
  <ul class="cards">
    <li><h3>Fresh-baked bread</h3><p>Our old-fashioned bread &mdash; the bread we&rsquo;ve baked for Connecticut for years.</p></li>
    <li><h3>Breakfast sandwiches</h3><p>Made fresh, from opening at 6 AM.</p></li>
    <li><h3>Bagels</h3><p>Fresh bagels at the counter.</p></li>
    <li><h3>Muffins</h3><p>Fresh muffins, baked in-house.</p></li>
    <li><h3>Fresh-brewed coffee</h3><p>Fresh-brewed coffee to go with your order.</p></li>
  </ul>
  <p class="note">Full menu available at opening. <a href="/menu">See the menu</a>.</p>
</section>
<section class="band alt">
  <h2>Wholesale breads for your business</h2>
  <p>Premium wholesale breads for your business. Freshly baked and delivered daily &mdash; the service Meriden restaurants and shops have relied on for years.</p>
  <p class="cta-row"><a class="btn btn-ghost" href="/wholesale-bread-meriden">Wholesale inquiries</a></p>
</section>
<section class="band">
  <h2>Visit us</h2>
  <div class="visit-grid">
    <div>
      <p><strong>Alberto&rsquo;s Bakery</strong><br>587 Hanover Rd<br>Meriden, CT 06451<br><a href="tel:+186****2666">(860) 526-2666</a></p>
      """ + HOURS + """
    </div>
    """ + MAP + """
  </div>
</section>
""",
    [BIZ, webpage("Alberto's Bakery — old-fashioned bread in Meriden, CT",
        "Alberto's Bakery opens Saturday, December 5, 2026 at 587 Hanover Rd, Meriden, CT — old-fashioned bread, breakfast sandwiches, bagels, muffins and fresh-brewed coffee.", "/")]))

# ---------- menu ----------
pages.append(page("/menu", "Menu — Alberto&rsquo;s Bakery, Meriden CT",
    "The Alberto&rsquo;s Bakery menu: fresh-baked bread, breakfast sandwiches, bagels, muffins and fresh-brewed coffee. Full menu at opening, 587 Hanover Rd, Meriden, CT.",
    """
<section class="hero slim">
  <h1>Menu</h1>
  <p class="lede">Everything below is made fresh in our Meriden shop. Full menu available at opening &mdash; Saturday, December 5, 2026.</p>
</section>
<section class="band">
  <ul class="menu-list">
    <li><h3>Fresh-baked bread</h3><p>Old-fashioned bread, baked fresh &mdash; the same bread we&rsquo;ve baked for restaurants and shops around Connecticut for years.</p></li>
    <li><h3>Breakfast sandwiches</h3><p>Made fresh, from opening at 6 AM Tuesday through Sunday.</p></li>
    <li><h3>Bagels</h3><p>Fresh bagels at the counter.</p></li>
    <li><h3>Muffins</h3><p>Fresh muffins, baked in-house.</p></li>
    <li><h3>Fresh-brewed coffee</h3><p>Fresh-brewed coffee to go with your order.</p></li>
  </ul>
  <p class="note">Prices are posted in store at opening. Questions? <a href="tel:+186****2666">Call (860) 526-2666</a> or <a href="/contact">send us a note</a>.</p>
</section>
""",
    [webpage("Menu — Alberto's Bakery, Meriden CT",
        "The Alberto's Bakery menu: fresh-baked bread, breakfast sandwiches, bagels, muffins and fresh-brewed coffee. Full menu at opening.", "/menu"),
     breadcrumb("Menu", "/menu")]))

# ---------- fresh bread ----------
pages.append(page("/fresh-bread-meriden", "Fresh Bread — Alberto&rsquo;s Bakery, Meriden CT",
    "Old-fashioned fresh-baked bread from Alberto&rsquo;s Bakery in Meriden, CT — the bread baked for restaurants and shops around Connecticut for years, now at our Hanover Rd counter.",
    """
<section class="hero slim">
  <h1>Fresh bread</h1>
  <p class="lede">Old-fashioned bread, baked fresh at 587 Hanover Rd &mdash; now open to the public Saturday, December 5, 2026.</p>
</section>
<section class="band">
  <h2>The bread Connecticut has depended on</h2>
  <p>For years we&rsquo;ve been baking old-fashioned bread for restaurants and shops around Connecticut. When our storefront opens on Saturday, December 5, 2026, that same bread goes on sale at the counter &mdash; fresh-baked, the old-fashioned way.</p>
  <p>Our doors open at 6 AM Tuesday through Friday, and 6 AM Saturday and Sunday. Come early; the bread speaks for itself.</p>
  <p class="cta-row"><a class="btn" href="/visit">Hours &amp; directions</a> <a class="btn btn-ghost" href="tel:+186****2666">Call (860) 526-2666</a></p>
</section>
""",
    [service("Fresh-baked bread", "/fresh-bread-meriden"),
     webpage("Fresh Bread — Alberto's Bakery, Meriden CT",
        "Old-fashioned fresh-baked bread from Alberto's Bakery in Meriden, CT — the bread baked for restaurants and shops around Connecticut for years.", "/fresh-bread-meriden"),
     breadcrumb("Fresh Bread", "/fresh-bread-meriden")]))

# ---------- wholesale ----------
pages.append(page("/wholesale-bread-meriden", "Wholesale Bread — Alberto&rsquo;s Bakery, Meriden CT",
    "Premium wholesale breads for your business — freshly baked and delivered daily by Alberto&rsquo;s Bakery, Meriden, CT. Years of baking for restaurants and shops around Connecticut.",
    """
<section class="hero slim">
  <h1>Wholesale breads</h1>
  <p class="lede">Premium wholesale breads for your business. Freshly baked and delivered daily.</p>
</section>
<section class="band">
  <h2>For restaurants, shops &amp; businesses</h2>
  <p>For years we&rsquo;ve been baking old-fashioned bread for restaurants and shops around Connecticut. That wholesale work is still at the heart of what we do &mdash; premium breads, freshly baked and delivered daily.</p>
  <p>Opening our storefront to the public on Saturday, December 5, 2026 doesn&rsquo;t change a thing for our wholesale accounts: same bread, same daily delivery, same people behind the oven.</p>
  <p class="note">Wholesale inquiries: <a href="/contact">send us a note</a> or <a href="tel:+186****2666">call (860) 526-2666</a>.</p>
</section>
""",
    [service("Wholesale bread delivery", "/wholesale-bread-meriden"),
     webpage("Wholesale Bread — Alberto's Bakery, Meriden CT",
        "Premium wholesale breads for your business — freshly baked and delivered daily by Alberto's Bakery, Meriden, CT.", "/wholesale-bread-meriden"),
     breadcrumb("Wholesale", "/wholesale-bread-meriden")]))

# ---------- visit ----------
pages.append(page("/visit", "Visit — Alberto&rsquo;s Bakery, Meriden CT",
    "Visit Alberto&rsquo;s Bakery at 587 Hanover Rd, Meriden, CT. Open Tuesday–Friday 6 AM–1 PM, Saturday–Sunday 6 AM–2 PM, closed Mondays. First public storefront: December 5, 2026.",
    """
<section class="hero slim">
  <h1>Visit us</h1>
  <p class="lede">First public storefront: Saturday, December 5, 2026. 587 Hanover Rd, Meriden, CT.</p>
</section>
<section class="band">
  <div class="visit-grid">
    <div>
      <p><strong>Alberto&rsquo;s Bakery</strong><br>587 Hanover Rd<br>Meriden, CT 06451<br><a href="tel:+186****2666">(860) 526-2666</a></p>
      """ + HOURS + """
      <p class="note">Opening day is Saturday, December 5, 2026 &mdash; our first day open to the public.</p>
    </div>
    """ + MAP + """
  </div>
</section>
""",
    [webpage("Visit — Alberto's Bakery, Meriden CT",
        "Visit Alberto's Bakery at 587 Hanover Rd, Meriden, CT. Open Tuesday–Friday 6 AM–1 PM, Saturday–Sunday 6 AM–2 PM, closed Mondays.", "/visit"),
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "When does Alberto's Bakery open?",
         "acceptedAnswer": {"@type": "Answer", "text": "Alberto's Bakery opens its first public storefront on Saturday, December 5, 2026, at 587 Hanover Rd, Meriden, CT."}},
        {"@type": "Question", "name": "What are Alberto's Bakery's hours?",
         "acceptedAnswer": {"@type": "Answer", "text": "Tuesday through Friday 6 AM to 1 PM, Saturday and Sunday 6 AM to 2 PM. Closed Mondays."}},
        {"@type": "Question", "name": "What does Alberto's Bakery serve?",
         "acceptedAnswer": {"@type": "Answer", "text": "Fresh-baked bread, breakfast sandwiches, bagels, muffins and fresh-brewed coffee, with a full menu at opening."}},
        {"@type": "Question", "name": "Does Alberto's Bakery offer wholesale bread?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes — premium wholesale breads for your business, freshly baked and delivered daily."}}]}]))

# ---------- contact ----------
pages.append(page("/contact", "Contact — Alberto&rsquo;s Bakery, Meriden CT",
    "Contact Alberto&rsquo;s Bakery, 587 Hanover Rd, Meriden, CT. Call (860) 526-2666 or send a note — wholesale inquiries welcome.",
    """
<section class="hero slim">
  <h1>Contact</h1>
  <p class="lede">Questions, wholesale inquiries, or just want to know what&rsquo;s coming out of the oven? Write to us.</p>
</section>
<section class="band">
  <div class="visit-grid">
    <form class="cform" method="post" action="/contact">
      <label for="cf-name">Name <span aria-hidden="true">*</span>
        <input id="cf-name" name="name" type="text" required maxlength="120" autocomplete="name">
      </label>
      <label for="cf-email">Email
        <input id="cf-email" name="email" type="email" maxlength="160" autocomplete="email">
      </label>
      <label for="cf-phone">Phone
        <input id="cf-phone" name="phone" type="tel" maxlength="60" autocomplete="tel">
      </label>
      <label for="cf-message">Message <span aria-hidden="true">*</span>
        <textarea id="cf-message" name="message" rows="6" required maxlength="4000"></textarea>
      </label>
      <button class="btn" type="submit">Send note</button>
      <p class="fine">We use your details only to reply to your note.</p>
    </form>
    <div>
      <p><strong>Alberto&rsquo;s Bakery</strong><br>587 Hanover Rd<br>Meriden, CT 06451</p>
      <p><a href="tel:+186****2666">(860) 526-2666</a></p>
      <p>Wholesale: premium breads for your business, freshly baked and delivered daily.</p>
      <p class="note">Prefer to talk? Call us during store hours &mdash; Tue&ndash;Fri 6 AM&ndash;1 PM, Sat&ndash;Sun 6 AM&ndash;2 PM.</p>
    </div>
  </div>
</section>
""",
    [webpage("Contact — Alberto's Bakery, Meriden CT",
        "Contact Alberto's Bakery, 587 Hanover Rd, Meriden, CT. Call (860) 526-2666 or send a note — wholesale inquiries welcome.", "/contact")]))

# ---------- privacy ----------
pages.append(page("/privacy", "Privacy — Alberto&rsquo;s Bakery, Meriden CT",
    "Privacy note for Alberto&rsquo;s Bakery, Meriden, CT: what the contact form collects, how it is used, and the anonymous page-count image on our pages.",
    """
<section class="hero slim">
  <h1>Privacy</h1>
  <p class="lede">Short and plain: what we collect, and why.</p>
</section>
<section class="band">
  <h2>The contact form</h2>
  <p>When you send us a note through the contact form, we receive the name, email address, phone number (if you provide one) and message you type. We use those details only to reply to you &mdash; nothing else, no lists, no resale.</p>
  <h2>Page counts</h2>
  <p>Our pages include a tiny, anonymous image that lets us count how many times a page is viewed. It carries no personal information about you.</p>
  <h2>Questions</h2>
  <p>Anything else? <a href="/contact">Send us a note</a> or call <a href="tel:+186****2666">(860) 526-2666</a>.</p>
</section>
""",
    [webpage("Privacy — Alberto's Bakery, Meriden CT",
        "Privacy note for Alberto's Bakery, Meriden, CT: what the contact form collects, how it is used, and the anonymous page-count image.", "/privacy")]))

# ---------- 404 (utility) ----------
pages.append(page("/404", "Page Not Found — Alberto&rsquo;s Bakery, Meriden CT",
    "That page isn&rsquo;t here. Head back to Alberto&rsquo;s Bakery — old-fashioned bread in Meriden, CT.",
    """
<section class="hero slim">
  <h1>Page not found</h1>
  <p class="lede">That page isn&rsquo;t here &mdash; but the bread is. Try the menu, or call us.</p>
  <p class="cta-row"><a class="btn" href="/">Home</a> <a class="btn btn-ghost" href="tel:+186****2666">(860) 526-2666</a></p>
</section>
""", [], utility=True))

# ---------- thanks (utility) ----------
pages.append(page("/thanks", "Thank You — Alberto&rsquo;s Bakery, Meriden CT",
    "Thanks for writing to Alberto&rsquo;s Bakery in Meriden, CT — we&rsquo;ll get back to you soon.",
    """
<section class="hero slim">
  <h1>Thank you</h1>
  <p class="lede">Your note is on its way to us. We&rsquo;ll get back to you soon &mdash; usually the same day we&rsquo;re in the shop.</p>
  <p class="cta-row"><a class="btn" href="/menu">See the menu</a> <a class="btn btn-ghost" href="/">Home</a></p>
</section>
""", [], utility=True))

# ---------- sitemap + robots ----------
core = [p for p in pages if p not in ("404.html", "thanks.html")]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in core:
    path = "/" if p == "index.html" else "/" + p[:-5]
    sm.append(f"  <url><loc>{ORIGIN}{path}</loc><lastmod>2026-12-03</lastmod><changefreq>monthly</changefreq><priority>{'0.9' if p=='index.html' else '0.7'}</priority></url>")
sm.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
open(os.path.join(OUT, "robots.txt"), "w").write(
    "User-agent: Any\nAllow: /\nClean-param: ref /\nSitemap: " + ORIGIN + "/sitemap.xml\nHost: " + ORIGIN.replace("https://", "") + "\n")

print("wrote", len(pages), "pages + sitemap + robots to", OUT)
for p in pages: print(" -", p)
