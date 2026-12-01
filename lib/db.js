// Minimal Supabase (PostgREST) client using the service role key. Server-side only.
import { env } from "./env.js";

// Works with legacy JWT service_role keys (eyJ...) and new secret keys (sb_secret_...).
// New-style keys go in the apikey header only; they are not JWTs, so no Bearer header.
export function serviceKey() {
  return env("SUPABASE_SERVICE_ROLE_KEY") || env("SUPABASE_SECRET_KEY");
}
function headers(extra = {}) {
  const key = serviceKey();
  const h = { apikey: key, "Content-Type": "application/json", ...extra };
  if (key.startsWith("eyJ")) h.Authorization = `Bearer ${key}`;
  return h;
}
const base = () => `${env("SUPABASE_URL").replace(/\/$/, "")}/rest/v1`;

async function call(method, path, body, prefer) {
  const res = await fetch(`${base()}/${path}`, {
    method,
    headers: headers(prefer ? { Prefer: prefer } : {}),
    body: body === undefined ? undefined : JSON.stringify(body)
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`Database error ${res.status}: ${text}`);
  return text ? JSON.parse(text) : null;
}

export const db = {
  select: (table, query = "") => call("GET", `${table}?${query}`),
  insert: async (table, row) => (await call("POST", table, row, "return=representation"))[0],
  update: async (table, query, patch) => call("PATCH", `${table}?${query}`, patch, "return=representation"),
  remove: (table, query) => call("DELETE", `${table}?${query}`)
};

export const eq = (v) => `eq.${encodeURIComponent(v)}`;

// Supabase Auth
export async function authPasswordLogin(email, password) {
  const res = await fetch(`${env("SUPABASE_URL").replace(/\/$/, "")}/auth/v1/token?grant_type=password`, {
    method: "POST",
    headers: { apikey: serviceKey(), "Content-Type": "application/json" },
    body: JSON.stringify({ email, password })
  });
  if (!res.ok) return null;
  return res.json();
}

export async function authUser(token) {
  const res = await fetch(`${env("SUPABASE_URL").replace(/\/$/, "")}/auth/v1/user`, {
    headers: { apikey: serviceKey(), Authorization: `Bearer ${token}` }
  });
  if (!res.ok) return null;
  return res.json();
}

export async function authCreateUser(email, password) {
  const res = await fetch(`${env("SUPABASE_URL").replace(/\/$/, "")}/auth/v1/admin/users`, {
    method: "POST",
    headers: headers(),
    body: JSON.stringify({ email, password, email_confirm: true })
  });
  const body = await res.json();
  if (!res.ok) throw new Error(body.msg || body.message || "Could not create user");
  return body;
}
