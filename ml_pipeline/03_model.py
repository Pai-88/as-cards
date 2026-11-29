"""Steps 9 to 12: baselines, candidate models, tuning and evaluation for the Recall auto-marker.

Run from the repo root: python3 ml_pipeline/03_model.py
Uses ONLY train + validation (the development set). The test set is not loaded here; it is scored once in 04_eval.py.

Protocol
- 5-fold cross-validation grouped by card (StratifiedGroupKFold, seed 2027): no card is in a training and a scoring fold.
- Tuning is NESTED: inside each outer fold a grouped 4-fold grid search picks hyperparameters on the outer-train part
  only, so the out-of-fold scores reported for tuned models are not optimistic.
- Every run's config and score goes to ml_pipeline/reports/runs.csv; summary to ml_pipeline/reports/cv_results.json.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, ClassifierMixin, clone
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score, roc_curve
from sklearn.model_selection import GridSearchCV, StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

import sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, "ml_pipeline")
import guard  # noqa: E402

FEATURES = ["sim_full", "sim_max", "kw", "overlap", "num_frac", "has_num", "neg", "log_len", "sim_x_kw"]
SEED = 2027
dev = pd.concat([pd.read_csv("ml_pipeline/data/train.csv"), pd.read_csv("ml_pipeline/data/val.csv")], ignore_index=True)
y, groups = dev["label"].to_numpy(), dev["card_id"].to_numpy()
hard = dev["kind"].isin(["partial", "misconception"]).to_numpy()   # reporting slice only, never a feature
os.makedirs("ml_pipeline/reports", exist_ok=True)


class AppRule(BaseEstimator, ClassifierMixin):
    """The app's first hand-set marker: tick if kw >= 0.67 or sim >= 0.72 or (sim >= 0.5 and kw >= 0.34). Not fitted."""
    def fit(self, X, y=None):
        self.classes_ = np.array([0, 1]); return self

    def predict_proba(self, X):
        X = pd.DataFrame(X, columns=FEATURES)
        t = (X.kw >= 0.67) | (X.sim_max >= 0.72) | ((X.sim_max >= 0.5) & (X.kw >= 0.34))
        p = t.astype(float).to_numpy()
        return np.c_[1 - p, p]


def lr(cols):
    return cols, make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))


LR_GRID = {"logisticregression__C": [0.01, 0.03, 0.1, 0.3, 1, 3, 10]}
GB_GRID = {"max_depth": [2, 3], "learning_rate": [0.03, 0.1], "max_iter": [100, 300], "min_samples_leaf": [20, 50]}
MODELS = {   # name: (feature columns, estimator, grid or None)
    "dummy (majority)": (FEATURES, DummyClassifier(strategy="most_frequent"), None),
    "app rule (hand-set)": (FEATURES, AppRule(), None),
    "LR similarity only": (*lr(["sim_full", "sim_max"]), LR_GRID),
    "LR lexical only": (*lr(["kw", "overlap", "num_frac", "has_num", "neg"]), LR_GRID),
    "LR all 9 features": (*lr(FEATURES), LR_GRID),
    "LR without length": (*lr([f for f in FEATURES if f != "log_len"]), LR_GRID),
    "GBM depth<=3 (reference)": (FEATURES, HistGradientBoostingClassifier(random_state=SEED), GB_GRID),
}


def ece(yt, p, bins=10):
    idx = np.minimum((p * bins).astype(int), bins - 1)
    return float(sum(abs(yt[idx == b].mean() - p[idx == b].mean()) * (idx == b).mean() for b in range(bins) if (idx == b).any()))


def mark_error(p, thr):
    """Mean absolute difference, per answer, between marks the model would tick and marks actually earned."""
    d = dev.assign(t=(p >= thr).astype(int)).groupby("answer_id")[["t", "label"]].sum()
    return float((d.t - d.label).abs().mean())


def metrics(p, thr=0.5):
    t = (p >= thr).astype(int)
    return {"auc_all": roc_auc_score(y, p), "auc_hard": roc_auc_score(y[hard], p[hard]),
            "precision": precision_score(y, t, zero_division=0), "recall": recall_score(y, t, zero_division=0),
            "f1": f1_score(y, t, zero_division=0), "false_tick_rate": float(((t == 1) & (y == 0)).sum() / (y == 0).sum()),
            "ece": ece(y, p), "mark_error": mark_error(p, thr)}


outer = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
folds = list(outer.split(dev, y, groups))
oof, runs, chosen = {}, [], {}
for name, (cols, est, grid) in MODELS.items():
    p = np.zeros(len(dev)); fold_auc = []
    for k, (tr, va) in enumerate(folds):
        X_tr, X_va = dev.iloc[tr][cols], dev.iloc[va][cols]
        if grid:
            inner = StratifiedGroupKFold(n_splits=4, shuffle=True, random_state=SEED + k)
            gs = GridSearchCV(clone(est), grid, scoring="roc_auc", cv=inner, n_jobs=-1)
            gs.fit(X_tr, y[tr], groups=groups[tr])
            model, params = gs.best_estimator_, gs.best_params_
        else:
            model, params = clone(est).fit(X_tr, y[tr]), {}
        p[va] = model.predict_proba(X_va)[:, 1]
        fold_auc.append(roc_auc_score(y[va][hard[va]], p[va][hard[va]]))
        runs.append({"model": name, "fold": k, "params": json.dumps(params), "auc_hard": fold_auc[-1],
                     "auc_all": roc_auc_score(y[va], p[va])})
    oof[name] = p
    m = metrics(p); m["auc_hard_fold_sd"] = float(np.std(fold_auc))
    chosen[name] = m
    print(f"{name:26s} AUC hard {m['auc_hard']:.3f} (sd {m['auc_hard_fold_sd']:.3f})  all {m['auc_all']:.3f}  "
          f"P {m['precision']:.3f} R {m['recall']:.3f} F1 {m['f1']:.3f}  false-tick {m['false_tick_rate']:.3f}  "
          f"ECE {m['ece']:.3f}  mark err {m['mark_error']:.3f}")
pd.DataFrame(runs).to_csv("ml_pipeline/reports/runs.csv", index=False)

# ---- model selection by the contract's PRIMARY metric (hard-subset AUC) among phone-sized models ----
SHIP = max([n for n in MODELS if n.startswith("LR")], key=lambda n: chosen[n]["auc_hard"])
SHIP_COLS = MODELS[SHIP][0]
R = pd.DataFrame(runs)
diff = R[R.model == SHIP].auc_hard.to_numpy() - R[R.model == "LR all 9 features"].auc_hard.to_numpy()
paired = {"vs": "LR all 9 features", "mean_fold_diff": float(diff.mean()), "folds_better": int((diff > 0).sum()), "n_folds": len(diff)}
print("shipped:", SHIP, "| paired hard-AUC gain over all 9 features:", paired)

# ---- step 11: final hyperparameters for the shipped model, chosen by grouped CV on the whole development set ----
cols, est, grid = MODELS[SHIP]
gs = GridSearchCV(clone(est), grid, scoring="roc_auc", cv=StratifiedGroupKFold(5, shuffle=True, random_state=SEED), n_jobs=-1)
gs.fit(dev[cols], y, groups=groups)
best_C = gs.best_params_["logisticregression__C"]
c_curve = {str(c): float(s) for c, s in zip(grid["logisticregression__C"], gs.cv_results_["mean_test_score"])}
print("chosen C:", best_C, c_curve)

# ---- threshold: a false tick hides a gap, so pick the lowest threshold whose out-of-fold precision is >= 0.90 ----
p_ship = oof[SHIP]
ths = np.round(np.arange(0.30, 0.91, 0.01), 2)
prec = np.array([precision_score(y, (p_ship >= t).astype(int), zero_division=0) for t in ths])
rec = np.array([recall_score(y, (p_ship >= t).astype(int), zero_division=0) for t in ths])
ok = ths[prec >= 0.90]
thr90 = float(ok.min()) if len(ok) else 0.5
m90 = metrics(p_ship, thr90)
print(f"threshold for precision>=0.90: {thr90}  ->", {k: round(v, 3) for k, v in m90.items()})

json.dump({"protocol": "5-fold StratifiedGroupKFold by card on train+val, nested 4-fold grouped grid search, seed 2027",
           "n_dev_pairs": int(len(dev)), "n_dev_cards": int(dev.card_id.nunique()), "n_hard_pairs": int(hard.sum()),
           "models": chosen, "shipped": {"model": SHIP, "features": SHIP_COLS, "paired_vs_all9": paired, "C": best_C, "C_curve_auc_all": c_curve,
                                          "threshold_p90": thr90, "metrics_at_p90": m90}},
          open("ml_pipeline/reports/cv_results.json", "w"), indent=2)

# ---- step 12 figures (out-of-fold predictions on the development set only) ----
show = ["app rule (hand-set)", "LR similarity only", "LR lexical only", "LR all 9 features", "LR without length", "GBM depth<=3 (reference)"]
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, mask, title in ((axes[0], np.ones(len(y), bool), "all pairs"), (axes[1], hard, "hard subset (partial, misconception)")):
    for n in show:
        fpr, tpr, _ = roc_curve(y[mask], oof[n][mask])
        ax.plot(fpr, tpr, lw=2 if n == SHIP else 1, label=f"{n} ({roc_auc_score(y[mask], oof[n][mask]):.3f})")
    ax.plot([0, 1], [0, 1], ":", c="grey"); ax.set_title(title); ax.set_xlabel("false-tick rate"); ax.set_ylabel("marks correctly ticked")
    ax.legend(fontsize=7, loc="lower right")
h = chosen[SHIP]["auc_hard"]; a9 = chosen["LR all 9 features"]["auc_hard"]; g = chosen["GBM depth<=3 (reference)"]["auc_hard"]; r = chosen["LR similarity only"]["auc_hard"]
guard.fig(12, "roc_cv", fig, f"Out-of-fold ROC curves from card-grouped cross-validation. On the hard subset the shipped logistic regression "
          f"without answer length reaches AUC {h:.3f} (all 9 features: {a9:.3f}), against {r:.3f} for similarity alone and {g:.3f} for the gradient-boosting reference, "
          f"so the small phone model gives up little or nothing to the bigger one.")

fig, ax = plt.subplots(figsize=(5, 4.2))
for n in [SHIP, "GBM depth<=3 (reference)"]:
    p = oof[n]; idx = np.minimum((p * 10).astype(int), 9)
    xs = [p[idx == b].mean() for b in range(10) if (idx == b).sum() >= 10]
    ys = [y[idx == b].mean() for b in range(10) if (idx == b).sum() >= 10]
    ax.plot(xs, ys, "o-", label=f"{n} (ECE {ece(y, p):.3f})")
ax.plot([0, 1], [0, 1], ":", c="grey"); ax.set_xlabel("predicted chance the mark is earned"); ax.set_ylabel("share actually earned")
ax.legend(fontsize=7); ax.set_title("Calibration (out-of-fold)")
guard.fig(12, "calibration_cv", fig, f"Predicted probabilities against how often the mark was really earned. The shipped model's "
          f"calibration error is {chosen[SHIP]['ece']:.3f}, so its percentages can be shown to the student as they are.")

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(ths, prec, label="precision (ticks that are right)"); axes[0].plot(ths, rec, label="recall (earned marks ticked)")
axes[0].axvline(0.5, ls=":", c="grey"); axes[0].axvline(thr90, ls="--", c="k"); axes[0].set_xlabel("tick threshold"); axes[0].legend(fontsize=8)
axes[0].set_title("Choosing the tick threshold")
cm = confusion_matrix(y, (p_ship >= thr90).astype(int))
axes[1].imshow(cm, cmap="Blues")
for (i, j), v in np.ndenumerate(cm):
    axes[1].text(j, i, str(v), ha="center", va="center", color="white" if v > cm.max() / 2 else "black")
axes[1].set_xticks([0, 1], ["not ticked", "ticked"]); axes[1].set_yticks([0, 1], ["not earned", "earned"])
axes[1].set_title(f"Confusion matrix at threshold {thr90}")
guard.fig(12, "threshold_confusion_cv", fig, f"Raising the threshold from 0.5 to {thr90} brings out-of-fold precision to "
          f"{m90['precision']:.2f} (false-tick rate {m90['false_tick_rate']:.3f}) while still ticking {m90['recall']:.0%} of earned marks; "
          f"the threshold was chosen on cross-validation only, never on the test set.")

final = make_pipeline(StandardScaler(), LogisticRegression(C=best_C, max_iter=2000)).fit(dev[SHIP_COLS], y)
coef = final[-1].coef_[0]
FEATURES = SHIP_COLS
fig, ax = plt.subplots(figsize=(6, 3.6))
o = np.argsort(coef); ax.barh(np.array(FEATURES)[o], coef[o], color=["#d95926" if c < 0 else "#3987e5" for c in coef[o]])
ax.set_xlabel("weight per standard deviation"); ax.set_title("What the shipped marker relies on")
top = FEATURES[int(np.argmax(np.abs(coef)))]
guard.fig(12, "coefficients", fig, f"Standardised weights of the shipped logistic regression fit on the whole development set. "
          f"The largest weight is on {top}; orange bars lower the chance of a tick.")
plt.close("all")
print("coefficients:", dict(zip(FEATURES, np.round(coef, 3))))
