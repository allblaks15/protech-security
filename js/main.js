/* Protech Digital: small site script (nav, footer year, contact form). */
(function () {
  "use strict";
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }
  // Crossfading slideshows: <div class="slideshow" data-base="images/seo/shop" data-count="6" data-hold="3000"><img src="...-1.webp"></div>
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function setup(box) {
    if (box.getAttribute("data-ready")) return;
    box.setAttribute("data-ready", "1");
    var base = box.getAttribute("data-base"), n = +box.getAttribute("data-count") || 1, hold = +box.getAttribute("data-hold") || 2600;
    var first = box.querySelector("img"), imgs = [first], i = 0, timer = null, paused = false;
    first.classList.add("on");
    for (var k = 2; k <= n; k++) {
      var im = document.createElement("img");
      im.src = base + "-" + k + ".webp"; im.alt = ""; im.decoding = "async";
      im.setAttribute("aria-hidden", "true");
      box.appendChild(im); imgs.push(im);
    }
    var dots = document.createElement("div"); dots.className = "dots";
    imgs.forEach(function (_, k) {
      var b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", "Show step " + (k + 1));
      b.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); go(k); restart(); });
      dots.appendChild(b);
    });
    box.appendChild(dots);
    function go(k) {
      imgs[i].classList.remove("on"); dots.children[i].classList.remove("on");
      i = (k + n) % n;
      imgs[i].classList.add("on"); dots.children[i].classList.add("on");
    }
    function restart() { clearInterval(timer); if (!reduce) timer = setInterval(function () { if (!paused) go(i + 1); }, hold); }
    box.addEventListener("mouseenter", function () { paused = true; });
    box.addEventListener("mouseleave", function () { paused = false; });
    dots.children[0].classList.add("on");
    restart();
  }
  window.startSlides = function (root) {
    var boxes = (root || document).querySelectorAll(".slideshow:not([data-ready])");
    if (!("IntersectionObserver" in window)) { boxes.forEach(setup); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { io.unobserve(en.target); setup(en.target); } });
    }, { rootMargin: "200px" });
    boxes.forEach(function (b) { io.observe(b); });
  };
  window.startSlides();
  // Blog quick-order form: keep contact details out of the URL, hand them to the order page.
  document.querySelectorAll("form[data-quick-order]").forEach(function (f) {
    f.addEventListener("submit", function () {
      var d = {};
      f.querySelectorAll("[data-qo]").forEach(function (el) { if (el.value.trim()) d[el.getAttribute("data-qo")] = el.value.trim(); });
      try { sessionStorage.setItem("qo", JSON.stringify(d)); } catch (e) {}
      var none = f.querySelector('input[name="design"][value="none"]:checked');
      if (none && !f.querySelector('input[name="hosting"]')) {
        var h = document.createElement("input"); h.type = "hidden"; h.name = "hosting"; h.value = "none"; f.appendChild(h);
      }
    });
  });
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Contact form via FormSubmit AJAX (falls back to a normal POST without JS)
  document.querySelectorAll("form[data-ajax]").forEach(function (form) {
    var status = form.querySelector(".form-status");
    var button = form.querySelector('button[type="submit"]');
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = String(v); });
      button.disabled = true;
      fetch(form.getAttribute("data-ajax"), {
        method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data)
      }).then(function (r) { if (!r.ok) throw new Error(); form.reset(); status.className = "form-status ok"; status.textContent = form.getAttribute("data-success"); })
        .catch(function () { status.className = "form-status err"; status.textContent = "Sorry, that didn't send. Please call or WhatsApp 0725 310 112."; })
        .then(function () { button.disabled = false; });
    });
  });
})();
