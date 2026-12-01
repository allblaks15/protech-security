// Paystack webhook. Set this URL in Paystack > Settings > API Keys & Webhooks:
//   https://pro-tech.co.ke/api/paystack-webhook
// The payload is never trusted: the reference is re-verified with Paystack before anything is marked paid.
import { readJson } from "../lib/http.js";
import { confirmReference } from "../lib/confirm.js";

export default async function handler(req, res) {
  if (req.method !== "POST") { res.statusCode = 405; return res.end(); }
  const event = await readJson(req);
  if (event?.event === "charge.success" && event.data?.reference) {
    try { await confirmReference(String(event.data.reference)); } catch (e) { console.error(e); }
  }
  res.statusCode = 200;
  res.end("ok");
}
