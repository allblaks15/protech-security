import { send, readJson, needConfig, requireStaff } from "../../lib/http.js";
import { authPasswordLogin } from "../../lib/db.js";

export default async function handler(req, res) {
  if (req.method !== "POST") return send(res, 405, { error: "POST only" });
  if (needConfig(res, "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY")) return;
  const { email, password } = await readJson(req);
  const session = await authPasswordLogin(String(email || "").trim(), String(password || ""));
  if (!session?.access_token) return send(res, 401, { error: "Wrong email or password." });
  // The role is checked again on every request made with this token.
  req.headers.authorization = `Bearer ${session.access_token}`;
  const staff = await requireStaff(req, res);
  if (!staff) return;
  return send(res, 200, { token: session.access_token, expires_in: session.expires_in, role: staff.role, email: staff.email });
}
