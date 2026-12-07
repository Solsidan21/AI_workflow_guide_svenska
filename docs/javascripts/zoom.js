/* Scroll-zoom för kontextdiagrammen.
   Varje .zoom-steg har en figure.kd. På bred skärm, utan önskemål om minskad rörelse,
   flyttas figurerna till en scen som står still medan texten scrollar. När nästa steg
   blir aktivt zoomar diagrammet in mot den ruta som länkar till stegets id
   (<a href="#id"> i SVG:n) och nästa nivå växer fram ur rutan. */
(function () {
  var mq = window.matchMedia("(min-width: 75em) and (prefers-reduced-motion: no-preference)");

  function init(root) {
    if (root.dataset.zoomKlar || !mq.matches) return;
    var steg = Array.prototype.slice.call(root.querySelectorAll(":scope > .zoom-steg"));
    var figs = steg.map(function (s) { return s.querySelector("figure.kd"); });
    if (steg.length < 2 || figs.some(function (f) { return !f; })) return;
    root.dataset.zoomKlar = "1";

    var scen = document.createElement("div"); scen.className = "zoom-scen"; scen.setAttribute("aria-hidden", "true");
    var ram = document.createElement("div"); ram.className = "zoom-ram"; scen.appendChild(ram);
    var prickar = document.createElement("div"); prickar.className = "zoom-prickar"; ram.appendChild(prickar);
    var lager = figs.map(function (f) {
      var l = document.createElement("div"); l.className = "zoom-lager";
      l.appendChild(f); ram.appendChild(l);
      prickar.appendChild(document.createElement("span"));
      return l;
    });
    root.classList.add("zoom--pa");
    root.insertBefore(scen, steg[0]);
    scen.style.gridRow = "1 / span " + steg.length;
    steg.forEach(function (s, i) { s.style.gridRow = String(i + 1); });

    // Rutan i lager i som leder till steg i+1, som bråkdelar av ramen.
    var rutor = [];
    function mat() {
      lager.forEach(function (l) { l.style.transition = "none"; l.style.transform = "none"; });
      var r = ram.getBoundingClientRect();
      rutor = lager.map(function (l, i) {
        if (i === lager.length - 1) return null;
        var a = l.querySelector('a[href="#' + steg[i + 1].id + '"]');
        if (!a) return null;
        var b = a.getBoundingClientRect();
        return { x: (b.left - r.left) / r.width, y: (b.top - r.top) / r.height, w: b.width / r.width, h: b.height / r.height };
      });
      void ram.offsetWidth;
      lager.forEach(function (l) { l.style.transition = ""; });
      visa(aktiv, true);
    }
    // Avbildning som för rutan (x,y,w,h) till hela ramen, och dess omvändning.
    function in_(b, W, H) {
      var s = Math.min(1 / b.w, 1 / b.h);
      var tx = (0.5 - (b.x + b.w / 2) * s) * W, ty = (0.5 - (b.y + b.h / 2) * s) * H;
      return "translate(" + tx + "px," + ty + "px) scale(" + s + ")";
    }
    function ut(b, W, H) {
      var s = Math.min(b.w, b.h);
      return "translate(" + (b.x + b.w / 2 - s / 2) * W + "px," + (b.y + b.h / 2 - s / 2) * H + "px) scale(" + s + ")";
    }
    var aktiv = -1;
    function visa(n, tvinga) {
      if (n === aktiv && !tvinga) return;
      aktiv = n;
      var W = ram.clientWidth, H = ram.clientHeight;
      lager.forEach(function (l, i) {
        l.classList.toggle("pa", i === n);
        if (i === n) l.style.transform = "none";
        else if (i < n) l.style.transform = rutor[i] ? in_(rutor[i], W, H) : "scale(1.4)";
        else l.style.transform = rutor[i - 1] ? ut(rutor[i - 1], W, H) : "scale(.7)";
      });
      steg.forEach(function (s, i) { s.classList.toggle("pa", i === n); });
      Array.prototype.forEach.call(prickar.children, function (p, i) { p.classList.toggle("pa", i === n); });
    }
    var vantar = false;
    function scroll() {
      if (vantar) return; vantar = true;
      requestAnimationFrame(function () {
        vantar = false;
        var linje = window.innerHeight * 0.55, n = 0;
        steg.forEach(function (s, i) { var r = s.getBoundingClientRect(); if (r.top + r.height / 2 < linje + r.height / 2 - 1 && r.top < linje) n = i; });
        visa(n);
      });
    }
    // Klick på en ruta i diagrammet scrollar till steget.
    ram.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href^='#']");
      if (!a) return;
      var mal = document.getElementById(a.getAttribute("href").slice(1));
      if (mal) { e.preventDefault(); mal.scrollIntoView({ behavior: "smooth" }); }
    });
    window.addEventListener("scroll", scroll, { passive: true });
    window.addEventListener("resize", function () { mat(); scroll(); });
    mat(); scroll();
  }

  // Val av examinerande moment: visar valda diagram och skriver in valet i prompten.
  function initVal(val) {
    if (val.dataset.klar) return; val.dataset.klar = "1";
    var knappar = Array.prototype.slice.call(val.querySelectorAll("button[data-moment]"));
    var egna = knappar.map(function (b) { return b.dataset.moment; });
    var figs = Array.prototype.filter.call(document.querySelectorAll("figure.mom[data-moment], .mom-rad[data-moment]"), function (f) { return egna.indexOf(f.dataset.moment) > -1; });
    var rad = val.dataset.rad || "- Examinerande moment:";
    var koder = Array.prototype.filter.call(document.querySelectorAll("pre code"), function (c) { return c.textContent.indexOf(rad) > -1; });
    var original = koder.map(function (c) { return c.textContent; });
    function uppdatera() {
      var valda = knappar.filter(function (b) { return b.getAttribute("aria-pressed") === "true"; });
      var ids = valda.map(function (b) { return b.dataset.moment; });
      figs.forEach(function (f) { f.hidden = ids.length > 0 && ids.indexOf(f.dataset.moment) < 0; });
      koder.forEach(function (c, i) {
        var text = original[i];
        if (valda.length) {
          var namn = valda.map(function (b) { return b.textContent.trim().toLowerCase(); }).join(", ");
          text = text.split("\n").map(function (l) { return l.indexOf(rad) === 0 ? rad + " " + namn : l; }).join("\n");
        }
        c.textContent = text;
      });
    }
    knappar.forEach(function (b) {
      b.addEventListener("click", function () {
        b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true");
        uppdatera();
      });
    });
  }

  // Översikten: växla mellan utan och med projekt. Första gången bilden syns visas
  // utan-läget en stund och går sedan över till med-läget, om läsaren inte vill ha minskad rörelse.
  function initOv(f) {
    if (f.dataset.ovKlar) return; f.dataset.ovKlar = "1";
    f.classList.add("ov-js");
    var knappar = Array.prototype.slice.call(f.querySelectorAll(".ov-vaxel button"));
    var styrd = false;
    function lage(l) {
      f.classList.toggle("lage-utan", l === "utan");
      knappar.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.lage === l ? "true" : "false"); });
    }
    knappar.forEach(function (b) { b.addEventListener("click", function (e) { e.stopPropagation(); styrd = true; lage(b.dataset.lage); }); });
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;
    lage("utan");
    var io = new IntersectionObserver(function (poster) {
      if (!poster.some(function (p) { return p.isIntersecting; })) return;
      io.disconnect();
      setTimeout(function () { if (!styrd) lage("med"); }, 2600);
    }, { threshold: 0.2 });
    io.observe(f);
  }

  function start() {
    document.querySelectorAll("figure.kd.ov").forEach(initOv);
    document.querySelectorAll(".zoom").forEach(init);
    document.querySelectorAll(".moment-val").forEach(initVal);
    // En länk till ett hopfällt avsnitt öppnar det.
    function oppna() { var h = location.hash.slice(1); var e = h && document.getElementById(decodeURIComponent(h)); if (e && e.tagName === "DETAILS") e.open = true; }
    oppna(); window.addEventListener("hashchange", oppna);
    // Smal skärm: breda diagram börjar mitt i, där projektet står, i stället för i vänsterkanten.
    document.querySelectorAll("figure.kd").forEach(function (f) {
      if (f.scrollWidth > f.clientWidth + 20 && !f.dataset.mitt) { f.dataset.mitt = "1"; f.scrollLeft = (f.scrollWidth - f.clientWidth) / 2; }
    });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(start);
  else if (document.readyState !== "loading") start();
  else document.addEventListener("DOMContentLoaded", start);
  mq.addEventListener && mq.addEventListener("change", function () { location.reload(); });
})();
