/* Zoombart systemdiagram (startsidan, docs/index.md, ritningen från scripts/build_system.py).
   En kamera (SVG:ns viewBox) flyttas med scrollen mellan stegens ramar (data-kam).
   I sista steget blir bilden interaktiv: klick på en del zoomar in så att den hamnar i mitten,
   klick på bakgrunden zoomar ut ett steg, och promptrutan byter prompt efter valet. */
(function () {
  function init(rot) {
    if (rot.dataset.klar) return; rot.dataset.klar = "1";
    var data = JSON.parse(document.getElementById("sy-data").textContent);
    var FOR = data.forelder, PR = data.prompter, NAMN = data.namn || {};
    var ram = rot.querySelector(".sy-ram");
    var steg = Array.prototype.slice.call(rot.querySelectorAll(".sy-steg"));
    var sista = steg[steg.length - 1];
    var lugn = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var svg, kam, lod, inre = [], grupper, vbAlla, nu = null, val = "alla", interaktiv = false, tween = null;

    function valjSvg() {
      var alla = rot.querySelectorAll(".sy-svg");
      for (var i = 0; i < alla.length; i++) if (getComputedStyle(alla[i]).display !== "none") return alla[i];
      return alla[0];
    }
    function ladda() {
      svg = valjSvg();
      kam = JSON.parse(svg.dataset.kam);
      // data-in/data-ut: efter förstoring mot hela bilden. data-fr/data-frut: efter hur stor del av
      // scenens bredd en ruta tar (data-w), så att ett kort tonas in när just den rutan fyller bilden.
      var tal = function (v) { return v ? v.split(",").map(Number) : null; };
      lod = Array.prototype.slice.call(svg.querySelectorAll("[data-in],[data-ut],[data-fr],[data-frut]")).map(function (e) {
        return { e: e, i: tal(e.dataset.in), u: tal(e.dataset.ut), fi: tal(e.dataset.fr), fu: tal(e.dataset.frut), w: Number(e.dataset.w || 0), h: Number(e.dataset.h || 0), c: tal(e.dataset.c) };
      });
      inre = (svg.dataset.inre || "").split(" ");
      grupper = Array.prototype.slice.call(svg.querySelectorAll("[data-f]"));
      vbAlla = pass(kam.alla, 1.02);
    }
    // Ram (x,y,w,h) till en viewBox med scenens proportioner och lite luft runt om.
    function pass(r, luft) {
      var W = ram.clientWidth || 1, H = ram.clientHeight || 1, A = W / H;
      var w = r[2] * luft, h = r[3] * luft;
      if (w / h > A) h = w / A; else w = h * A;
      return [r[0] + r[2] / 2 - w / 2, r[1] + r[3] / 2 - h / 2, w, h];
    }
    function ramFor(namn) {
      // Val utan egen del i bilden (som "Analysera mitt system") visar hela bilden.
      if (!kam[namn]) namn = "alla";
      var r = kam[namn];
      return pass(r, namn === "alla" ? 1.02 : (inre.indexOf(namn) > -1 ? 1.08 : 1.3));
    }
    // Zoom som känns jämn: mitten glider linjärt, storleken geometriskt.
    function blanda(a, b, t) {
      var w = a[2] * Math.pow(b[2] / a[2], t), h = a[3] * Math.pow(b[3] / a[3], t);
      // Långt mellan två inzoomade lägen: zooma ut en bit på vägen, så att man ser var man är.
      var d = Math.hypot((b[0] + b[2] / 2) - (a[0] + a[2] / 2), (b[1] + b[3] / 2) - (a[1] + a[3] / 2));
      var lyft = Math.min(2.2, d / Math.max(a[2], b[2]));
      if (lyft > 0.6) { var f = 1 + (lyft - 0.6) * Math.sin(Math.PI * t); w *= f; h *= f; }
      var cx = (a[0] + a[2] / 2) + ((b[0] + b[2] / 2) - (a[0] + a[2] / 2)) * t;
      var cy = (a[1] + a[3] / 2) + ((b[1] + b[3] / 2) - (a[1] + a[3] / 2)) * t;
      return [cx - w / 2, cy - h / 2, w, h];
    }
    function mjuk(t) { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); }
    function satt(vb) {
      nu = vb;
      svg.setAttribute("viewBox", vb.map(function (v) { return v.toFixed(2); }).join(" "));
      var z = vbAlla[2] / vb[2];
      lod.forEach(function (o) {
        var op = 1;
        if (o.i) op *= mjuk((z - o.i[0]) / (o.i[1] - o.i[0]));
        if (o.u) op *= 1 - mjuk((z - o.u[0]) / (o.u[1] - o.u[0]));
        if (o.fi || o.fu) {
          var fr = Math.max(o.w / vb[2], o.h / vb[3]), nara = 1;
          // Bara den ruta kameran står över öppnas, inte grannar som råkar vara lika stora.
          if (o.c) {
            var dx = Math.abs(o.c[0] - (vb[0] + vb[2] / 2)) / vb[2], dy = Math.abs(o.c[1] - (vb[1] + vb[3] / 2)) / vb[3];
            nara = 1 - mjuk((Math.max(dx, dy) - 0.12) / 0.16);
          }
          if (o.fi) op *= mjuk((fr - o.fi[0]) / (o.fi[1] - o.fi[0])) * nara;
          if (o.fu) op *= 1 - mjuk((fr - o.fu[0]) / (o.fu[1] - o.fu[0])) * nara;
        }
        o.e.style.opacity = op.toFixed(3);
        o.e.style.visibility = op < 0.02 ? "hidden" : "";
      });
    }
    function fokus(f) {
      rot.dataset.fokus = f || "";
      grupper.forEach(function (g) {
        var fs = (g.dataset.f || "").split(" ");
        var vill = (f || "").split(" ").filter(Boolean);
        g.classList.toggle("dim", vill.length > 0 && !vill.some(function (v) { return fs.indexOf(v) > -1; }));
      });
    }
    function aka(mal, ms) {
      if (tween) cancelAnimationFrame(tween);
      var fran = nu || mal, t0 = performance.now();
      if (lugn || !ms) { satt(mal); return; }
      (function steg_(t) {
        var p = Math.min(1, (t - t0) / ms);
        satt(blanda(fran, mal, mjuk(p)));
        if (p < 1) tween = requestAnimationFrame(steg_);
      })(t0);
    }

    // ----- scrollen
    function linje() {
      var r = ram.getBoundingClientRect();
      // Mobilen: scenen ligger överst, texten läses under den.
      if (window.innerWidth < 960) return r.bottom + (window.innerHeight - r.bottom) * 0.45;
      return window.innerHeight * 0.5;
    }
    var vantar = false;
    function scroll() {
      if (vantar) return; vantar = true;
      requestAnimationFrame(function () {
        vantar = false;
        var L = linje();
        var c = steg.map(function (s) { var r = s.getBoundingClientRect(); return r.top + Math.min(r.height, window.innerHeight * 0.8) / 2; });
        var i = 0, t = 0;
        if (L <= c[0]) { i = 0; t = 0; }
        else if (L >= c[c.length - 1]) { i = c.length - 1; t = 0; }
        else for (var k = 0; k < c.length - 1; k++) if (L >= c[k] && L < c[k + 1]) { i = k; t = (L - c[k]) / (c[k + 1] - c[k]); }
        var narmast = t < 0.5 ? i : i + 1;
        steg.forEach(function (s, k) { s.classList.toggle("pa", k === narmast); });
        var et = rot.querySelector(".sy-etikett"), txt = steg[narmast].dataset.etikett || "";
        if (et && et.textContent !== txt) { et.textContent = txt; et.classList.toggle("pa", !!txt); }
        var arInter = narmast === steg.length - 1;
        if (arInter !== interaktiv) {
          interaktiv = arInter;
          rot.classList.toggle("interaktiv", interaktiv);
          if (interaktiv) { visaVal(); aka(ramFor(val), 600); fokus(""); visaHand(); return; }
          gomHand();
        }
        if (interaktiv) return;
        var a = ramFor(steg[i].dataset.kam), b = steg[i + 1] ? ramFor(steg[i + 1].dataset.kam) : a;
        if (tween) { cancelAnimationFrame(tween); tween = null; }
        // Kameran står still medan man läser ett steg och rör sig mellan stegen.
        satt(blanda(a, b, mjuk((t - 0.2) / 0.6)));
        fokus(steg[narmast].dataset.fokus);
      });
    }

    // ----- pekfingret: visar att bilden går att trycka på, tills läsaren har tryckt själv
    var hand = rot.querySelector(".sy-hand"), provat = false, handTid = [], handMal = ["plugget", "sb", "jobbet"];
    function gomHand() {
      handTid.forEach(clearTimeout); handTid = [];
      if (hand) hand.classList.remove("pa", "tryck");
      svg.querySelectorAll(".mal.demo").forEach(function (g) { g.classList.remove("demo"); });
    }
    function handTill(n) {
      var g = svg.querySelector('.mal[data-mal="' + n + '"]'), b = g && g.querySelector(".b");
      if (!b) return false;
      var r = b.getBoundingClientRect(), f = ram.getBoundingClientRect();
      hand.style.transform = "translate(" + (r.left - f.left + Math.min(r.width * 0.5, 70)) + "px," + (r.top - f.top + Math.min(r.height * 0.5, 22)) + "px)";
      return g;
    }
    function visaHand() {
      gomHand();
      if (!hand || provat || lugn) return;
      var k = 0;
      function nasta() {
        if (!interaktiv || provat || val !== "alla") return gomHand();
        var g = handTill(handMal[k % handMal.length]);
        hand.classList.add("pa");
        handTid.push(setTimeout(function () {
          hand.classList.add("tryck"); if (g) g.classList.add("demo");
        }, 900));
        handTid.push(setTimeout(function () {
          hand.classList.remove("tryck"); if (g) g.classList.remove("demo");
        }, 1700));
        k++;
        // Tre tryck, en paus, sedan igen.
        handTid.push(setTimeout(nasta, k % handMal.length ? 2100 : 4200));
      }
      handTid.push(setTimeout(nasta, 900));
    }

    // ----- det interaktiva steget
    var bc = sista.querySelector(".sy-vag"), barn = sista.querySelector(".sy-barn");
    var titel = sista.querySelector(".sy-valt"), rad = sista.querySelector(".sy-rad"), kod = sista.querySelector(".sy-prompt code");
    function vag(n) { var v = [n]; while (FOR[v[0]]) v.unshift(FOR[v[0]]); return v; }
    function namn(n) { return NAMN[n] || (PR[n] ? PR[n].titel : n); }
    function knapp(n, txt, cls) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = txt; b.className = cls || "";
      b.addEventListener("click", function () { valj(n); }); return b;
    }
    function visaVal() {
      var p = PR[val] || PR.alla;
      rot.dataset.val = val;  // start.css döljer promptrutan tills läsaren har valt en del
      titel.textContent = p.titel; rad.textContent = p.rad; kod.textContent = p.prompt;
      bc.innerHTML = "";
      vag(val).forEach(function (n, i, v) {
        if (i) { var s = document.createElement("span"); s.textContent = "›"; s.className = "sep"; bc.appendChild(s); }
        bc.appendChild(i === v.length - 1 ? Object.assign(document.createElement("b"), { textContent: namn(n) }) : knapp(n, namn(n)));
      });
      barn.innerHTML = "";
      var b = Object.keys(FOR).filter(function (k) { return FOR[k] === val && kam[k]; });
      if (b.length) {
        var l = document.createElement("span"); l.textContent = "Zooma in på:"; l.className = "lbl"; barn.appendChild(l);
        b.forEach(function (k) { barn.appendChild(knapp(k, namn(k), "chip")); });
      }
      if (val !== "alla") barn.appendChild(knapp(FOR[val], "Zooma ut", "ut"));
      svg.querySelectorAll(".mal").forEach(function (g) { g.classList.toggle("vald", g.dataset.mal === val); });
      rot.querySelectorAll("[data-valj]").forEach(function (b) { b.setAttribute("aria-pressed", vag(val).indexOf(b.dataset.valj) > -1 ? "true" : "false"); });
    }
    function valj(n, hoppa) {
      provat = true; gomHand();
      if (!kam[n] && !PR[n]) n = "alla";
      val = n; visaVal(); aka(ramFor(n), 750);
      if (hoppa || !interaktiv) sista.scrollIntoView({ behavior: lugn ? "auto" : "smooth", block: "start" });
    }
    // Snabbvalen i sista steget och länkar utanför bilden, till exempel Analysera mitt system.
    document.querySelectorAll("[data-valj]").forEach(function (b) {
      b.addEventListener("click", function (e) { if (b.tagName === "A") e.preventDefault(); valj(b.dataset.valj, !rot.contains(b)); });
    });
    ram.addEventListener("click", function (e) {
      if (!interaktiv) return;
      var g = e.target.closest && e.target.closest(".mal");
      var n = g ? g.dataset.mal : null;
      if (!n) { if (val !== "alla") valj(FOR[val]); return; }
      if (n === val) return;
      // Klick på bakgrunden till en del man redan står i zoomar ut till den delen.
      valj(n);
    });
    document.addEventListener("keydown", function (e) {
      if (interaktiv && e.key === "Escape" && val !== "alla") valj(FOR[val]);
    });
    var kopiera = sista.querySelector(".sy-kopiera");
    kopiera.addEventListener("click", function () {
      var txt = kod.textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () {
        kopiera.textContent = "Kopierad"; setTimeout(function () { kopiera.textContent = "Kopiera prompten"; }, 1600);
      }, function () {
        var r = document.createRange(); r.selectNodeContents(kod); var s = getSelection(); s.removeAllRanges(); s.addRange(r);
      });
    });

    function omstart() {
      var gammal = svg; ladda();
      if (gammal !== svg) nu = null;
      if (interaktiv) { satt(ramFor(val)); visaVal(); visaHand(); } else { nu = null; scroll(); }
    }
    ladda(); satt(ramFor("alla")); visaVal();
    window.addEventListener("scroll", scroll, { passive: true });
    window.addEventListener("resize", omstart);
    scroll();
  }
  function start() { document.querySelectorAll(".sy").forEach(init); }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(start);
  else if (document.readyState !== "loading") start();
  else document.addEventListener("DOMContentLoaded", start);
})();
