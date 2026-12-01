import { send, readJson, needConfig } from "../lib/http.js";
import { createOrder } from "../lib/billing.js";
import { startPayment } from "../lib/checkout.js";

export default async function handler(req, res) {
  if (req.method !== "POST") return send(res, 405, { error: "POST only" });
  if (needConfig(res, "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY", "PAYSTACK_SECRET_KEY")) return;
  const body = await readJson(req);
  if (body.website_url) return send(res, 400, { error: "Rejected" }); // honeypot field
  let created;
  try {
    created = await createOrder(body);
  } catch (e) {
    const userError = !/Database error/.test(e.message);
    console.error(e);
    return send(res, userError ? 400 : 500, {
      error: userError ? e.message : "We could not save your order. Please call or WhatsApp 0725 310 112."
    });
  }
  const base = { ref: created.order.ref, invoice: created.invoice.number, amount: created.invoice.amount };
  try {
    return send(res, 200, { ...base, payUrl: await startPayment(created.order, created.invoice) });
  } catch (e) {
    console.error(e);
    return send(res, 200, { ...base, payUrl: null,
      warning: "Your order is saved and the invoice is in your email, but the payment page did not open. Use the Pay button in the email or call us." });
  }
}
