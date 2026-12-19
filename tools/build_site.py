"""Builds the static pages of pro-tech.co.ke (Protech Digital).

Run from the project root:  python tools/build_site.py --blog-only
(--blog-only writes just blog/*, blog tag pages and sitemap.xml. The other pages have been
edited by hand since this generator was written, so a full build would overwrite them.)
Prices come from lib/pricing.js (the same file the checkout uses), so they never drift apart.
"""
import json, subprocess, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://pro-tech.co.ke"
PHONE, PHONE_H, WA = "+254725310112", "0725 310 112", "https://wa.me/254725310112"
EMAIL = "hello@pro-tech.co.ke"
BRAND = "Protech Digital"

PRICING = json.loads(subprocess.check_output(
    ["node", "--input-type=module", "-e",
     "import('./lib/pricing.js').then(m=>console.log(JSON.stringify(m.PRICING)))"], cwd=ROOT))

def kes(n): return f"KES {n:,}"
def esc(s): return html.escape(s, quote=True)

ICON = {
 "code": '<path d="M8 6l-6 6 6 6"/><path d="M16 6l6 6-6 6"/><path d="M14 4l-4 16"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
 "mega": '<path d="M3 11v2a1 1 0 001 1h3l5 4V6L7 10H4a1 1 0 00-1 1z"/><path d="M16 8a5 5 0 010 8"/><path d="M19 5a9 9 0 010 14"/>',
 "money": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 12h.01M18 12h.01"/>',
 "chat": '<path d="M21 12a8 8 0 01-11.6 7.1L4 20l1-4.6A8 8 0 1121 12z"/><path d="M9 10h6M9 13h4"/>',
 "ads": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',
 "cart": '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.4a2 2 0 002 1.6h8.6a2 2 0 002-1.5L22 8H6"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
 "link": '<path d="M10 13a5 5 0 007.5.5l3-3a5 5 0 00-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 00-7.5-.5l-3 3a5 5 0 007 7l1.7-1.7"/>',
 "report": '<path d="M14 3H6a2 2 0 00-2 2v14a2 2 0 002 2h12a2 2 0 002-2V9z"/><path d="M14 3v6h6M8 17v-3M12 17v-6M16 17v-4"/>',
 "shield": '<path d="M12 2l8 3v6c0 5-3.4 9.4-8 11-4.6-1.6-8-6-8-11V5z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}
def icon(name, sw="2"):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'
from PIL import Image as _Img
PHOTO_DIR = ROOT / "images" / "photos"
def photo(name, alt, cls="", eager=False, sizes="(max-width: 900px) 100vw, 50vw"):
    """Responsive <img> for images/photos/<name>.webp (1200px) and <name>-640.webp."""
    w, h = _Img.open(PHOTO_DIR / f"{name}.webp").size
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{{pre}}images/photos/{name}.webp" '
            f'srcset="{{pre}}images/photos/{name}-640.webp 640w, {{pre}}images/photos/{name}.webp {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{esc(alt)}" {load} decoding="async">')
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.4-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2z"/></svg>'
MARK = '<svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0a1630"/><path d="M13 29V11h8.5a6 6 0 010 12H17" fill="none" stroke="#22c55e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="28.5" cy="29" r="2.6" fill="#22c55e"/></svg>'

NAV = [("services/website-design-company-kenya", "Web Development"), ("services/seo", "SEO"), ("services/digital-marketing", "Digital Marketing"), ("pricing", "Pricing"), ("about", "About"), ("contact", "Contact")]

MENU = [
 ("services/website-design-company-kenya", "Web Design", [
   ("services/website-design-company-kenya", "Website design company"), ("services/ecommerce-website-design-kenya", "E-commerce websites"),
   ("services/mpesa-integration-kenya", "M-Pesa integration"), ("services/website-redesign-kenya", "Website redesign"),
   ("services/website-maintenance-kenya", "Website maintenance"), ("services/web-hosting-domains-kenya", "Hosting &amp; domains"),
   ("website-cost-calculator-kenya", "Website cost calculator")]),
 ("services/seo", "SEO", [
   ("services/seo", "SEO services"), ("services/local-seo-google-business-profile-kenya", "Local SEO &amp; Google Maps"),
   ("blog/seo-prices-in-kenya", "SEO prices in Kenya"), ("blog/website-not-showing-on-google-kenya", "Not showing on Google?")]),
 ("services/digital-marketing", "Marketing", [
   ("services/digital-marketing", "Digital marketing"), ("services/google-ads-management-kenya", "Google Ads management"),
   ("services/social-media-marketing-kenya", "Social media marketing")]),
 ("locations", "Locations", [
   ("locations/web-design-seo-nairobi", "Nairobi"), ("locations/web-design-seo-westlands", "Westlands"), ("locations/web-design-seo-kilimani", "Kilimani"),
   ("locations/web-design-seo-thika", "Thika"), ("locations/web-design-seo-mombasa", "Mombasa"), ("locations/web-design-seo-kisumu", "Kisumu"),
   ("locations/web-design-seo-nakuru", "Nakuru"), ("locations/web-design-seo-eldoret", "Eldoret"), ("locations", "All 38 locations &rarr;")]),
 ("pricing", "Pricing", []), ("blog", "Blog", []), ("about", "About", []), ("contact", "Contact", []),
]
def nav_items(pre, cur):
    out = []
    for u, n, sub in MENU:
        here = cur == u or any(cur == s for s, _ in sub) or (u == "locations" and str(cur).startswith("locations"))
        ac = ' aria-current="page"' if here else ""
        if not sub:
            out.append(f'<li><a href="{pre}{u}"{ac}>{n}</a></li>')
        else:
            items = "".join(f'<li><a href="{pre}{s}">{sn}</a></li>' for s, sn in sub)
            out.append(f'<li class="has-sub"><a href="{pre}{u}"{ac} aria-haspopup="true">{n}</a><ul class="sub">{items}</ul></li>')
    return "".join(out)

ORG = {
 "@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#organization",
 "name": BRAND, "alternateName": ["Protech Digital Kenya", "Protech Digital website designers in Kenya"], "url": SITE + "/", "logo": SITE + "/images/icon-512.png",
 "image": SITE + "/images/share-logo.jpg", "email": EMAIL, "telephone": PHONE, "priceRange": "KES",
 "description": "Website designers in Kenya: web development, SEO and digital marketing company in Nairobi. Websites with free M-Pesa, WhatsApp and call integration and one month of free Google Ads.",
 "address": {"@type": "PostalAddress", "addressLocality": "Nairobi", "addressCountry": "KE"},
 "areaServed": {"@type": "Country", "name": "Kenya"},
 "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "08:00", "closes": "19:00"},
 "knowsAbout": ["Web development", "Web design", "Search engine optimisation", "Digital marketing", "Google Ads", "M-Pesa integration"],
}

def page(path, title, desc, body, *, depth=0, nav=None, schema=(), noindex=False, scripts=(), og_type="website", crumbs=None):
    pre = "../" * depth
    canonical = SITE + "/" + ("" if path == "index" else path)
    ld = [ORG] if path == "index" else []
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (u, n) in enumerate([("", "Home")] + crumbs)]})
    ld += list(schema)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    nav_html = nav_items(pre, nav or path)
    script_html = "".join(f'<script src="{pre}{s}" defer></script>\n' for s in scripts)
    robots = "noindex,nofollow" if noindex else "index,follow,max-image-preview:large"
    return f"""<!doctype html>
<html lang="en-KE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0a1630">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/images/share-logo.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_KE">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/images/share-logo.jpg">
<meta name="geo.region" content="KE-110">
<meta name="geo.placename" content="Nairobi">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre}images/favicon-48.png?v=3" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="{pre}images/apple-touch-icon.png?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@700;800&display=swap">
<link rel="stylesheet" href="{pre}css/style.css?v=10">
{ld_html}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="topbar">Everything is going digital. Don't be left behind: <a href="{pre}order">order your website today</a> and get 1 month of Google Ads FREE.</div>
<header class="site-header"><div class="wrap nav-row">
  <a class="brand" href="{pre or './'}">{MARK}Protech<span>Digital</span></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
  <nav class="site-nav" id="site-nav" aria-label="Main">
    <ul>{nav_html}</ul>
    <a class="btn btn-green" href="{pre}order">Order now</a>
  </nav>
</div></header>
<main id="main">
{body.replace("{pre}", pre).replace('href=""', 'href="./"')}
</main>
<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div>
      <a class="brand" href="{pre or './'}">{MARK}Protech<span>Digital</span></a>
      <p>Web development, SEO and digital marketing company in Nairobi, Kenya. We build websites that bring you paying clients.</p>
      <p><a href="tel:{PHONE}">{PHONE_H}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div><h2>Services</h2><ul>
      <li><a href="{pre}services/website-design-company-kenya">Website design &amp; development</a></li>
      <li><a href="{pre}services/ecommerce-website-design-kenya">E-commerce websites</a></li>
      <li><a href="{pre}services/mpesa-integration-kenya">M-Pesa integration</a></li>
      <li><a href="{pre}services/seo">SEO services</a></li>
      <li><a href="{pre}services/local-seo-google-business-profile-kenya">Local SEO &amp; Google Maps</a></li>
      <li><a href="{pre}services/google-ads-management-kenya">Google Ads</a></li>
      <li><a href="{pre}services/social-media-marketing-kenya">Social media marketing</a></li>
      <li><a href="{pre}services/digital-marketing">Digital marketing</a></li>
      <li><a href="{pre}services/web-hosting-domains-kenya">Hosting &amp; domains</a></li>
      <li><a href="{pre}services/website-redesign-kenya">Website redesign</a></li>
      <li><a href="{pre}services/website-maintenance-kenya">Website maintenance</a></li>
    </ul></div>
    <div><h2>Company</h2><ul>
      <li><a href="{pre}about">About us</a></li>
      <li><a href="{pre}contact">Contact</a></li>
      <li><a href="{pre}order">Order online</a></li>
      <li><a href="{pre}website-cost-calculator-kenya">Website cost calculator</a></li>
      <li><a href="{pre}blog">Blog &amp; guides</a></li>
      <li><a href="{pre}terms">Terms &amp; payment policy</a></li>
    </ul></div>
    <div><h2>Where we work</h2><ul>
      <li><a href="{pre}locations/web-design-seo-nairobi">Nairobi</a></li><li><a href="{pre}locations/web-design-seo-westlands">Westlands</a></li><li><a href="{pre}locations/web-design-seo-kilimani">Kilimani</a></li><li><a href="{pre}locations/web-design-seo-thika">Thika</a></li><li><a href="{pre}locations/web-design-seo-mombasa">Mombasa</a></li><li><a href="{pre}locations/web-design-seo-kisumu">Kisumu</a></li><li><a href="{pre}locations/web-design-seo-nakuru">Nakuru</a></li><li><a href="{pre}locations/web-design-seo-eldoret">Eldoret</a></li><li><a href="{pre}locations">All locations &rarr;</a></li>
    </ul></div>
  </div>
  <div class="foot-bottom"><span>&copy; <span data-year>2026</span> {BRAND}. All rights reserved.</span><span>Secure payments by Paystack: M-Pesa &amp; cards</span></div>
</div></footer>
<a class="wa-float" href="{WA}?text=Hi%20Protech%20Digital%2C%20I%20want%20a%20website" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>
<nav class="mobile-cta" aria-label="Quick actions"><a href="tel:{PHONE}">Call us</a><a href="{pre}order">Order now</a></nav>
<script src="{pre}js/main.js?v=4" defer></script>
{script_html}</body>
</html>
"""

def faq_block(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in items) + "</div>"

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

FREEBIES = f"""<div class="freebies">
  <div class="freebie"><span class="ico">{icon("money")}</span><div><strong>FREE M-Pesa integration</strong><span>Customers pay you straight from your website.</span></div></div>
  <div class="freebie"><span class="ico">{icon("chat")}</span><div><strong>FREE WhatsApp &amp; call integration</strong><span>One tap and a customer is chatting or calling you.</span></div></div>
  <div class="freebie"><span class="ico">{icon("ads")}</span><div><strong>FREE 1 month of Google Ads</strong><span>To get your first paying clients, fast.</span></div></div>
</div>"""

def price_cards(items, period, order_query, cta="Choose"):
    out = []
    for it in items:
        if not it["price"]: continue
        pop = it.get("popular")
        feats = "".join(f"<li>{esc(f)}</li>" for f in it.get("features", []))
        out.append(f"""<article class="card price-card{' popular' if pop else ''}">{'<span class="badge-pop">Most popular</span>' if pop else ''}
  <h3>{esc(it['label'])}</h3><p class="price">{kes(it['price'])} <small>{period}</small></p>
  <ul class="ticks">{feats}</ul>
  <a class="btn {'btn-green' if pop else 'btn-ink'} btn-block" href="{{pre}}order?{order_query}={it['id']}">{cta} {esc(it['label'])}</a>
</article>""")
    return "".join(out)

def cta_band(title="Your competitors are already online. Are you?", text="Order your website today. It comes with FREE M-Pesa, WhatsApp and call integration plus 1 month of Google Ads."):
    return f"""<section class="cta-band"><div class="wrap">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions"><a class="btn btn-ink btn-lg" href="{{pre}}order">Order online now</a><a class="btn btn-outline btn-lg" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div>
</div></section>"""

PAIN = """<div class="vs">
  <div class="card bad"><h3>Without a website, every day you&#39;re&hellip;</h3><ul>
    <li>Losing customers who search Google and find your competitor first</li>
    <li>Looking less trustworthy than businesses that are online</li>
    <li>Depending on walk-ins and word of mouth alone</li>
    <li>Missing orders that come in at night and on weekends</li>
    <li>Paying for adverts that send people nowhere</li>
  </ul></div>
  <div class="card good"><h3>With a Protech Digital website you&hellip;</h3><ul>
    <li>Show up on Google when customers search for what you sell</li>
    <li>Get paid by M-Pesa straight from your site</li>
    <li>Get WhatsApp messages and calls with one tap</li>
    <li>Look professional and trusted from day one</li>
    <li>Get your first clients with 1 FREE month of Google Ads</li>
  </ul></div>
</div>"""

SERP = """<div class="hero-visual" aria-hidden="true">
  <div class="browser"><div class="browser-bar"><i></i><i></i><i></i><span class="url">google.co.ke</span></div>
    <div class="serp"><div class="serp-search">best salon in Westlands Nairobi</div>
      <div class="serp-item you"><small>yourbusiness.co.ke</small><b>Your Business: Book online, pay by M-Pesa</b><span></span><span></span></div>
      <div class="serp-item dim"><small>competitor.co.ke</small><b>Competitor Ltd</b><span></span><span></span></div>
      <div class="serp-item dim"><small>directory.ke</small><b>Listings in Nairobi</b><span></span><span></span></div>
    </div></div>
  <div class="float-chip chip-a"><span class="ic">&#128176;</span><span>New M-Pesa payment<small>KES 4,500 received</small></span></div>
  <div class="float-chip chip-b"><span class="ic">&#128172;</span><span>New WhatsApp lead<small>&ldquo;Do you deliver today?&rdquo;</small></span></div>
</div>"""

STEPS = """<ol class="steps">
  <li><h3>Order online</h3><p>Pick your domain, hosting and design package, or an SEO or marketing plan. See your total instantly.</p></li>
  <li><h3>Pay 80% or in full</h3><p>Pay securely with M-Pesa or card. With the 80% option, the 20% balance is due only when the work is done.</p></li>
  <li><h3>We build &amp; launch</h3><p>We design, build and launch your site with M-Pesa, WhatsApp and call buttons set up.</p></li>
  <li><h3>You get clients</h3><p>We help your site climb Google and run 1 month of Google Ads free to bring your first paying clients.</p></li>
</ol>"""

def svc_cards():
    return f"""<div class="grid g3">
  <article class="card"><span class="ico">{icon("code")}</span><h3><a href="{{pre}}services/website-design-company-kenya">Website design &amp; development</a></h3><p>Fast, mobile-friendly business websites and online shops, built to turn visitors into paying customers.</p><a class="more" href="{{pre}}services/website-design-company-kenya">Web development &rarr;</a></article>
  <article class="card"><span class="ico">{icon("search")}</span><h3><a href="{{pre}}services/seo">SEO services</a></h3><p>Rank on the first page of Google for the searches your customers make. Includes quality backlinks and monthly reports.</p><a class="more" href="{{pre}}services/seo">SEO packages &rarr;</a></article>
  <article class="card"><span class="ico">{icon("mega")}</span><h3><a href="{{pre}}services/digital-marketing">Digital marketing</a></h3><p>Google Ads, Facebook, Instagram and TikTok campaigns and content that bring enquiries every week.</p><a class="more" href="{{pre}}services/digital-marketing">Marketing packages &rarr;</a></article>
</div>"""

HOME_FAQ = [
 ("Who are the best website designers in Kenya?", "Protech Digital is a team of website designers in Kenya, based in Nairobi. We design fast, mobile-friendly websites that rank on Google, with free M-Pesa, WhatsApp and call integration, and you can order and pay online."),
 ("How much does a website cost in Kenya?", f"Our business websites start at {kes(PRICING['design'][0]['price'])} for design and build, plus your domain (from {kes(PRICING['domains'][0]['price'])} a year) and hosting (from {kes(PRICING['hosting'][0]['price'])} a year). The order page shows your exact total before you pay."),
 ("Can I pay in instalments?", "Yes. You can pay the full amount, or pay 80% of the website cost to start and the remaining 20% when your website is complete. SEO and marketing packages are paid one month at a time, with the first month paid when you order."),
 ("Does my website come with M-Pesa?", "Yes. Every website package includes free M-Pesa integration, free WhatsApp and click-to-call buttons, and one free month of Google Ads to get your first paying clients."),
 ("Will my website appear on Google?", "We build every site with on-page SEO so Google can find it, and we help your website rank among the first results for your services. For competitive searches, our SEO packages add backlinks, content and monthly ranking reports."),
 ("How long does it take to build a website?", "Most business websites are ready in 7 to 14 days after we receive your content. Online shops take a little longer, depending on the number of products."),
 ("Do you work outside Nairobi?", "Yes. We are based in Nairobi and work with businesses across Kenya. Everything, from ordering to payment and updates, can be done online."),
]

def build():
    pages = {}
    # ---------- Home ----------
    pages["index"] = page("index",
      "Website Designers in Kenya | Web Design & SEO Nairobi | Protech Digital",
      "Professional website designers in Kenya. We build websites that rank on Google, with free M-Pesa, WhatsApp & call integration and 1 month of Google Ads.",
      f"""<section class="hero"><div class="wrap hero-grid">
  <div>
    <span class="pill"><span class="dot"></span> Web design, SEO &amp; digital marketing in Nairobi</span>
    <h1><span class="h1-kw">Website designers in Kenya</span> Your customers are on Google. <em>Are you?</em></h1>
    <p class="lede">Every day without a website, customers find your competitors instead of you. As website designers in Kenya, Protech Digital builds websites that rank on Google and bring you paying clients. Everything is going digital, so don&#39;t be left behind.</p>
    <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order">Get my website now</a><a class="btn btn-ghost btn-lg" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div>
    <ul class="ticks"><li>FREE M-Pesa integration</li><li>FREE WhatsApp &amp; call buttons</li><li>FREE 1 month Google Ads</li><li>Pay 80% now, 20% on completion</li></ul>
  </div>
  <div class="hero-visual hero-photo">
    {photo("website-designer-kenya-laptop", "Kenyan business owner working on her new website on a laptop", eager=True)}
    <div class="float-chip chip-a"><span class="ic">&#128176;</span><span>New M-Pesa payment<small>KES 4,500 received</small></span></div>
    <div class="float-chip chip-b"><span class="ic">&#128172;</span><span>New WhatsApp lead<small>&ldquo;Do you deliver today?&rdquo;</small></span></div>
  </div>
</div></section>
<div class="alert-band"><div class="wrap">&#9888;&#65039; Right now, someone in Nairobi is searching for what you sell, and buying from whoever shows up first. <a href="{{pre}}order">Make sure it&#39;s you &rarr;</a></div></div>
<section class="section"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Free with every website</span><h2>Everything you need to start getting paid online</h2><p>Every website package includes these at no extra cost.</p></div>
  {FREEBIES}
  <div class="split" style="margin-top:56px">
    <div class="ph">{photo("customer-paying-online-phone", "Smiling customer paying for an order on his phone")}</div>
    <div>
      <span class="eyebrow">Get paid while you sleep</span>
      <h2>Your customers are ready to pay. Make it easy for them.</h2>
      <p>Kenyans pay with their phones. With M-Pesa on your website and a WhatsApp button on every page, a customer can find you on Google, ask a question and pay you in minutes, even at midnight.</p>
      <ul class="ticks"><li>M-Pesa checkout on your website</li><li>One-tap WhatsApp chat and calls</li><li>Order alerts straight to your phone</li></ul>
      <p><a class="btn btn-green btn-lg" href="{{pre}}order">Get my website now</a></p>
    </div>
  </div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">The cost of waiting</span><h2>No website means no new paying clients</h2><p>Kenyan customers search, compare and pay on their phones. If they can&#39;t find you online, they can&#39;t buy from you.</p></div>
  {PAIN}
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Our services</span><h2>Website designers in Kenya: web development, SEO and digital marketing</h2><p>One team to build your website, get it ranking on Google and fill it with customers.</p></div>
  {svc_cards()}
</div></section>
<section class="section dark"><div class="wrap">
  <div class="section-head"><span class="eyebrow">How it works</span><h2>From order to paying clients in 4 steps</h2><p>Order online in minutes. No long meetings, no surprises.</p></div>
  {STEPS}
  <p style="margin-top:36px"><a class="btn btn-green btn-lg" href="{{pre}}order">Start my order</a></p>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Website packages</span><h2>Simple prices. See your total before you pay.</h2><p>Design and build is a one-off price. Add a domain and hosting on the order page.</p></div>
  <div class="grid g3">{price_cards(PRICING['design'], 'one-off', 'design', 'Order')}</div>
  <p style="text-align:center;margin-top:24px"><a href="{{pre}}pricing">See hosting, domain, SEO and marketing prices &rarr;</a></p>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="split rev" style="margin-bottom:40px">
    <div class="ph">{photo("web-design-team-nairobi-meeting", "Protech Digital web design team planning a client website in Nairobi")}</div>
    <div>
      <span class="eyebrow">Why Protech Digital</span>
      <h2>A web development company that cares about your sales</h2>
      <p>Real people, here in Nairobi, who pick up the phone. We sit down with your business, learn who your customers are and build a website that makes them call, chat and pay. Then we stay with you to keep it climbing on Google.</p>
      <p><a class="btn btn-ink" href="{{pre}}about">Meet the team</a> <a class="btn btn-outline" href="{WA}" target="_blank" rel="noopener">Talk to us on WhatsApp</a></p>
    </div>
  </div>
  <div class="grid g4">
    <div class="card"><span class="ico">{icon("search")}</span><h3>Built to rank</h3><p>SEO is built into every site so Google can find you and show you to buyers.</p></div>
    <div class="card"><span class="ico">{icon("money")}</span><h3>Built to sell</h3><p>M-Pesa, WhatsApp and call buttons turn visitors into paying customers.</p></div>
    <div class="card"><span class="ico">{icon("shield")}</span><h3>Fair payment terms</h3><p>Pay 80% to start and 20% only when your website is done.</p></div>
    <div class="card"><span class="ico">{icon("report")}</span><h3>Monthly reports</h3><p>SEO and marketing clients get a clear report every month.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Free guides</span><h2>Website design in Kenya: guides before you buy</h2></div>
  <ul class="guide-links">
    <li><a href="{{pre}}blog/how-much-does-a-website-cost-in-kenya">How much does a website cost in Kenya?</a></li>
    <li><a href="{{pre}}blog/best-web-designers-in-kenya">Best web designers in Kenya: 8 signs</a></li>
    <li><a href="{{pre}}blog/website-designers-in-nairobi">Website designers in Nairobi</a></li>
    <li><a href="{{pre}}blog/website-design-prices-in-kenya">Website design prices in Kenya</a></li>
    <li><a href="{{pre}}blog/ecommerce-website-developers-in-kenya">Ecommerce website developers in Kenya</a></li>
    <li><a href="{{pre}}blog">All guides &rarr;</a></li>
  </ul>
</div></section>
<section class="section"><div class="narrow">
  <div class="section-head"><span class="eyebrow">Questions</span><h2>Frequently asked questions</h2></div>
  {faq_block(HOME_FAQ)}
</div></section>
{cta_band()}""",
      schema=[faq_schema(HOME_FAQ)])

    # ---------- Service pages ----------
    web_faq = [
      ("How much does website design cost in Nairobi?", f"Our packages start at {kes(PRICING['design'][0]['price'])} for a 5-page business website, {kes(PRICING['design'][1]['price'])} for a 10-page site with SEO, and {kes(PRICING['design'][2]['price'])} for an online shop. Domain and hosting are added on the order page."),
      ("Is M-Pesa integration really free?", "Yes. Every website package includes M-Pesa integration, WhatsApp chat and click-to-call buttons at no extra cost."),
      ("Can I update the website myself?", "Yes. We can set up an easy editor and show you how to change text, photos and products."),
      ("Do I own my website and domain?", "Yes. The domain is registered in your name, and once your invoices are paid the website is yours."),
    ]
    pages["services/website-design-company-kenya"] = page("services/website-design-company-kenya",
      "Web Design & Development Company in Nairobi, Kenya | Protech Digital",
      "Professional website design and development in Nairobi, Kenya. Business websites and online shops with free M-Pesa, WhatsApp & call integration. From KES 25,000.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Web development</li></ol></nav>
  <h1>Website design &amp; development in Nairobi that brings you clients</h1>
  <p class="lede">A website is your best salesperson: it works 24/7, never takes leave and answers customers while you sleep. We design fast, mobile-friendly websites for Kenyan businesses that rank on Google and turn visitors into paying customers.</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order?website=1">Order my website</a><a class="btn btn-ghost btn-lg" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Included free</span><h2>Every website comes with</h2></div>
  {FREEBIES}
</div></section>
<section class="section soft"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Design packages</span><h2>Website design packages</h2><p>One-off price for design and build. Pick your domain and hosting when you order.</p></div>
  <div class="grid g3">{price_cards(PRICING['design'], 'one-off', 'design', 'Order')}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Hosting</span><h2>Fast, secure web hosting in Kenya</h2><p>Every hosting plan includes free SSL, daily backups and business email at your own domain.</p></div>
  <div class="grid g3">{price_cards(PRICING['hosting'], 'per year', 'hosting', 'Choose')}</div>
</div></section>
<section class="section soft"><div class="wrap split">
  <div class="ph">{photo("web-developers-kenya-coding", "Web developers in Kenya building and testing a business website")}</div>
  <div class="prose">
  <h2>What you get from our web development team</h2>
  <ul class="ticks">
    <li>A custom design that matches your brand, not a copy-paste template</li>
    <li>Mobile-first: looks great and loads fast on any phone</li>
    <li>On-page SEO so Google can find and rank you</li>
    <li>M-Pesa checkout, WhatsApp chat and click-to-call buttons</li>
    <li>Google Business Profile, Analytics and Search Console set up</li>
    <li>Business email at your domain (for example info@yourbusiness.co.ke)</li>
    <li>1 month of FREE Google Ads to bring your first paying clients</li>
  </ul>
  <h2>Websites for every Kenyan business</h2>
  <p>Shops, salons, restaurants, schools, clinics, law firms, real estate agents, contractors, churches, NGOs and online sellers: if your customers use a phone, you need a website that sells for you.</p>
  </div>
</div></section>
<section class="section"><div class="narrow"><h2>Web development FAQs</h2>{faq_block(web_faq)}</div></section>
{cta_band("Stop losing customers to businesses that are online", "Order your website now and pay just 80% to get started.")}""",
      depth=1, nav="services/website-design-company-kenya", crumbs=[("services/website-design-company-kenya", "Web development")],
      schema=[faq_schema(web_faq), {"@context": "https://schema.org", "@type": "Service", "serviceType": "Web design and development", "provider": {"@id": SITE + "/#organization"}, "areaServed": "Kenya",
              "offers": [{"@type": "Offer", "name": d["label"], "price": d["price"], "priceCurrency": "KES"} for d in PRICING["design"]]}])

    seo = PRICING["monthly"]["seo"]["packages"]
    seo_faq = [
      ("How long does SEO take to work?", "Most sites see movement in 1 to 3 months, and strong results in 3 to 6 months, depending on how competitive your keywords are. That is why we offer 1, 3 and 6 month plans."),
      ("What are backlinks and why do they matter?", "Backlinks are links to your website from other websites. Google treats quality backlinks as votes of trust, so they are one of the biggest factors in ranking on page 1. Every SEO package includes backlinks every month."),
      ("How do I pay for SEO?", "Choose a package and a duration of 1, 3 or 6 months. You pay the first month in full when you order, and each following month is invoiced every 30 days."),
      ("Will I get reports?", "Yes. Every SEO package includes a monthly report showing your rankings, traffic and the work done."),
    ]
    pages["services/seo"] = page("services/seo",
      "SEO Company in Kenya | SEO Services Nairobi with Backlinks | Protech Digital",
      "SEO services in Nairobi, Kenya that get you on Google page 1. Packages include quality backlinks and monthly reports. 1, 3 or 6 month plans from KES 15,000/month.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">SEO</li></ol></nav>
  <h1>SEO services in Kenya: get found on Google page 1</h1>
  <p class="lede">Most people never scroll past the first page of Google. If you are not there, your competitors get the call. Our SEO packages include on-page SEO, quality backlinks and a monthly report, so you can see your rankings climb.</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order?seo=growth">Choose an SEO package</a><a class="btn btn-ghost btn-lg" href="{WA}" target="_blank" rel="noopener">{WA_SVG}Free SEO check on WhatsApp</a></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">SEO packages</span><h2>Monthly SEO packages with backlinks</h2><p>Choose 1, 3 or 6 months. Pay the first month in full when you order. All packages include a monthly report.</p></div>
  <div class="grid g3">{price_cards(seo, 'per month', 'seo', 'Choose')}</div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="split" style="margin-bottom:36px">
    <div class="ph">{photo("seo-code-screen-nairobi", "Technical SEO work on a website in Nairobi, Kenya")}</div>
    <div><span class="eyebrow">Real work, every month</span><h2>What our SEO service includes</h2><p>No magic tricks. Our team fixes your site, publishes useful content and earns quality backlinks every month, then shows you exactly what moved in your monthly report.</p></div>
  </div>
  <div class="grid g4">
    <div class="card"><span class="ico">{icon("search")}</span><h3>Keyword research</h3><p>We find the searches your buyers make in Nairobi and across Kenya.</p></div>
    <div class="card"><span class="ico">{icon("code")}</span><h3>On-page &amp; technical SEO</h3><p>Titles, speed, mobile, structure and schema fixed so Google loves your site.</p></div>
    <div class="card"><span class="ico">{icon("link")}</span><h3>Quality backlinks</h3><p>Links from relevant, trusted websites every month to build your authority.</p></div>
    <div class="card"><span class="ico">{icon("report")}</span><h3>Monthly reports</h3><p>Clear reports on rankings, traffic and leads, every month.</p></div>
  </div>
</div></section>
<section class="section"><div class="narrow"><h2>SEO FAQs</h2>{faq_block(seo_faq)}</div></section>
{cta_band("Every day off page 1 is customers lost", "Start your SEO plan today. First month paid on order, monthly reports included.")}""",
      depth=1, nav="services/seo", crumbs=[("services/seo", "SEO")],
      schema=[faq_schema(seo_faq), {"@context": "https://schema.org", "@type": "Service", "serviceType": "Search engine optimisation", "provider": {"@id": SITE + "/#organization"}, "areaServed": "Kenya",
              "offers": [{"@type": "Offer", "name": d["label"], "price": d["price"], "priceCurrency": "KES"} for d in seo]}])

    mk = PRICING["monthly"]["marketing"]["packages"]
    mk_faq = [
      ("Which platforms do you manage?", "Google Ads, Facebook, Instagram and TikTok, depending on your package and where your customers spend time."),
      ("Is ad spend included?", "Our packages cover strategy, content and campaign management. The budget you pay Google or Meta to show your ads is separate, and we agree it with you first. Website clients also get 1 month of Google Ads free."),
      ("How do I pay for digital marketing?", "Choose a package and a duration of 1, 3 or 6 months. The first month is paid in full when you order, and each following month is invoiced every 30 days."),
      ("Will I see results?", "Every package includes a monthly performance report showing reach, clicks, leads and what we will improve next month."),
    ]
    pages["services/digital-marketing"] = page("services/digital-marketing",
      "Digital Marketing Agency in Nairobi, Kenya | Google & Social Media Ads | Protech Digital",
      "Digital marketing agency in Nairobi: Google Ads, Facebook, Instagram and TikTok marketing that brings enquiries. Monthly reports. 1, 3 or 6 month plans.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Digital marketing</li></ol></nav>
  <h1>Digital marketing in Nairobi that brings paying clients</h1>
  <p class="lede">Your customers spend hours a day on Google, Facebook, Instagram and TikTok. Pick your platforms and your goal (conversions, sales, ads setup, more followers, or having us reply to and manage your messages) and we put your business in front of them, with results reported every month.</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order?marketing=growth">Choose a marketing package</a><a class="btn btn-ghost btn-lg" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Marketing packages</span><h2>Monthly digital marketing packages</h2><p>Choose 1, 3 or 6 months. Pay the first month in full when you order. Monthly reports included.</p></div>
  <div class="grid g3">{price_cards(mk, 'per month', 'marketing', 'Choose')}</div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="split" style="margin-bottom:36px">
    <div class="ph">{photo("digital-marketing-team-laptop", "Digital marketing team in Nairobi reviewing an ad campaign")}</div>
    <div><span class="eyebrow">What we do for you</span><h2>A marketing team on your side</h2><p>We plan your campaigns, design your posts and adverts, reply to your messages if you want us to, and report back every month on the enquiries and sales they brought in.</p></div>
  </div>
  <div class="grid g4">
    <div class="card"><span class="ico">{icon("ads")}</span><h3>Google Ads</h3><p>Show up at the top of Google the moment someone searches for you.</p></div>
    <div class="card"><span class="ico">{icon("mega")}</span><h3>Social media marketing</h3><p>Designed posts, reels and stories that build trust and bring messages.</p></div>
    <div class="card"><span class="ico">{icon("chat")}</span><h3>WhatsApp lead campaigns</h3><p>Ads that open a WhatsApp chat with you, the way Kenyans like to buy.</p></div>
    <div class="card"><span class="ico">{icon("report")}</span><h3>Monthly reports</h3><p>Know exactly what you got for your money, every month.</p></div>
  </div>
</div></section>
<section class="section"><div class="narrow"><h2>Digital marketing FAQs</h2>{faq_block(mk_faq)}</div></section>
{cta_band("Everything is going digital. Don't be left behind.", "Start your marketing plan today and get your phone ringing.")}""",
      depth=1, nav="services/digital-marketing", crumbs=[("services/digital-marketing", "Digital marketing")],
      schema=[faq_schema(mk_faq), {"@context": "https://schema.org", "@type": "Service", "serviceType": "Digital marketing", "provider": {"@id": SITE + "/#organization"}, "areaServed": "Kenya",
              "offers": [{"@type": "Offer", "name": d["label"], "price": d["price"], "priceCurrency": "KES"} for d in mk]}])

    # ---------- Pricing ----------
    dom = "".join(f"<li>{esc(d['label'])}: <strong>{kes(d['price'])}</strong></li>" for d in PRICING["domains"] if d["price"])
    pages["pricing"] = page("pricing",
      "Website, Hosting, SEO & Marketing Prices in Kenya | Protech Digital",
      "Clear prices for website design, hosting, domains (.co.ke & .com), SEO and digital marketing in Kenya. Pay 80% now and 20% on completion.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Pricing</li></ol></nav>
  <h1>Pricing</h1><p class="lede">No hidden costs. Build your order online and see your exact total before you pay. Websites: pay 80% now and 20% when it&#39;s done.</p>
</div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>Website design &amp; build</h2><p>One-off price. Includes FREE M-Pesa, WhatsApp &amp; call integration and 1 month of Google Ads.</p></div><div class="grid g3">{price_cards(PRICING['design'], 'one-off', 'design', 'Order')}</div></div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><h2>Hosting</h2></div><div class="grid g3">{price_cards(PRICING['hosting'], 'per year', 'hosting', 'Choose')}</div>
<div class="card" style="margin-top:22px"><h3>Domain names</h3><ul class="ticks">{dom}</ul></div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>SEO packages</h2><p>Monthly, with backlinks and a monthly report. 1, 3 or 6 months; first month paid on order.</p></div><div class="grid g3">{price_cards(seo, 'per month', 'seo', 'Choose')}</div></div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><h2>Digital marketing packages</h2><p>Monthly, with a monthly report. 1, 3 or 6 months; first month paid on order.</p></div><div class="grid g3">{price_cards(mk, 'per month', 'marketing', 'Choose')}</div></div></section>
{cta_band()}""", nav="pricing", crumbs=[("pricing", "Pricing")])

    # ---------- Order ----------
    pages["order"] = page("order",
      "Order a Website, SEO or Digital Marketing Online | Protech Digital",
      "Order your website, hosting, domain, SEO or digital marketing package online. See your total instantly and pay 80% or in full by M-Pesa or card.",
      f"""<section class="page-hero" style="padding:40px 0 44px"><div class="wrap">
  <h1>Order online</h1>
  <p class="lede">Choose what you need, see your total, then pay securely by M-Pesa or card. We help your website rank among the first results on Google so you get clients, and every website comes with 1 month of FREE Google Ads to get your first paying clients.</p>
</div></section>
<section class="section" style="padding-top:36px"><div class="wrap">
<form id="order-form" class="order-layout" novalidate>
  <div>
    <div class="step-box"><h2><span class="n">1</span>What do you need?</h2>
      <div class="svc-pick">
        <label class="opt"><input type="checkbox" name="want" value="website"><span class="box"><strong>{icon("code")} Website</strong>Domain, hosting &amp; design</span></label>
        <label class="opt"><input type="checkbox" name="want" value="seo"><span class="box"><strong>{icon("search")} SEO</strong>Rank on Google page 1</span></label>
        <label class="opt"><input type="checkbox" name="want" value="marketing"><span class="box"><strong>{icon("mega")} Digital marketing</strong>Ads &amp; social media</span></label>
      </div>
    </div>
    <div class="step-box" id="box-website" hidden><h2><span class="n">2</span>Your website</h2>
      <div class="field"><label for="domain">Domain name you want</label>
        <div class="domain-row"><input id="domain" name="domain" placeholder="mybusiness.co.ke" autocomplete="off" inputmode="url" spellcheck="false"></div>
        <label style="display:flex;gap:8px;align-items:center;font-weight:500;margin-top:6px"><input type="checkbox" id="own-domain" style="width:auto"> I already own this domain</label>
        <p class="domain-hint" id="domain-hint" aria-live="polite">We register <strong>.co.ke</strong> ({kes(PRICING['domains'][0]['price'])}/yr) and <strong>.com</strong> ({kes(PRICING['domains'][1]['price'])}/yr). We confirm availability before registering.</p>
      </div>
      <div class="sub"><span class="label">Hosting package</span><div class="pkg-grid" data-group="hosting"></div></div>
      <div class="sub"><span class="label">Design package</span><div class="pkg-grid" data-group="design"></div></div>
      <p style="margin-top:18px;font-weight:600;color:var(--green-d)">&#10003; FREE M-Pesa integration &nbsp; &#10003; FREE WhatsApp &amp; call integration &nbsp; &#10003; FREE 1 month Google Ads</p>
    </div>
    <div class="step-box" id="box-seo" hidden><h2><span class="n">{icon("search")}</span>SEO package</h2>
      <div class="pkg-grid" data-group="seo"></div>
      <div class="sub"><span class="label">Project duration</span><div class="seg" data-months="seo"></div></div>
      <p class="domain-hint">Includes backlinks and a monthly report. You pay the first month in full now; later months are invoiced every 30 days.</p>
    </div>
    <div class="step-box" id="box-marketing" hidden><h2><span class="n">{icon("mega")}</span>Digital marketing package</h2>
      <div class="pkg-grid" data-group="marketing"></div>
      <fieldset class="sub chips-set"><legend class="label">Which platforms? <span id="plat-limit" class="domain-hint"></span></legend><div class="chips" data-chips="marketingPlatforms"></div></fieldset>
      <fieldset class="sub chips-set"><legend class="label">What do you want to achieve?</legend><div class="chips" data-chips="marketingGoals"></div></fieldset>
      <div class="sub"><span class="label">Project duration</span><div class="seg" data-months="marketing"></div></div>
      <p class="domain-hint">Includes a monthly report. You pay the first month in full now; later months are invoiced every 30 days.</p>
    </div>
    <div class="step-box"><h2><span class="n">&#9742;</span>Your details</h2>
      <div class="grid g2" style="gap:0 16px">
        <div class="field"><label for="name">Full name</label><input id="name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="business">Business name (optional)</label><input id="business" name="business" autocomplete="organization"></div>
        <div class="field"><label for="email">Email (your invoice is sent here)</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="phone">Phone / M-Pesa number</label><input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="07xx xxx xxx" required></div>
      </div>
      <div class="field"><label for="notes">Tell us about your business (optional)</label><textarea id="notes" name="notes" placeholder="What you sell, who your customers are, websites you like..."></textarea></div>
      <input class="hp" type="text" name="website_url" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p style="font-size:.9rem;color:var(--muted)">By ordering you agree to our <a href="{{pre}}terms" target="_blank">terms &amp; payment policy</a>.</p>
    </div>
  </div>
  <aside class="summary" aria-live="polite">
    <h2>Your order</h2>
    <div id="sum-body"><p class="empty">Choose a service to see your total.</p></div>
    <div id="pay-block" hidden>
      <div class="pay-opts" id="pay-opts">
        <label class="opt"><input type="radio" name="payOption" value="deposit" checked><span class="box" style="background:transparent;color:#fff"><strong style="color:#fff">Pay 80% now</strong><span id="dep-txt"></span></span></label>
        <label class="opt"><input type="radio" name="payOption" value="full"><span class="box" style="background:transparent;color:#fff"><strong style="color:#fff">Pay in full</strong><span id="full-txt"></span></span></label>
      </div>
      <div class="now" style="margin-top:12px">Pay now<strong id="pay-now">KES 0</strong><span id="pay-later"></span></div>
      <p class="rank">&#128640; We&#39;ll help your website rank among the first results on Google so you get clients.</p>
      <button class="btn btn-green btn-lg btn-block" type="submit" id="pay-btn">Pay securely now</button>
      <p class="form-status" id="order-status" role="status"></p>
      <p style="font-size:.8rem;color:#8da0c0;margin:10px 0 0">M-Pesa &amp; cards via Paystack. Your invoice is emailed to you.</p>
    </div>
  </aside>
</form>
</div></section>""", nav=None, scripts=["js/order.js?v=3"], crumbs=[("order", "Order online")])

    # ---------- Payment result ----------
    pages["payment"] = page("payment", "Payment status | Protech Digital", "Payment status for your Protech Digital order.",
      f"""<section class="section"><div class="narrow result" id="pay-result">
  <div class="big wait">&#8987;</div><h1>Confirming your payment&hellip;</h1><p class="lede">Please wait a moment and don&#39;t close this page.</p>
</div></section>""", noindex=True, scripts=["js/payment.js?v=3"])

    # ---------- About ----------
    pages["about"] = page("about",
      "About Protech Digital | Web Development Company in Nairobi, Kenya",
      "Protech Digital is a Nairobi web development, SEO and digital marketing company helping Kenyan businesses get found online and get paid.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">About</li></ol></nav>
  <h1>We help Kenyan businesses get found online and get paid</h1>
  <p class="lede">Protech Digital is a web development, SEO and digital marketing company in Nairobi. We build websites that don&#39;t just look good: they bring in customers.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div class="ph">{photo("web-design-team-nairobi-meeting", "The Protech Digital team meeting about a client project in Nairobi")}</div>
  <div class="prose">
  <h2>Why we exist</h2>
  <p>Kenyan customers now search, compare and pay on their phones. Too many good businesses lose those customers simply because they can&#39;t be found online, or because their website doesn&#39;t make it easy to call, chat or pay. We fix that.</p>
  <h2>How we work</h2>
  <ul class="ticks">
    <li>Clear, fixed prices you see before you pay</li>
    <li>Pay 80% to start and 20% only when your website is complete</li>
    <li>Every website includes M-Pesa, WhatsApp and call integration at no extra cost</li>
    <li>1 month of free Google Ads to get your first paying clients</li>
    <li>Monthly reports on every SEO and marketing package</li>
  </ul>
  <p><a class="btn btn-green btn-lg" href="{{pre}}order">Start your order</a></p>
  </div>
</div></section>
<section class="section soft"><div class="wrap split rev">
  <div class="ph">{photo("web-developers-kenya-coding", "Kenyan web developers coding a client website")}</div>
  <div class="prose"><h2>Built by people who know Kenyan business</h2><p>We know how your customers search, chat and pay, because we are building for the same market every day. That is why every website we build comes with M-Pesa, WhatsApp and click-to-call ready from day one.</p></div>
</div></section>
{cta_band()}""", nav="about", crumbs=[("about", "About")])

    # ---------- Contact ----------
    pages["contact"] = page("contact",
      "Contact Protech Digital | Web Design & SEO Company Nairobi",
      "Call, WhatsApp or email Protech Digital in Nairobi about your website, SEO or digital marketing. 0725 310 112, hello@pro-tech.co.ke.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Contact</li></ol></nav>
  <h1>Talk to us today</h1><p class="lede">Ask us anything about your website, SEO or marketing. We usually reply within the hour during working hours.</p>
</div></section>
<section class="section"><div class="wrap grid g2">
  <div>
    <div class="ph ph-contact" style="margin-bottom:18px">{photo("happy-client-nairobi", "Smiling Nairobi business owner, a happy Protech Digital client", sizes="(max-width: 900px) 100vw, 40vw")}</div>
    <div class="card" style="margin-bottom:18px"><h3>{icon("phone")} Call</h3><p><a href="tel:{PHONE}">{PHONE_H}</a><br>Monday to Saturday, 8am to 7pm</p></div>
    <div class="card" style="margin-bottom:18px"><h3>WhatsApp</h3><p><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{WA_SVG}Chat on WhatsApp</a></p></div>
    <div class="card"><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br>Nairobi, Kenya</p></div>
  </div>
  <form class="card" id="contact-form" action="https://formsubmit.co/{EMAIL}" method="POST" data-ajax="https://formsubmit.co/ajax/{EMAIL}" data-success="Message sent. We'll get back to you shortly.">
    <h2 style="font-size:1.4rem">Send us a message</h2>
    <input type="hidden" name="_subject" value="New enquiry from pro-tech.co.ke">
    <input type="hidden" name="_template" value="table">
    <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
    <div class="field"><label for="c-name">Name</label><input id="c-name" name="Name" required autocomplete="name"></div>
    <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="Phone" type="tel" required autocomplete="tel"></div>
    <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
    <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="Message" required></textarea></div>
    <button class="btn btn-green btn-block" type="submit">Send message</button>
    <p class="form-status" role="status"></p>
  </form>
</div></section>""", nav="contact", crumbs=[("contact", "Contact")])

    # ---------- Terms ----------
    pages["terms"] = page("terms",
      "Terms & Payment Policy | Protech Digital",
      "Protech Digital terms and payment policy: deposits, balances, monthly packages, reminders and suspension of hosting and email for unpaid invoices.",
      f"""<section class="page-hero"><div class="wrap"><h1>Terms &amp; payment policy</h1><p class="lede">Please read these terms before ordering. By placing an order you agree to them.</p></div></section>
<section class="section"><div class="wrap prose">
  <h2>1. Website orders</h2>
  <p>You may pay the full website price when you order, or pay 80% of the website price as a deposit. When the deposit option is chosen, the remaining 20% balance is invoiced when the project is marked complete and is due on receipt.</p>
  <h2>2. SEO and digital marketing packages</h2>
  <p>Monthly packages run for the duration you choose (1, 3 or 6 months). The first month is paid in full when you order. Each following month is invoiced every 30 days and is due on receipt. Ad budgets paid to Google, Meta or TikTok are separate from our management fee unless stated otherwise.</p>
  <h2>3. Free extras</h2>
  <p>Every website package includes free M-Pesa integration, free WhatsApp and click-to-call integration, and one month of free Google Ads, set up and run by us.</p>
  <h2>4. Invoices and reminders</h2>
  <p>Invoices are sent by email with a secure payment link. Unpaid invoices receive reminders every 2 days.</p>
  <h2>5. Suspension for unpaid balances</h2>
  <p><strong>Failure to pay an outstanding invoice will result in your website hosting and email being suspended until the balance is cleared.</strong> Service is restored once payment is confirmed.</p>
  <h2>6. Domains and ownership</h2>
  <p>Domains are registered in the client&#39;s name. Ownership of the finished website passes to the client once all invoices for it are paid in full.</p>
  <h2>7. Contact</h2>
  <p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a> or {PHONE_H}.</p>
</div></section>""", crumbs=[("terms", "Terms")])

    # ---------- Admin ----------
    pages["admin"] = page("admin", "Dashboard | Protech Digital", "Staff dashboard.",
      """<section class="section" style="padding-top:30px"><div class="wrap" id="admin-app">
  <div class="narrow card" id="login-box" style="max-width:440px">
    <h1 style="font-size:1.6rem">Staff login</h1>
    <form id="login-form">
      <div class="field"><label for="l-email">Email</label><input id="l-email" type="email" autocomplete="username" required></div>
      <div class="field"><label for="l-pass">Password</label><input id="l-pass" type="password" autocomplete="current-password" required></div>
      <button class="btn btn-green btn-block" type="submit">Log in</button>
      <p class="form-status err" id="login-status" role="status"></p>
    </form>
  </div>
  <div id="dash" hidden></div>
</div></section>""", noindex=True, scripts=["js/admin.js?v=3"])

    # ---------- 404 ----------
    pages["404"] = page("404", "Page not found | Protech Digital", "This page could not be found.",
      """<section class="section"><div class="narrow result"><div class="big err">?</div><h1>This page isn&#39;t here</h1>
<p class="lede">The link may be old. Here&#39;s where to go next:</p>
<p><a class="btn btn-green" href="/order">Order a website</a> <a class="btn btn-outline" href="/">Home page</a></p></div></section>""", noindex=True)

    # ---------- Blog ----------
    from blog_posts import POSTS as P1, DATE
    from blog_posts_2 import POSTS as P2
    POSTS = P2 + P1  # newest first
    prices = {
      "basic": kes(PRICING["design"][0]["price"]), "business": kes(PRICING["design"][1]["price"]), "shop": kes(PRICING["design"][2]["price"]),
      "host": kes(PRICING["hosting"][0]["price"]), "hostbiz": kes(PRICING["hosting"][1]["price"]), "hostpro": kes(PRICING["hosting"][2]["price"]),
      "coke": kes(PRICING["domains"][0]["price"]), "com": kes(PRICING["domains"][1]["price"]),
      "seo": kes(PRICING["monthly"]["seo"]["packages"][0]["price"]), "seogrowth": kes(PRICING["monthly"]["seo"]["packages"][1]["price"]),
      "seopremium": kes(PRICING["monthly"]["seo"]["packages"][2]["price"]), "mkt": kes(PRICING["monthly"]["marketing"]["packages"][0]["price"]),
    }
    POST_CTA = f"""<aside class="post-cta"><strong>Get a website that brings you paying clients</strong>
  <p>Free M-Pesa integration, free WhatsApp &amp; call buttons and 1 free month of Google Ads with every website. Pay 80% now, 20% when it&#39;s done. Call or WhatsApp <a href="tel:{PHONE}">{PHONE_H}</a>.</p>
  <a class="btn btn-green" href="{{pre}}order">Order your website online &rarr;</a> <a class="btn btn-outline" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></aside>"""
    SEO_CTA = f"""<aside class="post-cta"><strong>Want your business at number 1 on Google?</strong>
  <p>Our SEO packages include keyword research, on-page fixes, quality backlinks every month and a monthly ranking report. Call or WhatsApp <a href="tel:{PHONE}">{PHONE_H}</a> for a free SEO check.</p>
  <a class="btn btn-green" href="{{pre}}order?seo=growth">Choose an SEO package &rarr;</a> <a class="btn btn-outline" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></aside>"""
    def slideshow(base, n, w, h, hold, alt):
        return f'<div class="slideshow" data-base="{{pre}}images/{base}" data-count="{n}" data-hold="{hold}"><img src="{{pre}}images/{base}-1.webp" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async"></div>'
    LOOKS = '<div class="showcase post-showcase">' + "".join(
        f'<a href="{{pre}}order?design={d}&amp;style={i}">{slideshow("templates/" + i, 9, 478, 358, 2400, l + " website design example")}<div class="cap"><strong>{l}</strong><em>Get this look &rarr;</em></div></a>'
        for i, l, d in [("construction", "Construction &amp; services", "business"), ("photography", "Creative &amp; portfolio", "business"),
                        ("shop", "Online shop", "ecommerce"), ("corporate", "Corporate &amp; company", "business")]) + "</div>"
    def journey(k, who):
        return f'<figure class="post-journey">{slideshow("seo/" + k, 6, 508, 503, 3000, "How SEO works: a " + who + " searches on Google, finds the website at number 1 and sends an enquiry")}<figcaption>How SEO brings a {who} to your website: search, #1 result, visit, enquiry, sale.</figcaption></figure>'
    QUICK = """<section class="quick-order" id="order-now">
  <h2>Order now: get started in 2 minutes</h2>
  <p>Pick what you need. We show your exact total on the next page, and you can pay 80% now by M-Pesa or card. Prefer to talk? Call or WhatsApp <a href="tel:""" + PHONE + """">""" + PHONE_H + """</a>.</p>
  <form action="{pre}order" method="get" class="qo-form" data-quick-order>
    <fieldset><legend>Website</legend><div class="chips">
      <label class="chip"><input type="radio" name="design" value="basic"><span>Basic website</span></label>
      <label class="chip"><input type="radio" name="design" value="business" checked><span>Business website</span></label>
      <label class="chip"><input type="radio" name="design" value="ecommerce"><span>Online shop</span></label>
      <label class="chip"><input type="radio" name="design" value="none"><span>I already have a website</span></label>
    </div></fieldset>
    <fieldset><legend>Grow your business</legend><div class="chips">
      <label class="chip"><input type="checkbox" name="seo" value="growth"[[SEOCHK]]><span>Rank #1 on Google (SEO)</span></label>
      <label class="chip"><input type="checkbox" name="marketing" value="growth"><span>Digital marketing &amp; ads</span></label>
    </div></fieldset>
    <div class="qo-grid">
      <div class="field"><label for="qo-name">Your name</label><input id="qo-name" data-qo="name" autocomplete="name" placeholder="Jane Wanjiku"></div>
      <div class="field"><label for="qo-phone">Phone / M-Pesa number</label><input id="qo-phone" data-qo="phone" type="tel" autocomplete="tel" placeholder="07xx xxx xxx"></div>
      <div class="field"><label for="qo-email">Email</label><input id="qo-email" data-qo="email" type="email" autocomplete="email" placeholder="you@business.co.ke"></div>
    </div>
    <button class="btn btn-green btn-lg" type="submit">See my total and order &rarr;</button>
  </form>
</section>"""
    by_slug = {x["slug"]: x for x in POSTS}
    POST_PHOTO = {
      "web-designers-in-kenya": ("website-designer-kenya-laptop", "Web designer in Kenya working on a client website"),
      "best-web-designers-in-kenya": ("web-design-team-nairobi-meeting", "One of the best web design teams in Kenya planning a website"),
      "website-designers-in-nairobi": ("web-design-team-nairobi-meeting", "Website designers in Nairobi meeting with a client"),
      "website-design-in-nairobi": ("website-designer-kenya-laptop", "Website design in Nairobi: a business owner reviewing her new site"),
      "website-design-company-in-kenya": ("marketing-team-planning", "Website design company in Kenya planning a project"),
      "website-design-in-kenya": ("digital-marketing-team-laptop", "Team discussing website design in Kenya on a laptop"),
      "web-developers-in-kenya": ("web-developers-kenya-coding", "Web developers in Kenya coding a website"),
      "how-much-does-a-website-cost-in-kenya": ("customer-paying-online-phone", "Man paying for a website online with his phone"),
      "website-design-prices-in-kenya": ("customer-paying-online-phone", "Comparing website design prices in Kenya on a phone"),
      "ecommerce-website-developers-in-kenya": ("seo-code-screen-nairobi", "Ecommerce website code on a developer screen in Nairobi"),
      "e-commerce-companies-in-kenya": ("happy-client-nairobi", "Kenyan online shop owner smiling"),
    }
    for x in P2: POST_PHOTO[x["slug"]] = x["photo"]
    import re as _re
    tslug = lambda t: _re.sub(r"[^a-z0-9]+", "-", t.lower().replace(".co.ke", "co-ke")).strip("-")
    def fill(t, x=None):
        t = t.replace("[[CTA]]", POST_CTA).replace("[[SEOCTA]]", SEO_CTA).replace("[[LOOKS]]", LOOKS)
        t = t.replace("[[ORDER]]", QUICK.replace("[[SEOCHK]]", " checked" if x and x.get("seo") else ""))
        t = _re.sub(r"\[\[JOURNEY:(\w+):([^\]]+)\]\]", lambda m: journey(m.group(1), m.group(2)), t)
        for k, v in prices.items():
            t = t.replace(f"[[{k}]]", v)
        return t
    cap = lambda t: t[0].upper() + t[1:]
    def post_card(x):
        ph, alt = POST_PHOTO[x["slug"]]
        return f"""<article class="card post-card"><a class="post-thumb" href="{{pre}}blog/{x['slug']}" tabindex="-1" aria-hidden="true">{photo(ph, alt, sizes="(max-width: 900px) 100vw, 33vw")}</a><span class="eyebrow">Guide</span><h3><a href="{{pre}}blog/{x['slug']}">{esc(cap(x['h1']))}</a></h3><p>{esc(x['desc'])}</p><a class="more" href="{{pre}}blog/{x['slug']}">Read the guide &rarr;</a></article>"""
    # Tags: every keyword tag gets its own indexable page listing the guides that cover it.
    tags = {}
    for x in POSTS:
        for t in x.get("tags", []):
            tags.setdefault(tslug(t), {"name": t, "posts": []})["posts"].append(x)
    def tag_list(x):
        return '<nav class="post-tags" aria-label="Topics"><strong>Topics:</strong> ' + "".join(
            f'<a rel="tag" href="{{pre}}blog/tag/{tslug(t)}">{esc(t)}</a>' for t in x.get("tags", [])) + "</nav>"
    for x in POSTS:
        url = f"{SITE}/blog/{x['slug']}"
        date = x.get("date", DATE)
        nice_date = {"2026-12-01": "1 December 2026", "2026-12-11": "11 December 2026"}.get(date, date)
        faq = [(q, fill(a)) for q, a in x["faq"]]
        rel = "".join(post_card(by_slug[r]) for r in x["related"])
        words = len(_re.sub(r"<[^>]+>", " ", x["body"]).split())
        article = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": x["title"], "description": x["desc"],
                   "keywords": ", ".join([x["keyword"]] + x.get("tags", [])), "datePublished": date, "dateModified": date, "inLanguage": "en-KE",
                   "wordCount": words, "mainEntityOfPage": url, "url": url, "image": f"{SITE}/images/photos/{POST_PHOTO[x['slug']][0]}.webp",
                   "author": {"@id": SITE + "/#organization"}, "publisher": {"@id": SITE + "/#organization"}}
        order_q = "order?seo=growth" if x.get("seo") else "order"
        body = fill(x["body"], x)
        if "quick-order" not in body:
            body += fill("[[ORDER]]", x)
        pages["blog/" + x["slug"]] = page("blog/" + x["slug"], x["title"] + " | Protech Digital", x["desc"],
          f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li><a href="{{pre}}blog">Blog</a></li><li aria-current="page">{esc(cap(x['keyword']))}</li></ol></nav>
  <h1>{esc(cap(x['h1']))}</h1>
  <p class="lede">{esc(x['lede'])}</p>
  <p class="post-meta">By Protech Digital &middot; <time datetime="{date}">{nice_date}</time> &middot; {max(3, round(words / 200))} min read</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="#order-now">{"Get to #1 on Google" if x.get("seo") else "Order your website"}</a><a class="btn btn-ghost btn-lg" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp {PHONE_H}</a></div>
</div></section>
<section class="section"><div class="wrap"><article class="prose post">
<figure class="post-hero">{photo(POST_PHOTO[x['slug']][0], POST_PHOTO[x['slug']][1], eager=True, sizes="(max-width: 820px) 100vw, 760px")}</figure>
{body}
<h2>Frequently asked questions</h2>
{faq_block(faq)}
{tag_list(x)}
</article></div></section>
<section class="section soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Keep reading</span><h2>Related guides</h2></div>
  <div class="grid g3">{rel}</div>
</div></section>
{cta_band()}""",
          depth=1, og_type="article", crumbs=[("blog", "Blog"), ("blog/" + x["slug"], cap(x["keyword"]))],
          schema=[article, faq_schema(faq)])

    import landing
    page_tags = landing.register_tags(tags, tslug)
    def land_card(x):
        if "key" in x:
            pth, ttl, txt, eb = landing.loc_path(x), f"Web design & SEO in {x['name']}", x["intro"].split(". ")[0] + ".", "Location"
        else:
            pth, ttl, txt, eb = landing.svc_path(x), x["name"], fill(x["lede"]).split(". ")[0].rstrip(".") + ".", "Service"
        return f'<article class="card"><span class="eyebrow">{eb}</span><h3><a href="{{pre}}{pth}">{esc(ttl)}</a></h3><p>{esc(txt)}</p><a class="more" href="{{pre}}{pth}">Learn more &rarr;</a></article>'
    all_tags = sorted(tags.items(), key=lambda kv: (-len(kv[1]["posts"]), kv[1]["name"]))
    def tag_cloud(skip=None, limit=40):
        return '<nav class="post-tags tag-cloud" aria-label="All topics">' + "".join(
            f'<a href="{{pre}}blog/tag/{k}">{esc(v["name"])}</a>' for k, v in all_tags[:limit] if k != skip) + "</nav>"
    SPECIAL = {"seo": "SEO", "mpesa": "M-Pesa", "m-pesa": "M-Pesa", "ui": "UI", "ux": "UX", "ssl": "SSL", "gmb": "GMB", "cbd": "CBD",
               "vps": "VPS", "ngo": "NGO", "sme": "SME", "api": "API", "stk": "STK", "b2b": "B2B", "wordpress": "WordPress",
               "woocommerce": "WooCommerce", "e-commerce": "E-commerce", "ecommerce": "Ecommerce", ".co.ke": ".co.ke", "kenic": "KeNIC",
               "lipa": "Lipa", "na": "na", "pole": "pole", "rongai": "Rongai", "vs": "vs", "near": "near", "me": "me"}
    SMALL = {"in", "on", "of", "and", "for", "to", "a", "the", "with", "my", "near", "me", "vs", "per", "or", "at", "pole", "na"}
    def pretty(t):
        out = []
        for i, w in enumerate(t.split()):
            lw = w.lower()
            if lw in SPECIAL and not (i == 0 and lw in SMALL): out.append(SPECIAL[lw])
            elif lw in SMALL and i: out.append(lw)
            else: out.append(w[:1].upper() + w[1:])
        return " ".join(out)
    def more_for(ps):
        seen = {x["slug"] for x in ps}; out = []
        for x in ps:
            for r in x["related"]:
                if r not in seen and len(out) < 3:
                    seen.add(r); out.append(by_slug[r])
        return out
    LOC_CLOUD = '<nav class="post-tags tag-cloud" aria-label="Locations">' + "".join(
        f'<a href="{{pre}}{landing.loc_path(l)}">{esc(l["name"])}</a>' for l in landing.LOCATIONS) + '<a href="{pre}locations">All locations &rarr;</a></nav>'
    for k, v in tags.items():
        name, ps, lp = v["name"], v["posts"], v.get("pages", [])
        nice = pretty(name)
        seo_tag = any(w in name.lower() for w in ("seo", "google", "rank"))
        n = len(ps)
        extra = [by_slug[r] for x in lp for r in x.get("related", []) if r in by_slug]
        extra = [x for i, x in enumerate(extra) if x not in ps and x not in extra[:i]][:3]
        intro = (f"Looking for {nice}? Below are our services and in-depth guides on {nice}, written for Kenyan businesses in Nairobi, Mombasa, Kisumu, Nakuru, Eldoret and across Kenya. "
                 f"Each guide explains costs, what to look for and how to get results fast. When you are ready, order online in minutes or call {PHONE_H}.")
        pages[f"blog/tag/{k}"] = page(f"blog/tag/{k}",
          f"{nice}: Guides, Prices & Tips | Protech Digital",
          (f"{nice}: {n} expert guide{'s' if n > 1 else ''} with prices, tips and FAQs for Kenyan businesses. Order online or call {PHONE_H}." if n else
           f"{nice}: prices, packages and expert help for Kenyan businesses. See what's included, order online or call {PHONE_H}."),
          f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li><a href="{{pre}}blog">Blog</a></li><li aria-current="page">{esc(nice)}</li></ol></nav>
  <span class="eyebrow">Topic</span>
  <h1>{esc(nice)}</h1>
  <p class="lede">{esc(intro)}</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="#order-now">{"Get to #1 on Google" if seo_tag else "Order your website"}</a><a class="btn btn-ghost btn-lg" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp {PHONE_H}</a></div>
</div></section>
<section class="section"><div class="wrap">
  {('<div class="section-head"><h2>' + esc(nice) + ': services &amp; locations</h2></div><div class="grid g3">' + "".join(land_card(x) for x in lp) + '</div><div style="height:40px"></div>') if lp else ""}
  {('<div class="section-head"><h2>Guides about ' + esc(nice) + '</h2></div><div class="grid g3">' + "".join(post_card(x) for x in ps) + "</div>") if ps else ""}
  {('<div class="section-head" style="margin-top:48px"><h2>Related guides</h2></div><div class="grid g3">' + "".join(post_card(x) for x in (more_for(ps) if ps else extra)) + "</div>") if (more_for(ps) if ps else extra) else ""}
</div></section>
<section class="section soft"><div class="wrap prose">{fill("[[ORDER]]", {"seo": seo_tag})}</div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>More topics</h2></div>{tag_cloud(skip=k)}
<div class="section-head" style="margin-top:32px"><h2>Where we work</h2></div>{LOC_CLOUD}</div></section>""",
          depth=2, crumbs=[("blog", "Blog"), (f"blog/tag/{k}", nice)],
          schema=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": nice, "url": f"{SITE}/blog/tag/{k}",
                   "about": name, "hasPart": [{"@type": "BlogPosting", "headline": x["title"], "url": f"{SITE}/blog/{x['slug']}"} for x in ps]
                   + [{"@type": "WebPage", "url": f"{SITE}/" + (landing.loc_path(x) if "key" in x else landing.svc_path(x))} for x in lp]}])
    from types import SimpleNamespace
    h = SimpleNamespace(page=page, kes=kes, PRICING=PRICING, fill=fill, tslug=tslug, esc=esc, pretty=pretty, icon=icon, post_card=post_card,
                        by_slug=by_slug, price_cards=price_cards, SITE=SITE, BRAND=BRAND, PHONE=PHONE, PHONE_H=PHONE_H, WA=WA, WA_SVG=WA_SVG,
                        photo=photo, STEPS=STEPS, faq_block=faq_block, faq_schema=faq_schema, cta_band=cta_band, PAIN=PAIN)
    pages.update(landing.render(h, tags, page_tags))

    pages["blog"] = page("blog",
      "Web Design & SEO Blog Kenya: Prices, Tips & Guides | Protech Digital",
      "Guides for Kenyan businesses: website design prices in Kenya, SEO services and costs, M-Pesa websites, hosting, choosing web designers and getting more clients online.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Blog</li></ol></nav>
  <h1>Website design and SEO guides for Kenyan businesses</h1>
  <p class="lede">Honest advice on website design and SEO in Kenya: what it costs, how to choose the right team, and how to turn your website into a source of paying clients.</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order">Order your website</a></div>
</div></section>
<section class="section"><div class="wrap"><div class="grid g3">{"".join(post_card(x) for x in POSTS)}</div></div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><h2>Browse by topic</h2></div>{tag_cloud(limit=400)}
<div class="section-head" style="margin-top:32px"><h2>Where we work</h2></div>{LOC_CLOUD}</div></section>
{cta_band()}""",
      crumbs=[("blog", "Blog")],
      schema=[{"@context": "https://schema.org", "@type": "Blog", "name": "Protech Digital Blog", "url": SITE + "/blog",
               "publisher": {"@id": SITE + "/#organization"},
               "blogPost": [{"@type": "BlogPosting", "headline": x["title"], "url": f"{SITE}/blog/{x['slug']}", "datePublished": x.get("date", DATE)} for x in POSTS]}])

    if "--blog-only" in sys.argv:
        keep = set(landing.paths())
        pages = {k: v for k, v in pages.items() if k == "blog" or k.startswith("blog/") or k in keep}

    for path, content in pages.items():
        f = ROOT / (path + "/index.html" if path in ("blog", "locations") else path + ".html")
        f.parent.mkdir(parents=True, exist_ok=True)
        # 404 is served at any depth, so use root-absolute paths there
        if path == "404":
            content = content.replace('href="./"', 'href="/"').replace('href="css/', 'href="/css/').replace('src="js/', 'src="/js/') \
                .replace('href="images/', 'href="/images/').replace('href="favicon', 'href="/favicon')
            for u, _ in NAV + [("order", ""), ("terms", ""), ("about", ""), ("contact", ""), ("pricing", "")]:
                content = content.replace(f'href="{u}"', f'href="/{u}"')
            content = content.replace('href="services/', 'href="/services/')
        f.write_text(content, encoding="utf-8")

    urls = ["", "services/website-design-company-kenya", "services/seo", "services/digital-marketing", "pricing", "order", "about", "contact", "terms"] + ["blog"] + ["blog/" + x["slug"] for x in POSTS] + ["blog/tag/" + k for k, _ in all_tags] + landing.paths()
    NEW = set(landing.paths())
    home_img = f"<image:image><image:loc>{SITE}/images/share-logo.jpg</image:loc><image:title>Website designers in Kenya | Protech Digital</image:title><image:caption>Protech Digital, website designers in Kenya: web design, SEO and digital marketing in Nairobi</image:caption></image:image>"
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "".join(
        f"  <url><loc>{SITE}/{u}</loc><lastmod>{'2026-12-19' if u in NEW else '2026-12-11' if u.startswith('blog') else '2026-12-01'}</lastmod><changefreq>{'weekly' if not u else 'monthly'}</changefreq><priority>{'1.0' if not u else '0.9' if 'services' in u or u in ('order','pricing') else '0.8' if u.startswith('locations') or u == landing.CALC else '0.5' if u.startswith('blog/tag') else '0.8' if u.startswith('blog') else '0.6'}</priority>{home_img if not u else ''}</url>\n" for u in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    print("built", len(pages), "pages")

if __name__ == "__main__":
    build()
