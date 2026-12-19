# Dedicated service landing pages. Rendered by build_site.py (allowlisted, never touches hand-edited pages).
# Tokens: {pre}, [[price-keys]], [[LOOKS]], [[JOURNEY:key:who]], [[CTA]], [[SEOCTA]]
# "match": substrings used to pull keyword tags from tools/keywords.json; "tags": extra explicit tags.

SERVICES = [
{
"slug": "ecommerce-website-design-kenya",
"name": "E-commerce websites",
"icon": "cart",
"keyword": "ecommerce website design kenya",
"title": "Ecommerce Website Design Kenya | Online Shops with M-Pesa | Protech Digital",
"desc": "Ecommerce website design in Kenya from [[shop]]: online shops with M-Pesa checkout, delivery options, stock management and SEO. Sell 24/7. Order online today.",
"h1": "Ecommerce website design in Kenya: an online shop that sells while you sleep",
"lede": "Your customers are buying online tonight. If they can't find your products, see the price and pay by M-Pesa in two minutes, they will buy from the shop that lets them. We build online shops that take orders and payments around the clock.",
"ticks": ["M-Pesa & card checkout", "Up to 100 products to start", "Order alerts on WhatsApp & email", "Ready in 2 to 4 weeks"],
"order": "design=ecommerce&style=shop",
"prices": "design",
"photo": ("happy-client-nairobi", "Kenyan shop owner smiling after receiving online orders"),
"fear": [
 "A customer DMs you on Instagram at 11pm, you reply at 8am, and they have already bought elsewhere",
 "You spend hours every day answering \"price?\" and \"is it available?\" instead of selling",
 "Jumia, Kilimall and bigger shops take the customers who search Google for what you stock",
 "You can't run Google or Meta ads properly because there is no checkout to send people to",
 "Every sale depends on you being awake, online and on your phone",
],
"win": [
 "Customers browse, pick a size, and pay by M-Pesa without waiting for you",
 "Orders arrive on WhatsApp and email with the customer's details and delivery area",
 "Your products show up on Google Search and Google Shopping",
 "Ads send buyers straight to a product page that converts",
 "You sell while you sleep, travel or serve walk-in customers",
],
"body": """
<h2>Every day without an online shop, you are handing sales to someone else</h2>
<p>Look at how your own customers shop. They see something on TikTok or Instagram, search the name on Google, compare two or three shops, and buy from the one that feels safe and lets them pay immediately. If your business only sells through DMs and phone calls, you lose the buyers who don't want to wait, and the ones shopping at midnight, and the ones who simply prefer to click "Buy". You will never see these lost sales in your books, which is exactly why they are so dangerous.</p>
<p>An online shop fixes that. It shows every product with clear photos, prices and stock, answers the common questions before they are asked, and takes payment by M-Pesa or card. You wake up to paid orders instead of unanswered messages.</p>
<h2>What your Protech Digital online shop includes</h2>
<ul>
 <li><strong>M-Pesa checkout built in.</strong> Customers pay with an STK push to their phone, or by card. Money goes to your Paybill or Till. See our <a href="{pre}services/mpesa-integration-kenya">M-Pesa integration service</a>.</li>
 <li><strong>Product catalogue.</strong> Up to 100 products to start, with variants such as size and colour, multiple photos, and stock tracking so you never sell what you don't have.</li>
 <li><strong>Delivery options.</strong> Set delivery fees by area: Nairobi CBD, estates, upcountry towns, or pickup from your shop or a parcel agent.</li>
 <li><strong>Order notifications.</strong> Every new order arrives by email and WhatsApp with the customer's name, phone, items and delivery location.</li>
 <li><strong>SEO for every product.</strong> Product and category pages are built so Google can rank them for the exact names customers search.</li>
 <li><strong>Mobile-first design.</strong> Most Kenyan shoppers buy on their phones. Your shop loads fast on mobile data and checks out in a few taps.</li>
 <li><strong>FREE WhatsApp button and 1 month of Google Ads</strong> to bring your first buyers.</li>
</ul>
<h2>Choose the look of your shop</h2>
<p>Pick a style below and we will build your shop around it, with your logo, colours and products. Click any example to start your order with that look already selected.</p>
[[LOOKS]]
<h2>Who we build online shops for</h2>
<p>Fashion and shoe shops, cosmetics and beauty brands, electronics and phone accessories, supermarkets and wholesalers, furniture and home décor, hardware and building materials, bakeries and food delivery, farm produce and agro-vets, books and stationery. We also build <strong>multivendor marketplaces</strong>, <strong>wholesale and B2B shops</strong> with bulk pricing, and shops linked to your <strong>POS system</strong>.</p>
<h2>How much does an ecommerce website cost in Kenya?</h2>
<p>Our e-commerce shop package is <strong>[[shop]]</strong> for design and build, plus your domain (from [[coke]] a year for .co.ke) and hosting (from [[host]] a year; we recommend Business hosting at [[hostbiz]] for shops). You can pay 80% to start and 20% when the shop is live. Bigger catalogues, marketplaces and custom integrations are quoted after a short call. Use our <a href="{pre}website-cost-calculator-kenya">website cost calculator</a> to see your total in seconds.</p>
<h2>Why most Kenyan online shops fail, and how yours won't</h2>
<p>Most shops fail for three reasons: nobody can find them, the checkout is confusing, and the owner never updates them. We solve the first with SEO built in and optional <a href="{pre}services/seo">SEO packages</a>, the second with a two-step M-Pesa checkout, and the third with simple training plus our <a href="{pre}services/website-maintenance-kenya">maintenance plans</a>. If you want buyers from day one, pair your shop with <a href="{pre}services/google-ads-management-kenya">Google Ads</a> or <a href="{pre}services/social-media-marketing-kenya">social media marketing</a>.</p>
[[CTA]]
""",
"faq": [
 ("How much does an ecommerce website cost in Kenya?", "Our online shop package costs [[shop]] for design and build, plus a domain from [[coke]] a year and hosting from [[host]] a year. You can pay 80% to start and 20% when the shop goes live."),
 ("Can customers pay with M-Pesa on my online shop?", "Yes. M-Pesa checkout is included free. Customers get an STK push on their phone and the money goes to your Paybill or Till number. Card payments can be added too."),
 ("How long does it take to build an online shop?", "Most shops are ready in 2 to 4 weeks after we receive your product photos, prices and descriptions. We can load your products for you."),
 ("Can I add and edit products myself?", "Yes. You get a simple dashboard to add products, change prices, update stock and see orders. We train you at launch and support you after."),
 ("Do you build multivendor marketplaces and wholesale shops?", "Yes. We build multivendor marketplaces, B2B and wholesale shops with bulk pricing, and shops connected to POS systems. These are quoted after a short call."),
],
"related": ["ecommerce-website-developers-in-kenya", "e-commerce-companies-in-kenya", "website-with-mpesa-integration-kenya"],
"match": ["ecommerce", "online shop", "multivendor", "shopify", "woocommerce"],
"tags": ["website with mpesa integration kenya", "website design kenya prices"],
},
{
"slug": "mpesa-integration-kenya",
"name": "M-Pesa integration",
"icon": "money",
"keyword": "website with mpesa integration kenya",
"title": "M-Pesa Integration for Websites in Kenya | STK Push & Daraja | Protech Digital",
"desc": "Website M-Pesa integration in Kenya: STK push, Lipa na M-Pesa Paybill & Till, Daraja API, WooCommerce and Shopify. FREE with every website we build.",
"h1": "M-Pesa integration for your website: get paid the moment a customer says yes",
"lede": "Every time a customer has to copy your Paybill, type an amount and send you a screenshot, some of them give up. An STK push on your website lets them pay in one tap, and you see the money instantly. It's FREE with every website we build.",
"ticks": ["STK push (Lipa na M-Pesa Online)", "Paybill & Till numbers", "WooCommerce, Shopify & custom sites", "Automatic payment confirmation"],
"order": "design=business",
"prices": None,
"photo": ("customer-paying-online-phone", "Customer paying on a website with M-Pesa on his phone"),
"fear": [
 "Customers say \"I'll pay later\" and never come back",
 "You lose hours matching M-Pesa messages to orders and chasing fake screenshots",
 "Buyers abandon your site because the only option is a card they don't have",
 "Competitors with one-tap M-Pesa checkout look more professional and get the sale",
 "Staff errors: wrong amounts, wrong accounts, missing payments",
],
"win": [
 "The customer enters their number, gets a prompt and pays in seconds",
 "Your website confirms the payment automatically and records the order",
 "No screenshots, no manual matching, no fake messages",
 "Works for products, bookings, deposits, donations, tickets and invoices",
 "Money lands in your own Paybill or Till, not a middleman's",
],
"body": """
<h2>The payment step is where you lose the most money</h2>
<p>You did the hard work: the customer found you, liked what they saw and decided to buy. Then you ask them to leave your website, open the M-Pesa menu, type a Paybill and account number, and send you a message to confirm. Some will do it. Many get distracted, doubt it, or decide to "pay later". That is a sale you already won, lost at the very last step.</p>
<p>With M-Pesa built into your website, the customer types their phone number, gets a PIN prompt, and pays. Your website receives the confirmation from Safaricom and marks the order as paid. It feels as easy and safe as buying airtime.</p>
<h2>What we integrate</h2>
<ul>
 <li><strong>Lipa na M-Pesa Online (STK push)</strong> through Safaricom's Daraja API, for Paybill or Buy Goods Till numbers.</li>
 <li><strong>Payment confirmation (callbacks)</strong> so orders, bookings and invoices update automatically when the money arrives.</li>
 <li><strong>WooCommerce M-Pesa</strong> for WordPress shops, and <strong>Shopify M-Pesa</strong> through supported payment apps.</li>
 <li><strong>Payment gateways</strong> such as Paystack and others, when you want M-Pesa plus Visa and Mastercard in one checkout.</li>
 <li><strong>Custom uses:</strong> school fees, event tickets, booking deposits, church and NGO donations, subscriptions, SACCO contributions and invoice payments.</li>
</ul>
<h2>Who needs M-Pesa on their website?</h2>
<p>Online shops, restaurants and food delivery, hotels and Airbnbs taking deposits, salons and clinics taking bookings, schools and colleges, event organisers selling tickets, churches and charities collecting donations, and any service business that sends invoices. If a customer ever pays you, they should be able to do it from your website.</p>
<h2>How much does M-Pesa integration cost?</h2>
<p>When we build your website, M-Pesa integration is <strong>FREE</strong>. That includes setting up STK push and confirmation on our Basic ([[basic]]), Business ([[business]]) and E-commerce ([[shop]]) packages. If you already have a website built by someone else, contact us for a quote: it depends on the platform and what should happen after payment. You'll need a Paybill or Till number registered with Safaricom; we guide you through applying for Daraja API access.</p>
<h2>Already have a website without M-Pesa?</h2>
<p>We can add it, or, if your site is old, slow or hard to update, it may be cheaper and better to <a href="{pre}services/website-redesign-kenya">redesign it</a> with M-Pesa built in. Read our full guide to <a href="{pre}blog/website-with-mpesa-integration-kenya">websites with M-Pesa integration in Kenya</a>.</p>
[[CTA]]
""",
"faq": [
 ("Is M-Pesa integration really free?", "Yes, when we build your website. M-Pesa STK push and payment confirmation are included free on every website package. For websites built by others we quote separately."),
 ("What do I need to accept M-Pesa on my website?", "A Safaricom Paybill or Buy Goods Till number, and access to the Daraja API. We guide you through the application and handle the technical setup."),
 ("Does the money go to my account?", "Yes. Payments go straight to your own Paybill or Till. We never hold your money."),
 ("Can you add M-Pesa to WooCommerce or Shopify?", "Yes. We set up M-Pesa on WooCommerce and on Shopify through supported payment apps, plus custom PHP and JavaScript websites."),
 ("Will my website know when a customer has paid?", "Yes. Safaricom sends a confirmation to your website, which marks the order, booking or invoice as paid automatically."),
],
"related": ["website-with-mpesa-integration-kenya", "ecommerce-website-developers-in-kenya", "website-design-payment-plans-kenya"],
"match": ["mpesa"],
"tags": ["ecommerce website design kenya"],
},
{
"slug": "web-hosting-domains-kenya",
"name": "Hosting & domains",
"icon": "server",
"keyword": "domain and hosting prices in kenya",
"title": "Web Hosting & Domains Kenya | .co.ke from [[coke]] | Protech Digital",
"desc": "Web hosting and domain registration in Kenya: .co.ke domains from [[coke]], hosting from [[host]] a year with SSL, business email and daily backups. Order online.",
"h1": "Web hosting and domains in Kenya: keep your business online, fast and safe",
"lede": "A slow or broken website loses customers in seconds, and an expired domain can hand your business name to someone else. Get a .co.ke or .com domain and fast, secure hosting with business email and daily backups, managed for you.",
"ticks": [".co.ke from [[coke]] / year", "Hosting from [[host]] / year", "Free SSL & daily backups", "Business email included"],
"order": "hosting=starter&design=none",
"prices": "hosting",
"photo": ("seo-code-screen-nairobi", "Website hosting and code on a screen in Nairobi"),
"fear": [
 "Your website goes down and you only find out when a customer tells you",
 "A cheap host makes your site so slow that visitors leave before it loads",
 "Your domain expires, the site and emails stop, and someone else buys your name",
 "No backups: one hack or mistake wipes out years of work",
 "Using a Gmail address makes your business look small and less trustworthy",
],
"win": [
 "Fast SSD hosting with free SSL (https) so browsers trust you",
 "Daily backups: if anything breaks, we restore it",
 "Professional emails like you@yourbusiness.co.ke",
 "We remind you before renewals so you never lose your domain",
 "Real support by phone and WhatsApp, in Kenya",
],
"body": """
<h2>Your website is only as good as the place it lives</h2>
<p>Customers don't see your hosting, but they feel it. When a page takes eight seconds to load on Safaricom data, they press back and tap the next result, often your competitor. When your SSL certificate expires, Chrome shows a big red "Not secure" warning and nobody will pay you. When a domain renewal is missed, your website and business email go silent overnight, and recovering it can take weeks or be impossible.</p>
<p>We host websites the way a business needs them to be hosted: fast, secure, backed up daily and watched by people you can actually call.</p>
<h2>Domain prices in Kenya</h2>
<ul>
 <li><strong>.co.ke domain:</strong> [[coke]] per year. Best for Kenyan businesses: it tells customers and Google you serve Kenya.</li>
 <li><strong>.com domain:</strong> [[com]] per year. Good if you sell outside Kenya too.</li>
 <li><strong>Already own a domain?</strong> We connect it or transfer it to us at no extra cost when you host with us.</li>
</ul>
<p>We register your domain in <strong>your business name</strong>, so you always own it. Learn more in our guide to <a href="{pre}blog/domain-and-hosting-prices-in-kenya">domain and hosting prices in Kenya</a>.</p>
<h2>What every hosting plan includes</h2>
<ul>
 <li>Fast SSD or NVMe storage and free SSL (https)</li>
 <li>Daily backups and malware scanning</li>
 <li>Business email accounts on your domain</li>
 <li>Renewal reminders by email before anything expires</li>
 <li>Support by phone, WhatsApp and email</li>
</ul>
<h2>Moving from another host?</h2>
<p>If your current host is slow, keeps going down or never answers, we migrate your website and emails for you, keeping your Google rankings intact. If the site itself is outdated, consider a <a href="{pre}services/website-redesign-kenya">website redesign</a> at the same time, and add a <a href="{pre}services/website-maintenance-kenya">maintenance plan</a> so updates and security are handled for you.</p>
[[CTA]]
""",
"faq": [
 ("How much is a .co.ke domain in Kenya?", "A .co.ke domain costs [[coke]] per year with us, and a .com costs [[com]] per year. We register it in your name so you always own it."),
 ("How much is web hosting in Kenya?", "Our hosting starts at [[host]] per year for Starter, [[hostbiz]] for Business and [[hostpro]] for Pro. Every plan has free SSL, business email and daily backups."),
 ("Can I transfer my domain and website to you?", "Yes. We move your domain, website files and emails for you, with no downtime in most cases and without losing your Google rankings."),
 ("Do I get business email?", "Yes. Every hosting plan includes business email accounts like info@yourbusiness.co.ke: 5 on Starter, 25 on Business and unlimited on Pro."),
 ("What happens if I forget to renew?", "We send renewal reminders by email well before your domain or hosting expires, so you never lose your website or your business name."),
],
"related": ["domain-and-hosting-prices-in-kenya", "how-much-does-a-website-cost-in-kenya", "small-business-website-packages-kenya"],
"match": ["hosting", "domain", ".co.ke", "ssl", "business email"],
"tags": [],
},
{
"slug": "website-redesign-kenya",
"name": "Website redesign",
"icon": "code",
"keyword": "website redesign services kenya",
"title": "Website Redesign Kenya | Turn an Old Site into a Client Magnet | Protech Digital",
"desc": "Website redesign services in Kenya: faster, mobile-friendly, SEO-safe redesigns with M-Pesa and WhatsApp built in. Keep your rankings, win more clients. Order online.",
"h1": "Website redesign in Kenya: your old website is quietly sending clients to your competitors",
"lede": "If your website looks dated, loads slowly or is hard to use on a phone, visitors judge your business in seconds and leave. We redesign it into a fast, modern site that wins trust, keeps your Google rankings and turns visitors into enquiries.",
"ticks": ["Modern, mobile-first design", "SEO-safe: keep your rankings", "M-Pesa & WhatsApp built in", "Pay 80% now, 20% on completion"],
"order": "design=business",
"prices": "design",
"photo": ("web-design-team-nairobi-meeting", "Website redesign team in Nairobi reviewing a client site"),
"fear": [
 "Visitors see an old design and assume your business is old, closed or cheap",
 "Your site breaks on phones, where most Kenyans browse",
 "Pages load so slowly that Google ranks faster competitors above you",
 "You can't update prices or photos without calling a developer who no longer answers",
 "Your contact form has been broken for months and nobody noticed",
],
"win": [
 "A design that makes you look like the leader in your field",
 "Loads fast on mobile data and works perfectly on every phone",
 "Every old URL is redirected, so you keep your Google rankings",
 "M-Pesa, WhatsApp and call buttons that turn visitors into clients",
 "An easy dashboard so you can make changes yourself",
],
"body": """
<h2>Your website is making a first impression right now. Is it a good one?</h2>
<p>A potential client finds you on Google, taps your link and makes a judgement before they read a word. If the site looks like it was built ten years ago, if text is tiny on their phone, or if it takes forever to load, they assume the business behind it is the same, and go back to the results. You will never know they came. You just won't get the call.</p>
<p>A redesign is not about looking pretty. It is about removing every reason a visitor has to doubt you, and giving them a clear, fast path to call, WhatsApp or pay you.</p>
<h2>Signs your website needs a redesign</h2>
<ul>
 <li>It isn't mobile-friendly, or you have to pinch and zoom to read it</li>
 <li>It takes more than three seconds to load</li>
 <li>You get traffic but very few calls, WhatsApp messages or orders</li>
 <li>It has no https padlock, or browsers show a "Not secure" warning</li>
 <li>You can't update it yourself, or the original developer has disappeared</li>
 <li>It doesn't show up on Google for your own services (see <a href="{pre}blog/website-not-showing-on-google-kenya">why your website isn't on Google</a>)</li>
 <li>Your services, prices or branding have changed but the website hasn't</li>
</ul>
<h2>A redesign that protects your Google rankings</h2>
<p>The biggest risk of a redesign is losing the rankings you already have. Careless developers change page addresses, delete content and forget redirects, and traffic collapses overnight. We start with an SEO audit of your current site, keep or improve the content that ranks, map every old URL to its new page with permanent redirects, and resubmit everything to Google Search Console after launch.</p>
<h2>What's included</h2>
<ul>
 <li>Fresh, modern design based on one of our proven styles, with your branding</li>
 <li>Rewritten, conversion-focused copy for your key pages</li>
 <li>FREE M-Pesa integration, WhatsApp and click-to-call buttons</li>
 <li>On-page SEO, speed optimisation and SSL</li>
 <li>Google Analytics and Search Console setup</li>
 <li>FREE 1 month of Google Ads to bring in new clients straight away</li>
</ul>
[[LOOKS]]
<h2>Website redesign cost in Kenya</h2>
<p>A redesign is priced like a new build: Basic [[basic]], Business [[business]] or E-commerce [[shop]], depending on the size of the site. You keep your domain, and we can move your hosting to us. Pay 80% to start and 20% when the new site is live.</p>
[[CTA]]
""",
"faq": [
 ("How much does a website redesign cost in Kenya?", "Our redesigns cost the same as a new build: [[basic]] for Basic, [[business]] for Business and [[shop]] for an online shop. You can pay 80% now and 20% on completion."),
 ("Will I lose my Google rankings if I redesign my website?", "Not with us. We audit your current rankings, keep the content that ranks and redirect every old page to its new address, then resubmit the site to Google."),
 ("Can you redesign a website built by another company?", "Yes. As long as you control your domain, we can redesign any website, whatever platform it was built on."),
 ("How long does a redesign take?", "Most redesigns take 2 to 3 weeks, depending on the number of pages and how quickly content is approved."),
 ("Can I keep my domain and emails?", "Yes. Your domain and business emails stay the same. We handle the switch so there is no interruption."),
],
"related": ["website-not-showing-on-google-kenya", "website-design-company-in-kenya", "website-design-prices-in-kenya"],
"match": ["redesign", "restructuring", "migration", "speed", "mobile friendly"],
"tags": [],
},
{
"slug": "website-maintenance-kenya",
"name": "Website maintenance",
"icon": "shield",
"keyword": "website maintenance services kenya",
"title": "Website Maintenance Services Kenya | Updates, Security & Backups | Protech Digital",
"desc": "Website maintenance in Kenya: security updates, backups, uptime checks, content changes and SEO health. Stop worrying about hacks and downtime. Call 0725 310 112.",
"h1": "Website maintenance in Kenya: don't wait for a hack or a crash to find out",
"lede": "Websites don't break all at once. Plugins go out of date, a form stops sending, a hacker slips in spam links, and you find out when a customer complains or Google flags your site. We keep your website updated, secure, backed up and working, every month.",
"ticks": ["Security & plugin updates", "Daily backups & restores", "Uptime & form checks", "Content changes on request"],
"order": "design=none&hosting=business",
"prices": None,
"photo": ("web-developers-kenya-coding", "Web developer in Kenya maintaining and updating a website"),
"fear": [
 "Hackers target outdated WordPress sites automatically, every day",
 "Google warns visitors your site is dangerous, and traffic drops to zero",
 "Your contact form silently stops working and enquiries vanish",
 "You need a price changed today and your developer won't pick up",
 "A failed update breaks the site and there's no backup",
],
"win": [
 "Software, themes and plugins updated safely every month",
 "Daily backups, tested, with fast restores when needed",
 "We check uptime, forms, M-Pesa and WhatsApp buttons",
 "Send us changes on WhatsApp and we make them",
 "A monthly report so you know your site is healthy",
],
"body": """
<h2>An unmaintained website is a liability, not an asset</h2>
<p>Your website runs on software that needs updates, just like your phone. Skip them for a few months and you are running a site with known security holes that automated bots scan for around the clock. When they get in, they add spam pages, redirect your visitors to scam sites or send spam emails from your server. Google then marks your site as dangerous and your hosting provider may suspend it. The repair costs far more than prevention, and the damage to trust lasts longer.</p>
<p>Smaller problems are just as costly: a contact form that stopped sending emails in March, a broken M-Pesa callback, an expired SSL certificate, a WhatsApp button pointing to an old number. Each one quietly kills enquiries.</p>
<h2>What our maintenance covers</h2>
<ul>
 <li><strong>Updates:</strong> core, theme and plugin updates, tested so nothing breaks</li>
 <li><strong>Security:</strong> malware scans, firewall rules, login protection and spam clean-up</li>
 <li><strong>Backups:</strong> daily backups stored off-site, with restores on request</li>
 <li><strong>Monitoring:</strong> uptime checks plus regular tests of forms, payments and buttons</li>
 <li><strong>Content changes:</strong> new photos, prices, products, staff or blog posts, sent by WhatsApp or email</li>
 <li><strong>SEO health:</strong> broken links, speed and Google Search Console errors fixed</li>
 <li><strong>Renewals:</strong> we track your domain, hosting and SSL so nothing expires</li>
</ul>
<h2>Website maintenance cost in Kenya</h2>
<p>Basic maintenance is included with every website we build for the first month, and continues with our hosting plans: <strong>Business hosting ([[hostbiz]] a year)</strong> includes priority support, and <strong>Pro hosting ([[hostpro]] a year)</strong> includes a dedicated support line. For larger sites, monthly content work or sites hosted elsewhere, call us for a maintenance quote. If you also want to climb Google, our <a href="{pre}services/seo">SEO packages</a> include ongoing technical fixes.</p>
<h2>Is your site already hacked or broken?</h2>
<p>Call or WhatsApp <a href="tel:+254725310112">0725 310 112</a>. We clean hacked sites, remove malware, fix Google warnings and restore from backups where possible. If the site is too far gone, we'll recommend a <a href="{pre}services/website-redesign-kenya">redesign</a> on secure, modern hosting.</p>
[[CTA]]
""",
"faq": [
 ("How much does website maintenance cost in Kenya?", "Basic maintenance comes with our hosting: Business hosting at [[hostbiz]] a year includes priority support, and Pro at [[hostpro]] adds a dedicated support line. Larger sites and monthly content work are quoted separately."),
 ("Can you maintain a website you didn't build?", "Yes. We start with a health check of your site, fix anything urgent, then keep it updated and backed up."),
 ("My website has been hacked. Can you fix it?", "Yes. We remove malware and spam, close the security hole, clean up Google warnings and restore from backup where possible."),
 ("How do I request changes?", "Send them on WhatsApp or email. Small changes are usually done within one working day."),
 ("Do you back up my website?", "Yes. Websites on our hosting are backed up daily and stored off-site, so we can restore them quickly if anything goes wrong."),
],
"related": ["website-not-showing-on-google-kenya", "domain-and-hosting-prices-in-kenya", "web-developers-in-kenya"],
"match": ["maintenance", "website support", "website security", "hacked", "backup"],
"tags": [],
},
{
"slug": "local-seo-google-business-profile-kenya",
"name": "Local SEO & Google Business Profile",
"icon": "globe",
"keyword": "local seo services in kenya",
"title": "Local SEO Kenya | Google Business Profile Optimisation | Protech Digital",
"desc": "Local SEO services in Kenya: Google Business Profile setup and optimisation, Google Maps ranking, reviews and local citations. Get found 'near me'. From [[seo]]/month.",
"h1": "Local SEO in Kenya: when someone searches \"near me\", it should be you they call",
"lede": "Right now, people in your area are searching Google Maps for exactly what you sell. The three businesses in the map box get almost all the calls and directions. If you aren't one of them, you are invisible to the customers closest to you.",
"ticks": ["Google Business Profile setup & verification", "Google Maps top-3 strategy", "Reviews & citations", "From [[seo]] / month"],
"order": "seo=starter&design=none&hosting=none",
"prices": "seo",
"seo": True,
"photo": ("marketing-team-planning", "Local SEO team planning Google Maps rankings for a Kenyan business"),
"fear": [
 "Customers search \"near me\" and get directions to your competitor's door",
 "Your Google profile is missing, unverified, or shows the wrong phone number",
 "A few bad reviews with no replies are the first thing people see",
 "Someone else has claimed or edited your business listing",
 "Your profile was suspended and you don't know why",
],
"win": [
 "A verified, complete Google Business Profile with photos, services and hours",
 "A plan to reach the top 3 of Google Maps in your area",
 "More reviews, with professional replies to every one",
 "Consistent listings on Kenyan directories that Google trusts",
 "Calls, WhatsApp messages and direction requests you can count",
],
"body": """
<h2>The map box is where local customers decide</h2>
<p>When someone searches "salon near me", "plumber in Kilimani" or "hardware Thika", Google shows a map with three businesses before any website. Those three get the calls, the direction requests and the walk-ins. Everyone else is behind a "More places" button that most people never press. If your business is not in that top three, local customers simply don't know you exist, no matter how good you are.</p>
<p>The good news: local rankings are winnable. Most of your competitors have incomplete profiles, few reviews and no website behind them. A focused local SEO campaign can move you ahead of them.</p>
[[JOURNEY:clinic:patient]]
<h2>What our local SEO service includes</h2>
<ul>
 <li><strong>Google Business Profile setup and verification</strong>, or recovery if someone else controls it</li>
 <li><strong>Full optimisation:</strong> categories, services, products, hours, service areas, photos and posts</li>
 <li><strong>Review strategy:</strong> a simple link and WhatsApp message to collect reviews, plus professional replies</li>
 <li><strong>Local citations:</strong> consistent name, address and phone on Kenyan and international directories</li>
 <li><strong>Location pages</strong> on your website for each area you serve</li>
 <li><strong>Suspension fixes</strong> and reinstatement requests</li>
 <li><strong>Monthly report</strong> showing calls, direction requests and ranking positions</li>
</ul>
<h2>Local SEO pricing in Kenya</h2>
<p>Local SEO is included in all our <a href="{pre}services/seo">SEO packages</a>. <strong>SEO Starter ([[seo]] per month)</strong> covers Google Business Profile optimisation, 5 keywords and backlinks, which is enough for most single-location businesses. <strong>SEO Growth ([[seogrowth]] per month)</strong> adds local citations, content and 15 keywords for businesses competing across several areas. No website yet? Get one built with local SEO from day one on our <a href="{pre}services/website-design-company-kenya">website design</a> packages. Read our full <a href="{pre}blog/local-seo-kenya">local SEO guide for Kenya</a>.</p>
[[SEOCTA]]
""",
"faq": [
 ("What is local SEO?", "Local SEO helps your business appear in Google Maps and the local results when people nearby search for what you sell, for example \"pharmacy near me\" or \"web designers in Westlands\"."),
 ("How much does local SEO cost in Kenya?", "Local SEO is included in our SEO packages from [[seo]] per month. SEO Growth at [[seogrowth]] per month adds citations and content for businesses in competitive areas."),
 ("How long does it take to rank on Google Maps?", "Many businesses see more calls and direction requests within 4 to 8 weeks of a fully optimised profile. Competitive areas take longer."),
 ("My Google Business Profile was suspended. Can you help?", "Yes. We find the cause, fix the listing to meet Google's guidelines and submit a reinstatement request."),
 ("Do I need a physical address for Google Business Profile?", "No. Service-area businesses that visit customers can hide their address and list the areas they serve instead."),
],
"related": ["local-seo-kenya", "seo-company-in-nairobi", "website-not-showing-on-google-kenya"],
"match": ["local seo", "google business", "google maps", "citation", "gmb"],
"tags": ["google reviews management kenya", "seo services in kenya"],
},
{
"slug": "google-ads-management-kenya",
"name": "Google Ads management",
"icon": "ads",
"keyword": "google ads management kenya",
"title": "Google Ads Management Kenya | Get Calls This Week | Protech Digital",
"desc": "Google Ads management in Kenya: search, Maps and YouTube campaigns that bring calls, WhatsApp leads and sales fast. 1 month FREE with every website. Order online.",
"h1": "Google Ads management in Kenya: be at the top of Google tomorrow, not next year",
"lede": "SEO takes months. Google Ads can put your business at the top of the results for buyers who are ready now, from the day your campaign goes live. We set up and manage campaigns that bring calls and enquiries, not just clicks.",
"ticks": ["Search, Maps & YouTube ads", "Call & WhatsApp tracking", "Weekly optimisation", "1 month FREE with every website"],
"order": "marketing=growth&design=none&hosting=none",
"prices": "marketing",
"photo": ("digital-marketing-team-laptop", "Digital marketing team managing Google Ads campaigns on a laptop"),
"fear": [
 "Competitors are paying to appear above you for your own services",
 "You boosted a post or ran ads yourself and burned money with nothing to show",
 "Your ads send people to a homepage that doesn't convert",
 "You have no idea which clicks became calls or sales",
 "You're waiting months for SEO while customers buy elsewhere today",
],
"win": [
 "Ads shown only to people searching for what you sell, where you sell it",
 "Landing pages built to turn clicks into calls and M-Pesa payments",
 "Tracking of calls, WhatsApp clicks and form leads",
 "Weekly optimisation to cut wasted spend",
 "Clear monthly reports in plain language",
],
"body": """
<h2>The customers searching today won't wait for you to rank</h2>
<p>Someone searching "emergency plumber Nairobi" or "buy office chairs Kenya" needs it now. The top results get the call. Organic rankings through <a href="{pre}services/seo">SEO</a> are the best long-term investment, but they take time to build. Google Ads puts you in front of those buyers while SEO grows, and it's the fastest way to test which services and areas bring the most profit.</p>
<p>The danger is doing it badly. Google will happily spend your budget on the wrong searches, the wrong towns and accidental clicks. Most businesses who say "Google Ads doesn't work" were simply paying for the wrong traffic and sending it to a page that didn't convert.</p>
<h2>How we manage your Google Ads</h2>
<ul>
 <li><strong>Keyword research</strong> focused on buying intent, with negative keywords to block time-wasters</li>
 <li><strong>Location targeting</strong> to the towns and estates you actually serve</li>
 <li><strong>Ad copy</strong> that stands out, with call, location and price extensions</li>
 <li><strong>Landing pages</strong> with WhatsApp, call and M-Pesa buttons, so clicks become clients</li>
 <li><strong>Conversion tracking</strong> for calls, WhatsApp clicks, forms and purchases</li>
 <li><strong>Weekly optimisation</strong> of bids, keywords and ads</li>
 <li><strong>Monthly report</strong> showing spend, leads and cost per lead</li>
</ul>
<h2>Google Ads cost in Kenya</h2>
<p>There are two costs: your ad budget, paid directly to Google, and our management fee. Management is included in our <a href="{pre}services/digital-marketing">digital marketing packages</a> from <strong>[[mkt]] per month</strong>. Every new website we build comes with <strong>1 month of Google Ads FREE</strong> to bring your first paying clients. Many businesses combine ads for quick wins with SEO for long-term growth. See our guide on <a href="{pre}blog/seo-prices-in-kenya">SEO prices in Kenya</a> to compare.</p>
[[CTA]]
""",
"faq": [
 ("How much does Google Ads cost in Kenya?", "You set your own ad budget, paid directly to Google. Our management is included in digital marketing packages from [[mkt]] per month. New websites get 1 month of Google Ads free."),
 ("How fast will I get results from Google Ads?", "Ads can appear within a day of approval. Most businesses get their first enquiries in the first week, then results improve as we optimise."),
 ("Is Google Ads better than SEO?", "They work best together. Ads bring buyers immediately, while SEO builds free traffic that grows over time. We usually recommend ads while your SEO matures."),
 ("Do I need a website to run Google Ads?", "A website or landing page converts far better than a social page. Every website we build is ready for ads, with call, WhatsApp and M-Pesa buttons."),
 ("Can you fix my existing Google Ads account?", "Yes. We audit your account, stop wasted spend, fix tracking and rebuild campaigns that bring leads."),
],
"related": ["seo-prices-in-kenya", "seo-services-in-kenya", "small-business-website-packages-kenya"],
"match": ["google ads", "ppc", "pay per click", "adwords"],
"tags": ["seo vs google ads kenya", "seo and google ads packages kenya"],
},
{
"slug": "social-media-marketing-kenya",
"name": "Social media marketing",
"icon": "mega",
"keyword": "social media marketing kenya",
"title": "Social Media Marketing Kenya | Facebook, Instagram & TikTok | Protech Digital",
"desc": "Social media marketing in Kenya: Facebook, Instagram, TikTok and LinkedIn content, ads and inbox management that bring real leads. From [[mkt]] per month.",
"h1": "Social media marketing in Kenya: turn followers into paying customers",
"lede": "Posting now and then and hoping for sales doesn't work any more. Your competitors are running ads, replying to every DM in minutes and posting video daily. We plan, design, post, advertise and reply for you, so social media brings in customers.",
"ticks": ["Facebook, Instagram, TikTok & LinkedIn", "Designed posts & short videos", "Ads & inbox management", "From [[mkt]] / month"],
"order": "marketing=growth&design=none&hosting=none",
"prices": "marketing",
"photo": ("digital-marketing-team-laptop", "Social media marketing team in Nairobi planning content"),
"fear": [
 "Your page has been quiet for weeks and customers think you've closed",
 "DMs sit unanswered and buyers go to whoever replies first",
 "You boost posts, get likes, and still no sales",
 "Competitors with worse products look bigger and more trusted online",
 "You spend hours on content when you should be running your business",
],
"win": [
 "A content calendar with designed posts and short videos every week",
 "Ads targeted to buyers in your area, age group and interests",
 "Fast replies to messages and comments, so leads don't go cold",
 "Traffic sent to your website, where people can pay by M-Pesa",
 "Monthly reports on reach, leads and sales",
],
"body": """
<h2>A silent page tells customers you've given up</h2>
<p>Before many Kenyans buy, they check your Instagram, Facebook or TikTok. If the last post is from months ago, the photos are poor, and comments asking "price?" are unanswered, they quietly move on. Meanwhile, the business with consistent posts, real customer videos and fast replies looks bigger and safer, even if your product is better.</p>
<p>Social media is now the shop window for most Kenyan businesses. Leaving it empty costs you customers every single day.</p>
<h2>What we do for you</h2>
<ul>
 <li><strong>Strategy:</strong> who your buyers are, which platforms they use, and what makes them act</li>
 <li><strong>Content:</strong> designed posts, carousels, reels and short videos in your brand style</li>
 <li><strong>Ads:</strong> Meta (Facebook and Instagram), TikTok and LinkedIn campaigns aimed at leads and sales, not just likes</li>
 <li><strong>Community management:</strong> replying to messages and comments, and handing hot leads to you</li>
 <li><strong>Follower growth</strong> campaigns with real, local audiences</li>
 <li><strong>Website integration:</strong> Facebook Pixel and tracking, so you know what each post and ad earns</li>
 <li><strong>Monthly report</strong> and strategy review</li>
</ul>
<h2>Social media marketing packages</h2>
<p>Our <a href="{pre}services/digital-marketing">digital marketing packages</a> start at <strong>[[mkt]] per month</strong> for up to 2 platforms with 12 designed posts, ads setup and inbox replies. Growth and Premium add more platforms, more posts, short videos and sales campaigns. Social media works best when it sends people to a website that converts. If you don't have one, start with a <a href="{pre}services/website-design-company-kenya">website</a> or an <a href="{pre}services/ecommerce-website-design-kenya">online shop</a>.</p>
[[CTA]]
""",
"faq": [
 ("How much does social media marketing cost in Kenya?", "Our packages start at [[mkt]] per month for 2 platforms with designed posts, ads setup and message replies. The ad budget is paid separately to the platform."),
 ("Which platforms do you manage?", "Facebook, Instagram, TikTok, LinkedIn, X (Twitter) and Google and YouTube. We recommend the ones your customers actually use."),
 ("Do you create the content?", "Yes. We design posts and carousels and produce short videos from your photos and clips, or plan shoots with you."),
 ("Will you reply to my DMs and comments?", "Yes. Inbox and comment management is included, and we pass serious buyers straight to you or your sales team."),
 ("How soon will I see results?", "Ads can bring enquiries in the first week. Organic growth and brand trust build over the first 2 to 3 months of consistent posting."),
],
"related": ["e-commerce-companies-in-kenya", "seo-services-in-kenya", "small-business-website-packages-kenya"],
"match": ["social media", "facebook", "instagram", "tiktok", "digital marketing"],
"tags": [],
},
]
