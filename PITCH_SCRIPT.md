# Sapsonic: 5-minute pitch (3 speakers)

Speak slowly. Pause after every **bold** line. 11 slides (slide 11 = references, not shown). ~520 words + 60 s of demo = 5:00.
Before you start: laptop volume 100% (speaker if possible), the console open at http://localhost:8000 in a second window, full screen, **not started** (press Reset).

---

## Slide 1 · Title · Speaker A (0:00–0:15)
"Good morning. We are team Sapsonic, Track 4. Sapsonic is a **stethoscope for plants**. Before we explain anything, one question."

## Slide 2 · The problem nobody hears · Speaker A (0:15–0:50)
"How many of you have had a plant die at home?
*(wait, people will raise hands)*
**Your plant was crying for days. You just couldn't hear it.**
This is not poetry. In 2023, Tel Aviv University recorded it: a thirsty plant makes 30 to 50 small clicks an hour. As loud as us talking, but too high for human ears. And it starts **before** the plant looks dry."

## Slide 3 · Mars · Speaker B (0:50–1:35)
"Now take that plant to Mars.
In 2015, flowers on the Space Station got mould. The fix from Earth was still on its way. Astronaut Scott Kelly saved them by hand and wrote: *'Our plants aren't looking too good. Would be a problem on Mars.'*
On Mars it is worse. One message takes up to 22 minutes. Every 26 months, for two weeks, Earth cannot send any command. And in 2018 a dust storm silenced NASA's Opportunity rover forever.
**The greenhouse must notice by itself.**"

## Slide 4 · Solution · Speaker B (1:35–2:00)
"So Sapsonic listens to the plant itself. The plant clicks. Our ultrasonic ear hears what humans can't. The AI names it: thirsty, cut, or just noise. And it **speaks up**, in English, Tamil or Hindi."

## Slide 5 · Demo · Speaker C (2:00–3:00)
Switch to the console. "This is a Mars greenhouse with four trays. What you will see is one Mars day, replayed: **real plant recordings our AI never heard in training**. One second here is one minute there."
Press **Start** (Space). Let the clicks play. When **Tray 2 turns red** and the voice says "Your plant is thirsty":
"**Nobody on Earth told it. The greenhouse noticed by itself.**" Point at *Crew alerted* vs *If Earth had to spot it*.
Press **Dust storm** (D): "A Mars dust storm. No light, the camera is blind." *(pause)* "Sapsonic is still hearing."
Switch language to Tamil, press **Water it**: the voice thanks you. Back to slides.

## Slide 6 · How it works · Speaker C (3:00–3:30)
"We train once on the real recordings and listen every day. On sounds it had never heard before, our model was right **[say your exact held-out number]** percent of the time; guessing gets 33. Green is built today. Orange is our next build, and we are telling you that honestly: the console replays real recordings; the live ear comes next."

## Slide 7 · What makes it different · Speaker C (3:30–3:55)
"Others check the soil or watch the leaves. **We ask the plant.** It works in total darkness, one device covers a whole rack, and it needs about 150 bytes a day, small enough for a weak Mars link."

## Slide 8 · Feasibility · Speaker A (3:55–4:15)
"The software works today. Next: the ultrasonic ear, target under 1,500 rupees, the same mic hobbyists use for bat detectors. Then we test on cut stems, on cowpea, and on a polyhouse row."

## Slide 9 · Impact · Speaker A (4:15–4:45)
"ISRO sprouted cowpea seeds in orbit in just four days. Their next run lasts 30 to 45 days. Those plants will need someone listening.
And on Earth, a farmer here in Vellore waters when the plant asks, in their own language. A blind or elderly grower doesn't even need a screen. They just listen."

## Slide 10 · Close · Speaker A (4:45–5:00)
"Plants have always been asking for help.
**Plants cry before they wilt. Now someone's listening.** Thank you."

---

## If something fails on stage
- No sound from laptop → say "Imagine a soft tick, like bubble wrap" and show the waveform; move on.
- Console shows "One step first" → the trainer was not run; open lab.html or show slide 5 and describe the states. Never fake it.
- A tray turns red late, or the log shows a yellow model mistake → say "and that is a real mistake by our model; we show those too." It builds trust.
- Never invent a number. Say only the held-out number the trainer printed.

## Q&A: one calm line each
| Question | Answer |
|---|---|
| Is this your discovery? | No. The discovery is Tel Aviv University's (Cell, 2023). We built the program on their open data, the Mars greenhouse console with voice alerts, and the design for Mars. |
| Is the console live? | It replays real recordings from the test set, sounds the model never saw while learning. Every verdict on screen is the model's own answer, mistakes included. The live ultrasonic ear is our next build. |
| Does a cheap mic really work? | Hobby bat detectors already use cheap ultrasonic MEMS mics with a Raspberry Pi. That is exactly our next build; we have not tested it on plants yet. |
| Why not just a soil-moisture sensor? | A soil sensor reads one spot of soil. The plant itself tells you how it feels, and one ear covers many plants. We use both. |
| Mars air is thin; does sound travel? | The greenhouse is pressurised for plants, so sound travels like on Earth. |
| What about fans and pumps noise? | Plant clicks are very high-pitched; most machine noise is lower. The scientists also recorded in a noisy greenhouse and the program still told them apart. |
| How accurate is it in real life? | Lab clips are cleaner than a real farm, and the public clips are not grouped by plant, so real accuracy may be lower. Testing on live plants is our next step. |
| Which crops? | Tomato and tobacco so far; corn, wheat, grape and cactus also click. We want to test cowpea next, the crop ISRO grew in orbit. |
| Cost? | Our target for the ear is under ₹1,500, plus any laptop or Raspberry Pi to run the console. |
| Patent? | Tel Aviv University holds a US patent on plant-sound monitoring. Ours is a student research prototype, and we credit them. |
