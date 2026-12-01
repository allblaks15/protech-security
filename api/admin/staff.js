// Admin only: list, add and remove editors / admins.
import { send, readJson, needConfig, requireStaff } from "../../lib/http.js";
import { db, eq, authCreateUser } from "../../lib/db.js";

export default async function handler(req, res) {
  if (needConfig(res, "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY")) return;
  const staff = await requireStaff(req, res, ["admin"]);
  if (!staff) return;
  if (req.method === "GET") return send(res, 200, { staff: await db.select("staff", "select=*&order=created_at.asc") });

  const b = await readJson(req);
  const email = String(b.email || "").trim().toLowerCase();
  if (b.action === "remove") {
    await db.remove("staff", `email=${eq(email)}`);
    return send(res, 200, { notes: [`${email} removed.`] });
  }
  const role = b.role === "admin" ? "admin" : "editor";
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return send(res, 400, { error: "Enter a valid email." });
  if (String(b.password || "").length < 8) return send(res, 400, { error: "Password must be at least 8 characters." });
  try {
    await authCreateUser(email, String(b.password));
  } catch (e) {
    if (!/already/i.test(e.message)) return send(res, 400, { error: e.message });
  }
  const existing = await db.select("staff", `email=${eq(email)}`);
  if (existing.length) await db.update("staff", `email=${eq(email)}`, { role });
  else await db.insert("staff", { email, role });
  return send(res, 200, { notes: [`${email} can now log in as ${role}.`] });
}
