/* Protech Digital staff dashboard (admins and editors). */
(function () {
  "use strict";
  var KEY = "pd_admin";
  var session = null;
  try { session = JSON.parse(sessionStorage.getItem(KEY) || "null"); } catch (e) {}
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var kes = function (n) { return "KES " + Number(n || 0).toLocaleString("en-KE"); };
  var esc = function (s) { var d = document.createElement("div"); d.textContent = s == null ? "" : String(s); return d.innerHTML; };
  var date = function (s) { return s ? new Date(s).toLocaleString("en-KE", { dateStyle: "medium", timeStyle: "short" }) : ""; };
  var STATUS = [["awaiting_payment", "Awaiting payment"], ["in_progress", "In progress"], ["completed", "Completed"], ["suspended", "Suspended"], ["cancelled", "Cancelled"]];
  var orders = [], filter = { q: "", status: "" };

  function toast(msg) {
    var t = document.createElement("div"); t.className = "toast"; t.textContent = msg; document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, 4500);
  }
  function api(path, body) {
    return fetch(path, {
      method: body ? "POST" : "GET",
      headers: { "Content-Type": "application/json", Authorization: "Bearer " + (session && session.token) },
      body: body ? JSON.stringify(body) : undefined
    }).then(function (r) {
      return r.json().then(function (b) {
        if (r.status === 401) { logout(); throw new Error("Session expired, please log in again."); }
        if (!r.ok) throw new Error(b.error || "Request failed");
        return b;
      });
    });
  }
  function logout() { sessionStorage.removeItem(KEY); session = null; $("#dash").hidden = true; $("#login-box").hidden = false; }

  $("#login-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var st = $("#login-status"); st.textContent = "";
    fetch("/api/admin/login", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: $("#l-email").value, password: $("#l-pass").value }) })
      .then(function (r) { return r.json().then(function (b) { if (!r.ok) throw new Error(b.error || "Login failed"); return b; }); })
      .then(function (b) { session = b; try { sessionStorage.setItem(KEY, JSON.stringify(b)); } catch (x) {} start(); })
      .catch(function (err) { st.textContent = err.message; });
  });

  function start() {
    $("#login-box").hidden = true;
    var d = $("#dash"); d.hidden = false;
    d.innerHTML =
      '<div class="toolbar" style="justify-content:space-between"><h1 style="margin:0;font-size:1.6rem">Orders</h1>' +
      '<span>' + esc(session.email) + ' (' + esc(session.role) + ') <button class="btn btn-outline sm" id="logout" type="button">Log out</button></span></div>' +
      '<div class="kpis" id="kpis"></div>' +
      '<div class="toolbar"><input id="f-q" type="search" placeholder="Search name, email, phone, order, domain"><select id="f-status"><option value="">All statuses</option>' +
      STATUS.map(function (s) { return '<option value="' + s[0] + '">' + s[1] + "</option>"; }).join("") +
      '</select><button class="btn btn-ink sm" id="refresh" type="button">Refresh</button></div>' +
      '<div id="list"></div>' + (session.role === "admin" ? '<div id="staff" style="margin-top:40px"></div>' : "");
    $("#logout").onclick = logout;
    $("#refresh").onclick = load;
    $("#f-q").oninput = function () { filter.q = this.value.toLowerCase(); draw(); };
    $("#f-status").onchange = function () { filter.status = this.value; draw(); };
    load();
    if (session.role === "admin") loadStaff();
  }

  function load() {
    $("#list").innerHTML = "<p>Loading…</p>";
    api("/api/admin/orders").then(function (b) { orders = b.orders; draw(); }).catch(function (e) { $("#list").innerHTML = '<p class="form-status err">' + esc(e.message) + "</p>"; });
  }

  function draw() {
    var unpaid = 0, paid = 0, counts = {};
    orders.forEach(function (o) {
      counts[o.status] = (counts[o.status] || 0) + 1;
      (o.invoices || []).forEach(function (i) { if (i.status === "unpaid") unpaid += Number(i.amount); if (i.status === "paid") paid += Number(i.amount); });
    });
    $("#kpis").innerHTML =
      '<div class="kpi"><b>' + orders.length + '</b><span>Orders</span></div>' +
      '<div class="kpi"><b>' + (counts.awaiting_payment || 0) + '</b><span>Awaiting payment</span></div>' +
      '<div class="kpi"><b>' + (counts.in_progress || 0) + '</b><span>In progress</span></div>' +
      '<div class="kpi"><b>' + kes(paid) + '</b><span>Paid</span></div>' +
      '<div class="kpi"><b>' + kes(unpaid) + '</b><span>Unpaid invoices</span></div>';
    var list = orders.filter(function (o) {
      if (filter.status && o.status !== filter.status) return false;
      if (!filter.q) return true;
      return [o.ref, o.customer_name, o.email, o.phone, o.business, o.domain].join(" ").toLowerCase().indexOf(filter.q) >= 0;
    });
    if (!list.length) { $("#list").innerHTML = "<p>No orders found.</p>"; return; }
    $("#list").innerHTML = list.map(card).join("");
  }

  function card(o) {
    var items = (o.items || []).map(function (i) { return "<li>" + esc(i.label) + ": " + kes(i.amount) + "</li>"; }).join("");
    var inv = (o.invoices || []).slice().sort(function (a, b) { return a.created_at < b.created_at ? -1 : 1; }).map(function (i) {
      var acts = i.status === "unpaid"
        ? '<button class="btn btn-green sm" data-act="paid" data-id="' + i.id + '" data-label="' + esc(i.number) + " (" + kes(i.amount) + ')">Mark paid</button> <button class="btn btn-outline sm" data-act="resend" data-id="' + i.id + '">Resend</button>'
        : i.paid_at ? "Paid " + esc(date(i.paid_at)) + (i.paid_via ? " · " + esc(i.paid_via) : "") : "";
      return "<tr><td>" + esc(i.number) + "</td><td>" + esc(i.description || i.kind) + "</td><td>" + kes(i.amount) + '</td><td><span class="st st-' + i.status + '">' + i.status + "</span></td><td>" +
        (i.status === "unpaid" ? i.reminders_sent + "/" + i.max_reminders : "") + "</td><td>" + acts + "</td></tr>";
    }).join("");
    var opts = STATUS.map(function (s) { return '<option value="' + s[0] + '"' + (s[0] === o.status ? " selected" : "") + ">" + s[1] + "</option>"; }).join("");
    return '<article class="order-card"><header><h3>' + esc(o.ref) + " · " + esc(o.customer_name) + (o.business ? " (" + esc(o.business) + ")" : "") +
      '</h3><span class="st st-' + o.status + '">' + esc(o.status.replace("_", " ")) + "</span></header>" +
      '<p class="meta">' + esc(date(o.created_at)) + " · <a href=\"mailto:" + esc(o.email) + '">' + esc(o.email) + "</a> · <a href=\"tel:" + esc(o.phone) + '">' + esc(o.phone) + "</a>" +
      (o.domain ? " · " + esc(o.domain) : "") + " · Total <strong>" + kes(o.total) + "</strong> · " + (o.pay_option === "full" ? "Full payment" : "80% deposit") +
      (o.months_total ? " · Monthly: " + o.months_billed + "/" + o.months_total + " billed" : "") + "</p>" +
      '<ul style="margin:6px 0;font-size:.9rem">' + items + "</ul>" + (o.notes ? '<p class="meta">Notes: ' + esc(o.notes) + "</p>" : "") +
      '<div class="table-wrap"><table><thead><tr><th>Invoice</th><th>For</th><th>Amount</th><th>Status</th><th>Reminders</th><th></th></tr></thead><tbody>' + inv + "</tbody></table></div>" +
      '<div class="actions"><label>Order status <select data-status="' + o.id + '">' + opts + '</select></label><button class="btn btn-ink sm" data-act="status" data-id="' + o.id + '">Update status</button></div></article>';
  }

  var CONFIRM = {
    completed: "Mark as COMPLETED? If the client paid an 80% deposit, the 20% balance invoice is emailed now, with reminders every 2 days (up to 5).",
    suspended: "SUSPEND this client? They will be emailed that their website hosting and email are suspended until the invoice is cleared.",
    cancelled: "CANCEL this order? Unpaid invoices are cancelled and reminders stop."
  };

  document.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-act]"); if (!b) return;
    var act = b.getAttribute("data-act"), id = b.getAttribute("data-id"), body;
    if (act === "paid") {
      if (!confirm("Mark invoice " + b.getAttribute("data-label") + " as PAID? The client will be emailed a receipt.")) return;
      body = { action: "mark_paid", invoice_id: id };
    } else if (act === "resend") {
      body = { action: "resend", invoice_id: id };
    } else {
      var status = document.querySelector('select[data-status="' + id + '"]').value;
      if (CONFIRM[status] && !confirm(CONFIRM[status])) return;
      body = { action: "set_status", order_id: id, status: status };
    }
    b.disabled = true;
    api("/api/admin/update", body).then(function (r) { toast((r.notes || ["Done"]).join(" ")); load(); })
      .catch(function (err) { toast(err.message); b.disabled = false; });
  });

  function loadStaff() {
    api("/api/admin/staff").then(function (b) {
      $("#staff").innerHTML = '<h2 style="font-size:1.4rem">Team logins</h2><div class="order-card"><div class="table-wrap"><table><thead><tr><th>Email</th><th>Role</th><th></th></tr></thead><tbody>' +
        b.staff.map(function (s) { return "<tr><td>" + esc(s.email) + "</td><td>" + esc(s.role) + '</td><td><button class="btn btn-outline sm" data-rm="' + esc(s.email) + '">Remove</button></td></tr>'; }).join("") +
        '</tbody></table></div><form id="staff-form" class="actions" style="margin-top:14px"><input name="email" type="email" placeholder="Email" required style="flex:1 1 200px;width:auto">' +
        '<input name="password" type="text" placeholder="Temporary password (8+ characters)" minlength="8" required style="flex:1 1 200px;width:auto">' +
        '<select name="role"><option value="editor">Editor</option><option value="admin">Admin</option></select><button class="btn btn-green sm" type="submit">Add login</button></form></div>';
      $("#staff-form").onsubmit = function (e) {
        e.preventDefault();
        var f = new FormData(this);
        api("/api/admin/staff", { email: f.get("email"), password: f.get("password"), role: f.get("role") })
          .then(function (r) { toast(r.notes.join(" ")); loadStaff(); }).catch(function (err) { toast(err.message); });
      };
      Array.prototype.forEach.call(document.querySelectorAll("[data-rm]"), function (btn) {
        btn.onclick = function () {
          if (!confirm("Remove access for " + btn.getAttribute("data-rm") + "?")) return;
          api("/api/admin/staff", { action: "remove", email: btn.getAttribute("data-rm") }).then(function (r) { toast(r.notes.join(" ")); loadStaff(); });
        };
      });
    }).catch(function () {});
  }

  if (session && session.token) start();
})();
