// html -> pdf (16:9 slides)
const { chromium } = require('playwright');
(async () => {
  const [html, pdf] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: pdf, width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
  const dir = process.env.PNG_DIR;   // optional: a PNG of every slide, for checking
  const n = dir ? await p.$$eval('.s', s => s.length) : 0;
  for (let i = 0; i < n; i++) {
    const el = (await p.$$('.s'))[i];
    await el.screenshot({ path: require('path').join(dir, require('path').basename(pdf, '.pdf')) + '-' + String(i + 1).padStart(2, '0') + '.png' });
  }
  await b.close();
})();
