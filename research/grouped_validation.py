# Compare random clip splits with plant-grouped validation on the public plant-sound dataset.
# Usage: python research/grouped_validation.py prototype/<dryad zip>
import sys, re, numpy as np
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'prototype'))
import train_sapsonic as T
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold, cross_val_predict
from sklearn.metrics import balanced_accuracy_score
items = T.load(sys.argv[1])
X = np.array([T.features(x, sr) for _, _, _, sr, x in items])
lab = np.array([v[0] for _, _, v, _, _ in items])
grp = np.array([k + ':' + re.search(r'id_(\d+)_', n).group(1) for n, k, _, _, _ in items])
grp = np.array([g if not g.startswith(('empty pot','greenhouse noises')) else g + ':' + str(i) for i, g in enumerate(grp)])
print('plants/instances per folder:', {k: len(set(g for g in grp if g.startswith(k + ':'))) for k in sorted(set(k for _, k, _, _, _ in items))})
def run(y, mask, name):
    Xm, ym, gm = X[mask], y[mask], grp[mask]
    rf = RandomForestClassifier(400, class_weight='balanced', random_state=7, n_jobs=-1)
    a = balanced_accuracy_score(ym, cross_val_predict(rf, Xm, ym, cv=StratifiedKFold(5, shuffle=True, random_state=7)))
    b = balanced_accuracy_score(ym, cross_val_predict(rf, Xm, ym, cv=StratifiedGroupKFold(5, shuffle=True, random_state=7), groups=gm))
    print(f'{name}: random clip split {a*100:.1f}% | grouped by plant {b*100:.1f}% | n={len(ym)} groups={len(set(gm))}')
allm = np.ones(len(lab), bool)
run(lab, allm, 'thirsty/cut/noise')
run(np.where(lab == 'noise', 'noise', 'plant'), allm, 'plant vs noise')
pm = lab != 'noise'
run(lab, pm, 'thirsty vs cut')
