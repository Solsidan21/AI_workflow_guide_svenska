/* Startsidan: valet av område byter exempel, projekt och prompt på hela sidan.
   Valet står i adressen (?for=jobbet), så att det finns kvar när sidan laddas om och går att länka till. */
(function () {
  function kopiera(txt, klar, annars) {
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(klar, annars);
  }
  function init() {
    var rot = document.querySelector(".st");
    if (!rot || rot.dataset.klar) return;
    rot.dataset.klar = "1";
    var knappar = rot.querySelectorAll("[data-omr]");
    function valj(o) {
      rot.dataset.omrade = o;
      knappar.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.omr === o ? "true" : "false"); });
      rot.querySelectorAll(".nasta").forEach(function (e) { e.classList.remove("nasta"); });
      rot.querySelectorAll(".st-efter").forEach(function (e) { e.textContent = ""; });
    }
    var fran = new URLSearchParams(location.search).get("for");
    if (fran && rot.querySelector('[data-omr="' + CSS.escape(fran) + '"]')) valj(fran);
    knappar.forEach(function (b) {
      b.addEventListener("click", function () {
        valj(b.dataset.omr);
        history.replaceState(history.state, "", "?for=" + b.dataset.omr + location.hash);
      });
    });
    rot.querySelectorAll("[data-kopiera]").forEach(function (b) {
      var text = b.textContent;
      b.addEventListener("click", function () {
        var kod = document.getElementById(b.dataset.kopiera), del = b.closest("[data-for]");
        var efter = del && del.querySelector(".st-efter");
        kopiera(kod.textContent.trim(), function () {
          b.textContent = "Kopierad";
          setTimeout(function () { b.textContent = text; }, 2000);
          if (efter) efter.innerHTML = 'Nu: <a href="https://claude.ai/projects">öppna Claude</a>, skapa projektet och klistra in i en ny chatt där. Är projektet ett enda långt samtal, klistra in den i det.';
          rot.querySelectorAll(".st-steg li:first-child").forEach(function (l) { l.classList.add("nasta"); });
        }, function () {
          var d = b.closest(".st-vag"); if (d && d.querySelector("details")) d.querySelector("details").open = true;
          var r = document.createRange(); r.selectNodeContents(kod);
          var s = getSelection(); s.removeAllRanges(); s.addRange(r);
          if (efter) efter.textContent = "Prompten är markerad. Kopiera den med Ctrl eller Cmd och C.";
        });
      });
    });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(init);
  else if (document.readyState !== "loading") init();
  else document.addEventListener("DOMContentLoaded", init);
})();
