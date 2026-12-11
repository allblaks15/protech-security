// Protech Digital prices in KES. Change a number here and both the order page and the
// server-side totals (what Paystack charges) update together.
export const PRICING = {
  currency: "KES",
  depositPercent: 80,
  domains: [
    { id: "co.ke", label: ".co.ke domain (1 year)", price: 1500 },
    { id: "com", label: ".com domain (1 year)", price: 2000 },
    { id: "own", label: "I already own a domain", price: 0 }
  ],
  hosting: [
    { id: "starter", label: "Starter hosting", price: 6000,
      features: ["1 website", "10 GB SSD storage", "5 business emails", "Free SSL (https)", "Daily backups"] },
    { id: "business", label: "Business hosting", price: 12000, popular: true,
      features: ["3 websites", "50 GB SSD storage", "25 business emails", "Free SSL (https)", "Daily backups", "Priority support"] },
    { id: "pro", label: "Pro hosting", price: 24000,
      features: ["Unlimited websites", "100 GB NVMe storage", "Unlimited business emails", "Free SSL (https)", "Daily backups", "Dedicated support line"] },
    { id: "none", label: "No hosting (I have my own)", price: 0, features: [] }
  ],
  design: [
    { id: "basic", label: "Basic website", price: 25000,
      features: ["Up to 5 pages", "Mobile-friendly design", "Contact form", "Google Maps & Google Business setup"] },
    { id: "business", label: "Business website", price: 45000, popular: true,
      features: ["Up to 10 pages", "On-page SEO for your keywords", "Blog / news section", "Google Analytics & Search Console"] },
    { id: "ecommerce", label: "E-commerce shop", price: 85000,
      features: ["Online shop with cart & checkout", "Up to 100 products", "Order notifications", "Stock management"] },
    { id: "none", label: "No new website (I already have one)", price: 0, features: [] }
  ],
  // Website looks the client picks from. Images live in /images/templates/<id>.gif (email) and .webp (site).
  styles: [
    { id: "construction", label: "Construction & services", desc: "Builders, contractors, cleaners, repairs and other service businesses" },
    { id: "photography", label: "Creative & portfolio", desc: "Photographers, salons, artists, events and creative brands" },
    { id: "shop", label: "Online shop", desc: "Sell products online with cart, delivery and M-Pesa checkout" },
    { id: "corporate", label: "Corporate & company", desc: "Companies, consultants, logistics, real estate and groups" }
  ],
  // Included free with every website package
  freebies: [
    "FREE M-Pesa integration",
    "FREE WhatsApp & click-to-call integration",
    "FREE 1 month of Google Ads to get your first paying clients"
  ],
  durations: [1, 3, 6],
  // Monthly services: the first month is paid in full with the order, then billed every 30 days.
  monthly: {
    seo: {
      label: "SEO",
      packages: [
        { id: "starter", label: "SEO Starter", price: 15000,
          features: ["5 target keywords", "On-page SEO fixes", "Google Business Profile optimisation", "10 quality backlinks / month", "Monthly ranking report"] },
        { id: "growth", label: "SEO Growth", price: 25000, popular: true,
          features: ["15 target keywords", "Technical & on-page SEO", "2 SEO blog articles / month", "25 quality backlinks / month", "Local citations & directories", "Monthly ranking report"] },
        { id: "premium", label: "SEO Premium", price: 40000,
          features: ["30+ target keywords", "Full technical SEO", "4 SEO blog articles / month", "50 quality backlinks / month", "Competitor analysis", "Monthly report & strategy call"] }
      ]
    },
    marketing: {
      label: "Digital marketing",
      platforms: [
        { id: "facebook", label: "Facebook" },
        { id: "instagram", label: "Instagram" },
        { id: "tiktok", label: "TikTok" },
        { id: "google", label: "Google & YouTube" },
        { id: "linkedin", label: "LinkedIn" },
        { id: "x", label: "X (Twitter)" }
      ],
      goals: [
        { id: "conversions", label: "Conversions (leads & enquiries)" },
        { id: "sales", label: "Sales" },
        { id: "ads", label: "Ads setup & management" },
        { id: "followers", label: "Grow followers" },
        { id: "community", label: "Reply & manage messages and comments" }
      ],
      packages: [
        { id: "starter", label: "Marketing Starter", price: 20000, platforms: 2,
          features: ["Up to 2 platforms", "12 designed posts / month", "Ad campaign setup", "Reply to messages & comments", "Monthly performance report"] },
        { id: "growth", label: "Marketing Growth", price: 35000, popular: true, platforms: 3,
          features: ["Up to 3 platforms", "20 designed posts / month", "Ads setup & management", "Follower growth campaigns", "Reply to messages & comments", "Monthly performance report"] },
        { id: "premium", label: "Marketing Premium", price: 55000, platforms: 4,
          features: ["Up to 4 platforms", "30 posts + short videos / month", "Ads setup & management", "Conversion & sales campaigns", "Full inbox & comment management", "Monthly report & strategy call"] }
      ]
    }
  }
};

const find = (list, id) => list.find((x) => x.id === id);

export function tldOf(domain) {
  const d = String(domain || "").toLowerCase().trim();
  if (d.endsWith(".co.ke")) return "co.ke";
  if (d.endsWith(".com")) return "com";
  return null;
}

export function cleanDomain(domain) {
  return String(domain || "").toLowerCase().trim()
    .replace(/^https?:\/\//, "").replace(/^www\./, "").replace(/\/.*$/, "");
}

// sel = { website: bool, domain, domainOption: "register"|"own", hosting, design,
//         seo: packageId|"", seoMonths, marketing: packageId|"", marketingMonths, marketingPlatforms: [], marketingGoals: [] }
// Returns { items, total, webTotal, monthly: [{code,label,price,months}], firstMonth, domain }
export function priceOrder(sel) {
  const items = [];
  let webTotal = 0;
  let domain = null;
  if (sel.website) {
    domain = cleanDomain(sel.domain);
    if (!/^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(domain)) throw new Error("Type a valid domain name, for example mybusiness.co.ke");
    const opt = sel.domainOption === "own" ? find(PRICING.domains, "own") : find(PRICING.domains, tldOf(domain));
    if (!opt) throw new Error("We register .co.ke and .com domains. Choose one of those, or tick that you already own the domain.");
    items.push({ code: "domain", label: `${opt.label}: ${domain}`, amount: opt.price });
    const h = find(PRICING.hosting, sel.hosting);
    if (!h) throw new Error("Choose a hosting package.");
    if (h.price) items.push({ code: "hosting", label: `${h.label} (1 year)`, amount: h.price });
    const d = find(PRICING.design, sel.design);
    if (!d) throw new Error("Choose a website design package.");
    if (d.price) {
      items.push({ code: "design", label: `${d.label} design & build`, amount: d.price });
      const st = find(PRICING.styles, sel.style);
      if (!st) throw new Error("Choose the website style you like.");
      items.push({ code: "style", style: st.id, label: `Website style: ${st.label}`, amount: 0 });
    }
    webTotal = items.reduce((s, i) => s + i.amount, 0);
  }
  const monthly = [];
  for (const [code, group] of Object.entries(PRICING.monthly)) {
    if (!sel[code]) continue;
    const pkg = find(group.packages, sel[code]);
    if (!pkg) throw new Error(`Choose a ${group.label} package.`);
    const months = PRICING.durations.includes(Number(sel[code + "Months"])) ? Number(sel[code + "Months"]) : 1;
    let extra = "";
    if (group.platforms) {
      const pick = (list, chosen) => list.filter((x) => [].concat(chosen || []).includes(x.id));
      const plats = pick(group.platforms, sel[code + "Platforms"]);
      const goals = pick(group.goals, sel[code + "Goals"]);
      if (!plats.length) throw new Error("Choose at least one platform for digital marketing.");
      if (plats.length > pkg.platforms) throw new Error(`${pkg.label} covers up to ${pkg.platforms} platforms. Choose fewer, or a bigger package.`);
      if (!goals.length) throw new Error("Choose at least one goal for digital marketing.");
      extra = ` | Platforms: ${plats.map((x) => x.label).join(", ")} | Goals: ${goals.map((x) => x.label).join(", ")}`;
    }
    monthly.push({ code, label: pkg.label, price: pkg.price, months });
    items.push({ code, label: `${pkg.label}: KES ${pkg.price.toLocaleString("en-KE")}/month x ${months} month${months > 1 ? "s" : ""}${extra}`, amount: pkg.price * months });
  }
  if (!items.length) throw new Error("Choose at least one service.");
  const total = items.reduce((s, i) => s + i.amount, 0);
  if (total <= 0) throw new Error("Choose at least one paid service.");
  const firstMonth = monthly.reduce((s, m) => s + m.price, 0);
  return { items, total, webTotal, monthly, firstMonth, domain };
}

// What is paid now and what is left. The 80/20 split applies to the website part only;
// monthly services always pay their first month in full now.
export function splitPayment(priced, option) {
  const deposit = option === "deposit" && priced.webTotal > 0;
  const webNow = deposit ? Math.round((priced.webTotal * PRICING.depositPercent) / 100) : priced.webTotal;
  return {
    kind: deposit ? "deposit" : "full",
    payNow: webNow + priced.firstMonth,
    balance: priced.webTotal - webNow,
    later: priced.total - priced.webTotal - priced.firstMonth
  };
}
