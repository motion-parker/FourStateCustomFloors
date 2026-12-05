// Usage: node scan.js "<search>" <output folder>
// Geo-grid rank scan: search Google Maps from a 7x7 grid of points and record Tim's rank at each
const { chromium } = require('playwright');
const fs = require('fs');
const kw = process.argv[2] || 'tile contractor';
const outDir = process.argv[3] || __dirname;
const c = [36.70, -94.50], N = 7, dLat = 0.15, dLon = 0.19;
const pts = [];
for (let r = 0; r < N; r++) for (let col = 0; col < N; col++)
  pts.push({ r, col, lat: +(c[0] + (Math.floor(N / 2) - r) * dLat).toFixed(4), lon: +(c[1] + (col - Math.floor(N / 2)) * dLon).toFixed(4) });
(async () => {
  const b = await chromium.launch();
  const work = async (list) => {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'en-US' }); const p = await ctx.newPage();
    for (const pt of list) {
      try {
        await p.goto(`https://www.google.com/maps/search/${encodeURIComponent(kw)}/@${pt.lat},${pt.lon},12z?hl=en`, { waitUntil: 'domcontentloaded', timeout: 30000 });
        await p.waitForTimeout(5500);
        const names = await p.evaluate(() => [...document.querySelectorAll('a.hfpxzc')].map(a => a.getAttribute('aria-label')));
        const i = names.findIndex(n => /four state custom floors/i.test(n || ''));
        pt.n = names.length; pt.rank = i >= 0 ? i + 1 : null; pt.top = names.slice(0, 3);
      } catch (e) { pt.err = e.message.slice(0, 80); }
      process.stdout.write('.');
    }
    await ctx.close();
  };
  const groups = [[], [], []]; pts.forEach((pt, i) => groups[i % 3].push(pt));
  await Promise.all(groups.map(work));
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(outDir + '/grid-' + kw.replace(/\W+/g, '-') + '.json', JSON.stringify(pts, null, 1));
  console.log('\n' + kw);
  for (let r = 0; r < N; r++) console.log(pts.filter(p => p.r === r).map(p => p.err ? ' err' : p.rank ? String(p.rank).padStart(4) : (p.n ? '  --' : '  ??')).join(''));
  await b.close();
})();
