// Startsidan: tänder delarna i bilden av hela systemet när den syns.
(function () {
  function init() {
    document.querySelectorAll(".hela-bild:not(.klar)").forEach(function (el) {
      el.classList.add("klar");
      if (!("IntersectionObserver" in window)) return;
      var io = new IntersectionObserver(function (e) {
        if (e[0].isIntersecting) { el.classList.add("spela"); io.disconnect(); }
      }, { threshold: 0.35 });
      io.observe(el);
    });
  }
  if (window.document$) window.document$.subscribe(init); else document.addEventListener("DOMContentLoaded", init);
})();
