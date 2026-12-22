import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', args: ['--allow-file-access-from-files'] });
for (const [tryb, w, h] of [['duzy', 164, 314], ['maly', 55, 55]]) for (const [pct, s] of [[100, 1], [150, 1.5], [200, 2]]) {
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s });
  await p.goto('file://' + process.cwd() + '/lawa.html?w=' + w + '&h=' + h + '&tryb=' + tryb);
  await p.waitForFunction(() => document.title === 'gotowe' && document.getElementById('ag').complete);
  await p.waitForTimeout(200);
  const name = (tryb === 'duzy' ? 'wizard-large-' : 'wizard-small-') + pct;
  await p.screenshot({ path: name + '.png', clip: { x: 0, y: 0, width: w, height: h } });
  await p.close();
}
await b.close();
