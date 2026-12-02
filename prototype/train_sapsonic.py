"""Sapsonic: learn plant sounds from the public Tel Aviv recordings.

Data: Khait et al. (2023, Cell) "Recorded plant sounds", Dryad doi:10.5061/dryad.jwstqjqf7 (CC0).
Each file is one 2 ms sound recorded at 500 kHz.

Usage:
    python train_sapsonic.py path/to/PlantSounds        (unzipped folder or the .zip itself)

Writes (next to this script):
    results.json          real numbers for the slides and the web demo
    confusion.png         confusion matrix on the held-out test set
    web/audio/*.wav       real clicks slowed 11x so a human can hear them
    web/results.json, web/confusion.png   copies for the web demo
    web/replay.json       held-out real clips + the model's verdicts, for the Mars greenhouse console
"""
import io, json, os, re, sys, wave, zipfile, shutil
from collections import Counter, defaultdict
import numpy as np
from scipy.io import wavfile
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, accuracy_score

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 7
# folder name in the dataset -> (sound type, plant)
CLASSES = {
    "dry tomato": ("thirsty", "tomato"), "dry tobacco": ("thirsty", "tobacco"),
    "cut tomato": ("cut", "tomato"), "cut tobacco": ("cut", "tobacco"),
    "empty pot": ("noise", "none"), "greenhouse noises": ("noise", "none"),
}

def label_for(path):
    """Match a dataset folder name, forgiving case, '_' / '-', word order and plural (e.g. 'Tomato_Dry')."""
    for part in reversed(re.split(r"[\\/]", path)[:-1] + [os.path.splitext(os.path.basename(path))[0]]):
        w = set(re.sub(r"[^a-z]+", " ", part.lower()).split())
        plant = "tomato" if "tomato" in w else "tobacco" if "tobacco" in w else None
        if plant and (w & {"dry", "drought", "dried", "thirsty"}):
            k = "dry " + plant
        elif plant and (w & {"cut", "cutting", "severed"}):
            k = "cut " + plant
        elif "empty" in w:
            k = "empty pot"
        elif "greenhouse" in w or w & {"noise", "noises"}:
            k = "greenhouse noises"
        else:
            continue
        return k, CLASSES[k]
    return None, None

def read_wav(buf):
    sr, x = wavfile.read(buf)
    x = x.astype(np.float64)
    if x.ndim > 1:
        x = x[:, 0]
    if np.issubdtype(np.asarray(x).dtype, np.floating) and np.abs(x).max() > 1.5:
        x = x / 32768.0
    return sr, x

def _load_zip(z, prefix, items, seen):
    for n in z.namelist():
        low = n.lower()
        if "__macosx" in low or n.endswith("/"):
            continue
        seen.append(prefix + n)
        if low.endswith(".zip"):                       # zips inside the zip
            _load_zip(zipfile.ZipFile(io.BytesIO(z.read(n))), prefix + n[:-4] + "/", items, seen)
        elif low.endswith(".wav"):
            k, v = label_for(prefix + n)
            if k:
                try:
                    sr, x = read_wav(io.BytesIO(z.read(n)))
                except Exception:
                    continue
                items.append((prefix + n, k, v, sr, x))

def load(src):
    items, seen = [], []
    if src.lower().endswith(".zip"):
        _load_zip(zipfile.ZipFile(src), "", items, seen)
    else:
        for root, _, files in os.walk(src):
            for f in files:
                p = os.path.join(root, f)
                seen.append(os.path.relpath(p, src))
                if f.lower().endswith(".zip"):
                    _load_zip(zipfile.ZipFile(p), os.path.relpath(p, src)[:-4] + "/", items, seen)
                elif f.lower().endswith(".wav"):
                    k, v = label_for(os.path.relpath(p, src))
                    if k:
                        sr, x = read_wav(p)
                        items.append((p, k, v, sr, x))
    if not items:
        print("I could not match any files. First entries I saw:")
        for n in seen[:25]:
            print("   ", n)
        print("Total entries:", len(seen))
    return items

def features(x, sr):
    """Plain, explainable features: loudness, shape, and how energy spreads over 20-150 kHz."""
    x = x - x.mean()
    n = len(x)
    spec = np.abs(np.fft.rfft(x * np.hanning(n))) ** 2
    f = np.fft.rfftfreq(n, 1 / sr)
    tot = spec.sum() + 1e-20
    edges = np.arange(10_000, 160_001, 10_000)          # 15 bands of 10 kHz
    bands = [spec[(f >= a) & (f < b)].sum() / tot for a, b in zip(edges[:-1], edges[1:])]
    centroid = (f * spec).sum() / tot
    spread = np.sqrt((((f - centroid) ** 2) * spec).sum() / tot)
    peak = f[np.argmax(spec[1:]) + 1]
    env = np.abs(x)
    rms = np.sqrt((x ** 2).mean()) + 1e-12
    return np.array([
        np.log10(rms), np.log10(env.max() + 1e-12), env.max() / rms,        # loudness, crest
        ((x[:-1] * x[1:]) < 0).mean(),                                      # zero crossings
        centroid / 1e3, spread / 1e3, peak / 1e3,
        float(np.argmax(env)) / n,                                          # where the peak sits
        (env > 0.5 * env.max()).mean(),                                     # how long it rings
        *bands,
    ])

def slowed_montage(clips, sr_in, path, slow=None, gap_s=0.45):
    """Play 500 kHz clicks at 44.1 kHz: ~11x slower and lower, so 50 kHz -> ~4.4 kHz (audible)."""
    out_sr = 44_100
    parts = [np.zeros(int(0.25 * out_sr))]
    for x in clips:
        x = x - x.mean()
        x = x / (np.abs(x).max() + 1e-12)
        fade = np.ones(len(x)); k = max(1, len(x) // 20)
        fade[:k] = np.linspace(0, 1, k); fade[-k:] = np.linspace(1, 0, k)
        parts += [x * fade * 0.9, np.zeros(int(gap_s * out_sr))]
    y = np.concatenate(parts)
    pcm = (np.clip(y, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(out_sr); w.writeframes(pcm.tobytes())
    return round(sr_in / out_sr, 1), round(len(y) / out_sr, 2)

def evaluate(X, y, names, title):
    """Held-out test (20%, stratified) + 5-fold cross-validation, against a 'guess the biggest class' baseline."""
    idx_tr, idx_te = train_test_split(np.arange(len(y)), test_size=0.2, stratify=y, random_state=SEED)
    Xtr, Xte, ytr, yte = X[idx_tr], X[idx_te], y[idx_tr], y[idx_te]
    clf = RandomForestClassifier(n_estimators=400, class_weight="balanced", random_state=SEED, n_jobs=-1)
    clf.fit(Xtr, ytr)
    pred = clf.predict(Xte)
    clf.held_out_ = (idx_te, pred, clf.predict_proba(Xte))
    cvp = cross_val_predict(RandomForestClassifier(n_estimators=400, class_weight="balanced", random_state=SEED, n_jobs=-1),
                            X, y, cv=StratifiedKFold(5, shuffle=True, random_state=SEED))
    majority = Counter(ytr).most_common(1)[0][0]
    return {
        "task": title, "classes": names, "n_total": int(len(y)), "n_test": int(len(yte)),
        "test_accuracy": round(100 * accuracy_score(yte, pred), 1),
        "test_balanced_accuracy": round(100 * balanced_accuracy_score(yte, pred), 1),
        "cv5_balanced_accuracy": round(100 * balanced_accuracy_score(y, cvp), 1),
        "chance_balanced_accuracy": round(100 / len(names), 1),
        "majority_guess_accuracy": round(100 * np.mean(np.array(yte) == majority), 1),
        "confusion_test": confusion_matrix(yte, pred, labels=names).tolist(),
    }, clf

def export_replay(items, clf, path, per_folder=80):
    """Held-out sounds only (never used in training) + what the trained model said about each one.
    The console replays these real recordings; its verdicts are the model's verdicts, mistakes included."""
    import base64
    idx_te, pred, proba = clf.held_out_
    classes = list(clf.classes_)
    clips, per = [], Counter()
    for i, pr, pb in zip(idx_te, pred, proba):
        _, key, (kind, plant), sr, x = items[i]
        if per[key] >= per_folder:
            continue
        per[key] += 1
        x = x - x.mean(); x = x / (np.abs(x).max() + 1e-12)
        x = x[: 1000] if len(x) > 1000 else x
        w = base64.b64encode((np.clip(x, -1, 1) * 127).astype(np.int8).tobytes()).decode()
        clips.append({"folder": key, "plant": plant, "truth": kind, "pred": str(pr), "sr": int(sr), "w": w,
                      "p": {c: round(float(v), 3) for c, v in zip(classes, pb)}})
    correct = sum(c["pred"] == c["truth"] for c in clips)
    json.dump({"source": "Khait et al. 2023, Dryad doi:10.5061/dryad.jwstqjqf7 (CC0); held-out test clips only",
               "n": len(clips), "correct": correct, "clips": clips}, open(path, "w"))
    return len(clips), correct

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    items = load(sys.argv[1])
    if not items:
        sys.exit("No labelled WAV files found. Point me at the unzipped PlantSounds folder or the zip.")
    srs = Counter(sr for *_, sr, _ in items)
    print("files per folder:", dict(Counter(k for _, k, *_ in items)))
    print("sample rates:", dict(srs))

    X = np.array([features(x, sr) for *_, sr, x in items])
    kind = np.array([v[0] for _, _, v, *_ in items])
    plant = np.array([v[1] for _, _, v, *_ in items])

    r3, clf3 = evaluate(X, kind, ["thirsty", "cut", "noise"], "Thirsty plant vs cut plant vs background noise")
    is_plant = kind != "noise"
    rp, _ = evaluate(X, np.where(is_plant, "plant", "noise"), ["plant", "noise"], "Plant sound vs background noise")
    rtc, _ = evaluate(X[is_plant], kind[is_plant], ["thirsty", "cut"], "Thirsty vs cut (plant sounds only)")
    rsp, _ = evaluate(X[is_plant], plant[is_plant], ["tomato", "tobacco"], "Which plant: tomato vs tobacco")

    # confusion matrix picture (3-class, held-out test)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    cm = np.array(r3["confusion_test"]); cmn = cm / cm.sum(1, keepdims=True)
    fig, ax = plt.subplots(figsize=(4.6, 4))
    ax.imshow(cmn, cmap="Greens", vmin=0, vmax=1)
    lab = ["Thirsty", "Cut", "Noise"]
    ax.set_xticks(range(3), lab); ax.set_yticks(range(3), lab)
    ax.set_xlabel("Sapsonic says"); ax.set_ylabel("Truth")
    for i in range(3):
        for j in range(3):
            ax.text(j, i, f"{100*cmn[i,j]:.0f}%\n({cm[i,j]})", ha="center", va="center",
                    color="white" if cmn[i, j] > .5 else "black", fontsize=10)
    ax.set_title(f"Held-out test: {r3['test_balanced_accuracy']}% (chance 33%)", fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, "confusion.png"), dpi=200)

    # audible clips: the 12 loudest real sounds of each type
    os.makedirs(os.path.join(HERE, "web", "audio"), exist_ok=True)
    audio = {}
    for key, fname in [("dry tomato", "thirsty_tomato"), ("cut tomato", "cut_tomato"),
                       ("dry tobacco", "thirsty_tobacco"), ("empty pot", "empty_pot")]:
        group = [(x, sr) for _, k, _, sr, x in items if k == key]
        if not group:
            continue
        group.sort(key=lambda t: -np.abs(t[0]).max())
        pick = group[:12] if key != "empty pot" else group[:6]
        slow, secs = slowed_montage([g[0] for g in pick], pick[0][1], os.path.join(HERE, "web", "audio", fname + ".wav"))
        audio[fname] = {"clicks": len(pick), "slowed_by": slow, "seconds": secs}

    n_rep, ok_rep = export_replay(items, clf3, os.path.join(HERE, "web", "replay.json"))
    print(f"replay pack: {n_rep} held-out clips, model right on {ok_rep}")

    # how much data a day of "listening" costs vs sending video
    res = {
        "dataset": "Khait et al. 2023 (Cell), Dryad doi:10.5061/dryad.jwstqjqf7, CC0",
        "files_per_folder": dict(Counter(k for _, k, *_ in items)),
        "sample_rate_hz": dict((str(k), v) for k, v in srs.items()),
        "features": int(X.shape[1]), "model": "Random forest, 400 trees, balanced classes",
        "tasks": [r3, rp, rtc, rsp], "audio": audio,
        "limits": [
            "Clips are not grouped by plant in the public files, so sounds from the same plant can sit in both train and test; real-world accuracy can be lower.",
            "Only tomato and tobacco, recorded in an acoustic box and a greenhouse; Indian crops (e.g. cowpea) are untested.",
            "Lab microphones; our low-cost ear is the next build, not tested yet.",
        ],
    }
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=2)
    shutil.copy(os.path.join(HERE, "results.json"), os.path.join(HERE, "web", "results.json"))
    shutil.copy(os.path.join(HERE, "confusion.png"), os.path.join(HERE, "web", "confusion.png"))
    for t in res["tasks"]:
        print(f"{t['task']}: held-out balanced acc {t['test_balanced_accuracy']}% | 5-fold {t['cv5_balanced_accuracy']}% | chance {t['chance_balanced_accuracy']}% | n={t['n_total']}")
    print("wrote results.json, confusion.png, web/audio/*.wav")

if __name__ == "__main__":
    main()
