// Render slides.html -> PNGs + PDF (Playwright) -> PPTX (pptxgenjs, one full-bleed image per slide + speaker notes)
// Usage: NODE_PATH=<node_modules with playwright + pptxgenjs> node render.js <outdir>
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const pptxgen = require("pptxgenjs");

const NOTES = [
  "Good morning. We are team Sapsonic, Track 4, Remote Monitoring. Before we explain anything, one question.",
  "How many of you have had a plant die at home? (wait) Your plant was crying for days. You just couldn't hear it. In 2023, Tel Aviv University recorded it: a thirsty plant makes 30 to 50 clicks an hour. As loud as us talking, but too high for our ears. And it starts before the plant looks dry.",
  "In 2015, flowers on the Space Station got mould. The fix from Earth was still on its way. An astronaut saved them by hand and wrote: 'Our plants aren't looking too good. Would be a problem on Mars.'",
  "On Mars it is worse. One message takes up to 22 minutes. Every 26 months, for about two weeks, Earth cannot send any command. And in 2018 a dust storm silenced the Opportunity rover forever. So the greenhouse must notice by itself.",
  "So we asked: what if the greenhouse could hear its plants? DEMO: play the thirsty tomato, then the empty pot. That was a plant asking for water.",
  "Sapsonic listens, finds the clicks, names them, and speaks. We trained our program on the real recordings. DEMO: say the exact held-out accuracy. Then the live pot: dry soil, it asks for water; pour water, it says thank you. The ear and the click finder are our next build; we say that honestly.",
  "Why not a camera? Zero light needed, one ear for a whole rack, and about 150 bytes a day for a weak Mars link.",
  "ISRO sprouted cowpea seeds in orbit in January 2025; the next run is 30 to 45 days. On Earth, a farmer in Vellore waters when the plant asks. Plants have always been asking for help. Plants cry before they wilt. Now someone's listening. Thank you.",
  "References.",
];

(async () => {
  const out = path.resolve(process.argv[2] || ".");
  const src = "file://" + path.join(__dirname, "slides.html");
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto(src, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  const ids = await page.$$eval(".slide", (s) => s.map((x) => x.id));
  fs.mkdirSync(path.join(out, "png"), { recursive: true });
  const pngs = [];
  for (const id of ids) {
    const f = path.join(out, "png", id + ".png");
    await (await page.$("#" + id)).screenshot({ path: f });
    pngs.push(f);
  }
  await page.pdf({ path: path.join(out, "Sapsonic_SoilThon2026.pdf"), width: "1920px", height: "1080px", printBackground: true });
  await browser.close();

  const pptx = new pptxgen();
  pptx.layout = "LAYOUT_16x9";
  pptx.title = "Sapsonic";
  pngs.forEach((f, i) => {
    const s = pptx.addSlide();
    s.addImage({ path: f, x: 0, y: 0, w: 10, h: 5.625, altText: `Sapsonic slide ${i + 1}` });
    s.addNotes(NOTES[i] || "");
  });
  await pptx.writeFile({ fileName: path.join(out, "Sapsonic_SoilThon2026.pptx") });
  console.log("rendered", pngs.length, "slides");
})();
