// html/ içindeki çerçeveleri tam ölçüde PNG'ye çevirir: node cikar.js [html/liste2.json]
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const L = JSON.parse(fs.readFileSync(path.join(__dirname, process.argv[2] || 'html/liste.json'), 'utf8'));
  fs.mkdirSync(path.join(__dirname, 'png'), {recursive: true});
  const b = await chromium.launch();
  for (const f of L) {
    const p = await b.newPage({viewport: {width: f.w, height: f.h}, deviceScaleFactor: 1});
    await p.goto('file://' + path.join(__dirname, 'html', f.f + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({path: path.join(__dirname, 'png', f.f + '.png')});
    await p.close();
  }
  await b.close();
  console.log(L.length, 'PNG');
})();
