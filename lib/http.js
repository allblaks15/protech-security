import { authUser, db, eq } from "./db.js";
import { env, missing } from "./env.js";

export function send(res, status, data) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(data));
}

export async function readJson(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") { try { return JSON.parse(req.body); } catch { return {}; } }
  let raw = "";
  for await (const chunk of req) raw += chunk;
  try { return JSON.parse(raw || "{}"); } catch { return {}; }
}

export function needConfig(res, ...names) {
  const m = missing(...names);
  if (m.length) {
    send(res, 503, { error: "The online order system is not switched on yet. Please call or WhatsApp us.", missing: m });
    return true;
  }
  return false;
}

// Returns { user, role } for a logged-in admin or editor, or sends 401/403 and returns null.
export async function requireStaff(req, res, roles = ["admin", "editor"]) {
  const token = (req.headers.authorization || "").replace(/^Bearer\s+/i, "");
  const user = token ? await authUser(token) : null;
  if (!user?.email) { send(res, 401, { error: "Please log in again." }); return null; }
  const email = user.email.toLowerCase();
  const admins = env("ADMIN_EMAILS").toLowerCase().split(",").map((s) => s.trim()).filter(Boolean);
  let role = admins.includes(email) ? "admin" : null;
  if (!role) {
    const rows = await db.select("staff", `select=role&email=${eq(email)}`);
    role = rows[0]?.role || null;
  }
  if (!role || !roles.includes(role)) { send(res, 403, { error: "You don't have access to this." }); return null; }
  return { user, role, email };
}
