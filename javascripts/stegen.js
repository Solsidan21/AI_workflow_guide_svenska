/* Animationen "Så växer det" på exempelsidorna: spelar steg 1, ett varv, steg 2 (och steg 3)
   när kortet syns, och stannar. Knapparna hoppar till ett steg. Minskad rörelse spelar inget. */
(function () {
  var lugn = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function init(sc) {
    if (sc.dataset.klar) return; sc.dataset.klar = "1";
    var antal = +sc.dataset.antal, cap = sc.querySelector(".st-bild");
    var btn = Array.prototype.slice.call(sc.querySelectorAll("[data-n]")), tim = [];
    function visa(n) {
      sc.dataset.steg = n; cap.innerHTML = sc.dataset["text" + n];
      btn.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.n == n)); });
    }
    function stopp() { tim.forEach(clearTimeout); tim = []; sc.classList.remove("varvar"); }
    function at(ms, f) { tim.push(setTimeout(f, ms)); }
    function spela() {
      stopp(); visa(1); if (lugn) return;
      for (var i = 2; i <= antal; i++) (function (n, t0) {
        at(t0 - 1300, function () { sc.classList.add("varvar"); });
        at(t0, function () { sc.classList.remove("varvar"); visa(n); });
      })(i, 3900 + (i - 2) * 4300);
    }
    btn.forEach(function (b) { b.addEventListener("click", function () { stopp(); visa(+b.dataset.n); }); });
    sc.querySelector(".st-igen").addEventListener("click", spela);
    if (lugn || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); spela(); } }, { threshold: 0.5 });
    io.observe(sc);
  }
  function start() { document.querySelectorAll(".stegen").forEach(init); }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(start);
  else if (document.readyState !== "loading") start();
  else document.addEventListener("DOMContentLoaded", start);
})();
