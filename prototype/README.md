# Sapsonic prototype: run it tonight (about 30 minutes)

## 1. Get the real plant sounds (5 min)
1. Open https://datadryad.org/dataset/doi:10.5061/dryad.jwstqjqf7 in a browser → download **PlantSounds.zip** (10 MB, free, CC0).
2. Put it in this `prototype/` folder (no need to unzip).

## 2. Train + make the audible clips (5 min)
```
pip install numpy scipy scikit-learn matplotlib
python train_sapsonic.py PlantSounds.zip
```
It prints the accuracy for 4 questions and writes `results.json`, `confusion.png`, the slowed real clicks in `web/audio/`, and `web/replay.json` (real clips the model never saw in training, with its verdicts) for the console.
**Write down the first line's held-out number: it is the number you say on stage.** Never round it up.

## 3. The Mars Greenhouse Console (the demo)
```
cd web
python -m http.server 8000
```
Open **http://localhost:8000** in Chrome or Edge, full screen (F11). Laptop volume to max; a speaker if you can.
- **Start mission** (or Space): one Mars day replayed at 60× (1 second = 1 minute). Every sound is a real recording from the test set, and every verdict is the trained model's own answer. Mistakes show in yellow in the log; do not hide them.
- Around T+00:20 Tray 2 (tomato) turns red and the voice says "Your plant is thirsty". Tray 3 follows, then Tray 4 gets a cut-stem alert near T+01:00. The exact timing changes a little each run.
- **Dust storm** (or D): the camera goes black; the ear keeps hearing.
- **Water it** on a red tray → "Thank you" voice, tray back to green.
- Language: English / Tamil / Hindi. "Hear clicks" plays each plant click slowed 11×.
- If `replay.json` is missing the console says so and shows nothing. It never makes up a sound.

## 4. Extra screens
- `web/lab.html`: hear single plant clips, see the accuracy and confusion matrix.
- Optional, if you have an Arduino + soil probe: `arduino/sapsonic_alert/` (probe AO → A0, buzzer → pin 8, 9600 baud; set `DRY_RAW`/`WET_RAW`), then "Connect plant" in `lab.html`. Not needed for the pitch.
- Works offline once loaded.

## Honest lines for Q&A
- The sounds and the finding are from Tel Aviv University (Cell, 2023). **What we built:** the program that tells the sounds apart, the Mars greenhouse console with voice alerts, and the Mars design.
- The console is a **replay** of real recordings, not a live greenhouse. If asked: "These are real plant sounds our model never heard in training; the live ultrasonic ear is our next build."
- Tested on unseen plants the scores stay close (75% vs 77%; 97% plant vs noise). New background noise is harder, so real-greenhouse accuracy may be lower. We say so.
