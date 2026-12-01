import { initialize } from "./paystack.js";
import { SITE_URL } from "./env.js";

// Opens a Paystack checkout for one invoice and returns the URL to send the customer to.
export async function startPayment(order, invoice) {
  const data = await initialize({
    email: order.email,
    amount: Number(invoice.amount),
    reference: `${invoice.number}-${Date.now().toString(36)}`,
    callback_url: `${SITE_URL()}/payment`,
    metadata: {
      invoice_id: invoice.id,
      order_ref: order.ref,
      invoice_number: invoice.number,
      custom_fields: [{ display_name: "Order", variable_name: "order_ref", value: order.ref }]
    }
  });
  return data.authorization_url;
}
