/* Protech Digital order calculator + checkout. Totals are recalculated on the server before payment. */
(function () {
  "use strict";
  var form = document.getElementById("order-form");
  if (!form) return;
  var P = null;
  var params = new URLSearchParams(location.search);
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var kes = function (n) { return "KES " + Number(n).toLocaleString("en-KE"); };
  var esc = function (s) { var d = document.createElement("div"); d.textContent = s; return d.innerHTML; };

  function radioCards(container, name, items, period, def) {
    container.innerHTML = items.map(function (it, i) {
      var feats = (it.features || []).map(function (f) { return "<li>" + esc(f) + "</li>"; }).join("");
      var price = it.price ? kes(it.price) + (period ? " / " + period : "") : "Free";
      return '<label class="opt"><input type="radio" name="' + name + '" value="' + it.id + '"' + (it.popular ? " data-popular" : "") + ">" +
        '<span class="box"><strong>' + esc(it.label) + (it.popular ? '<span class="tag">Popular</span>' : "") + '</strong><span class="p">' + price + "</span>" +
        (feats ? "<ul>" + feats + "</ul>" : "") + "</span></label>";
    }).join("");
    var pre = params.get(name);
    var pick = (pre && container.querySelector('input[value="' + CSS.escape(pre) + '"]')) || (def && container.querySelector('input[value="' + def + '"]')) || container.querySelector("input[data-popular]") || container.querySelector("input");
    if (pick) pick.checked = true;
  }
  function styleCards(container) {
    container.innerHTML = P.styles.map(function (st) {
      return '<label class="opt style-opt"><input type="radio" name="style" value="' + st.id + '">' +
        '<span class="box"><span class="slideshow" data-base="images/templates/' + st.id + '" data-count="9" data-hold="2400"><img src="images/templates/' + st.id + '-1.webp" width="478" height="358" alt="' + esc(st.label) + ' website example" loading="lazy" decoding="async"></span>' +
        "<strong>" + esc(st.label) + "</strong><span>" + esc(st.desc) + "</span></span></label>";
    }).join("");
    var pre = params.get("style") || (params.get("design") === "ecommerce" ? "shop" : "");
    if (pre) setRadio("style", pre);
    if (window.startSlides) window.startSlides(container);
  }
  function monthsSeg(container, code) {
    container.innerHTML = P.durations.map(function (m, i) {
      return '<label><input type="radio" name="' + code + 'Months" value="' + m + '"' + (i === 0 ? " checked" : "") + "><span>" + m + " month" + (m > 1 ? "s" : "") + "</span></label>";
    }).join("");
    var pre = params.get(code + "Months");
    var el = pre && container.querySelector('input[value="' + CSS.escape(pre) + '"]');
    if (el) el.checked = true;
  }

  function chips(container, name, list) {
    var pre = (params.get(name) || "").split(",");
    container.innerHTML = list.map(function (x) {
      return '<label class="chip"><input type="checkbox" name="' + name + '" value="' + x.id + '"' + (pre.indexOf(x.id) >= 0 ? " checked" : "") + "><span>" + esc(x.label) + "</span></label>";
    }).join("");
  }
  function checked(name) { return $$('input[name="' + name + '"]:checked').map(function (el) { return el.value; }); }
  function labels(list, ids) { return list.filter(function (x) { return ids.indexOf(x.id) >= 0; }).map(function (x) { return x.label; }); }
  // Limit platforms to what the chosen marketing package covers
  function platformLimit() {
    var pkg = P && find(P.monthly.marketing.packages, val("marketing"));
    var max = pkg ? pkg.platforms : 0, boxes = $$('input[name="marketingPlatforms"]');
    var on = boxes.filter(function (b) { return b.checked; });
    if (on.length > max) { on.slice(max).forEach(function (b) { b.checked = false; }); }
    var n = Math.min(on.length, max);
    boxes.forEach(function (b) { b.disabled = !b.checked && n >= max; });
    var el = $("#plat-limit"); if (el && pkg) el.textContent = "(" + n + " of " + max + " chosen with " + pkg.label + ")";
  }

  function tld(d) { return /\.co\.ke$/.test(d) ? "co.ke" : /\.com$/.test(d) ? "com" : null; }
  function cleanDomain(d) { return String(d || "").toLowerCase().trim().replace(/^https?:\/\//, "").replace(/^www\./, "").replace(/\/.*$/, ""); }
  function val(name) { var el = form.querySelector('input[name="' + name + '"]:checked'); return el ? el.value : ""; }
  function wants(v) {
    if (v === "website") return (val("hosting") || "none") !== "none" || (val("design") || "none") !== "none";
    return val(v === "seo" ? "wantSeo" : "wantMarketing") === "yes";
  }
  function setRadio(name, value) { var el = form.querySelector('input[name="' + name + '"][value="' + value + '"]'); if (el) el.checked = true; }
  function find(list, id) { return list.filter(function (x) { return x.id === id; })[0]; }

  function selection() {
    return {
      website: wants("website"),
      domain: cleanDomain($("#domain").value),
      domainOption: val("domainOption") === "own" ? "own" : "register",
      hosting: val("hosting"), design: val("design"), style: val("design") === "none" ? "" : val("style"),
      seo: wants("seo") ? val("seo") : "", seoMonths: val("seoMonths"),
      marketing: wants("marketing") ? val("marketing") : "", marketingMonths: val("marketingMonths"),
      marketingPlatforms: checked("marketingPlatforms"), marketingGoals: checked("marketingGoals")
    };
  }

  function calc(sel) {
    var items = [], web = 0, err = null, first = 0, monthly = 0;
    if (sel.website) {
      var hint = $("#domain-hint");
      var d = sel.domain, t = tld(d);
      if (!d) { err = "Type the domain name you want."; hint.className = "domain-hint"; }
      else if (!/^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(d)) { err = "That domain doesn't look right."; hint.className = "domain-hint err"; hint.textContent = "Use letters, numbers and dashes, for example mybusiness.co.ke"; }
      else if (sel.domainOption === "own") { items.push([d + " (your own domain)", 0]); hint.className = "domain-hint ok"; hint.textContent = "Great, we'll connect " + d + " to your new website."; }
      else if (!t) { err = "We register .co.ke and .com domains."; hint.className = "domain-hint err"; hint.textContent = "We register .co.ke and .com domains. Try " + d.split(".")[0] + ".co.ke or " + d.split(".")[0] + ".com"; }
      else { var dm = find(P.domains, t); items.push([dm.label + ": " + d, dm.price]); hint.className = "domain-hint ok"; hint.textContent = d + " is " + kes(dm.price) + " a year. We'll confirm it's available before registering."; }
      var h = find(P.hosting, sel.hosting); if (h && h.price) items.push([h.label + " (1 year)", h.price]);
      var ds = find(P.design, sel.design);
      if (ds && ds.price) {
        items.push([ds.label + " design & build", ds.price]);
        var st = find(P.styles, sel.style);
        if (st) items.push(["Website style: " + st.label, 0, "Included"]);
        else err = err || "Choose the look you want for your website.";
      }
      web = items.reduce(function (s, i) { return s + i[1]; }, 0);
    }
    ["seo", "marketing"].forEach(function (code) {
      if (!sel[code]) return;
      var pkg = find(P.monthly[code].packages, sel[code]); if (!pkg) return;
      var m = Number(sel[code + "Months"]) || 1;
      var extra = "";
      if (code === "marketing") {
        var pl = labels(P.monthly.marketing.platforms, sel.marketingPlatforms), gl = labels(P.monthly.marketing.goals, sel.marketingGoals);
        if (!pl.length) err = err || "Choose at least one platform for digital marketing.";
        else if (!gl.length) err = err || "Choose at least one digital marketing goal.";
        extra = (pl.length ? " · " + pl.join(", ") : "") + (gl.length ? " · Goals: " + gl.join(", ") : "");
      }
      items.push([pkg.label + ": " + m + " month" + (m > 1 ? "s" : "") + " x " + kes(pkg.price) + extra, pkg.price * m]);
      first += pkg.price; monthly += pkg.price * m;
    });
    var total = web + monthly;
    var deposit = Math.round(web * P.depositPercent / 100);
    return { items: items, total: total, web: web, first: first, deposit: deposit, err: err };
  }

  function render() {
    platformLimit();
    $("#box-seo").hidden = !wants("seo");
    $("#box-marketing").hidden = !wants("marketing");
    $("#box-domain").hidden = !wants("website");
    $("#web-free").hidden = val("design") === "none";
    $("#style-pick").hidden = val("design") === "none";
    var demo = { shop: "shop", construction: "construction" }[val("style")] || "clinic", box = $("#seo-demo");
    if (box && box.getAttribute("data-k") !== demo && wants("seo")) {
      box.setAttribute("data-k", demo);
      box.innerHTML = '<div class="slideshow seo-demo" data-base="images/seo/' + demo + '" data-count="6" data-hold="3000"><img src="images/seo/' + demo + '-1.webp" width="508" height="503" alt="How SEO brings customers to your website, step by step" decoding="async"></div>';
      if (window.startSlides) window.startSlides(box);
    }
    $("#domain-label").textContent = val("domainOption") === "own" ? "Your domain name" : "Domain name you want us to buy";
    var sel = selection(), c = calc(sel);
    var body = $("#sum-body"), block = $("#pay-block");
    if (!c.items.length) { body.innerHTML = '<p class="empty">Choose a service to see your total.</p>'; block.hidden = true; return; }
    var html = "<ul>" + c.items.map(function (i) { return "<li><span>" + esc(i[0]) + "</span><b>" + (i[1] ? kes(i[1]) : i[2] || "Free") + "</b></li>"; }).join("") + "</ul>";
    html += '<div class="tot"><span>Total</span><span>' + kes(c.total) + "</span></div>";
    if (sel.website) html += '<ul class="free"><li>&#10003; FREE M-Pesa integration</li><li>&#10003; FREE WhatsApp &amp; call integration</li><li>&#10003; FREE 1 month Google Ads</li></ul>';
    if (sel.seo || sel.marketing) html += '<ul class="free"><li>&#10003; Monthly reports included</li></ul>';
    body.innerHTML = html;
    block.hidden = false;
    var opts = $("#pay-opts");
    opts.hidden = !c.web;
    var option = c.web ? val("payOption") : "full";
    $("#dep-txt").textContent = kes(c.deposit + c.first) + " now" + (c.first ? " (80% of website + first month)" : "") + ", 20% when done";
    $("#full-txt").textContent = kes(c.web + c.first) + " now" + (c.first ? " (website + first month)" : "");
    var now = option === "deposit" ? c.deposit + c.first : c.web + c.first;
    var later = [];
    if (option === "deposit" && c.web) later.push(kes(c.web - c.deposit) + " balance when your website is complete");
    if (c.total - c.web - c.first > 0) later.push(kes(c.total - c.web - c.first) + " in monthly invoices every 30 days");
    $("#pay-now").textContent = kes(now);
    $("#pay-later").textContent = later.length ? "Later: " + later.join("; ") : "";
    $("#pay-btn").textContent = "Pay " + kes(now) + " securely";
  }

  function status(type, msg) { var s = $("#order-status"); s.className = "form-status " + type; s.textContent = msg; }

  function fallbackEmail(payload, c) {
    // If the payment system is not switched on yet, still capture the order by email.
    var lines = c.items.map(function (i) { return i[0] + ": " + kes(i[1]); }).join("\n");
    return fetch("https://formsubmit.co/ajax/hello@pro-tech.co.ke", {
      method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ _subject: "New online order (payment system offline)", Name: payload.name, email: payload.email, Phone: payload.phone,
        Business: payload.business, Order: lines, Total: kes(c.total), "Payment option": payload.payOption, Notes: payload.notes, _template: "box" })
    });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var sel = selection(), c = calc(sel);
    if (!c.items.length || !c.total) return status("err", "Choose at least one service: hosting, a website, SEO or digital marketing.");
    if (c.err) { status("err", c.err); if (/domain/i.test(c.err)) $("#domain").focus(); else if (/look/i.test(c.err)) $("#style-pick").scrollIntoView({ behavior: "smooth", block: "center" }); return; }
    var req = ["#name", "#email", "#phone"];
    for (var i = 0; i < req.length; i++) { var el = $(req[i]); if (!el.checkValidity() || !el.value.trim()) { el.reportValidity(); el.focus(); return; } }
    var payload = {
      name: $("#name").value, email: $("#email").value, phone: $("#phone").value, business: $("#business").value, notes: $("#notes").value,
      website_url: form.querySelector('[name="website_url"]').value,
      payOption: c.web ? val("payOption") : "full", selection: sel
    };
    var btn = $("#pay-btn"); btn.disabled = true; btn.textContent = "Creating your invoice…"; status("", "");
    fetch("/api/orders", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
      .then(function (r) { return r.json().then(function (b) { return { code: r.status, body: b }; }); })
      .then(function (r) {
        if (r.code === 503) {
          return fallbackEmail(payload, c).then(function () {
            status("ok", "Order received! We'll email your invoice and call you shortly on " + payload.phone + ".");
            btn.textContent = "Order sent";
          });
        }
        if (r.code !== 200) throw new Error(r.body.error || "Something went wrong.");
        if (typeof window.gtag === "function") window.gtag("event", "begin_checkout", { value: r.body.amount, currency: "KES" });
        if (r.body.payUrl) { btn.textContent = "Opening secure payment…"; location.href = r.body.payUrl; return; }
        status("ok", "Order " + r.body.ref + " saved. " + (r.body.warning || ""));
        btn.textContent = "Order saved";
      })
      .catch(function (err) { status("err", err.message + " You can also call or WhatsApp 0725 310 112."); btn.disabled = false; render(); });
  });

  fetch("/api/pricing").then(function (r) { return r.json(); }).then(function (pricing) {
    P = pricing;
    var serviceOnly = (params.get("seo") || params.get("marketing")) && !(params.get("website") || params.get("design") || params.get("hosting"));
    radioCards(form.querySelector('[data-group="hosting"]'), "hosting", P.hosting, "year", serviceOnly ? "none" : "starter");
    radioCards(form.querySelector('[data-group="design"]'), "design", P.design, "", serviceOnly ? "none" : "");
    radioCards(form.querySelector('[data-group="seo"]'), "seo", P.monthly.seo.packages, "month");
    radioCards(form.querySelector('[data-group="marketing"]'), "marketing", P.monthly.marketing.packages, "month");
    styleCards(form.querySelector("[data-styles]"));
    monthsSeg(form.querySelector('[data-months="seo"]'), "seo");
    monthsSeg(form.querySelector('[data-months="marketing"]'), "marketing");
    chips(form.querySelector('[data-chips="marketingPlatforms"]'), "marketingPlatforms", P.monthly.marketing.platforms);
    chips(form.querySelector('[data-chips="marketingGoals"]'), "marketingGoals", P.monthly.marketing.goals);
    if (params.get("seo")) setRadio("wantSeo", "yes");
    if (params.get("marketing")) setRadio("wantMarketing", "yes");
    if (params.get("domainOption") === "own") setRadio("domainOption", "own");
    if (params.get("domain")) $("#domain").value = params.get("domain");
    try {
      var qo = JSON.parse(sessionStorage.getItem("qo") || "{}");
      ["name", "phone", "email"].forEach(function (k) { if (qo[k] && !$("#" + k).value) $("#" + k).value = qo[k]; });
    } catch (e) {}
    form.addEventListener("input", render);
    form.addEventListener("change", render);
    render();
  }).catch(function () { status("err", "Prices didn't load. Please refresh, or call 0725 310 112."); });
})();
