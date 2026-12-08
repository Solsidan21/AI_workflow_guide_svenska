// Rutan "Det här är jag" på startsidan: visas efter en stund, aldrig ovanpå cookierutan, och hålls stängd när den stängts.
(function () {
  var NYCKEL = "om-mig-stangd";
  function init() {
    var el = document.getElementById("om-mig");
    if (!el || el.dataset.klar) return;
    el.dataset.klar = "1";
    var tvinga = new URLSearchParams(location.search).has("om"); // ?om visar rutan igen
    try { if (!tvinga && localStorage.getItem(NYCKEL)) return; } catch (e) {}
    function stang() {
      el.classList.remove("syns");
      setTimeout(function () { el.hidden = true; }, 350);
      try { localStorage.setItem(NYCKEL, "1"); } catch (e) {}
    }
    el.querySelector(".om-mig__stang").addEventListener("click", stang);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !el.hidden) stang(); });
    function visa() {
      var cookie = document.querySelector("[data-md-component=consent]");
      if (cookie && !cookie.hidden) { setTimeout(visa, 800); return; }
      el.hidden = false;
      requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.add("syns"); }); });
    }
    setTimeout(visa, tvinga ? 300 : 2500);
  }
  if (window.document$) window.document$.subscribe(init); else document.addEventListener("DOMContentLoaded", init);
})();
