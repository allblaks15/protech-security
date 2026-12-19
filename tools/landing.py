# Renders service landing pages, location pages, the locations index and the website cost calculator.
# Called from build_site.py with a namespace `h` of shared helpers. Registers pages into the blog tag index
# so tag pages list them too.
import json, pathlib, re
from urllib.parse import quote
from service_pages import SERVICES
from locations import LOCATIONS

ROOT = pathlib.Path(__file__).resolve().parent.parent
KW = json.load(open(ROOT / "tools" / "keywords.json", encoding="utf-8"))
SVC_BY = {s["slug"]: s for s in SERVICES}
LOC_BY = {l["key"]: l for l in LOCATIONS}
CORE = [  # hand-edited core service pages (linked, never generated here)
    ("services/website-design-company-kenya", "Website design", "code", "Fast, mobile-friendly business websites that turn visitors into paying clients."),
    ("services/seo", "SEO services", "search", "Rank on the first page of Google for the searches your customers make."),
    ("services/digital-marketing", "Digital marketing", "mega", "Campaigns and content that bring enquiries every week."),
]
REGION_ORDER = ["Nairobi", "Central", "Coast", "Rift Valley", "Nyanza", "Western", "Eastern"]
REGION_NAME = {"Nairobi": "Nairobi & surrounding towns", "Central": "Central Kenya & Mt Kenya", "Coast": "The Coast",
               "Rift Valley": "Rift Valley", "Nyanza": "Nyanza", "Western": "Western Kenya", "Eastern": "Eastern Kenya"}
CALC = "website-cost-calculator-kenya"

def loc_path(l): return f"locations/web-design-seo-{l['key']}"
def svc_path(s): return f"services/{s['slug']}"

# Specific places first; "nairobi" last so "web designers in westlands nairobi" belongs to Westlands.
_LOC_ORDER = sorted(LOCATIONS, key=lambda l: l["key"] == "nairobi")
BAD = ("job", "intern", "course", "training", "certification", "mentorship", "learn ", "salary", "school of")
def ok_kw(k): return not any(b in k for b in BAD)
def kw_loc(k):
    kk = " " + k
    for l in _LOC_ORDER:
        if any(t in kk for t in l["match"]):
            return l
    return None

def town_keywords(l):
    return [k for k in KW if kw_loc(k) is l and ok_kw(k)]

def service_keywords(s, cap=16):
    out = []
    for k in KW:
        if kw_loc(k) is None and ok_kw(k) and any(m in k for m in s["match"]) and k not in out:
            out.append(k)
    out = out[:cap]
    for t in s.get("tags", []):
        if t not in out: out.append(t)
    return out

def paths():
    return [svc_path(s) for s in SERVICES] + ["locations"] + [loc_path(l) for l in LOCATIONS] + [CALC]


def register_tags(tags, tslug):
    """Attach service + location pages to tag entries (creating service tags). Returns page->tags map."""
    page_tags = {}
    for s in SERVICES:
        ts = service_keywords(s)
        page_tags[svc_path(s)] = ts
        for t in ts:
            tags.setdefault(tslug(t), {"name": t, "posts": []}).setdefault("pages", []).append(s)
    for l in LOCATIONS:
        # only link location pages to tag pages that already exist (from posts or services): no thin town tag pages
        ts = [v["name"] for k, v in tags.items() if any(m in " " + v["name"] for m in l["match"])
              and kw_loc(v["name"]) is l]
        page_tags[loc_path(l)] = ts
        for t in ts:
            tags[tslug(t)].setdefault("pages", []).append(l)
    return page_tags


def render(h, tags, page_tags):
    pages = {}
    pre_kes = h.kes
    P = h.PRICING
    fill = h.fill
    tslug = h.tslug
    esc = h.esc

    def chip_links(ts):
        return "".join(f'<a rel="tag" href="{{pre}}blog/tag/{tslug(t)}">{esc(h.pretty(t))}</a>' for t in ts if tslug(t) in tags)

    def loc_chips(ls, label=None):
        return "".join(f'<a href="{{pre}}{loc_path(l)}">{esc(label(l) if label else l["name"])}</a>' for l in ls)

    MAIN_LOCS = [LOC_BY[k] for k in ["nairobi", "westlands", "kilimani", "nairobi-cbd", "thika", "ruiru", "kitengela", "mombasa",
                                     "kisumu", "nakuru", "eldoret", "nyeri", "meru", "machakos", "naivasha", "kakamega"]]

    def svc_card(path, name, ico, text):
        return f'<article class="card"><span class="ico">{h.icon(ico)}</span><h3><a href="{{pre}}{path}">{esc(name)}</a></h3><p>{esc(text)}</p><a class="more" href="{{pre}}{path}">Learn more &rarr;</a></article>'

    def all_svc_cards(skip=None, loc=None):
        cards = [c for c in CORE if c[0] != skip]
        cards += [(svc_path(s), s["name"], s["icon"], fill(s["lede"]).split(". ")[0].rstrip(".") + ".") for s in SERVICES if svc_path(s) != skip]
        return '<div class="grid g3">' + "".join(svc_card(*c) for c in cards) + "</div>"

    price_rows = f"""<div class="table-wrap"><table class="cmp">
<thead><tr><th>What you need</th><th>Price</th><th></th></tr></thead><tbody>
<tr><td>Basic website (up to 5 pages)</td><td>{pre_kes(P['design'][0]['price'])}</td><td><a href="{{pre}}order?design=basic">Order</a></td></tr>
<tr><td>Business website (up to 10 pages, SEO-ready)</td><td>{pre_kes(P['design'][1]['price'])}</td><td><a href="{{pre}}order?design=business">Order</a></td></tr>
<tr><td>E-commerce shop with M-Pesa checkout</td><td>{pre_kes(P['design'][2]['price'])}</td><td><a href="{{pre}}order?design=ecommerce">Order</a></td></tr>
<tr><td>.co.ke domain / .com domain</td><td>{pre_kes(P['domains'][0]['price'])} / {pre_kes(P['domains'][1]['price'])} per year</td><td><a href="{{pre}}services/web-hosting-domains-kenya">Details</a></td></tr>
<tr><td>Hosting with SSL, email &amp; backups</td><td>from {pre_kes(P['hosting'][0]['price'])} per year</td><td><a href="{{pre}}services/web-hosting-domains-kenya">Details</a></td></tr>
<tr><td>SEO packages</td><td>from {pre_kes(P['monthly']['seo']['packages'][0]['price'])} per month</td><td><a href="{{pre}}order?seo=starter">Order</a></td></tr>
<tr><td>Digital marketing packages</td><td>from {pre_kes(P['monthly']['marketing']['packages'][0]['price'])} per month</td><td><a href="{{pre}}order?marketing=starter">Order</a></td></tr>
</tbody></table></div>
<p>Every website includes <strong>FREE M-Pesa integration</strong>, <strong>FREE WhatsApp &amp; call buttons</strong> and <strong>1 FREE month of Google Ads</strong>. Pay 80% to start and 20% when it&#39;s done. Work out your exact total with our <a href="{{pre}}{CALC}">website cost calculator</a>.</p>"""

    # ------------------------------------------------------------------ service pages
    for s in SERVICES:
        path = svc_path(s)
        faq = [(q, fill(a)) for q, a in s["faq"]]
        ts = page_tags[path]
        rel_posts = "".join(h.post_card(h.by_slug[r]) for r in s["related"] if r in h.by_slug)
        prices = ""
        if s.get("prices") == "design":
            prices = h.price_cards(P["design"], "one-off", "design")
        elif s.get("prices") == "hosting":
            prices = h.price_cards(P["hosting"], "/ year", "design=none&hosting", "Choose")
        elif s.get("prices") == "seo":
            prices = h.price_cards(P["monthly"]["seo"]["packages"], "/ month", "seo")
        elif s.get("prices") == "marketing":
            prices = h.price_cards(P["monthly"]["marketing"]["packages"], "/ month", "marketing")
        price_sec = f"""<section class="section soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Prices</span><h2>{esc(s['name'])} packages and prices</h2><p>Clear prices, no surprises. Order online and pay by M-Pesa or card.</p></div>
  <div class="grid g3">{prices}</div>
</div></section>""" if prices else ""
        service_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["keyword"],
                      "description": fill(s["desc"]), "url": f"{h.SITE}/{path}",
                      "provider": {"@type": "ProfessionalService", "name": h.BRAND, "url": h.SITE, "telephone": h.PHONE},
                      "areaServed": [{"@type": "Country", "name": "Kenya"}] + [{"@type": "City", "name": l["name"]} for l in MAIN_LOCS[:8]]}
        body = fill(s["body"], s)
        ticks = "".join(f"<li>{fill(t)}</li>" for t in s["ticks"])
        pages[path] = h.page(path, fill(s["title"]), fill(s["desc"]), f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li><a href="{{pre}}pricing">Services</a></li><li aria-current="page">{esc(s['name'])}</li></ol></nav>
  <span class="eyebrow">{esc(s['name'])} &middot; Kenya</span>
  <h1>{esc(s['h1'])}</h1>
  <p class="lede">{esc(fill(s['lede']))}</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order?{s['order']}">Get started now</a><a class="btn btn-ghost btn-lg" href="{h.WA}" target="_blank" rel="noopener">{h.WA_SVG}WhatsApp {h.PHONE_H}</a></div>
  <ul class="ticks">{ticks}</ul>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">The cost of waiting</span><h2>What doing nothing is costing you right now</h2></div>
  <div class="vs">
    <div class="card bad"><h3>Without it, every day you&hellip;</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in s['fear'])}</ul></div>
    <div class="card good"><h3>With Protech Digital you&hellip;</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in s['win'])}</ul></div>
  </div>
</div></section>
<section class="section"><div class="wrap"><article class="prose post">
<figure class="post-hero">{h.photo(s['photo'][0], s['photo'][1], sizes="(max-width: 820px) 100vw, 760px")}</figure>
{body}
</article></div></section>
{price_sec}
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">How it works</span><h2>From order to new customers in 4 steps</h2></div>
  {h.STEPS}
</div></section>
<section class="section soft"><div class="wrap prose post">
<h2>Frequently asked questions</h2>
{h.faq_block(faq)}
<nav class="post-tags" aria-label="Topics"><strong>Topics:</strong> {chip_links(ts)}</nav>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">More services</span><h2>Everything you need to win clients online</h2></div>
  {all_svc_cards(skip=path)}
</div></section>
<section class="section soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Guides</span><h2>Learn more before you decide</h2></div>
  <div class="grid g3">{rel_posts}</div>
  <div class="section-head" style="margin-top:40px"><h2>{esc(s['name'])} across Kenya</h2><p>We work with businesses in every town, fully online, by phone and WhatsApp.</p></div>
  <nav class="post-tags tag-cloud" aria-label="Locations">{loc_chips(MAIN_LOCS)}<a href="{{pre}}locations">All locations &rarr;</a></nav>
</div></section>
<section class="section"><div class="wrap prose">{fill("[[ORDER]]", s)}</div></section>
{h.cta_band()}""",
          depth=1, nav=None, crumbs=[("pricing", "Services"), (path, s["name"])], schema=[service_ld, h.faq_schema(faq)])

    # ------------------------------------------------------------------ location pages
    V_FEAR = [
        "Right now, someone in {a0} is typing &ldquo;{s0}&rdquo; into Google. They will call one of the first three businesses they see, and they will never scroll to page two. If that business isn&#39;t you, the sale is gone, and you will never even know it happened.",
        "Every day in {name}, customers search Google for &ldquo;{s0}&rdquo; and &ldquo;{s1}&rdquo;. The businesses that appear first get the calls, the WhatsApp messages and the M-Pesa payments. The ones that don&#39;t appear simply don&#39;t exist to those customers.",
        "Think about the last time you looked for a service in {name}. You searched, tapped one of the top results, and called. Your customers do exactly the same thing with searches like &ldquo;{s0}&rdquo;. If you are not in those top results, your competitor is getting the call that should have been yours.",
    ]
    V_WHY = [
        "Word of mouth and walk-ins built many {name} businesses, but they no longer grow them. New customers, especially younger buyers and people new to the area, check Google and Instagram before they spend a shilling. No website means no trust, and no trust means no sale.",
        "Your competitors in {name} are not standing still. Each month more of them launch websites, claim their Google Business Profile and run ads. Every month you wait, the top spots get harder and more expensive to win.",
        "Being good at what you do is no longer enough in {name}. Customers choose the business they can find, check and contact in under a minute. A professional website with M-Pesa, WhatsApp and call buttons makes that business you.",
    ]
    V_HOW = [
        "We are based in Nairobi{meet}. You order online, pay 80% by M-Pesa or card, and we build your website in 7 to 14 days, sending previews on WhatsApp for your feedback. When it&#39;s live, we set up your Google Business Profile and run your FREE month of Google Ads targeting {name}.",
        "You don&#39;t need to travel or take time off. We handle everything by phone, WhatsApp and video call{meet}. Pick a package, pay the 80% deposit, send us your logo, photos and services, and we do the rest, including local SEO aimed at {name} customers.",
        "Working with us from {name} is simple. Order online in two minutes, pay 80% with M-Pesa, and we get started the same week. Everything happens over WhatsApp, calls and video{meet}, and you pay the last 20% only when you&#39;re happy with your site.",
    ]
    all_loc_paths = {loc_path(x): x for x in LOCATIONS}
    for i, l in enumerate(LOCATIONS):
        path = loc_path(l)
        name = l["name"]
        tk = town_keywords(l)
        s = l["searches"]
        a = l["areas"]
        meet = " and can meet in person in Nairobi by arrangement" if l["metro"] else ", and we work with businesses in " + name + " fully online"
        fmt = dict(name=name, a0=a[0], s0=s[0], s1=s[1] if len(s) > 1 else s[0], meet=meet)
        fear = V_FEAR[i % 3].format(**fmt)
        why = V_WHY[(i + 1) % 3].format(**fmt)
        how = V_HOW[(i + 2) % 3].format(**fmt)
        nearby = [LOC_BY[k] for k in l["nearby"] if k in LOC_BY]
        gen_faq = [
            (f"How much does website design cost in {name}?", f"Our websites cost the same in {name} as anywhere in Kenya: Basic [[basic]], Business [[business]] and online shops [[shop]], plus a domain from [[coke]] a year and hosting from [[host]] a year. You can pay 80% now and 20% on completion."),
            (f"Can you get my {name} business to the top of Google?", f"Yes. We combine an SEO-ready website, a fully optimised Google Business Profile and local SEO targeting searches in {name} and {a[1] if len(a) > 1 else name}. SEO packages start at [[seo]] per month."),
            (f"Do I need to visit your office?", "No. Everything can be done online by phone, WhatsApp and video call, and you order and pay online with M-Pesa or card." + (" Within Nairobi we can also meet in person by arrangement." if l["metro"] else "")),
            ("What do I get for free?", "Every website includes FREE M-Pesa integration, FREE WhatsApp and click-to-call buttons and 1 FREE month of Google Ads to bring your first paying clients."),
        ]
        faq = [(q, fill(x)) for q, x in l["faq"] + gen_faq]
        inds = "".join(f"<li><strong>{esc(x[:1].upper() + x[1:])}</strong></li>" for x in l["industries"])
        searches = list(dict.fromkeys([x.lower() for x in s] + tk))
        ts = page_tags[path]
        chips = chip_links(ts + ["web designers in kenya", "seo services in kenya", "local seo kenya", "website design kenya prices"])
        title = f"Web Designers in {name} | SEO & Digital Marketing {name} | Protech Digital"
        if len(title) > 75: title = f"Web Design & SEO in {name} | Protech Digital"
        desc = f"Website design, SEO and digital marketing in {name}. Websites from {pre_kes(P['design'][0]['price'])} with FREE M-Pesa & WhatsApp. Get found on Google by customers in {a[0]} and beyond."
        ld = {"@context": "https://schema.org", "@type": "Service", "name": f"Website design and SEO in {name}",
              "serviceType": "Website design, SEO and digital marketing", "url": f"{h.SITE}/{path}",
              "provider": {"@type": "ProfessionalService", "name": h.BRAND, "url": h.SITE, "telephone": h.PHONE,
                           "address": {"@type": "PostalAddress", "addressLocality": "Nairobi", "addressCountry": "KE"}},
              "areaServed": {"@type": "City", "name": name, "containedInPlace": {"@type": "AdministrativeArea", "name": l["county"]}}}
        nb_cards = "".join(f'<article class="card"><span class="eyebrow">{esc(x["region"])}</span><h3><a href="{{pre}}{loc_path(x)}">Web design &amp; SEO in {esc(x["name"])}</a></h3><p>{esc(x["intro"].split(". ")[0])}.</p><a class="more" href="{{pre}}{loc_path(x)}">{esc(x["name"])} &rarr;</a></article>' for x in nearby[:3])
        pages[path] = h.page(path, title, desc, fill(f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li><a href="{{pre}}locations">Locations</a></li><li aria-current="page">{esc(name)}</li></ol></nav>
  <span class="eyebrow">{esc(l['county'])} &middot; Web design, SEO &amp; marketing</span>
  <h1>Web designers in {esc(name)}: get found by customers before your competitors do</h1>
  <p class="lede">{esc(l['intro'])} Protech Digital builds websites, Google rankings and ad campaigns that bring {esc(name)} businesses paying clients.</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="#order-now">Get my website now</a><a class="btn btn-ghost btn-lg" href="{h.WA}?text={quote("Hi Protech Digital, I'm in " + name + " and I want a website")}" target="_blank" rel="noopener">{h.WA_SVG}WhatsApp {h.PHONE_H}</a></div>
  <ul class="ticks"><li>Websites from {pre_kes(P['design'][0]['price'])}</li><li>FREE M-Pesa &amp; WhatsApp</li><li>FREE 1 month Google Ads</li><li>Pay 80% now, 20% later</li></ul>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">The cost of being invisible</span><h2>Customers in {esc(name)} are searching right now. Are they finding you?</h2></div>
  <div class="prose post"><p>{fear}</p><p>{why}</p></div>
  {h.PAIN}
</div></section>
<section class="section soft"><div class="wrap"><div class="prose post">
<h2>Website design in {esc(name)} that brings in clients</h2>
<p>A website from Protech Digital is not an online brochure. It is built to make a {esc(name)} customer pick up the phone, send a WhatsApp message or pay by M-Pesa within a minute of landing on it. Every site is mobile-first, loads fast on mobile data and is set up for Google from day one.</p>
<h3>{esc(name)} businesses we build for</h3>
<ul>{inds}</ul>
<p>Whatever you do, your customers in {esc(", ".join(a[:-1]))} and {esc(a[-1])} search before they buy. We put you in front of them. Need to sell products? See our <a href="{{pre}}services/ecommerce-website-design-kenya">e-commerce websites</a>. Want payments built in? Every site includes <a href="{{pre}}services/mpesa-integration-kenya">M-Pesa integration</a> free.</p>
<h2>SEO in {esc(name)}: own the searches your customers make</h2>
<p>Most people never look past the first few results. Our <a href="{{pre}}services/seo">SEO services</a> and <a href="{{pre}}services/local-seo-google-business-profile-kenya">local SEO with Google Business Profile</a> are built to get your business into the Google Maps top three and the first page for {esc(name)} searches. These are the kind of searches we target for {esc(name)} businesses:</p>
<ul class="search-list">{"".join(f"<li>&ldquo;{esc(x)}&rdquo;</li>" for x in searches[:10])}</ul>
[[JOURNEY:{["shop", "construction", "clinic"][i % 3]}:customer in {name.replace("&", "and")}]]
<h2>Digital marketing in {esc(name)}: clients this week, not next year</h2>
<p>SEO builds over months. <a href="{{pre}}services/google-ads-management-kenya">Google Ads</a> and <a href="{{pre}}services/social-media-marketing-kenya">social media marketing</a> put you in front of buyers in {esc(name)} straight away, targeted by location, so you don&#39;t pay for clicks from people you can&#39;t serve. Every new website includes one FREE month of Google Ads.</p>
</div></div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Pick your look</span><h2>Websites we build for {esc(name)} businesses</h2><p>Choose a style and we build it with your logo, colours, photos and services.</p></div>
  {fill("[[LOOKS]]")}
</div></section>
<section class="section soft"><div class="wrap"><div class="prose post">
<h2>Website design and SEO prices in {esc(name)}</h2>
{price_rows}
<h2>How it works when you&#39;re in {esc(name)}</h2>
<p>{how}</p>
</div>
{h.STEPS}
</div></section>
<section class="section"><div class="wrap prose post">
<h2>Frequently asked questions: web design &amp; SEO in {esc(name)}</h2>
{h.faq_block(faq)}
<nav class="post-tags" aria-label="Topics"><strong>Topics:</strong> {chips}{loc_chips(nearby, lambda x: "web designers in " + x["name"].lower())}</nav>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Nearby</span><h2>We also serve businesses near {esc(name)}</h2></div>
  <div class="grid g3">{nb_cards}</div>
  <div class="section-head" style="margin-top:40px"><h2>Our services</h2></div>
  {all_svc_cards()}
</div></section>
<section class="section"><div class="wrap prose">{fill("[[ORDER]]", {})}</div></section>
{h.cta_band(f"Your competitors in {esc(name)} are already online. Are you?")}"""),
          depth=1, crumbs=[("locations", "Locations"), (path, name)], schema=[ld, h.faq_schema(faq)])

    # ------------------------------------------------------------------ locations index
    groups = ""
    for r in REGION_ORDER:
        ls = [l for l in LOCATIONS if l["region"] == r]
        if not ls: continue
        groups += f'<div class="section-head" style="margin-top:40px"><h2>{REGION_NAME[r]}</h2></div><div class="grid g3">' + "".join(
            f'<article class="card"><span class="eyebrow">{esc(l["county"])}</span><h3><a href="{{pre}}{loc_path(l)}">Web design &amp; SEO in {esc(l["name"])}</a></h3><p>{esc(l["intro"].split(". ")[0])}.</p><a class="more" href="{{pre}}{loc_path(l)}">{esc(l["name"])} &rarr;</a></article>'
            for l in ls) + "</div>"
    pages["locations"] = h.page("locations", "Web Design & SEO Across Kenya: Nairobi, Mombasa, Kisumu, Nakuru | Protech Digital",
      "Website design, SEO and digital marketing in Nairobi, Westlands, Thika, Mombasa, Kisumu, Nakuru, Eldoret and 30+ towns across Kenya. Order online, pay by M-Pesa.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Locations</li></ol></nav>
  <h1>Web design, SEO and digital marketing across Kenya</h1>
  <p class="lede">Wherever your business is, your customers are searching Google right now. We are based in Nairobi and help businesses in every major town get found online, win trust and get paid by M-Pesa. Choose your area.</p>
  <div class="hero-actions"><a class="btn btn-green btn-lg" href="{{pre}}order">Order your website</a><a class="btn btn-ghost btn-lg" href="{h.WA}" target="_blank" rel="noopener">{h.WA_SVG}WhatsApp {h.PHONE_H}</a></div>
</div></section>
<section class="section"><div class="wrap">{groups}</div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><h2>Our services</h2></div>{all_svc_cards()}</div></section>
<section class="section"><div class="wrap prose">{fill("[[ORDER]]", {})}</div></section>
{h.cta_band()}""",
      crumbs=[("locations", "Locations")],
      schema=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Locations", "url": h.SITE + "/locations",
               "hasPart": [{"@type": "WebPage", "name": f"Web design & SEO in {l['name']}", "url": f"{h.SITE}/{loc_path(l)}"} for l in LOCATIONS]}])

    # ------------------------------------------------------------------ calculator
    calc_data = json.dumps({"design": P["design"], "hosting": P["hosting"], "domains": P["domains"],
                            "seo": P["monthly"]["seo"]["packages"], "marketing": P["monthly"]["marketing"]["packages"],
                            "deposit": P.get("depositPercent", 80)}, ensure_ascii=False)
    def opts(name, items, default, period=""):
        return '<div class="chips">' + "".join(
            f'<label class="chip"><input type="radio" name="{name}" value="{it["id"]}"{" checked" if it["id"] == default else ""}><span>{esc(it["label"])}{(" &middot; " + pre_kes(it["price"]) + period) if it["price"] else ""}</span></label>'
            for it in items) + "</div>"
    none_pkg = [{"id": "none", "label": "No thanks", "price": 0}]
    calc_faq = [
        ("How much does a website cost in Kenya?", f"With Protech Digital, a website costs {pre_kes(P['design'][0]['price'])} (Basic), {pre_kes(P['design'][1]['price'])} (Business) or {pre_kes(P['design'][2]['price'])} (online shop), plus a domain from {pre_kes(P['domains'][0]['price'])} a year and hosting from {pre_kes(P['hosting'][0]['price'])} a year."),
        ("Is the calculator price final?", "Yes, for our standard packages. The order page shows the same total. Custom features such as marketplaces or system integrations are quoted after a short call."),
        ("Can I pay in instalments?", "Yes. Pay 80% of the website, domain and hosting to start and 20% on completion. SEO and marketing are paid monthly, with the first month paid when you order."),
        ("What's included for free?", "Every website includes FREE M-Pesa integration, FREE WhatsApp and click-to-call buttons and 1 FREE month of Google Ads."),
    ]
    pages[CALC] = h.page(CALC, "Website Cost Calculator Kenya | See Your Exact Price in 30 Seconds | Protech Digital",
      f"Free website design cost calculator for Kenya. Pick your website, hosting, domain, SEO and marketing and see your exact total in KES, including the 80% deposit. Websites from {pre_kes(P['design'][0]['price'])}.",
      f"""<section class="page-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{pre}}">Home</a></li><li aria-current="page">Website cost calculator</li></ol></nav>
  <h1>Website cost calculator Kenya: see your exact price in 30 seconds</h1>
  <p class="lede">No &ldquo;call us for a quote&rdquo;, no hidden fees. Pick what you need and see exactly what your website, hosting, domain, SEO and marketing cost in Kenya shillings, then order in one click.</p>
</div></section>
<section class="section"><div class="wrap">
<form class="calc order-card" id="calc" onsubmit="return false">
  <fieldset><legend>1. Your website</legend>{opts("design", P["design"], "business")}</fieldset>
  <fieldset><legend>2. Hosting (per year)</legend>{opts("hosting", P["hosting"], "starter", "/yr")}</fieldset>
  <fieldset><legend>3. Domain (per year)</legend>{opts("domain", P["domains"], "co.ke", "/yr")}</fieldset>
  <fieldset><legend>4. Rank #1 on Google (SEO, per month)</legend>{opts("seo", none_pkg + P["monthly"]["seo"]["packages"], "none", "/mo")}</fieldset>
  <fieldset><legend>5. Digital marketing (per month)</legend>{opts("marketing", none_pkg + P["monthly"]["marketing"]["packages"], "none", "/mo")}</fieldset>
  <div class="calc-out" aria-live="polite">
    <div><span>Website, hosting &amp; domain (one-off / yearly)</span><strong id="c-web">KES 0</strong></div>
    <div><span>Pay now to start (80%)</span><strong id="c-dep">KES 0</strong></div>
    <div><span>Balance on completion (20%)</span><strong id="c-bal">KES 0</strong></div>
    <div><span>Monthly SEO &amp; marketing</span><strong id="c-mo">KES 0</strong></div>
    <a class="btn btn-green btn-lg btn-block" id="c-go" href="{{pre}}order">Order this package &rarr;</a>
    <p class="sm">Includes FREE M-Pesa integration, WhatsApp &amp; call buttons and 1 month of Google Ads.</p>
  </div>
</form>
</div></section>
<section class="section soft"><div class="wrap prose post">
<h2>What affects the cost of a website in Kenya?</h2>
<p>Three things decide your price: the size of the website (how many pages or products), the features you need (online payments, bookings, a shop), and whether you want help getting customers after launch (SEO and marketing). Domain and hosting are yearly running costs that keep your site online.</p>
<p>The real cost to worry about is the cost of <em>not</em> being online. Every week without a website that ranks is a week of customers finding your competitors instead. A {pre_kes(P['design'][1]['price'])} website that brings in two extra clients a month pays for itself quickly; a website nobody can find costs you money every day.</p>
<p>Read more: <a href="{{pre}}blog/how-much-does-a-website-cost-in-kenya">how much does a website cost in Kenya</a>, <a href="{{pre}}blog/website-design-prices-in-kenya">website design prices in Kenya</a> and <a href="{{pre}}blog/seo-prices-in-kenya">SEO prices in Kenya</a>.</p>
<h2>Frequently asked questions</h2>
{h.faq_block(calc_faq)}
<nav class="post-tags" aria-label="Topics"><strong>Topics:</strong> {chip_links(["website design cost calculator kenya", "website design kenya prices", "cost of website design in kenya", "website design packages prices kenya", "domain and hosting prices in kenya", "seo prices in kenya"])}</nav>
</div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>Our services</h2></div>{all_svc_cards()}</div></section>
{h.cta_band()}
<script>
(function(){{var P={calc_data};var f=document.getElementById("calc");
function v(n){{var c=f.querySelector('input[name="'+n+'"]:checked');return c?c.value:"none"}}
function p(list,id){{for(var i=0;i<list.length;i++)if(list[i].id===id)return list[i].price||0;return 0}}
function k(n){{return "KES "+Math.round(n).toLocaleString("en-KE")}}
function r(){{var d=v("design"),ho=v("hosting"),dm=v("domain"),s=v("seo"),m=v("marketing");
var web=p(P.design,d)+p(P.hosting,ho)+p(P.domains,dm),mo=p(P.seo,s)+p(P.marketing,m),dep=Math.round(web*P.deposit/100);
document.getElementById("c-web").textContent=k(web);document.getElementById("c-dep").textContent=k(dep);
document.getElementById("c-bal").textContent=k(web-dep);document.getElementById("c-mo").textContent=k(mo);
var q=["design="+d,"hosting="+ho];if(dm==="own")q.push("domainOption=own");if(s!=="none")q.push("seo="+s);if(m!=="none")q.push("marketing="+m);
document.getElementById("c-go").setAttribute("href","order?"+q.join("&"))}}
f.addEventListener("change",r);r()}})();
</script>""",
      crumbs=[(CALC, "Website cost calculator")],
      schema=[h.faq_schema(calc_faq), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Website cost calculator Kenya",
              "url": f"{h.SITE}/{CALC}", "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KES"}}])
    return pages
