// Rutan "Det här är jag" på startsidan: visas efter en stund, aldrig ovanpå cookierutan, och hålls stängd när den stängts.
(function () {
  var NYCKEL = "om-mig-stangd";
  function init() {
    var el = document.getElementById("om-mig");
    if (!el || el.dataset.klar) return;
    el.dataset.klar = "1";
    var form = new URLSearchParams(location.search).get("om") || "horn"; // horn, popup, rad (för att jämföra)
    var tvinga = new URLSearchParams(location.search).has("om");
    try { if (!tvinga && localStorage.getItem(NYCKEL)) return; } catch (e) {}
    var dimma = null;
    if (form === "popup") el.classList.add("om-mig--popup");
    if (form === "rad") {
      el.classList.add("om-mig--rad");
      var h1 = document.querySelector(".md-content h1");
      var efter = h1 && h1.nextElementSibling;
      if (efter) efter.after(el);
    }
    function stang() {
      el.classList.remove("syns");
      if (dimma) dimma.remove();
      setTimeout(function () { el.hidden = true; }, 350);
      try { localStorage.setItem(NYCKEL, "1"); } catch (e) {}
    }
    el.querySelector(".om-mig__stang").addEventListener("click", stang);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !el.hidden) stang(); });
    function visa() {
      var cookie = document.querySelector("[data-md-component=consent]");
      if (cookie && !cookie.hidden && form !== "rad") { setTimeout(visa, 800); return; }
      if (form === "popup") { dimma = document.createElement("div"); dimma.className = "om-mig-dimma"; dimma.onclick = stang; document.body.appendChild(dimma); }
      el.hidden = false;
      requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.add("syns"); }); });
    }
    setTimeout(visa, form === "rad" ? 0 : (tvinga ? 300 : 2500));
  }
  if (window.document$) window.document$.subscribe(init); else document.addEventListener("DOMContentLoaded", init);
})();
