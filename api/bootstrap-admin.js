// ONE-TIME: creates the first admin login (only for emails listed in ADMIN_EMAILS). Removed after use.
import { readJson, send } from "../lib/http.js";
import { authCreateUser } from "../lib/db.js";
import { env } from "../lib/env.js";

export default async function handler(req, res) {
  const token = env("BOOTSTRAP_TOKEN");
  if (req.method !== "POST" || !token || req.headers.authorization !== `Bearer ${token}`) return send(res, 401, { error: "no" });
  const { email, password } = await readJson(req);
  const admins = env("ADMIN_EMAILS").toLowerCase().split(",").map((s) => s.trim());
  if (!admins.includes(String(email || "").toLowerCase())) return send(res, 400, { error: "not an admin email" });
  try {
    await authCreateUser(String(email).toLowerCase(), String(password || ""));
    return send(res, 200, { ok: true });
  } catch (e) {
    return send(res, 400, { error: e.message });
  }
}
