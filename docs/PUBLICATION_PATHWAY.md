# Publishing without a lab experiment: the pathway

You cannot run the full experiments now. You can still publish, as long as the paper type matches what you actually did. A paper that only says "here is a method we propose" with no evidence is usually rejected as a research article. These formats are designed for work without new lab data.

No route guarantees acceptance. Picking the right format, the right venue and doing it rigorously gives you the best chance.

---

## Option 1 (recommended): computational study on the public dataset + proposed framework

**Why it's strongest:** it has real results, not just ideas, and needs only a laptop.

The public Dryad dataset (Khait et al., CC0) has **5,477 clips with plant IDs** in the file names (`id_<plant>_sound_<n>`): 170 plants across four plant classes, plus 5 noise recording sessions. That lets you test things the original paper did not.

**Pilot results we already have (5-fold cross-validation, random forest, 24 handcrafted features):**

| Task | Random clip split | Unseen plants | Unseen noise session |
|---|---|---|---|
| Thirsty / cut / noise | 77.4% | 75.1% | 61.2% |
| Plant vs noise | 97.2% | 97.2% | 75.9% |
| Thirsty vs cut | 70.1% | 67.1% | n/a |

(The 61.2% row hides both plants and noise sessions.)

**Story of the paper:**
"Plant-sound classifiers generalise well to new plants but poorly to new background environments. We quantify this on the public dataset, and propose a field-ready protocol (noise library, grouped validation, low-cost sensors) to fix it."

**What to add to make it publishable:**
1. **Benchmark several models:** random forest, SVM, gradient boosting, a small CNN on spectrograms. Compare against the features used by Khait et al.
2. **Three validation schemes:** random clip split, leave-one-plant-out, leave-one-noise-session-out. Report balanced accuracy with confidence intervals.
3. **Noise robustness test:** mix plant clicks with greenhouse-noise clips at different loudness ratios (signal-to-noise), and show where accuracy breaks down. This is a simulation of field conditions using real recordings.
4. **Feature explanation:** which pitch bands and shapes matter most (feature importance / SHAP).
5. **Proposed framework (theory part):** a field protocol for new stresses and crops: controls, ground-truth measurements, grouped validation, low-cost microphone validation. This is where your salt / pesticide / manure / new-crop ideas go, clearly labelled **"proposed, not yet tested"**.
6. **Open code** on GitHub/Zenodo so anyone can reproduce every number.

**Title idea:** *"Do plant ultrasonic stress classifiers generalise beyond the lab? A grouped-validation benchmark on public recordings and a protocol for field deployment."*

**Venues:** sensors, smart-agriculture or signal-processing conferences and journals (IEEE conferences, Scopus-indexed journals in agricultural informatics). Your guide will know which ones your department counts.

---

## Option 2: systematic or scoping review + research agenda

**No data needed.** A structured review of plant acoustic emissions (contact and airborne), stresses studied, species, setups, accuracies, and gaps, ending with a research agenda (your new stresses, crops, field use).

**To be accepted it must be systematic, not a casual summary:**
- Follow **PRISMA** (systematic) or **PRISMA-ScR** (scoping) guidelines.
- Search Scopus, Web of Science, Google Scholar with written search strings and dates.
- Inclusion/exclusion rules, a PRISMA flow diagram, a data-extraction table (species, stress, sensor, distance, accuracy, environment).
- Optional: register the protocol on OSF first.

**Title idea:** *"Listening to plant stress: a scoping review of acoustic emission sensing for crop monitoring, from lab to field."*

---

## Option 3: perspective / position paper

A short paper arguing a viewpoint with evidence, e.g. *"Acoustic sensing as a light-independent, low-bandwidth stress monitor for space greenhouses."* Uses verified facts: Mars communication delay, dust storms, ISS plant growth, ISRO CROPS, and Khait et al.

- Short (2,000–4,000 words); some journals invite these, so check "Perspective" or "Opinion" article types.
- Harder for students without a track record; strongest if combined with the Option 1 pilot numbers.

---

## Option 4: study protocol / registered report (Stage 1)

You write the full methods (hypotheses, groups, controls, sample size, analysis) **before** doing the experiment. Some journals review and accept in principle at this stage, then publish whatever results you get later.

- Only some journals offer **Registered Reports**; check the journal's article types.
- Fits your salt / waterlogging / pesticide ideas exactly, but commits you to doing the experiment later.

---

## Recommended plan

**Option 1 + the framework from Option 3/4 inside it.** You already have the dataset, code and pilot numbers. Timeline: about 6–8 weeks.

| Week | Work |
|---|---|
| 1 | Read Khait et al. fully; literature search; fix title and research questions |
| 2–3 | Benchmarks: models × three validation schemes |
| 4 | Noise-mixing robustness test; feature importance |
| 5 | Write the proposed field protocol (new stresses, crops, controls, low-cost sensors) |
| 6 | Write the paper; figures; upload code |
| 7 | Faculty review; preprint on arXiv (eess.AS or cs.LG) or bioRxiv |
| 8 | Submit |

---

## What gets these papers rejected

| Risk | Fix |
|---|---|
| "Proposal only", no evidence | Include the computational results (Option 1) |
| Claiming new biology from old data | Say clearly: "re-analysis of public data"; credit Khait et al. and cite the dataset DOI |
| Overclaiming field readiness | Noise-mixing is a simulation; say so |
| Unclear novelty | State it in one sentence: grouped validation + noise-environment generalisation + field protocol |
| Random splits only | Use plant-grouped and noise-session-grouped validation |
| Review without method | PRISMA flow, search strings, extraction table |
| Predatory journal (fast, guaranteed acceptance, fee-first) | Check Scopus / Web of Science indexing and your university's list |
| Unread citations | Read every paper you cite |

---

## Honesty rules for the paper

- Data: Khait et al. 2023, Dryad doi:10.5061/dryad.jwstqjqf7 (CC0). Cite it in the abstract or methods.
- Every proposed experiment is labelled "proposed" or "future work".
- Only 5 noise sessions exist in the dataset; state that the noise-generalisation result is preliminary.
