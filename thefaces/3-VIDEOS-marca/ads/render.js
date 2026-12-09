// Renders HTML pages to transparent PNGs. Input: JSON list of [htmlPath, width, height].
const {chromium} = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const [f, w, h] of JSON.parse(fs.readFileSync(process.argv[2]))) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
    await p.screenshot({path: f.replace(/\.html$/, '.png'), omitBackground: true});
    await p.close();
  }
  await b.close();
})();
