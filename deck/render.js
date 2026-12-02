// Render slides.html -> PNGs + PDF (Playwright) -> PPTX (pptxgenjs, one full-bleed image per slide + speaker notes)
// Usage: NODE_PATH=<node_modules with playwright + pptxgenjs> node render.js <outdir>
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const pptxgen = require("pptxgenjs");

const NOTES = [
  "Good morning. We are team Sapsonic, Track 4. Sapsonic is a stethoscope for plants. Before we explain, one question.",
  "How many of you have had a plant die at home? (wait) Your plant was crying for days. You just couldn't hear it. Tel Aviv University recorded it in 2023: 30 to 50 clicks an hour, as loud as talking, too high for our ears, and it starts before the plant looks dry.",
  "In 2015, flowers on the Space Station got mould while the fix from Earth was still on its way. Scott Kelly saved them by hand: 'Would be a problem on Mars.' On Mars, one message takes up to 22 minutes; every 26 months there are two weeks with no commands; a dust storm silenced Opportunity forever. The greenhouse must notice by itself.",
  "Sapsonic listens to the plant itself. The plant clicks, our ultrasonic ear hears it, the AI names it: thirsty, cut, or just noise. And it speaks up, in English, Tamil or Hindi.",
  "DEMO, switch to the console. This is one Mars day, replayed: real plant recordings our AI never heard in training, 1 second = 1 minute. Press Start. When Tray 2 turns red and the voice speaks, say: the greenhouse noticed by itself. Press Dust storm: the camera goes blind, Sapsonic keeps hearing. Point at Crew alerted vs Earth. Press Water it.",
  "We train once on real recordings and listen every day. Green is built today; orange is our next build.",
  "We tested on 1,096 real sounds it had never heard. Plant or just noise: right 97 times in 100. Thirsty, cut or noise: 77, where guessing gets 33. Our weak spot is tobacco, and live plants are our next test. We tell you that ourselves.",
  "Others check the soil or watch the leaves. We ask the plant. It works in the dark, one device covers a rack, and it needs about 150 bytes a day.",
  "The software works today, honest about the rest. Next: the ultrasonic ear under 1,500 rupees, then tests on cut stems, cowpea, and a polyhouse row.",
  "ISRO sprouted cowpea in orbit in four days. Those plants will need someone listening. On Earth, a farmer waters when the plant asks, in their own language, even without a screen.",
  "Plants have always been asking for help. Plants cry before they wilt. Now someone's listening. Thank you.",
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
