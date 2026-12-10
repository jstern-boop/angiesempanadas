// Angie's Empanadas demo homepages — small, dependency-free helpers.
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

  // ----- Intro: plays once per visit, click or key to skip -----
  var intro = document.querySelector(".intro");
  if (intro) {
    var seen = false;
    try { seen = sessionStorage.getItem("ae-intro") === "1"; } catch (e) {}
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (seen || reduce) {
      intro.remove();
    } else {
      document.body.style.overflow = "hidden";
      var done = false;
      var leave = function () {
        if (done) return;
        done = true;
        try { sessionStorage.setItem("ae-intro", "1"); } catch (e) {}
        intro.classList.add("is-leaving");
        setTimeout(function () { intro.remove(); document.body.style.overflow = ""; }, 720);
      };
      intro.addEventListener("click", leave);
      document.addEventListener("keydown", leave, { once: true });
      setTimeout(leave, 2600);
    }
  }

  // ----- Mobile menu -----
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("is-open", !open);
    });
  }

  // ----- Demo links: pages that will be built next -----
  var toast = document.createElement("div");
  toast.className = "toast";
  toast.setAttribute("role", "status");
  document.body.appendChild(toast);
  var timer;
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest ? ev.target.closest("a[data-page]") : null;
    if (!a) return;
    ev.preventDefault();
    toast.textContent = "";
    var b = document.createElement("b");
    b.textContent = a.getAttribute("data-page");
    toast.appendChild(b);
    toast.appendChild(document.createTextNode(" page comes next. This is a preview of the homepage."));
    toast.classList.add("is-on");
    clearTimeout(timer);
    timer = setTimeout(function () { toast.classList.remove("is-on"); }, 2600);
    if (nav && nav.classList.contains("is-open")) { toggle.click(); }
  });

  // ----- Reveal on scroll -----
  var els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add("is-in"); });
  }

  // ----- Hero video: only play when allowed -----
  var v = document.querySelector(".hero__media video");
  if (v && window.matchMedia("(prefers-reduced-motion: reduce)").matches) { v.removeAttribute("autoplay"); v.pause(); }

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
