import crypto from "node:crypto";
import { db, eq } from "./db.js";
import { env } from "./env.js";
import { priceOrder, splitPayment } from "./pricing.js";
import { sendEmail, invoiceEmail, paidEmail, suspendedEmail, reinstatedEmail, adminOrderEmail } from "./email.js";

export const STATUSES = ["awaiting_payment", "in_progress", "completed", "suspended", "cancelled"];
const MAX_REMINDERS = { full: 6, deposit: 6, balance: 5, monthly: 6 };
const MONTH_MS = 30 * 24 * 3600e3;
const REMINDER_GAP_HOURS = 47; // daily job, so this means "every 2 days"

const rand = (n) => crypto.randomBytes(n).toString("hex");
const code = () => crypto.randomBytes(4).readUInt32BE(0).toString(36).toUpperCase().padStart(6, "0").slice(-6);
const clip = (s, n) => String(s ?? "").trim().slice(0, n);

async function safeSend(msg) {
  try { await sendEmail(msg); return true; } catch (e) { console.error(e); return false; }
}

export async function getOrder(id) {
  return (await db.select("orders", `select=*,invoices(*)&id=${eq(id)}`))[0] || null;
}

async function newInvoice(order, kind, amount, extra = {}) {
  return db.insert("invoices", {
    order_id: order.id,
    number: `INV-${order.ref.replace(/^PD-/, "")}-${kind === "balance" ? "B" : kind === "deposit" ? "D" : kind === "monthly" ? "M" + (extra.month || "") : "F"}`,
    kind,
    amount,
    status: "unpaid",
    token: rand(20),
    reminders_sent: 0,
    max_reminders: MAX_REMINDERS[kind],
    last_sent_at: new Date().toISOString(),
    description: extra.description || null
  });
}

export async function createOrder(input) {
  const name = clip(input.name, 120), email = clip(input.email, 160).toLowerCase(), phone = clip(input.phone, 40);
  if (!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || phone.replace(/\D/g, "").length < 9)
    throw new Error("Enter your name, a valid email address and phone number.");
  const priced = priceOrder(input.selection || {});
  const payOption = input.payOption === "full" || !priced.webTotal ? "full" : "deposit";
  const split = splitPayment(priced, payOption);
  const months = priced.monthly.reduce((m, x) => Math.max(m, x.months), 0);

  const order = await db.insert("orders", {
    ref: `PD-${code()}`,
    customer_name: name, email, phone,
    business: clip(input.business, 160) || null,
    notes: clip(input.notes, 2000) || null,
    domain: priced.domain,
    items: priced.items,
    total: priced.total,
    web_total: priced.webTotal,
    balance_due: split.balance,
    monthly_plan: priced.monthly,
    months_billed: months ? 1 : 0,
    months_total: months,
    next_bill_at: null,
    pay_option: payOption,
    status: "awaiting_payment"
  });
  const parts = [];
  if (priced.webTotal) parts.push(split.kind === "deposit" ? "80% website deposit" : "website in full");
  if (priced.monthly.length) parts.push("first month of " + priced.monthly.map((m) => m.label).join(" + "));
  const inv = await newInvoice(order, split.kind, split.payNow, { description: parts.join(" + ") });
  await safeSend({ to: email, ...invoiceEmail(order, inv) });
  if (env("ADMIN_EMAIL")) await safeSend({ to: env("ADMIN_EMAIL").split(","), replyTo: email, ...adminOrderEmail(order, inv) });
  return { order, invoice: inv };
}

// Idempotent: only the first call for an unpaid invoice changes anything or sends email.
export async function markInvoicePaid(invoiceId, { source, reference } = {}) {
  const rows = await db.update("invoices", `id=${eq(invoiceId)}&status=eq.unpaid`,
    { status: "paid", paid_at: new Date().toISOString(), paid_via: source || "manual", paystack_ref: reference || null });
  const inv = rows?.[0];
  if (!inv) return { changed: false };
  const order = await getOrder(inv.order_id);
  if ((inv.kind === "full" || inv.kind === "deposit") && order.status === "awaiting_payment") {
    const patch = { status: "in_progress", updated_at: new Date().toISOString() };
    if (order.months_total > 1) patch.next_bill_at = new Date(Date.now() + MONTH_MS).toISOString();
    await db.update("orders", `id=${eq(order.id)}`, patch);
  }
  await safeSend({ to: order.email, ...paidEmail(order, inv) });
  if (order.status === "suspended" && !order.invoices.some((i) => i.id !== inv.id && i.status === "unpaid")) {
    await db.update("orders", `id=${eq(order.id)}`, { status: "completed", updated_at: new Date().toISOString() });
    await safeSend({ to: order.email, ...reinstatedEmail(order) });
  }
  return { changed: true, invoice: inv };
}

export async function setOrderStatus(orderId, status) {
  if (!STATUSES.includes(status)) throw new Error("Unknown status");
  const order = await getOrder(orderId);
  if (!order) throw new Error("Order not found");
  if (order.status === status) return { order };
  await db.update("orders", `id=${eq(orderId)}`, { status, updated_at: new Date().toISOString() });
  const notes = [];

  if (status === "completed" && order.pay_option === "deposit" && !order.invoices.some((i) => i.kind === "balance")) {
    const balance = Number(order.balance_due || 0);
    if (balance > 0) {
      const inv = await newInvoice(order, "balance", balance);
      const sent = await safeSend({ to: order.email, ...invoiceEmail(order, inv) });
      notes.push(sent ? `Balance invoice ${inv.number} emailed to the client.` : `Balance invoice ${inv.number} created, but the email failed.`);
    }
  }
  if (status === "suspended") {
    const fresh = await getOrder(orderId);
    const unpaid = fresh.invoices.find((i) => i.status === "unpaid");
    const sent = await safeSend({ to: order.email, ...suspendedEmail(order, unpaid) });
    notes.push(sent ? "Suspension notice emailed to the client." : "Suspension email failed.");
  }
  if (status === "cancelled") {
    await db.update("invoices", `order_id=${eq(orderId)}&status=eq.unpaid`, { status: "cancelled" });
    notes.push("Unpaid invoices cancelled, reminders stopped.");
  }
  return { order: await getOrder(orderId), notes };
}

export async function resendInvoice(invoiceId) {
  const inv = (await db.select("invoices", `id=${eq(invoiceId)}`))[0];
  if (!inv || inv.status !== "unpaid") throw new Error("Only unpaid invoices can be resent.");
  const order = await getOrder(inv.order_id);
  await sendEmail({ to: order.email, ...invoiceEmail(order, inv) });
}

// Bills the next month of SEO / marketing packages for orders whose clock has come round.
export async function runMonthlyBilling() {
  const now = new Date().toISOString();
  const due = await db.select("orders",
    `select=*&next_bill_at=lte.${encodeURIComponent(now)}&status=in.(in_progress,completed)&limit=200`);
  const out = [];
  for (const order of due) {
    if (order.months_billed >= order.months_total) {
      await db.update("orders", `id=${eq(order.id)}`, { next_bill_at: null });
      continue;
    }
    const month = order.months_billed + 1;
    const active = (order.monthly_plan || []).filter((m) => m.months >= month);
    const amount = active.reduce((s, m) => s + m.price, 0);
    if (amount > 0) {
      const description = `Month ${month}: ` + active.map((m) => m.label).join(" + ");
      const inv = await newInvoice(order, "monthly", amount, { month, description });
      await safeSend({ to: order.email, ...invoiceEmail(order, inv) });
      out.push(`${inv.number} ${description}`);
    }
    await db.update("orders", `id=${eq(order.id)}`, {
      months_billed: month,
      next_bill_at: month < order.months_total ? new Date(Date.parse(order.next_bill_at) + MONTH_MS).toISOString() : null
    });
  }
  return out;
}

export async function runReminders() {
  const cutoff = new Date(Date.now() - REMINDER_GAP_HOURS * 3600e3).toISOString();
  const due = await db.select("invoices",
    `select=*,orders(*)&status=eq.unpaid&last_sent_at=lt.${encodeURIComponent(cutoff)}&order=created_at.asc&limit=200`);
  const out = [];
  for (const inv of due) {
    const order = inv.orders;
    if (!order || order.status === "cancelled") continue;
    if (inv.reminders_sent >= inv.max_reminders) continue;
    const n = inv.reminders_sent + 1;
    const ok = await safeSend({ to: order.email, ...invoiceEmail(order, inv, n, inv.max_reminders) });
    if (ok) {
      await db.update("invoices", `id=${eq(inv.id)}`, { reminders_sent: n, last_sent_at: new Date().toISOString() });
      out.push(`${inv.number} reminder ${n}/${inv.max_reminders}`);
    }
  }
  return out;
}
