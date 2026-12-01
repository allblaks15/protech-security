// Yes/no status of each part of the order system. Never returns keys or data.
import { db, serviceKey } from "../lib/db.js";
import { env } from "../lib/env.js";

async function tableOk(t) {
  try { await db.select(t, "select=*&limit=0"); return true; } catch { return false; }
}

export default async function handler(req, res) {
  const out = {
    database_keys: Boolean(env("SUPABASE_URL") && serviceKey()),
    paystack_key: Boolean(env("PAYSTACK_SECRET_KEY")),
    email_key: Boolean(env("SMTP_HOST") || env("RESEND_API_KEY")),
    email_via: env("SMTP_HOST") ? "smtp" : env("RESEND_API_KEY") ? "resend" : "none",
    cron_secret: Boolean(env("CRON_SECRET"))
  };
  if (out.database_keys) {
    out.tables = { orders: await tableOk("orders"), invoices: await tableOk("invoices"), staff: await tableOk("staff") };
    try {
      const r = await fetch(`${env("SUPABASE_URL").replace(/\/$/, "")}/auth/v1/settings`, { headers: { apikey: serviceKey() } });
      out.auth = r.ok;
    } catch { out.auth = false; }
  }
  if (out.paystack_key) {
    try {
      const r = await fetch("https://api.paystack.co/balance", { headers: { Authorization: `Bearer ${env("PAYSTACK_SECRET_KEY")}` } });
      out.paystack_ok = r.ok;
    } catch { out.paystack_ok = false; }
  }
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(out));
}
