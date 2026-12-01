import { env } from "./env.js";

async function ps(path, init = {}) {
  const res = await fetch(`https://api.paystack.co${path}`, {
    ...init,
    headers: { Authorization: `Bearer ${env("PAYSTACK_SECRET_KEY")}`, "Content-Type": "application/json" }
  });
  const body = await res.json();
  if (!res.ok || !body.status) throw new Error(body.message || "Paystack error");
  return body.data;
}

// amount in KES; Paystack expects the lowest unit (cents)
export const initialize = ({ email, amount, reference, callback_url, metadata }) =>
  ps("/transaction/initialize", {
    method: "POST",
    body: JSON.stringify({ email, amount: Math.round(amount * 100), currency: "KES", reference, callback_url, metadata })
  });

export const verify = (reference) => ps(`/transaction/verify/${encodeURIComponent(reference)}`);
