// Webbläsarprovet i kontrollen (scripts/kontroll.py, del 5).
// Öppnar varje sida i den byggda sajten på dator (1280 px) och mobil (390 px) och letar efter
//   - sidor som scrollar i sidled,
//   - HTML-text som sticker ut ur sin ruta,
//   - text i diagrammen (SVG) som sticker ut ur rutan den står i.
// Kör: node scripts/kontroll_layout.cjs <mapp med byggd sajt>
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');

const root = process.argv[2];
if (!root) { console.error('Ange mappen med den byggda sajten.'); process.exit(2); }

const TYPER = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml',
  '.json': 'application/json', '.png': 'image/png', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const fil = path.join(root, p);
  if (!fil.startsWith(path.resolve(root))) { res.writeHead(403); return res.end(); }
  fs.readFile(fil, (err, data) => {
    if (err) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': TYPER[path.extname(fil)] || 'application/octet-stream' });
    res.end(data);
  });
});

const sidor = [''].concat(fs.readdirSync(root)
  .filter(f => fs.existsSync(path.join(root, f, 'index.html')) && f !== 'search')
  .map(f => f + '/'));

const LAGEN = [
  { namn: 'dator', viewport: { width: 1280, height: 800 } },
  { namn: 'mobil', viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true },
];

function prova() {
  const TOL = 1.5;
  const fynd = [];
  const kort = t => t.trim().replace(/\s+/g, ' ').slice(0, 60);
  const syns = el => {
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden') return false;
    }
    return true;
  };

  const docW = document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > docW + 1)
    fynd.push(`sidan scrollar i sidled (${document.documentElement.scrollWidth} px bred, fönstret ${docW} px)`);

  const innehall = document.querySelector('.md-main') || document.body;

  // HTML-text som sticker ut ur sin ruta.
  for (const el of innehall.querySelectorAll('*')) {
    if (el.children.length || !el.textContent.trim()) continue;
    if (el.closest('pre, code, table, svg, .md-typeset__scrollwrap, details:not([open])')) continue;
    const cs = getComputedStyle(el);
    if (cs.overflowX !== 'visible' || cs.display === 'inline') continue;
    if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && syns(el))
      fynd.push(`text sticker ut ur <${el.tagName.toLowerCase()}>: "${kort(el.textContent)}"`);
  }

  // Text i diagrammen: rutan är den minsta rektangeln som innehåller textens mittpunkt, sökt först
  // i textens egen grupp och sedan utåt. Då jämförs varje steg i ett animerat diagram med sina egna rutor.
  const ytor = new Map();
  const rutorI = g => {
    if (!ytor.has(g)) ytor.set(g, [...g.querySelectorAll('rect')].filter(syns)
      .map(r => r.getBoundingClientRect()).filter(r => r.width > 4 && r.height > 4));
    return ytor.get(g);
  };
  for (const svg of innehall.querySelectorAll('svg')) {
    if (!svg.querySelector('text') || !syns(svg)) continue;
    for (const t of svg.querySelectorAll('text')) {
      if (!t.textContent.trim() || !syns(t)) continue;
      // Text i en ruta är vänsterställd. Centrerad eller högerställd text är etiketter vid pilar,
      // kopplingar och kolumner, och de får gå över kanter.
      if (getComputedStyle(t).textAnchor !== 'start') continue;
      const b = t.getBoundingClientRect();
      if (!b.width) continue;
      const cx = b.left + b.width / 2, cy = b.top + b.height / 2;
      let ruta = null;
      for (let g = t.parentElement; g && !ruta; g = g === svg ? null : g.parentElement)
        for (const r of rutorI(g))
          if (cx >= r.left && cx <= r.right && cy >= r.top && cy <= r.bottom &&
              (!ruta || r.width * r.height < ruta.width * ruta.height)) ruta = r;
      // Text som börjar utanför rutan är en etikett ovanpå en liten markering (till exempel en
      // koppling), inte text i en ruta.
      if (!ruta || b.left < ruta.left - TOL) continue;
      const ut = b.right - ruta.right;
      if (ut > TOL)
        fynd.push(`diagramtext sticker ut ${Math.round(ut)} px ur sin ruta (${Math.round(ruta.width)}×${Math.round(ruta.height)} px): "${kort(t.textContent)}"`);
    }
  }
  return [...new Set(fynd)];
}

(async () => {
  await new Promise(r => server.listen(0, r));
  const bas = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  let antal = 0;
  for (const lage of LAGEN) {
    const ctx = await browser.newContext({ viewport: lage.viewport, isMobile: lage.isMobile, hasTouch: lage.hasTouch });
    const page = await ctx.newPage();
    for (const sida of sidor) {
      await page.goto(bas + sida, { waitUntil: 'networkidle' });
      // Inter laddas från Google Fonts och bara när texten behöver den. Utan att vänta på den mäts
      // diagrammen med en bredare reservfont, och provet blir olika på olika datorer.
      const inter = await page.evaluate(async () => {
        try {
          await Promise.all(['400', '500', '600', '700'].map(w => document.fonts.load(`${w} 16px Inter`)));
        } catch (e) { /* kontrolleras nedan */ }
        await document.fonts.ready;
        return document.fonts.check('600 16px Inter');
      });
      if (!inter) { console.log(`  ${lage.namn} /${sida}: typsnittet Inter gick inte att ladda, provet mäter fel`); antal++; continue; }
      const fynd = await page.evaluate(prova);
      for (const f of fynd) { console.log(`  ${lage.namn} /${sida}: ${f}`); antal++; }
    }
    await ctx.close();
  }
  await browser.close();
  server.close();
  if (antal) { console.log(`  ${antal} fynd`); process.exit(1); }
  console.log(`  ok (${sidor.length} sidor, dator och mobil)`);
})().catch(e => { console.error(e); process.exit(2); });
