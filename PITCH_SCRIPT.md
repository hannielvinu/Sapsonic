# Sapsonic: 5-minute pitch (3 speakers)

Speak slowly. Pause after every **bold** line. ~480 words + 60 s of demo = 5:00.
Before you start: laptop volume 100% (speaker if possible), web demo open at http://localhost:8000 in a second window, Arduino connected, probe in a **dry** pot, a cup of water ready.

---

## Slide 1 · Title · Speaker A (0:00–0:15)
"Good morning. We are team Sapsonic, Track 4, Remote Monitoring.
Before we explain anything, one question."

## Slide 2 · Hook · Speaker A (0:15–0:50)
"How many of you have had a plant die at home?
*(wait, people will raise hands)*
**Your plant was crying for days. You just couldn't hear it.**
This is not poetry. In 2023, scientists at Tel Aviv University recorded it: a thirsty plant makes small clicking sounds, 30 to 50 an hour. As loud as us talking. But too high for human ears. And it starts **before** the plant looks dry."

## Slide 3 · Space Station story · Speaker B (0:50–1:15)
"Now take that plant to space.
In 2015, flowers on the Space Station got mould. The fix from Earth was still on its way. An astronaut saved them by hand and wrote: *'Our plants aren't looking too good. Would be a problem on Mars.'*"

## Slide 4 · Earth is too far · Speaker B (1:15–1:40)
"On Mars it is worse. One message takes up to 22 minutes. Every 26 months, for about two weeks, Earth cannot send any command. And a dust storm can turn day into night. One such storm silenced NASA's Opportunity rover forever.
**On Mars, nobody from Earth can save your plant in time. The greenhouse must notice by itself.**"

## Slide 5 · LISTEN · Speaker B (1:40–2:20)
"So we asked: what if the greenhouse could **hear** its plants?
This is a real thirsty tomato. We slowed it down 11 times so you can hear it."
**DEMO 1:** switch to the web demo → tap **Thirsty tomato**. Let it play fully (~6 s). Silence in the room. Then tap **Empty pot**.
"That was a plant asking for water. And this is an empty pot: nothing.
Tiny air bubbles snap inside the stem as it dries. The thirstier it gets, the more it clicks."

## Slide 6 · How it works · Speaker C (2:20–3:30)
"Sapsonic does four things: an ear listens, it finds the clicks, a program names them (thirsty, cut, or just noise), and it **speaks**.
We trained our program on the real recordings from the scientists."
**DEMO 2:** web demo section 2 → "On sounds it had never heard before, it was right **[say your exact held-out number]** percent of the time. Guessing would get 33."
"And here is a real plant, live."
**DEMO 3:** section 3 → probe in dry soil → red **"I am thirsty"** + voice. Switch language to Tamil → tap Test voice. Pour water → green + "Thank you."
"The soil probe is Sapsonic's second opinion. The low-cost ultrasonic ear is our next build. We are telling you honestly which part is which."

## Slide 7 · Why listen · Speaker C (3:30–4:05)
"Why listen, and not just put a camera?
Zero light needed: it works in a dust storm and in the two-week Moon night, when a camera is blind.
One ear for a whole rack, not one camera per plant.
And about 150 bytes a day, small enough for a weak Mars link."

## Slide 8 · Two worlds · Speaker A (4:05–4:50)
"In January 2025, ISRO sprouted cowpea seeds in orbit in just four days. Their next run will be 30 to 45 days long. Those plants will need someone to listen.
And on Earth, the same ear lets a farmer here in Vellore water when the plant **asks**, not by guesswork. In Tamil, Hindi or English.
Next: we build the ear, we test it on cowpea, and we test it in a real polyhouse."

## Close (still slide 8) · Speaker A (4:50–5:00)
"Plants have always been asking for help.
**Plants cry before they wilt. Now someone's listening.** Thank you."

---

## If something fails on stage
- No sound from laptop → say "Imagine a soft tick, like bubble wrap" and show the waveform; move on.
- Arduino not found → close Serial Monitor; replug; if still no, show "Test voice" and say "here is what the plant says."
- Never invent a number. If the training script was not run, skip DEMO 2 and say "we trained it on their recordings; accuracy is in our repo."

## Q&A: one calm line each
| Question | Answer |
|---|---|
| Is this your discovery? | No. The discovery is Tel Aviv University's (Cell, 2023). We built the program on their open data, the speaking alert node, and the design for Mars. |
| Does a cheap mic really work? | Hobby bat detectors already use cheap ultrasonic MEMS mics with a Raspberry Pi. That is exactly our next build; we have not tested it on plants yet. |
| Why not just a soil-moisture sensor? | A soil sensor reads one spot of soil. The plant itself tells you how it feels, and one ear covers many plants. We use both. |
| Mars air is thin; does sound travel? | The greenhouse is pressurised for plants, so sound travels like on Earth. |
| What about fans and pumps noise? | Plant clicks are very high-pitched; most machine noise is lower. The scientists also recorded in a noisy greenhouse and the program still told them apart. |
| How accurate is it in real life? | Lab clips are cleaner than a real farm, and the public clips are not grouped by plant, so real accuracy may be lower. Testing on live plants is our next step. |
| Which crops? | Tomato and tobacco so far; corn, wheat, grape and cactus also click. We want to test cowpea next, the crop ISRO grew in orbit. |
| Cost? | Our target for the ear is under ₹1,500. The alert node uses a basic Arduino and a soil probe. |
| Patent? | Tel Aviv University holds a US patent on plant-sound monitoring. Ours is a student research prototype, and we credit them. |
