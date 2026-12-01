import { verify } from "./paystack.js";
import { db, eq } from "./db.js";
import { markInvoicePaid } from "./billing.js";

// Verifies a Paystack reference with Paystack itself and marks the invoice paid if it checks out.
export async function confirmReference(reference) {
  const tx = await verify(reference);
  if (tx.status !== "success") return { ok: false, status: tx.status };
  const invoiceId = tx.metadata?.invoice_id;
  const inv = invoiceId && (await db.select("invoices", `select=*,orders(ref)&id=${eq(invoiceId)}`))[0];
  if (!inv) return { ok: false, status: "unknown_invoice" };
  if (tx.currency !== "KES" || tx.amount < Math.round(Number(inv.amount) * 100)) return { ok: false, status: "amount_mismatch" };
  await markInvoicePaid(inv.id, { source: "paystack", reference });
  return { ok: true, amount: Number(inv.amount), invoice: inv.number, order: inv.orders?.ref, kind: inv.kind };
}
