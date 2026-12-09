# Sapsonic research plan: plant sounds beyond drought, and outside the box

Two directions:
1. **New causes:** do plants click differently when the trouble is not drought or cutting (salt, nutrients, over-watering, pests, disease, pesticides, fertiliser or manure), and in crops other than tomato and tobacco?
2. **Real world:** can plant clicks be detected reliably outside a soundproof chamber (polyhouse, open field)?

No plan can guarantee acceptance. What reviewers reward is a clear gap, a clean experiment, honest statistics and open data. This plan is built around that.

---

## 1. What is already known (verified sources)

| Finding | Source |
|---|---|
| Tomato and tobacco emit airborne ultrasonic clicks when dried out or cut; unstressed plants are mostly silent | Khait et al., *Cell* 2023 [1] |
| Clicks can be detected from several metres away, in an acoustic chamber and in a greenhouse | Khait et al. 2023 [1], press release [2] |
| Click rate follows transpiration and rises then falls as drying continues (hump-shaped) | Khait et al. 2023 [1] |
| A classifier separated drought from control and cut from intact at roughly 70%; greenhouse classifier reached ~81% balanced accuracy with leave-one-plant-out testing | Khait et al. 2023 / preprint [1][3] |
| Leading explanation: cavitation (air bubbles) in the water-conducting xylem | Reviews [5][7] |
| Female moths use plant drought clicks when choosing where to lay eggs; deafened moths lose this preference | Seltzer et al., *eLife* 2025 [6] |
| Contact acoustic-emission (AE) sensors on stems can flag water stress before wilting, but are point-specific, unstable to attach, noise-sensitive and hard to scale | *Frontiers in Water* review 2026 [8] |
| Plant ultrasonics for smart agriculture is "still exploratory", with weak quantitative benchmarks and confounding by water stress | *Computers and Electronics in Agriculture* review 2026 [9] |
| Combined hydrogen-peroxide and water stress studied with acoustic emissions in chilli (*Capsicum annuum*) | PMC article [10] |
| Ultrasonic emissions also occur during freezing in xylem | PMC article [11] |
| Hardware survey: electret and MEMS microphones, MEMS reach ~100 kHz | Vande Velde et al., Forum Acusticum 2025 [4] |
| Multimodal (acoustic + VOC) plant stress localisation is an active topic | arXiv 2026 [12] |
| Acoustic monitoring is absent from irrigation research in one 24-year regional review | MDPI scoping review [13] |

**To check in the original paper before citing:** a *Cell* commentary [5] and a *Trends in Plant Science* forum [7] mention clicks during early viral infection (tobacco/tomato mosaic virus). The secondary sources disagree on the details. Read Khait et al. [1] yourselves before using it.

---

## 2. Gaps in previous work (your "loopholes")

These are the gaps a reviewer will accept as real, because the papers above state or show them.

1. **Only two main species.** Recordings are tomato and tobacco. Other species (wheat, corn, grape, cactus) were shown to click, but with little data. **No Indian crops** (cowpea, chilli, brinjal, okra, rice) have been studied.
2. **Only two stresses studied in depth:** drought and cutting. Salinity, nutrient deficiency, over-watering, pests, disease and chemicals have little or no airborne-click data. We found no peer-reviewed emission-rate data for herbicide, pesticide or nitrogen stress.
3. **The water confound.** Clicks are linked to water transport and transpiration [1][9]. Many stresses (salt, pesticide, disease) also change transpiration. So a paper claiming "pesticide makes plants click" will be rejected unless it separates the chemical effect from the water effect. **This is the single biggest reviewer attack, and the biggest opportunity.**
4. **Mostly controlled conditions.** Most data comes from a soundproof box with microphones about 10 cm away. Real noise sources (wind, rain, insects, bats, rodents, fans, pumps, electronics) are not characterised.
5. **No detection range or false-alarm numbers in the field.** How far does a click carry in a polyhouse? How many false clicks per hour does an empty polyhouse produce? Nobody has a benchmark.
6. **Expensive equipment.** Research-grade ultrasonic microphones are costly. Low-cost MEMS microphones have not been validated against them for plant clicks.
7. **Public data has a leakage risk.** The public clips are not labelled by individual plant, so random train/test splits can put clips from the same plant in both. (We saw this in our own work.) Our 97% / 77% numbers may be optimistic for this reason. Khait et al. used leave-one-plant-out testing for their greenhouse result.
8. **Single-click classification only.** Work classifies clicks one at a time. Patterns over time (rate, rhythm, day/night cycle, how the pattern changes as stress grows) are barely used.
9. **No standard benchmark dataset** for plant ultrasonics across species and stresses [9].

---

## 3. Research questions (pick 1 main + 1 support)

Pick a narrow question you can answer well. "Plants talk about everything" will be rejected; "Salt-stressed cowpea shows a different click pattern from drought-stressed cowpea, after controlling for transpiration" can be accepted.

**Direction A · Real-world detection (most feasible, strongest gap)**
- A1. How far can a low-cost MEMS ultrasonic microphone detect plant clicks in a polyhouse, compared with a reference microphone?
- A2. What is the background ultrasonic noise in a polyhouse and an open field (sources, rates, day vs night), and how many false clicks per hour does it create?
- A3. Can a classifier trained in a chamber still work in a polyhouse? If not, how much field data fixes it?

**Direction B · New stresses and crops**
- B1. Does salt stress produce clicks that differ from drought clicks (rate, pitch, shape) in cowpea or chilli?
- B2. Does over-watering (waterlogging) produce clicks at all? It is a common farm problem and the opposite of drought.
- B3. Does nutrient deficiency, or excess fertiliser/manure, change click rate, after controlling for soil moisture?
- B4. Does a pesticide or herbicide change click rate, compared with a water-only spray and a solvent-only spray?
- B5. Do the click patterns of cowpea, chilli and brinjal differ from tomato under drought?

**Suggested combination for a first paper:** **A1 + A2** (real-world detection with a low-cost microphone) **or** **B1 + B2** (salt and waterlogging vs drought in one Indian crop). Both are narrow, new, and doable with your resources.

**Avoid saying "plants talk" or "casually talk"** in the paper. Reviewers see it as anthropomorphism. Use "acoustic emissions", "acoustic signatures" or "stress-related ultrasonic emissions".

---

## 4. Experiment design (what reviewers check first)

### 4.1 Groups and controls
- **Treatment groups** plus a **well-watered control** group.
- **Empty pot with soil** (same soil, same treatment) to catch sounds that come from soil, water or the pot, not the plant.
- **Dead or detached plant material** as a negative control (optional but strong).
- For chemicals: **mock spray with water** and **solvent/surfactant-only spray**, so the spraying itself and the wetting are not mistaken for a plant response.
- For fertiliser/manure: **dose levels** (none, normal, excess) and matching soil-moisture readings.

### 4.2 Replicates and fairness
- Several plants per group, decided **before** the experiment (do a simple power estimate; ask your statistics faculty).
- **Randomise** plant positions and recording order.
- **Blind** the person labelling clicks to the treatment where possible.
- Record the **same number of hours** per plant, at the same times of day.

### 4.3 Ground truth: measure the plant, not just the sound
This is how you beat the water confound.
- **Soil moisture** (probe) and **pot weight** (daily, for water loss / transpiration).
- **Leaf temperature** (cheap IR thermometer) and, if available, **stomatal conductance** (porometer) or leaf water potential.
- Photos at fixed times for visible symptoms.
- Room **temperature, humidity and light** logs.
Then test: "Does the treatment change clicks **beyond** what the change in transpiration explains?" (e.g., include transpiration as a covariate in the model).

### 4.4 Recording
- One microphone per plant at a fixed distance (start at 10 cm as in [1], then test longer distances for Direction A).
- Sampling rate at least 250–500 kHz for a reference microphone; record the low-cost microphone side by side.
- Save **raw audio + metadata** (plant ID, group, time, distance, mic, temperature, humidity).
- For field work, record **empty-field / empty-polyhouse** sessions with no plants nearby to measure false clicks.

### 4.5 Analysis
- **Leave-one-plant-out** testing (never random clip splits). This closes the leakage gap in section 2.
- Report **balanced accuracy with confidence intervals**, confusion matrix, and per-class recall. Report chance level.
- Compare against a **simple baseline** (e.g., click rate alone, or soil moisture alone). If your method doesn't beat soil moisture for water stress, say so; the value may be in stresses soil moisture can't see.
- For time patterns: click rate per hour, day/night profile, and change over days.
- For Direction A: detection rate vs distance, false clicks per hour, signal-to-noise ratio.
- Share code and data (Zenodo, Dryad or GitHub) under an open licence. Open data raises trust and citations.

### 4.6 Safety and ethics
- Pesticides and herbicides: use recommended doses, gloves, masks, ventilation and proper disposal, with permission from your lab in-charge.
- Report any plant that died or was excluded, and why.

---

## 5. Hardware (low cost)

| Part | Purpose |
|---|---|
| Ultrasonic MEMS microphone + amplifier | Low-cost ear to validate |
| Reference ultrasonic microphone + recorder (borrow from a bat-research or acoustics lab if possible) | Ground truth for comparison |
| Raspberry Pi or a fast ADC board | Recording at high sample rate |
| Soil-moisture probes, kitchen scale, IR thermometer, temperature-humidity logger | Plant ground truth |
| Simple foam-lined box | Low-cost "quiet chamber" for indoor runs |

Verify each microphone's frequency response in its datasheet before buying.

---

## 6. Why papers in this area get rejected, and how to avoid it

| Rejection reason | Fix |
|---|---|
| Overclaiming ("plants talk", "detects all diseases") | Narrow question, careful words, report limits |
| No controls for soil, water or spraying sounds | Empty pots, mock sprays, solvent controls |
| Water confound not addressed | Measure transpiration and soil moisture; include as covariate |
| Data leakage (same plant in train and test) | Leave-one-plant-out testing |
| Too few plants, no statistics | Pre-decided sample size, confidence intervals, simple tests |
| Only accuracy, no baseline | Compare with click rate alone and soil moisture alone |
| Lab results claimed for the field | Separate chamber and field results clearly |
| Not reproducible | Share data, code, setup photos, microphone specs |
| Weak related work | Cite [1]–[13] and explain the exact gap you fill |
| Predatory journal | Check the journal against Scopus/Web of Science and your university list |

---

## 7. Paper structure

1. **Title:** specific, e.g. *"Airborne ultrasonic emissions of cowpea under salt and waterlogging stress compared with drought"* or *"Low-cost detection of plant ultrasonic emissions in a polyhouse: range, noise and false alarms"*.
2. **Abstract:** gap → what you did → main numbers → limit → meaning.
3. **Introduction:** plant stress monitoring need; Khait et al. [1]; reviews [8][9]; the exact gap from section 2.
4. **Materials and methods:** plants, treatments, controls, recording, ground-truth measurements, analysis, statistics.
5. **Results:** click rates by group over time; classifier with leave-one-plant-out; covariate analysis; (field) range and false clicks.
6. **Discussion:** what's new, the water confound, comparison with [1], limits, next steps (space greenhouses, Indian farms).
7. **Data and code availability.**
8. **References.**

**Where to submit (check scope and indexing first):** start with a **preprint** (bioRxiv) to timestamp the idea. Then a peer-reviewed conference (e.g., IEEE sensors or agri-tech conferences) or journals in plant methods, sensors or smart agriculture. Ask your faculty guide which ones your department recognises.

---

## 8. Suggested timeline (12 weeks)

| Weeks | Work |
|---|---|
| 1–2 | Read [1], [5]–[9] fully; fix the question; get lab permission; buy/borrow hardware |
| 3 | Pilot run: 2–3 plants, check microphones, noise and controls |
| 4–8 | Main experiment with all groups and ground-truth measurements |
| 9–10 | Analysis with leave-one-plant-out; figures |
| 11 | Write; faculty review |
| 12 | Preprint + submission |

---

## 9. One-line summary for your guide

"Earlier work proved tomato and tobacco click under drought and cutting in a quiet chamber. We test **[salt and waterlogging stress in cowpea]** / **[detection with a low-cost microphone in a real polyhouse]**, with proper controls for water loss and leave-one-plant-out testing, and we share the data."

---

## References

1. Khait I. et al. Sounds emitted by plants under stress are airborne and informative. *Cell* 186(7), 2023. https://www.cell.com/cell/fulltext/S0092-8674(23)00262-3 · PDF: https://www.plant-ditech.com/images/pdf/Sounds_article_-_Khait_et_al_2023.pdf
2. Cell Press news release: Stressed plants emit airborne sounds that can be detected from over a meter away. https://www.eurekalert.org/news-releases/983739
3. Khait I. et al. Plants emit informative airborne sounds under stress (bioRxiv preprint). https://www.biorxiv.org/content/10.1101/507590v4.full.pdf
4. Vande Velde J. et al. Plant health monitoring using acoustics. Forum Acusticum 2025. https://doi.org/10.61782/fa.2025.0682
5. Robert D. Plant bioacoustics: The sound expression of stress. *Cell* 2023 (commentary). https://www.cell.com/cell/fulltext/S0092-8674(23)00222-2
6. Seltzer R. et al. Female moths incorporate plant acoustic emissions into their oviposition decision-making process. *eLife* 2025. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12768406/
7. Hussain M. et al. Plants can talk: a new era in plant acoustics. *Trends in Plant Science* 2023. https://www.cell.com/trends/plant-science/abstract/S1360-1385(23)00205-4
8. Review on acoustic emission for plant water stress. *Frontiers in Water* 2026. https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2026.1973897/full
9. Tuning into plant ultrasonics: Can acoustics enable smart agriculture? *Computers and Electronics in Agriculture* 2026. https://www.sciencedirect.com/science/article/pii/S0168169926008720
10. Stress responses to hydrogen peroxide and hydric stress-related acoustic emissions in *Capsicum annuum*. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12389487/
11. Ultrasonic emissions during ice nucleation and propagation in plant xylem. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5024006/
12. Acoustic, VOC, and multimodal stress source localization in the Internet of Plants. arXiv 2026. https://arxiv.org/pdf/2606.16618
13. Opportunities and challenges of sensor- and acoustic-based irrigation monitoring technologies in South Africa: a scoping review. MDPI 2026. https://www.mdpi.com/2624-7402/8/5/161
14. Plant bioacoustics: decoding ultrasonic emissions (review). https://pubmed.ncbi.nlm.nih.gov/42605891/
15. Xylem cavitation resistance can be estimated based on time-dependent rate of acoustic emissions. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4744691/
16. Dataset: Recorded plant sounds (Khait et al.), Dryad, CC0. https://doi.org/10.5061/dryad.jwstqjqf7

Read every paper you cite in full; some details above come from abstracts and secondary summaries.
