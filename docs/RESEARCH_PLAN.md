# Sapsonic research plan: plant sounds beyond drought, and outside the chamber

Two directions:
1. **New causes and crops:** do plants emit different ultrasonic clicks under stresses other than drought and cutting (salt, nutrients, waterlogging, pests, disease, pesticides, fertiliser or manure), and in crops other than tomato and tobacco?
2. **Real world:** can plant clicks be detected reliably outside an acoustic chamber (polyhouse, open field)?

No plan can guarantee acceptance. Reviewers reward a clear gap, a clean experiment, honest statistics and open data. This plan is built around that.

**Verification status.** Every fact below was checked against the source itself on 9 Dec 2026, except where marked *[not verified]*. For Khait et al. 2023 we read the full paper text.

---

## 1. What is already known

### 1.1 Khait et al., *Cell* 2023 (read in full) [1]
*Khait I., Lewin-Epstein O., Sharon R., …, Sade N., Yovel Y., Hadany L. "Sounds emitted by plants under stress are airborne and informative." Cell 186, 1328–1336, 30 March 2023. doi:10.1016/j.cell.2023.03.009*

| Finding | What the paper says |
|---|---|
| Stresses tested | Drought and stem cutting in detail; sounds also recorded from **tomato infected with tobacco mosaic virus (TMV)** (Figure S3F) |
| Main species | Tomato (*S. lycopersicum* 'Hawaii 7981') and tobacco (*N. tabacum* 'Samsun NN') |
| Other species (small survey) | Wheat, corn, grapevine (Cabernet Sauvignon), pincushion cactus (*Mammillaria spinosissima*), henbit (*Lamium amplexicaule*); **not** from woody parts of almond and grapevine |
| Click rates | Drought: **35.4 ± 6.1 /h (tomato)**, **11.0 ± 1.4 /h (tobacco)**. Cut: **25.2 ± 3.2 /h (tomato)**, **15.2 ± 2.6 /h (tobacco)**. All controls: **below 1 /h** |
| Setup | Three plants per **50 × 100 × 150 cm acoustic box**, two directional microphones per plant at **10 cm**; controls include pots with soil but no plant, the same plant before treatment, and untreated neighbours |
| Frequency | Ultrasonic range 20–100 kHz (analysed 20–150 kHz); mean peak frequencies around 50–58 kHz depending on group |
| Detection distance | Estimated detectable from **3–5 m** ("several meters") |
| Classification | ~**70%** accuracy for each pair of plant type/stress; **>98%** for plant sounds vs. empty-pot / noise; a CNN separated dry-tomato sounds from empty-greenhouse noise at **99.7%** balanced accuracy (cross-validation); in the greenhouse, drought-stressed vs. control plants were told apart by their number of plant sounds at **84%** balanced accuracy; single sounds from very dry (VWC < 0.01) vs. moister (VWC > 0.05) soil at **81%** balanced accuracy with **leave-one-plant-out** cross-validation |
| Transpiration | Sounds per hour correlate with transpiration rate, but as dehydration continues **transpiration falls while sound emission does not** |
| Mechanism | At least part of the sounds likely come from **cavitation** (air bubbles forming and collapsing in the xylem); authors say understanding of the mechanism is "still rudimentary" |
| Environments | Acoustic chamber and greenhouse only |

**The authors' own "Limitations of the study" (this is your strongest citation):**
1. Only a limited number of species; should be tested on more species from different families.
2. "Future studies could explore the sounds emitted under different conditions… Other potential conditions include **different pathogens, cold, herbivores attack, UV radiation**, and other life stages of the plant species, such as **flowering**."
3. The sound emission mechanism is "still rudimentary".
4. Results were obtained only in an acoustic chamber or a greenhouse. "**Recording and analysis of plant sounds in the field, with a wider range of background noises, would present additional challenges.**"

Your two directions are exactly limitations 2 and 4. Quote them in your introduction.

### 1.2 Other verified work

| Source | What it shows | Use in your paper |
|---|---|---|
| Seltzer R., …, Hadany L., Yovel Y. *eLife* 13:RP104700 (2026; preprint 2024). doi:10.7554/eLife.104700 [2] | Female Egyptian cotton leafworm moths (*Spodoptera littoralis*) laid more eggs near speakers playing drought-plant clicks when no plant was present; **with real plants present, preference reversed** to silent plants; deafened moths showed no preference | Plant clicks matter ecologically (pests may hear them) |
| Charrier G., …, Mayr S. *New Phytologist* 207(3):570–578 (2015). doi:10.1111/nph.13361 [3] | Ultrasonic emissions recorded with contact sensors on branches during **freezing** (mainly Norway spruce) | Another stress (cold) produces emissions; supports "cold" as a direction |
| Nolf M., …, Mayr S. *New Phytologist* 208(2):625–632 (2015). doi:10.1111/nph.13476 [4] | Time-dependent rate of acoustic emissions estimates xylem cavitation resistance across 16 woody species and 3 crop cultivars | Background on contact acoustic emission and cavitation |
| Vande Velde J., da Silva B., Touhafi A., Segers L. "Plant Health Monitoring using Acoustics." Forum Acusticum / EuroNoise 2025, pp. 4427–4434. doi:10.61782/fa.2025.0682 [5] | Review of plant acoustics, recording hardware, ML; notes open challenges such as standard protocols | Hardware and related-work section |
| Ghanghas S., Sihag N., Dhanger P. "Smart water management in agriculture…" *Frontiers in Water* 8 (2026), review. doi:10.3389/frwa.2026.1973897 [6] | States acoustic-emission sensors detect drought-induced cavitation and can indicate water stress before visible wilting; lists limitations: point-specific measurement, limited spatial scalability, sensor-coupling instability, environmental noise, signal attenuation in dense canopies (attributed to Saha & Rastogi 2026) | Limits of **contact** sensors → motivates **airborne** sensing |
| Nxumalo G.S., Ramabulana T.S., Vilakazi N.F., Nagy A. *AgriEngineering* 8(5):161 (2026), scoping review. doi:10.3390/agriengineering8050161 [7] | Found **no peer-reviewed studies applying acoustic monitoring to irrigation** in South African research (2000–2025) | Shows field acoustic monitoring is under-studied (regional evidence only) |
| Kilic A.B., Akan O.B. arXiv:2606.16618 (June 2026), preprint [8] | Locates a stress source using acoustic arrival times + VOC models across "agent plants"; **evaluated in simulation only**, not on real plants | Shows interest in field networks; real-plant validation is missing |
| Godínez-Mendoza P.L., …, Guevara-González R.G. *Plants* 14(16):2591 (2025). doi:10.3390/plants14162591 [9] | **Plays** sound frequencies (from earlier hydric-stress recordings) **to** chilli plants, alone or with hydrogen peroxide, and measures plant responses. It does **not** record emissions from the plants | Cite only as "sound applied to plants", a different question. Do not cite it as evidence of chemical-stress emissions |

*[not verified: pages blocked]* These exist per search results but their content was not checked. Read them before citing:
- Robert D. "Plant bioacoustics: The sound expression of stress." *Cell* 2023 (commentary on [1]).
- Hussain M. et al. "Plants can talk: a new era in plant acoustics." *Trends in Plant Science* 2023 (forum).
- "Tuning into plant ultrasonics: Can acoustics enable smart agriculture?" *Computers and Electronics in Agriculture* 2026.
- "Plant bioacoustics: decoding ultrasonic emissions." (PubMed 42605891).

---

## 2. Gaps in previous work (your "loopholes")

1. **Few species.** Detailed data only for tomato and tobacco; five other taxa in a small survey [1]. **No Indian crops** (cowpea, chilli, brinjal, okra, rice).
2. **Few stresses.** Drought and cutting in detail; TMV infection shown only briefly [1]. The authors themselves list pathogens, cold, herbivores, UV and flowering as untested [1]. In our search we found **no peer-reviewed airborne-click data for salinity, nutrient deficiency, waterlogging, fertiliser/manure, pesticides or herbicides**. (A search cannot prove absence; do your own Scopus/Google Scholar search and state its date and terms.)
3. **No field data.** Only chamber and greenhouse; the authors say field recording "would present additional challenges" [1]. No published detection-range or false-alarm numbers for a polyhouse or open field.
4. **The water confound.** Sound rate correlates with transpiration [1]. Salt, disease and chemicals also change water uptake and transpiration. A claim like "pesticide causes clicks" must show the effect goes **beyond** what water changes explain. (This is our reasoning based on [1]; reviewers will raise it.)
5. **Contact sensors don't scale.** Stem-mounted acoustic sensors are point-specific and unstable to attach [6]. Airborne microphones avoid this, but low-cost airborne microphones are not validated for plant clicks.
6. **Mechanism unclear.** Cavitation is proposed for at least part of the sounds; the authors call understanding "rudimentary" [1].
7. **Generalisation to new environments.** The public Dryad clips carry plant IDs in their file names [10]. In our re-analysis, accuracy barely drops on unseen plants (thirsty/cut/noise 77.4% → 75.1%; plant vs noise 97.2% → 97.2%), but plant-vs-noise falls to 75.9% when the background-noise recording session is unseen. The dataset has only 5 noise sessions, so this is preliminary, but it points to new environments as the real obstacle.
8. **Per-click focus.** Patterns over hours and days (rate, rhythm, day/night) are much less explored than single-click classification.

---

## 3. Research questions (pick 1 main + 1 support)

A narrow question you can answer well beats a broad one. "Plants talk about everything" will be rejected.

**Direction A · Real-world detection**
- A1. Detection rate of a low-cost ultrasonic MEMS microphone vs. a reference microphone at 10 cm, 50 cm, 1 m, 2 m, 3 m in a polyhouse.
- A2. Background ultrasonic noise in an empty polyhouse and open field: sources, false "clicks" per hour, day vs. night.
- A3. Does a classifier trained in a chamber still work in a polyhouse? How much field data is needed to fix it?

**Direction B · New stresses and crops**
- B1. Salt stress vs. drought in cowpea or chilli: rate, pitch and shape of clicks.
- B2. Waterlogging (over-watering): does it produce clicks at all?
- B3. Nutrient deficiency or excess fertiliser/manure: changes in click rate, controlling for soil moisture.
- B4. Pesticide or herbicide: click rate vs. water-only spray and solvent-only spray.
- B5. Cold or UV (named as open by [1]).
- B6. Drought clicks in cowpea, chilli, brinjal vs. tomato.

**Suggested first paper:** A1 + A2 (low-cost detection in a real polyhouse), **or** B1 + B2 (salt and waterlogging vs. drought in one Indian crop).

**Wording:** avoid "plants talk". Use "stress-related airborne ultrasonic emissions".

---

## 4. Experiment design (copy the strengths of [1])

### 4.1 Groups and controls ([1] used all of the first three)
- Well-watered control plants.
- **Pots with soil but no plant**, given the same treatment.
- **Self-control:** the same plant recorded before treatment.
- For chemicals: **water-only spray** and **solvent/surfactant-only spray**.
- For fertiliser/manure: dose levels (none, recommended, excess).

### 4.2 Fairness
- Several plants per group, number fixed **before** starting (ask your statistics faculty for a power estimate).
- Randomise positions and recording order; blind the labeller to treatment where possible.
- Same recording hours per plant; log time of day (emissions vary over the day [1]).

### 4.3 Ground truth: measure the plant, not only the sound
- Soil moisture (volumetric water content) and daily pot weight (water loss).
- Leaf temperature (IR thermometer); stomatal conductance or leaf water potential if your lab has the equipment.
- Room temperature, humidity and light.
- Photos at fixed times.
Analyse whether treatment changes click rate **after accounting for** transpiration and soil moisture.

### 4.4 Recording
- Microphone at 10 cm as in [1], plus longer distances for Direction A.
- Sampling rate high enough for 20–150 kHz (e.g., 500 kHz as in the public dataset [10]).
- Save raw audio + metadata (plant ID, group, time, distance, microphone, temperature, humidity).
- Direction A: record empty polyhouse / empty field sessions to count false clicks.

### 4.5 Analysis
- **Leave-one-plant-out** cross-validation [1]. Never random clip splits.
- Balanced accuracy with confidence intervals, confusion matrix, per-class recall, chance level.
- Baselines: click rate alone; soil moisture alone.
- Time patterns: clicks per hour, day/night profile, change over days.
- Direction A: detection rate vs. distance, false clicks per hour, signal-to-noise ratio.
- Publish data and code (Zenodo, Dryad or GitHub) with an open licence.

### 4.6 Safety and ethics
Pesticides/herbicides at label doses, with gloves, mask, ventilation, correct disposal, and your lab in-charge's permission. Report excluded plants and why.

---

## 5. Hardware

| Part | Purpose |
|---|---|
| Ultrasonic MEMS microphone + amplifier | Low-cost sensor to validate (check datasheet frequency response) |
| Reference ultrasonic microphone + recorder (borrow from an acoustics or bat-research lab) | Ground truth |
| Raspberry Pi or fast ADC board | High-sample-rate recording |
| Soil-moisture probe, kitchen scale, IR thermometer, temperature-humidity logger | Plant ground truth |
| Foam-lined box | Low-cost quiet chamber for indoor runs |

---

## 6. Why papers get rejected, and the fix

| Rejection reason | Fix |
|---|---|
| Overclaiming ("plants talk") | Narrow question, careful words, list limits |
| No controls for soil, water or spraying sounds | Empty pots, self-control, mock and solvent sprays |
| Water confound ignored | Measure transpiration and soil moisture; use as covariates |
| Data leakage | Leave-one-plant-out |
| Too few plants, no statistics | Pre-set sample size, confidence intervals |
| No baseline | Compare with click rate alone and soil moisture alone |
| Lab results claimed for the field | Report chamber and field results separately |
| Not reproducible | Share data, code, setup photos, microphone specs |
| Citing unread or misread papers | Read every cited paper; e.g. [9] plays sounds to plants, it does not record them |
| Predatory journal | Check Scopus / Web of Science and your university list |

---

## 7. Paper structure

1. **Title** (specific): e.g. *"Airborne ultrasonic emissions of cowpea under salt and waterlogging stress compared with drought"* or *"Low-cost detection of plant ultrasonic emissions in a polyhouse: range, background noise and false alarms."*
2. **Abstract:** gap → method → main numbers → limit → meaning.
3. **Introduction:** stress monitoring need; [1] and its limitations; [6] contact-sensor limits; your exact gap.
4. **Methods:** plants, treatments, controls, recording, ground truth, analysis.
5. **Results:** click rates over time; leave-one-plant-out classification; covariate analysis; (field) range and false clicks.
6. **Discussion:** what's new, water confound, comparison with [1], limits, applications (polyhouses, space greenhouses).
7. **Data and code availability.**

**Where:** preprint first (bioRxiv), then a peer-reviewed venue your department recognises (sensors, plant methods or smart-agriculture journals/conferences). Ask your guide.

---

## 8. Timeline (12 weeks)

| Weeks | Work |
|---|---|
| 1–2 | Read [1] fully (including supplementary Figure S3F) and [2]–[7]; fix the question; lab permission; hardware |
| 3 | Pilot with 2–3 plants; test microphones, noise, controls |
| 4–8 | Main experiment with ground-truth measurements |
| 9–10 | Analysis (leave-one-plant-out), figures |
| 11 | Writing, faculty review |
| 12 | Preprint + submission |

---

## 9. One-line summary for your guide

"Khait et al. (Cell 2023) showed tomato and tobacco emit ultrasonic clicks under drought and cutting in a chamber and greenhouse, and named other stresses and field recording as open problems. We test **[salt and waterlogging in cowpea]** / **[low-cost detection in a real polyhouse]**, with controls for water loss and leave-one-plant-out testing, and share the data."

---

## References (verified unless marked)

1. Khait I. et al. Sounds emitted by plants under stress are airborne and informative. *Cell* 186:1328–1336 (2023). https://doi.org/10.1016/j.cell.2023.03.009
2. Seltzer R. et al. Female moths incorporate plant acoustic emissions into their oviposition decision-making process. *eLife* 13:RP104700 (2026). https://doi.org/10.7554/eLife.104700 · https://pmc.ncbi.nlm.nih.gov/articles/PMC12768406/
3. Charrier G. et al. Ultrasonic emissions during ice nucleation and propagation in plant xylem. *New Phytologist* 207(3):570–578 (2015). https://doi.org/10.1111/nph.13361
4. Nolf M. et al. Xylem cavitation resistance can be estimated based on time-dependent rate of acoustic emissions. *New Phytologist* 208(2):625–632 (2015). https://doi.org/10.1111/nph.13476
5. Vande Velde J., da Silva B., Touhafi A., Segers L. Plant Health Monitoring using Acoustics. Forum Acusticum / EuroNoise 2025, pp. 4427–4434. https://doi.org/10.61782/fa.2025.0682
6. Ghanghas S., Sihag N., Dhanger P. Smart water management in agriculture: convergence of sensors, imaging, AI, precision irrigation, and robotics systems. *Frontiers in Water* 8 (2026). https://doi.org/10.3389/frwa.2026.1973897
7. Nxumalo G.S., Ramabulana T.S., Vilakazi N.F., Nagy A. Opportunities and challenges of sensor- and acoustic-based irrigation monitoring technologies in South Africa: a scoping review. *AgriEngineering* 8(5):161 (2026). https://doi.org/10.3390/agriengineering8050161
8. Kilic A.B., Akan O.B. Acoustic, VOC, and Multimodal Stress Source Localization in the Internet of Plants. arXiv:2606.16618 (2026), preprint. https://arxiv.org/abs/2606.16618
9. Godínez-Mendoza P.L. et al. Stress responses to hydrogen peroxide and hydric stress-related acoustic emissions (MHAF) in *Capsicum annuum* L. *Plants* 14(16):2591 (2025). https://doi.org/10.3390/plants14162591
10. Khait I. et al. Recorded plant sounds (dataset). Dryad, CC0. https://doi.org/10.5061/dryad.jwstqjqf7
11. *[not verified]* Robert D. Plant bioacoustics: The sound expression of stress. *Cell* (2023). https://www.cell.com/cell/fulltext/S0092-8674(23)00222-2
12. *[not verified]* Hussain M. et al. Plants can talk: a new era in plant acoustics. *Trends in Plant Science* (2023). https://www.cell.com/trends/plant-science/abstract/S1360-1385(23)00205-4
13. *[not verified]* Tuning into plant ultrasonics: Can acoustics enable smart agriculture? *Computers and Electronics in Agriculture* (2026). https://www.sciencedirect.com/science/article/pii/S0168169926008720
