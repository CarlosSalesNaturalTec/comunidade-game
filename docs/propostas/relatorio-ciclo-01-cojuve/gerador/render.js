const { chromium } = require("playwright");
(async () => {
  const [capaHtml, mioloHtml, capaPdf, mioloPdf] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto("file://" + capaHtml);
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({
    path: capaPdf,
    format: "A4",
    printBackground: true,
    margin: { top: 0, bottom: 0, left: 0, right: 0 },
  });
  await p.goto("file://" + mioloHtml);
  await p.evaluate(() => document.fonts.ready);
  const f =
    "font-family:Inter,sans-serif;font-size:7.5pt;color:#5c6885;width:100%;padding:0 18mm;display:flex;justify-content:space-between;";
  await p.pdf({
    path: mioloPdf,
    format: "A4",
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: `<div style="${f}"><span>Comunidade Game</span><span>Relatório do Ciclo 1 · COJUVE</span></div>`,
    footerTemplate: `<div style="${f}"><span>Comunidade Guerreira Zeferina · Salvador (BA)</span><span></span></div>`,
    margin: { top: "18mm", bottom: "18mm", left: "18mm", right: "18mm" },
  });
  await b.close();
})();
