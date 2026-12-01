// Pay link used in invoice emails: /api/pay?i=<invoice token>  ->  Paystack checkout
import { db, eq } from "../lib/db.js";
import { getOrder } from "../lib/billing.js";
import { startPayment } from "../lib/checkout.js";
import { SITE_URL, missing } from "../lib/env.js";

function redirect(res, url) {
  res.statusCode = 302;
  res.setHeader("Location", url);
  res.setHeader("Cache-Control", "no-store");
  res.end();
}

export default async function handler(req, res) {
  const token = new URL(req.url, "http://x").searchParams.get("i") || "";
  if (missing("SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY", "PAYSTACK_SECRET_KEY").length || !/^[a-f0-9]{40}$/.test(token))
    return redirect(res, `${SITE_URL()}/payment?status=invalid`);
  try {
    const inv = (await db.select("invoices", `token=${eq(token)}`))[0];
    if (!inv) return redirect(res, `${SITE_URL()}/payment?status=invalid`);
    if (inv.status === "paid") return redirect(res, `${SITE_URL()}/payment?status=already`);
    if (inv.status !== "unpaid") return redirect(res, `${SITE_URL()}/payment?status=invalid`);
    const order = await getOrder(inv.order_id);
    return redirect(res, await startPayment(order, inv));
  } catch (e) {
    console.error(e);
    return redirect(res, `${SITE_URL()}/payment?status=error`);
  }
}
