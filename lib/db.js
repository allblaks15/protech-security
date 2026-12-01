// Minimal Supabase (PostgREST) client using the service role key. Server-side only.
import { env } from "./env.js";

function headers(extra = {}) {
  const key = env("SUPABASE_SERVICE_ROLE_KEY");
  return { apikey: key, Authorization: `Bearer ${key}`, "Content-Type": "application/json", ...extra };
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
    headers: { apikey: env("SUPABASE_SERVICE_ROLE_KEY"), "Content-Type": "application/json" },
    body: JSON.stringify({ email, password })
  });
  if (!res.ok) return null;
  return res.json();
}

export async function authUser(token) {
  const res = await fetch(`${env("SUPABASE_URL").replace(/\/$/, "")}/auth/v1/user`, {
    headers: { apikey: env("SUPABASE_SERVICE_ROLE_KEY"), Authorization: `Bearer ${token}` }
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
