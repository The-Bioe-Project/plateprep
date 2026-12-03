// Screenshots of PlatePrep v1.2.0 for the README and the manuals (EN and PT).
// usage: node shots.js OUTDIR   (python3 -m http.server 8765 running in this folder)
const { chromium } = require('playwright');
const path = require('path');
const OUT = process.argv[2] || 'shots';
const NAMES = ['GOPR0731.JPG', 'GOPR0732.JPG', 'GOPR0733.JPG', 'GOPR0734.JPG', 'GOPR0735.JPG', 'GOPR0736.JPG', 'GOPR0737.JPG', 'GOPR0738.JPG'];
// corners (native px, TL TR BR BL) recorded in the published manifest of the companion dataset
const CORNERS = {
  'GOPR0732.JPG': [[2177.71, 1122.88], [4541.01, 1177.01], [4595.15, 3631.57], [2077.17, 3568.16]],
  'GOPR0734.JPG': [[2149.87, 1221.87], [4078.56, 1249.71], [4115.68, 3277.39], [2041.6, 3178.4]],
  'GOPR0735.JPG': [[2457.65, 1620.91], [4287.36, 1620.91], [4214.67, 3549.6], [2377.23, 3396.48]],
  'GOPR0738.JPG': [[1851.36, 887.79], [3979.57, 932.64], [3879.04, 3079.41], [1679.68, 2988.16]],
};
const wait = ms => new Promise(r => setTimeout(r, ms));
async function run(lang) {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Sao_Paulo' });
  const errors = [];
  page.on('pageerror', e => errors.push('PAGEERROR ' + e.message));
  await page.goto('http://localhost:8765/PlatePrep.html');
  await page.evaluate(l => setLang(l), lang);
  const shot = async (n, opt) => page.screenshot(Object.assign({ path: path.join(OUT, n + '_' + lang + '.png') }, opt || {}));
  await shot('step0-start');
  await page.click('#lnkRederive'); await wait(300); await shot('rederive'); await page.click('#rdClose');
  await page.evaluate(async (names) => {
    window.mock = (() => { const store = {}; return { store, name: 'out', kind: 'directory',
      async getFileHandle(name) { return { async createWritable() { const parts = []; return { async write(b) { parts.push(b); }, async close() { store[name] = new Blob(parts); } }; } }; },
      async *entries() {} }; })();
    const list = [];
    for (const n of names) { const b = await (await fetch(n)).blob(); list.push({ name: n, file: new File([b], n, { type: 'image/jpeg', lastModified: 1783420000000 }) }); }
    await __pp.inject(list, window.mock);
  }, NAMES);
  // step 1
  await page.fill('#cfgExp', 'UB1');
  await page.selectOption('#cfgSitePreset', { index: 2 }).catch(() => {});
  const presets = await page.evaluate(() => [...document.getElementById('cfgSitePreset').options].map(o => o.textContent));
  const ix = presets.findIndex(s => /Ubatuba/.test(s)); if (ix >= 0) await page.selectOption('#cfgSitePreset', { index: ix });
  await page.fill('#cfgSite', 'Instituto de Pesca'); await page.fill('#cfgPhotog', 'Carolina'); await page.fill('#cfgDepth', '20-40');
  await page.fill('#cfgInstall', '2026-07-07');
  await page.fill('#cfgAir', '19.0'); await page.fill('#cfgCond', lang === 'pt' ? 'chuva fraca' : 'light rain'); await page.fill('#cfgWater', '22.2');
  await page.selectOption('#cfgMedium', 'sea');
  await page.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
  await wait(400); await shot('step1-setup');
  // step 2
  await page.click('#stepGo button.primary'); await wait(500);
  for (const i of [2, 4, 6]) { await page.evaluate(i => document.querySelector('figure.tri img[data-i="' + i + '"]').closest('figure').click(), i); await wait(150); }
  await page.waitForFunction(() => [...document.querySelectorAll('figure.tri img')].every(im => im.src && im.complete && im.naturalWidth > 0), null, { timeout: 60000 });
  await wait(400); await shot('step2-triage');
  // step 3
  await page.click('#stepGo button.primary'); await wait(600);
  await page.evaluate(() => { const tl = [...document.querySelectorAll('#scrSelect .gchk')].map(e => e.parentElement); [0, 2, 5, 6].forEach(i => tl[i].click()); });
  await page.waitForFunction(() => [...document.querySelectorAll('#scrSelect img')].every(im => im.src && im.complete && im.naturalWidth > 0), null, { timeout: 60000 });
  await page.evaluate(() => { const tt = document.getElementById('toast'); if (tt) tt.classList.remove('on', 'show'); });
  await wait(3200); await shot('step3-selection');
  // step 4
  await page.click('#stepGo button.primary');
  const ready = () => page.waitForFunction(() => { try { return !!__pp.bitmap && !!__pp.photoCorr; } catch (e) { return false; } }, null, { timeout: 60000 });
  const toScr = (p) => page.evaluate((p) => { const r = document.getElementById('cv').getBoundingClientRect(); const q = img2scr(p[0], p[1]); return [r.left + q[0], r.top + q[1]]; }, p);
  const cur = () => page.evaluate(() => document.querySelector('#scrCrop .curname, #curName') ? (document.querySelector('#curName') || document.querySelector('#scrCrop .curname')).textContent : '');
  let n = 0;
  for (const name of ['GOPR0732.JPG', 'GOPR0734.JPG', 'GOPR0735.JPG', 'GOPR0738.JPG']) {
    await ready(); await wait(900);
    const C = CORNERS[name];
    if (n === 1) {
      // corner 1 from the two edges that meet at it: two points on the top edge, two on the left edge,
      // placed on the (bowed) edges through the correction
      await page.keyboard.press('e'); await wait(200);
      const pts = await page.evaluate((C) => { const c = __pp.photoCorr; const u = C.map(p => __pp.corrUnd(c, p)); const L = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
        return [L(u[0], u[1], 0.3), L(u[0], u[1], 0.8), L(u[0], u[3], 0.3), L(u[0], u[3], 0.8)].map(p => __pp.corrDis(c, p)); }, C);
      for (const p of pts) { const s = await toScr(p); await page.mouse.click(s[0], s[1]); await wait(120); }
      for (const i of [1, 2, 3]) { const s = await toScr(C[i]); await page.mouse.click(s[0], s[1]); await wait(120); }
      await page.mouse.move(700, 20); await wait(500); await shot('step4-edges');
    } else {
      for (const p of C) { const s = await toScr(p); await page.mouse.click(s[0], s[1]); await wait(120); }
      await page.mouse.move(700, 20); await wait(500);
      if (n === 0) await shot('step4-crop');
    }
    await page.keyboard.press('Enter'); await wait(1500); n++;
  }
  await wait(1500);
  const saved = await page.evaluate(() => Object.keys(mock.store));
  // step 5
  await page.evaluate(() => { if (typeof curScreen !== 'undefined' && curScreen !== 'finish') __pp.gotoFinish(); });
  await wait(4000); await shot('step5-finish');
  await page.evaluate(() => { document.getElementById('ifdoBox').open = true; });
  await page.fill('#ifPi', 'Eduardo Galembeck'); await page.dispatchEvent('#ifPi', 'change');
  await page.evaluate(() => { document.activeElement && document.activeElement.blur(); document.getElementById('ifdoBox').scrollIntoView({ block: 'start' }); });
  await wait(400);
  await shot('step5-ifdo');
  console.log(lang, 'saved:', saved.join(', '), '| errors:', errors);
  await browser.close();
}
(async () => { for (const l of ['en', 'pt']) await run(l); })().catch(e => { console.error('FAILED', e); process.exit(1); });
