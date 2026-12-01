// Runs daily (vercel.json "crons"). Bills the next month of monthly packages, then sends
// invoice reminders every 2 days: up to 6 for first/monthly invoices, up to 5 for balances.
import { send } from "../../lib/http.js";
import { runMonthlyBilling, runReminders } from "../../lib/billing.js";
import { env, missing } from "../../lib/env.js";

export default async function handler(req, res) {
  const secret = env("CRON_SECRET");
  if (!secret || req.headers.authorization !== `Bearer ${secret}`) return send(res, 401, { error: "unauthorised" });
  if (missing("SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY").length) return send(res, 200, { skipped: "not configured" });
  const billed = await runMonthlyBilling();
  const reminded = await runReminders();
  return send(res, 200, { billed, reminded });
}
