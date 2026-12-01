import { send, needConfig, requireStaff } from "../../lib/http.js";
import { db } from "../../lib/db.js";

export default async function handler(req, res) {
  if (needConfig(res, "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY")) return;
  const staff = await requireStaff(req, res);
  if (!staff) return;
  const status = new URL(req.url, "http://x").searchParams.get("status");
  const filter = status && /^[a-z_]+$/.test(status) ? `&status=eq.${status}` : "";
  const orders = await db.select("orders", `select=*,invoices(*)&order=created_at.desc&limit=300${filter}`);
  return send(res, 200, { orders, role: staff.role, email: staff.email });
}
