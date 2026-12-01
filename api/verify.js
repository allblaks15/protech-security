import { send, needConfig } from "../lib/http.js";
import { confirmReference } from "../lib/confirm.js";

export default async function handler(req, res) {
  if (needConfig(res, "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY", "PAYSTACK_SECRET_KEY")) return;
  const ref = new URL(req.url, "http://x").searchParams.get("reference") || "";
  if (!/^[A-Za-z0-9._=-]{6,100}$/.test(ref)) return send(res, 400, { ok: false, status: "invalid" });
  try {
    return send(res, 200, await confirmReference(ref));
  } catch (e) {
    console.error(e);
    return send(res, 200, { ok: false, status: "error" });
  }
}
