import { env, SITE_URL } from "./env.js";

const KES = (n) => "KES " + Number(n).toLocaleString("en-KE");
const MAP = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => MAP[c]);
const first = (order) => esc(String(order.customer_name || "").split(" ")[0]);
export const payLink = (inv) => `${SITE_URL()}/pay/${inv.token}`;

// Plain-text version of every email (spam filters penalise HTML-only mail).
const ENT = { "&amp;": "&", "&middot;": "-", "&nbsp;": " ", "&#39;": "'", "&quot;": '"', "&lt;": "<", "&gt;": ">", "&rarr;": "->" };
export function toText(html) {
  return html
    .replace(/<a [^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g, (m, href, label) => href.startsWith("tel:") ? label : label.replace(/<[^>]+>/g, "").trim() ? `${label}: ${href}` : "")
    .replace(/<br\s*\/?>/g, "\n")
    .replace(/<\/(p|h1|tr|table)>/g, "\n")
    .replace(/<\/td>/g, "   ")
    .replace(/<[^>]+>/g, "")
    .replace(/&[a-z#0-9]+;/g, (e) => ENT[e] ?? "")
    .split("\n").map((l) => l.trim()).join("\n")
    .replace(/\n{3,}/g, "\n\n").trim();
}

let transport = null;
async function smtp() {
  if (!transport) {
    const nodemailer = (await import("nodemailer")).default;
    const port = Number(env("SMTP_PORT") || 465);
    transport = nodemailer.createTransport({
      host: env("SMTP_HOST"),
      port,
      secure: port === 465,
      auth: { user: env("SMTP_USER"), pass: env("SMTP_PASS") }
    });
  }
  return transport;
}

export const emailConfigured = () => Boolean(env("SMTP_HOST") || env("RESEND_API_KEY"));

// Sends with SMTP when SMTP_HOST is set (the hello@pro-tech.co.ke mailbox), otherwise Resend.
export async function sendEmail({ to, subject, html, replyTo }) {
  const from = env("EMAIL_FROM") || "Protech Digital <hello@pro-tech.co.ke>";
  const text = toText(html);
  const reply = replyTo || env("ADMIN_EMAIL") || "hello@pro-tech.co.ke";
  if (env("SMTP_HOST")) {
    const t = await smtp();
    return t.sendMail({ from, to: Array.isArray(to) ? to.join(",") : to, replyTo: reply, subject, html, text });
  }
  const key = env("RESEND_API_KEY");
  if (!key) { console.warn("No email service configured, email not sent:", subject); return { skipped: true }; }
  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from,
      to: Array.isArray(to) ? to : [to],
      reply_to: reply,
      subject,
      html,
      text
    })
  });
  if (!res.ok) throw new Error("Email failed: " + (await res.text()));
  return res.json();
}

function layout(title, inner) {
  return `<!doctype html><html><body style="margin:0;background:#f1f4f9;font-family:Arial,Helvetica,sans-serif;color:#0f172a">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="100%" style="max-width:600px;background:#ffffff;border-radius:14px;overflow:hidden" cellpadding="0" cellspacing="0">
<tr><td style="background:#0a1630;padding:20px 28px;color:#fff;font-size:20px;font-weight:bold">Protech<span style="color:#22c55e"> Digital</span></td></tr>
<tr><td style="padding:28px">
<h1 style="font-size:22px;line-height:1.3;margin:0 0 16px">${title}</h1>
${inner}
<p style="margin:28px 0 0;font-size:14px;color:#475569">Questions? Call or WhatsApp <a href="tel:+254725310112" style="color:#16a34a">0725 310 112</a> or reply to this email.</p>
</td></tr>
<tr><td style="background:#f8fafc;padding:16px 28px;font-size:12px;color:#64748b">Protech Digital &middot; Web development, SEO &amp; digital marketing &middot; Nairobi, Kenya &middot; <a href="${SITE_URL()}" style="color:#64748b">pro-tech.co.ke</a></td></tr>
</table></td></tr></table></body></html>`;
}

const p = (t) => `<p style="font-size:15px;line-height:1.6;margin:0 0 14px">${t}</p>`;
const button = (href, label) =>
  `<p style="margin:22px 0"><a href="${href}" style="background:#22c55e;color:#04120a;text-decoration:none;font-weight:bold;padding:14px 26px;border-radius:999px;display:inline-block">${label}</a></p>`;

export const kindLabel = (inv) =>
  inv.description || (inv.kind === "deposit" ? "80% deposit" : inv.kind === "balance" ? "20% balance" : inv.kind === "monthly" ? "monthly payment" : "full payment");

function itemsTable(order, inv) {
  const rows = (order.items || []).map((i) =>
    `<tr><td style="padding:8px 0;border-bottom:1px solid #e2e8f0">${esc(i.label)}</td><td align="right" style="padding:8px 0;border-bottom:1px solid #e2e8f0">${i.code === "style" ? "Included" : KES(i.amount)}</td></tr>`).join("");
  const thisInv = inv
    ? `<tr><td style="padding:8px 0;color:#16a34a"><strong>This invoice (${esc(kindLabel(inv))})</strong></td><td align="right" style="color:#16a34a"><strong>${KES(inv.amount)}</strong></td></tr>`
    : "";
  return `<table role="presentation" width="100%" style="font-size:14px;margin:8px 0 16px" cellpadding="0" cellspacing="0">${rows}
<tr><td style="padding:8px 0"><strong>Order total</strong></td><td align="right"><strong>${KES(order.total)}</strong></td></tr>${thisInv}</table>`;
}

const FREEBIES = `<p style="font-size:14px;line-height:1.6;background:#ecfdf5;border-radius:10px;padding:12px 14px;margin:0 0 14px">Included with your website at no extra cost: M-Pesa integration, WhatsApp and call buttons, and one month of Google Ads.</p>`;

// "Your website will look like this": the look the client picked on the order page.
function stylePreview(order, inv) {
  const st = (order.items || []).find((i) => i.code === "style" && i.style);
  if (!st || !/^[a-z-]+$/.test(st.style)) return "";
  const name = String(st.label || "").replace(/^Website style:\s*/, "");
  return `<div style="margin:6px 0 18px;text-align:center">
<p style="font-size:17px;font-weight:bold;margin:0 0 10px;color:#0a1630">Your website will look like this</p>
<a href="${payLink(inv)}" style="text-decoration:none"><img src="${SITE_URL()}/images/templates/${st.style}.gif" width="478" alt="${esc(name)} website preview" style="display:block;width:100%;max-width:478px;height:auto;margin:0 auto;border-radius:12px;border:1px solid #e2e8f0"></a>
<p style="font-size:13px;color:#64748b;margin:8px 0 0">${esc(name)} style, made yours with your logo, photos and colours.</p>
<p style="font-size:16px;font-weight:bold;color:#16a34a;margin:14px 0 0">You're one step away from getting your first customers online.</p>
</div>`;
}

// "How SEO brings you customers" journey for orders that include SEO.
function seoPreview(order, inv) {
  const items = order.items || [];
  if (!items.some((i) => i.code === "seo")) return "";
  const style = (items.find((i) => i.code === "style") || {}).style;
  const demo = { shop: "shop", construction: "construction" }[style] || "clinic";
  return `<div style="margin:6px 0 18px;text-align:center">
<p style="font-size:17px;font-weight:bold;margin:0 0 10px;color:#0a1630">How SEO brings you customers</p>
<a href="${payLink(inv)}" style="text-decoration:none"><img src="${SITE_URL()}/images/seo/${demo}.gif" width="420" alt="A customer searches on Google, finds your website at number 1 and sends you an enquiry" style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;border-radius:12px;border:1px solid #e2e8f0"></a>
<p style="font-size:13px;color:#64748b;margin:8px 0 0">Customer searches &rarr; your website is #1 &rarr; they visit &rarr; they send an enquiry &rarr; it lands in your inbox.</p>
</div>`;
}

const TERMS = `<p style="font-size:13px;line-height:1.6;color:#b91c1c;border-left:3px solid #b91c1c;padding-left:12px;margin:16px 0">Terms and policy apply. Failure to comply will result in your website hosting and email being suspended until the balance is cleared.</p>`;

// First invoice (full or 80% deposit) and its reminders.
export function invoiceEmail(order, inv, reminderNo = 0, maxReminders = 6) {
  if (inv.kind === "balance") return balanceEmail(order, inv, reminderNo, maxReminders);
  const name = first(order);
  const subject = reminderNo
    ? `Don't miss out on making more money online with your website up and running (reminder ${reminderNo} of ${maxReminders})`
    : inv.kind === "monthly" ? `Invoice ${inv.number}: ${inv.description || "monthly payment"} (order ${order.ref})`
    : `Invoice ${inv.number}: your Protech Digital order ${order.ref}`;
  const title = reminderNo ? "Don't miss out on making more money online" : inv.kind === "monthly" ? "Your next month is due" : "Thank you for your order";
  const intro = reminderNo
    ? p(`Hi ${name}, your customers are searching on Google right now. Without your website, they find other businesses instead. Everything is going digital, so don't be left behind.`) +
      p(`Your invoice <strong>${esc(inv.number)}</strong> for <strong>${KES(inv.amount)}</strong> is still unpaid. Once it's paid, we'll start building straight away.`)
    : inv.kind === "monthly"
      ? p(`Hi ${name}, here is your invoice <strong>${esc(inv.number)}</strong> for ${esc(kindLabel(inv))} on order <strong>${esc(order.ref)}</strong>. Your monthly report is on its way, and we're keeping the work going so you keep climbing on Google.`)
    : p(`Hi ${name}, thank you for choosing Protech Digital. Here is your invoice <strong>${esc(inv.number)}</strong> for order <strong>${esc(order.ref)}</strong>.`) +
      p("You can pay by M-Pesa or card using the link below. Once payment is confirmed we'll start on your project and help your website rank among the first results on Google so you get clients.");
  const extras = order.web_total > 0 && inv.kind !== "monthly" ? FREEBIES : "";
  const preview = inv.kind !== "monthly" ? stylePreview(order, inv) + seoPreview(order, inv) : "";
  const early = preview ? button(payLink(inv), "Pay now and get started") : "";
  return { subject, html: layout(title, intro + preview + early + itemsTable(order, inv) + extras + button(payLink(inv), "View and pay invoice")) };
}

function balanceEmail(order, inv, reminderNo, maxReminders) {
  const name = first(order);
  const final = reminderNo && reminderNo >= maxReminders;
  const subject = final
    ? `Final notice: balance invoice ${inv.number} for order ${order.ref}`
    : reminderNo
      ? `Reminder ${reminderNo} of ${maxReminders}: your 20% balance for order ${order.ref} is due`
      : `Your website is complete: balance invoice ${inv.number}`;
  const title = final ? "Final notice: please clear your balance" : reminderNo ? "Your balance is still due" : "Your project is complete";
  const intro = reminderNo
    ? p(`Hi ${name}, invoice <strong>${esc(inv.number)}</strong> for the remaining <strong>${KES(inv.amount)}</strong> on order ${esc(order.ref)} is still unpaid.`)
    : p(`Hi ${name}, your project for order <strong>${esc(order.ref)}</strong> is complete. Here is the invoice for the remaining 20% balance.`);
  return { subject, html: layout(title, intro + itemsTable(order, inv) + button(payLink(inv), "View and pay invoice") + TERMS) };
}

export function paidEmail(order, inv) {
  const name = first(order);
  const msg = inv.kind === "monthly"
    ? p(`Hi ${name}, we've received <strong>${KES(inv.amount)}</strong> for ${esc(kindLabel(inv))} on order <strong>${esc(order.ref)}</strong>. Thank you. Your work continues and your monthly report will follow.`)
    : inv.kind === "deposit"
    ? p(`Hi ${name}, we've received your 80% deposit of <strong>${KES(inv.amount)}</strong> for order <strong>${esc(order.ref)}</strong>. Our team has started on your project and will keep you updated. The 20% balance is due once the work is complete.`)
    : inv.kind === "balance"
      ? p(`Hi ${name}, we've received your balance of <strong>${KES(inv.amount)}</strong>. Order <strong>${esc(order.ref)}</strong> is now fully paid. Thank you for working with us.`)
      : p(`Hi ${name}, we've received your full payment of <strong>${KES(inv.amount)}</strong> for order <strong>${esc(order.ref)}</strong>. Our team has started on your project and will keep you updated.`);
  return { subject: `Payment received: ${KES(inv.amount)} for order ${order.ref}`, html: layout("Payment received, thank you", msg + itemsTable(order, inv)) };
}

export function suspendedEmail(order, inv) {
  const name = first(order);
  const body = p(`Hi ${name}, your website hosting and email have been suspended due to an uncleared invoice${inv ? ` (<strong>${esc(inv.number)}</strong>, ${KES(inv.amount)})` : ""}.`) +
    p("Kindly clear the invoice to resume your visibility online. Service is restored as soon as payment is confirmed.") +
    (inv ? button(payLink(inv), "View and pay invoice") : "");
  return { subject: `Your website hosting and email have been suspended (order ${order.ref})`, html: layout("Your website hosting and email have been suspended", body) };
}

export function reinstatedEmail(order) {
  return {
    subject: `Your website and email are back online (order ${order.ref})`,
    html: layout("Welcome back online", p(`Hi ${first(order)}, your payment is confirmed and your website hosting and email have been restored. Thank you.`))
  };
}

export function adminOrderEmail(order, inv) {
  return {
    subject: `New order ${order.ref}: ${KES(order.total)} (${order.pay_option === "full" ? "full payment" : "80% deposit"})`,
    html: layout(`New order ${esc(order.ref)}`,
      p(`<strong>${esc(order.customer_name)}</strong>${order.business ? ` (${esc(order.business)})` : ""}<br>${esc(order.email)} &middot; ${esc(order.phone)}`) +
      (order.notes ? p(esc(order.notes)) : "") + itemsTable(order, inv) + button(`${SITE_URL()}/admin`, "Open dashboard"))
  };
}
