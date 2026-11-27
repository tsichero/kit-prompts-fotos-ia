const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + dir + '/ebook.html');
  await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: dir + '/Kit-de-Prompts-Fotos-com-IA.pdf', format: 'A5', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
