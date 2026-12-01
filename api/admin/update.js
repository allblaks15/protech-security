import { send, readJson, needConfig, requireStaff } from "../../lib/http.js";
import { markInvoicePaid, setOrderStatus, resendInvoice } from "../../lib/billing.js";

export default async function handler(req, res) {
  if (req.method !== "POST") return send(res, 405, { error: "POST only" });
  if (needConfig(res, "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY")) return;
  const staff = await requireStaff(req, res);
  if (!staff) return;
  const b = await readJson(req);
  try {
    if (b.action === "mark_paid") {
      const r = await markInvoicePaid(String(b.invoice_id), { source: `manual:${staff.email}` });
      return send(res, 200, { notes: [r.changed ? "Invoice marked paid. Receipt emailed to the client." : "That invoice was already paid."] });
    }
    if (b.action === "set_status") {
      const r = await setOrderStatus(String(b.order_id), String(b.status));
      return send(res, 200, { notes: r.notes?.length ? r.notes : ["Status updated."] });
    }
    if (b.action === "resend") {
      await resendInvoice(String(b.invoice_id));
      return send(res, 200, { notes: ["Invoice emailed again."] });
    }
    return send(res, 400, { error: "Unknown action" });
  } catch (e) {
    console.error(e);
    return send(res, 400, { error: e.message });
  }
}
