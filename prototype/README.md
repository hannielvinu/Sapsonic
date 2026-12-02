# Sapsonic prototype: run it tonight (about 30 minutes)

## 1. Get the real plant sounds (5 min)
1. Open https://datadryad.org/dataset/doi:10.5061/dryad.jwstqjqf7 in a browser → download **PlantSounds.zip** (10 MB, free, CC0).
2. Put it in this `prototype/` folder (no need to unzip).

## 2. Train + make the audible clips (5 min)
```
pip install numpy scipy scikit-learn matplotlib
python train_sapsonic.py PlantSounds.zip
```
It prints the accuracy for 4 questions and writes `results.json`, `confusion.png`, and the slowed real clicks in `web/audio/`.
**Write down the first line's held-out number: it is the number you say on stage.** Never round it up.

## 3. Arduino alert node (15 min)
- Parts: Arduino Uno/Nano, soil-moisture probe, LED (or onboard LED 13), buzzer (optional), a pot with soil, a cup of water.
- Wiring: probe AO → A0, VCC → 5V, GND → GND; buzzer → pin 8.
- Open `arduino/sapsonic_alert/sapsonic_alert.ino`, upload, open Serial Monitor at 9600.
- Calibrate: probe in dry air → note `raw` → set `DRY_RAW`; probe in water → set `WET_RAW`; upload again.
- **Close Serial Monitor** before the web demo (only one program can use the port).

## 4. The web demo (one screen for the whole pitch)
```
cd web
python -m http.server 8000
```
Open **http://localhost:8000** in **Chrome or Edge** (needed for "Connect plant").
- Section 1: tap "Thirsty tomato" → the room hears real plant clicks. Turn the laptop volume to max; use a speaker if you can.
- Section 2: your real accuracy.
- Section 3: "Connect plant" → choose the Arduino port. Probe in dry soil → red "I am thirsty" + voice. Pour water → green + "Thank you". Language: English / Tamil / Hindi.
- Works offline once loaded (fonts fall back to system fonts).

## Honest lines for Q&A
- The sounds and the finding are from Tel Aviv University (Cell, 2023). **What we built:** the program that tells the sounds apart, the alert node, and the Mars design.
- Our low-cost ultrasonic ear is the **next build**; tonight's live sensor is the soil probe, used as Sapsonic's second opinion.
- Public clips are not grouped by plant, so our accuracy may be higher than in a real greenhouse. We say so.
