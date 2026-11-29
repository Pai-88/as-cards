"""Steps 13 to 15 for the Recall auto-marker.

  python3 ml_pipeline/04_eval.py errors   # step 13: error analysis on out-of-fold predictions (development set only)
  python3 ml_pipeline/04_eval.py test     # step 14: the ONE scoring of the frozen test set (guard refuses a second run)
  python3 ml_pipeline/04_eval.py export   # step 15: fit on train+val, write app/marker.json, check it reloads identically

The shipped model and threshold were approved at Gate C and are read from ml_pipeline/reports/cv_results.json.
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, "ml_pipeline")
import guard  # noqa: E402

CV = json.load(open("ml_pipeline/reports/cv_results.json"))["shipped"]
COLS, C, THR, SEED = CV["features"], CV["C"], CV["threshold_p90"], 2027
cards = {c["id"]: c for c in json.load(open("app/cards.json"))}
answers = [json.loads(l) for l in open("ml/data/answers.jsonl")]


def load(name):
    # exact float round trip: the default fast parser changes the last bit of some values, which breaks the test fingerprint
    d = pd.read_csv(f"ml_pipeline/data/{name}.csv", float_precision="round_trip")
    d["mark_index"] = d.groupby("answer_id").cumcount()      # split kept rows in original order (guard sorts indices)
    return d


def model():
    return make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=2000))


def slice_table(d, p, by):
    rows = []
    for key, g in d.assign(p=p).groupby(by):
        t = (g.p >= THR).astype(int); yv = g.label
        rows.append({by: key, "pairs": len(g), "awarded": yv.mean(),
                     "auc": roc_auc_score(yv, g.p) if yv.nunique() == 2 else np.nan,
                     "precision": precision_score(yv, t, zero_division=0), "recall": recall_score(yv, t, zero_division=0),
                     "false_tick_rate": ((t == 1) & (yv == 0)).sum() / max((yv == 0).sum(), 1)})
    return pd.DataFrame(rows)


def show(d, p, idx, title):
    print(f"\n=== {title} ===")
    for i in idx:
        r = d.iloc[i]
        mark = cards[r.card_id]["marks"][r.mark_index]
        print(f"[{r.kind}, {r.area}] p={p[i]:.2f} label={r.label}\n  MARK: {mark}\n  ANS:  {answers[r.answer_id]['answer']}")


def errors():
    dev = pd.concat([load("train"), load("val")], ignore_index=True)
    y = dev.label.to_numpy()
    p = np.zeros(len(dev))
    for tr, va in StratifiedGroupKFold(5, shuffle=True, random_state=SEED).split(dev, y, dev.card_id):
        p[va] = model().fit(dev.iloc[tr][COLS], y[tr]).predict_proba(dev.iloc[va][COLS])[:, 1]
    dev.assign(p=p).to_csv("ml_pipeline/reports/oof_shipped.csv", index=False)
    out = {by: slice_table(dev, p, by) for by in ["kind", "area", "card_type"]}
    for by, t in out.items():
        print(t.round(3).to_string(index=False))
    ft = np.flatnonzero((y == 0) & (p >= THR)); ms = np.flatnonzero((y == 1) & (p < THR))
    show(dev, p, ft[np.argsort(-p[ft])][:12], f"worst false ticks ({len(ft)} total)")
    show(dev, p, ms[np.argsort(p[ms])][:8], f"worst misses ({len(ms)} total)")
    print("\nfalse ticks by kind:", dev.iloc[ft].kind.value_counts().to_dict())
    print("false ticks containing a negation word:", int(dev.iloc[ft].neg.sum()), "of", len(ft))
    # answer-level: how many answers get at least one wrong tick
    a = dev.assign(ft=((p >= THR) & (y == 0)).astype(int)).groupby("answer_id").ft.max()
    print("answers with >=1 false tick:", f"{a.mean():.3f}")
    for k, t in out.items():
        t.to_csv(f"ml_pipeline/reports/slices_{k}.csv", index=False)

    k = out["kind"].set_index("kind").reindex(["strong", "partial", "misconception", "vague"])
    ar = out["area"].sort_values("false_tick_rate")
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    x = np.arange(len(k)); w = 0.38
    axes[0].bar(x - w / 2, k.recall, w, label="earned marks ticked (recall)", color="#3987e5")
    axes[0].bar(x + w / 2, k.false_tick_rate, w, label="unearned marks ticked (false-tick rate)", color="#d95926")
    axes[0].set_xticks(x, k.index); axes[0].set_ylim(0, 1.05); axes[0].legend(fontsize=8); axes[0].set_title(f"By answer kind (threshold {THR})")
    axes[1].barh(ar.area, ar.false_tick_rate, color="#d95926"); axes[1].set_xlabel("false-tick rate"); axes[1].set_title("By topic area")
    for i, (v, n) in enumerate(zip(ar.false_tick_rate, ar.pairs)):
        axes[1].text(v + 0.003, i, f"{v:.2f} (n={n})", va="center", fontsize=8)
    mis = k.loc["misconception"]
    guard.fig(13, "slices", fig, f"Out-of-fold errors at threshold {THR}. Misconception answers are where it fails: "
              f"{mis.false_tick_rate:.0%} of their unearned marks get ticked, against "
              f"{k.loc['vague'].false_tick_rate:.0%} for vague answers. Areas range from {ar.false_tick_rate.min():.2f} to "
              f"{ar.false_tick_rate.max():.2f}, with no area far outside the rest.")

    fig, ax = plt.subplots(figsize=(7, 3.6))
    for j, kind in enumerate(["strong", "partial", "misconception", "vague"]):
        for lab, col, off in ((0, "#d95926", -0.15), (1, "#3987e5", 0.15)):
            v = p[(dev.kind == kind).to_numpy() & (y == lab)]
            if len(v):
                ax.scatter(np.full(len(v), j + off) + np.random.default_rng(0).uniform(-0.08, 0.08, len(v)), v, s=4, alpha=0.4, c=col)
    ax.axhline(THR, ls="--", c="k"); ax.set_xticks(range(4), ["strong", "partial", "misconception", "vague"])
    ax.set_ylabel("predicted chance mark earned"); ax.set_title("Scores by kind (orange not earned, blue earned)")
    guard.fig(13, "scores_by_kind", fig, "Out-of-fold scores per answer kind. Strong and vague answers sit cleanly on either side of the "
              "dashed threshold; the orange (not earned) points above it are mostly misconception answers that reuse the mark "
              "point's own words, which a similarity-and-keyword model cannot tell apart from a correct statement.")
    plt.close("all")


def final():
    train, val, test = load("train"), load("val"), load("test")
    dev = pd.concat([train, val], ignore_index=True)
    m = model().fit(dev[COLS], dev.label)
    test = test.drop(columns="mark_index")      # exactly the frame frozen at step 6
    hard = test.kind.isin(["partial", "misconception"]).to_numpy()
    seen = {}

    def predict(features):
        seen["p"] = m.predict_proba(features[COLS])[:, 1]
        return seen["p"]

    def auc_hard(yt, p):
        return roc_auc_score(yt[hard], p[hard])

    score = guard.final_test(predict, test, target="label", metric_fn=auc_hard)
    p, y = seen["p"], test.label.to_numpy(); t = (p >= THR).astype(int)
    test = test.assign(mark_index=test.groupby("answer_id").cumcount())
    d = test.assign(t=t).groupby("answer_id")[["t", "label"]].sum()
    res = {"auc_hard": score, "auc_all": roc_auc_score(y, p), "precision": precision_score(y, t), "recall": recall_score(y, t),
           "false_tick_rate": float(((t == 1) & (y == 0)).sum() / (y == 0).sum()), "mark_error": float((d.t - d.label).abs().mean()),
           "threshold": THR, "n_pairs": int(len(test)), "n_cards": int(test.card_id.nunique()), "n_hard": int(hard.sum())}
    idx = np.minimum((p * 10).astype(int), 9)
    res["ece"] = float(sum(abs(y[idx == b].mean() - p[idx == b].mean()) * (idx == b).mean() for b in range(10) if (idx == b).any()))
    # the app's hand-set rule on the same test rows, for the before/after line (no fitting, so no selection on test)
    rule = ((test.kw >= 0.67) | (test.sim_max >= 0.72) | ((test.sim_max >= 0.5) & (test.kw >= 0.34))).astype(int).to_numpy()
    res["app_rule"] = {"precision": precision_score(y, rule), "recall": recall_score(y, rule),
                       "false_tick_rate": float(((rule == 1) & (y == 0)).sum() / (y == 0).sum())}
    json.dump(res, open("ml_pipeline/reports/final_test.json", "w"), indent=2)
    print(json.dumps(res, indent=2))


def export():
    dev = pd.concat([load("train"), load("val")], ignore_index=True)
    m = model().fit(dev[COLS], dev.label)
    sc, lr = m[0], m[1]
    out = {"name": "recall-marker", "version": "1.0.0", "trained": "2026-11-29", "features": COLS,
           "mean": sc.mean_.round(6).tolist(), "scale": sc.scale_.round(6).tolist(),
           "coef": lr.coef_[0].round(6).tolist(), "intercept": round(float(lr.intercept_[0]), 6), "threshold": THR,
           "embedding_model": "Xenova/all-MiniLM-L6-v2 (quantized ONNX, mean pooling, L2 norm)",
           "training": f"{len(dev)} (answer, mark point) pairs from {dev.card_id.nunique()} cards; AI-written answers, AI examiner labels",
           "metrics": json.load(open("ml_pipeline/reports/final_test.json"))}
    json.dump(out, open("app/marker.json", "w"), indent=1)
    # reload check: the JSON arithmetic must reproduce sklearn's probabilities
    j = json.load(open("app/marker.json"))
    z = ((dev[COLS].to_numpy() - np.array(j["mean"])) / np.array(j["scale"])) @ np.array(j["coef"]) + j["intercept"]
    diff = np.abs(1 / (1 + np.exp(-z)) - m.predict_proba(dev[COLS])[:, 1]).max()
    print("app/marker.json written; max |p_json - p_sklearn| =", f"{diff:.2e}")
    assert diff < 1e-4


if __name__ == "__main__":
    {"errors": errors, "test": final, "export": export}[sys.argv[1]]()
