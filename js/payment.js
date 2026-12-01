/* Shows the result after Paystack redirects back to /payment?reference=... */
(function () {
  "use strict";
  var box = document.getElementById("pay-result");
  var q = new URLSearchParams(location.search);
  var ref = q.get("reference") || q.get("trxref");
  var kes = function (n) { return "KES " + Number(n).toLocaleString("en-KE"); };
  function show(kind, icon, title, text, actions) {
    box.innerHTML = '<div class="big ' + kind + '">' + icon + "</div><h1></h1><p class=\"lede\"></p>" + (actions || "");
    box.querySelector("h1").textContent = title;
    box.querySelector("p").textContent = text;
  }
  var home = '<p><a class="btn btn-green" href="/">Back to home</a> <a class="btn btn-outline" href="https://wa.me/254725310112" target="_blank" rel="noopener">WhatsApp us</a></p>';
  var st = q.get("status");
  if (st === "already") return show("ok", "&#10003;", "This invoice is already paid", "Thank you. There is nothing more to pay on this invoice.", home);
  if (st === "invalid") return show("err", "!", "This payment link isn't valid", "The link may be old or the invoice was cancelled. Please contact us and we'll help.", home);
  if (st === "error") return show("err", "!", "We couldn't open the payment page", "Please try the link again in a minute, or call 0725 310 112.", home);
  if (!ref) return show("err", "!", "No payment found", "If you have just paid, check your email for a receipt or contact us.", home);

  var tries = 0;
  (function check() {
    fetch("/api/verify?reference=" + encodeURIComponent(ref)).then(function (r) { return r.json(); }).then(function (r) {
      if (r.ok) {
        if (typeof window.gtag === "function") window.gtag("event", "purchase", { transaction_id: ref, value: r.amount, currency: "KES" });
        var what = r.kind === "deposit" ? "your 80% deposit" : r.kind === "balance" ? "your balance" : "your payment";
        return show("ok", "&#10003;", "Payment received. Thank you!",
          "We've received " + what + " of " + kes(r.amount) + " for order " + (r.order || "") + ". A receipt is on its way to your email, and our team will contact you shortly to get started.", home);
      }
      if ((r.status === "ongoing" || r.status === "pending" || r.status === "error") && tries++ < 6) return setTimeout(check, 4000);
      show("err", "!", "Payment not completed", "We couldn't confirm this payment. If money left your M-Pesa or card, contact us with reference " + ref + ". Otherwise use the Pay button in your invoice email to try again.", home);
    }).catch(function () { if (tries++ < 6) setTimeout(check, 4000); });
  })();
})();
