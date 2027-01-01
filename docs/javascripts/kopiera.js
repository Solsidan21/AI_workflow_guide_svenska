/* En tydlig knapp under varje startprompt, samma som på startsidan. Utan skript finns den lilla kopieringsikonen kvar. */
(function () {
  function init() {
    document.querySelectorAll(".md-typeset .startprompt").forEach(function (ruta) {
      var kod = ruta.querySelector("pre > code");
      if (!kod || ruta.querySelector(".sp-kop")) return;
      var b = document.createElement("button"), status = document.createElement("p");
      b.type = "button";
      b.className = "st-knapp st-kop sp-kop";
      b.textContent = "Kopiera prompten";
      status.className = "sp-efter";
      status.setAttribute("aria-live", "polite");
      b.addEventListener("click", function () {
        (navigator.clipboard ? navigator.clipboard.writeText(kod.textContent.trim()) : Promise.reject()).then(function () {
          b.textContent = "Kopierad";
          setTimeout(function () { b.textContent = "Kopiera prompten"; }, 2000);
        }, function () {
          var r = document.createRange(); r.selectNodeContents(kod);
          var s = getSelection(); s.removeAllRanges(); s.addRange(r);
          status.textContent = "Prompten är markerad. Kopiera den med Ctrl eller Cmd och C.";
        });
      });
      ruta.classList.add("sp-klar");
      ruta.appendChild(b);
      ruta.appendChild(status);
    });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(init);
  else if (document.readyState !== "loading") init();
  else document.addEventListener("DOMContentLoaded", init);
})();
