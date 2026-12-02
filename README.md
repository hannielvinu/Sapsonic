# Sapsonic

**Plants cry before they wilt. Now someone's listening.**

Soil-Thon 2026 (VIT Vellore) · Theme: *Can you grow your food on Mars or the Moon?* · Track 4: Remote Monitoring of Plant Growth

## The idea
Thirsty plants make tiny clicking sounds, 30–50 an hour, as loud as people talking but too high for human ears, and they start **before** the plant looks dry (Khait et al., *Cell*, 2023).
On Mars, Earth is too far to help: a message takes up to 22 minutes, and for about two weeks every 26 months no commands can be sent at all. So the greenhouse must notice by itself.
Sapsonic listens to the plants, names the sound (thirsty, cut, or just noise) and speaks up in English, Tamil or Hindi.

Why listening suits Mars: it needs no light (dust storms, the two-week Moon night), one ear covers a whole rack, and click counts need only ~150 bytes a day.

## What is in this repo
| Folder | What it does | Status |
|---|---|---|
| `prototype/train_sapsonic.py` | Learns plant sounds from the public Tel Aviv recordings; held-out accuracy, confusion matrix, audible slowed clips | Built |
| `prototype/web/index.html` | Mars Greenhouse Console: replays real held-out plant sounds through the trained model; trays turn red, the crew is warned out loud, dust-storm mode | Built |
| `prototype/arduino/` | Optional soil-probe alert node (second opinion) | Built, optional |
| `prototype/web/lab.html` | Hear single plant clips, see the accuracy | Built |
| Ultrasonic ear (MEMS mic + Raspberry Pi Pico) | Hears clicks from live plants | Next build |
| `deck/` | Presentation (PDF + PPTX) and its HTML source | Built |

## Run it
See `prototype/README.md`. Short version:
```
pip install numpy scipy scikit-learn matplotlib
python prototype/train_sapsonic.py PlantSounds.zip      # download from the Dryad link below
cd prototype/web && python -m http.server 8000           # open http://localhost:8000 in Chrome/Edge
```

## Credits
- Plant sound discovery and recordings: Khait I. et al., "Sounds emitted by plants under stress are airborne and informative", *Cell* 186(7), 2023. Dataset: https://doi.org/10.5061/dryad.jwstqjqf7 (CC0).
- Tel Aviv University holds US patent 12,480,915 ("Plant-monitor"). This repo is a student research prototype.
- Photos in the deck: NASA Image and Video Library (public domain).
