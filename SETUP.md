# Protech Digital: switching on the order system

The website is live. Orders, payments and invoice emails need three accounts connected.
Until then, orders placed on the site are emailed to hello@pro-tech.co.ke via FormSubmit.

Already set in Vercel (Project > Settings > Environment Variables):
`PAYSTACK_SECRET_KEY`, `SITE_URL`, `ADMIN_EMAIL`, `ADMIN_EMAILS`, `EMAIL_FROM`, `CRON_SECRET`.

## 1. Supabase (database and staff logins)
1. Create a free project at supabase.com.
2. SQL Editor > New query > paste `supabase/migrations/20261201000000_order_system.sql` > Run (not needed if the GitHub integration has deployed it).
3. Authentication > Users > Add user: `info@pro-tech.co.ke` with a strong password. This is the admin login.
4. Project Settings > API: copy the Project URL and the `service_role` key into Vercel as
   `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`.

## 2. Resend (invoice and reminder emails)
1. Create an account at resend.com, add the domain `pro-tech.co.ke` and add the DNS records it shows.
2. Create an API key and add it to Vercel as `RESEND_API_KEY`.

Or use your own mailbox instead of Resend: add `SMTP_HOST`, `SMTP_PORT` (465 or 587), `SMTP_USER` (info@pro-tech.co.ke) and `SMTP_PASS` to Vercel. SMTP is used whenever `SMTP_HOST` is set.

## 3. Paystack
Settings > API Keys & Webhooks > Live Webhook URL: `https://pro-tech.co.ke/api/paystack-webhook`

## 4. Redeploy
After adding variables: Vercel > Deployments > latest > Redeploy (or push any commit).

## Day to day
- Dashboard: https://pro-tech.co.ke/admin (admins can add editor logins at the bottom).
- Prices: edit `lib/pricing.js`, then run `python tools/build_site.py` and push.
- Order status emails:
  - Invoice paid (by Paystack or "Mark paid"): receipt to client.
  - Completed: 20% balance invoice sent (deposit orders), reminders every 2 days, up to 5; the last is a final notice.
  - Suspended: "your website hosting and email have been suspended" email.
  - Unpaid first invoices: reminders every 2 days, up to 6.
  - SEO / marketing packages: next month invoiced every 30 days until the chosen duration ends.
