# Sapsonic: 5-minute pitch (3 speakers)

Speak slowly. Pause after every **bold** line. 12 slides (slide 12 = references, not shown).
Before you start: laptop volume 100% (speaker if possible). Console open at http://localhost:8000 in a second Chrome window, full screen (F11), **Reset pressed, not started**. Voice set to English.

---

## Slide 1 · Title · Speaker A (0:00–0:15)
"Good morning. We are team Sapsonic, Track 4. Sapsonic is a **stethoscope for plants**. Before we explain anything, one question."

## Slide 2 · The problem nobody hears · Speaker A (0:15–0:50)
"How many of you have had a plant die at home?
*(wait, hands go up)*
**Your plant was crying for days. You just couldn't hear it.**
This is not poetry. In 2023, Tel Aviv University recorded it: a thirsty plant makes 30 to 50 small clicks an hour. As loud as us talking, but too high for human ears. And it starts **before** the plant looks dry."

## Slide 3 · Mars · Speaker B (0:50–1:30)
"Now take that plant to Mars.
In 2015, flowers on the Space Station got mould. Astronaut Scott Kelly saved them by hand and wrote: *'Our plants aren't looking too good. Would be a problem on Mars.'*
On Mars, one message takes up to 22 minutes. Every 26 months, for two weeks, Earth cannot send any command. And in 2018 a dust storm silenced NASA's Opportunity rover forever.
**The greenhouse must notice by itself.**"

## Slide 4 · Solution · Speaker B (1:30–1:50)
"So Sapsonic listens to the plant itself. The plant clicks. The ear hears what humans can't. Our AI names it: thirsty, cut, or just noise. And it **speaks up**, in English, Tamil or Hindi."

## Slide 5 · Demo · Speaker C (1:50–2:55)
Switch to the console. "This is a Mars greenhouse with four trays. You are watching one Mars day, replayed: **real plant recordings our AI never heard in training**. One second here is one minute there."
Press **Space**. Let two or three clicks play. Point at the spectrum: "Everything right of the blue band is too high for your ears. Sapsonic hears it."
When **Tray A2 turns red** and the voice speaks:
"**Nobody on Earth told it. The greenhouse noticed by itself.**" Point at *First alert by Sapsonic* vs *If Earth had to catch it*.
Press **D**: "A Mars dust storm. No light. The camera is blind." *(pause)* "**Sapsonic is still hearing.**"
Switch voice to Tamil, press **Mark watered** on A2: the voice thanks you. Back to slides.

## Slide 6 · How it works · Speaker C (2:55–3:15)
"We train once on real recordings and listen every day. Green is built today. Orange is our next build: the ultrasonic microphone. We are telling you that honestly."

## Slide 7 · Proof · Speaker C (3:15–3:40)
"We tested it on 1,096 real sounds it had never heard. Plant or just noise: **right 97 times out of 100**. Thirsty, cut or noise: 77, where guessing gets 33. Our weak spot is tobacco, and live plants are our next test. We would rather tell you than hide it."

## Slide 8 · What makes it different · Speaker A (3:40–4:00)
"Others check the soil or watch the leaves. **We ask the plant.** It works in total darkness, one ear covers a whole rack, and it sends a few bytes, not megabytes, over a weak Mars link."

## Slide 9 · Feasibility · Speaker A (4:00–4:15)
"The software works today. Next: the ultrasonic ear, target under 1,500 rupees, the same kind of mic hobbyists use for bat detectors. Then we test on cut stems, on cowpea, and on a polyhouse row."

## Slide 10 · Impact · Speaker A (4:15–4:45)
"ISRO sprouted cowpea seeds in orbit in just four days. Their next run lasts 30 to 45 days. Those plants will need someone listening.
And on Earth, a farmer here in Vellore waters when the plant asks, in their own language. A blind or elderly grower doesn't even need a screen. They just listen."

## Slide 11 · Close · Speaker A (4:45–5:00)
"Plants have always been asking for help.
**Plants cry before they wilt. Now someone's listening.** Thank you."

---

## If something fails on stage
- No sound from laptop → "Imagine a soft tick, like bubble wrap." Point at the waveform and keep going.
- Console shows "Replay data not found" → you are in the wrong folder or did not `git pull`. Show slide 5 instead and describe it.
- A tray is slow to turn red → keep talking about the spectrum; it comes within a minute.
- A yellow "model error" line appears → "That is a real mistake by our model. We show those too." It builds trust.
- Never invent a number. Only 97, 77, 33, 5,477 and 1,096.

## Q&A: one calm line each (full answers in PREP_GUIDE.pdf)
| Question | Answer |
|---|---|
| Is this your discovery? | No. The discovery is Tel Aviv University's (Cell, 2023). We built the AI on their open data, the greenhouse console with voice alerts, and the design for Mars. |
| Is the console live? | It replays real recordings from the test set, sounds the model never saw while learning. Every verdict is the model's own answer, mistakes included. The live ear is our next build. |
| Why not just a soil sensor? | A soil sensor reads one spot of soil. The plant tells you how the plant feels, cut stems included, and one ear covers many plants. We would use both. |
| Mars air is thin; does sound travel? | The greenhouse is pressurised for plants, so sound travels like on Earth. |
| What about fan and pump noise? | Plant clicks are very high-pitched; most machine noise is lower. Our model tells plant from noise 97% of the time, including real greenhouse noise. |
| How accurate in real life? | Lab clips are cleaner than a real farm, so real accuracy may be lower. Testing on live plants is our next step. |
| Cost? | Target under ₹1,500 per ear, plus any laptop or Raspberry Pi. |
| Patent? | Tel Aviv University holds a US patent on plant-sound monitoring. Ours is a student research prototype, and we credit them. |
