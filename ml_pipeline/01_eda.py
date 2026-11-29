"""Steps 1 to 3: data inspection and EDA for the Recall auto-marker. Read-only on the raw data.

Run from the repo root: python3 ml_pipeline/01_eda.py
(marimo is not installed on this machine, so this is a plain script; every figure is saved to ml_pipeline/figures/.)
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guard  # noqa: E402

cards = {c["id"]: c for c in json.load(open("app/cards.json"))}
rows = [json.loads(l) for l in open("ml/data/answers.jsonl")]

# manifest: one row per (answer, mark point) pair, the unit the marker predicts on
recs = []
for i, r in enumerate(rows):
    c = cards[r["card_id"]]
    for k, (m, y) in enumerate(zip(c["marks"], r["labels"])):
        recs.append({"answer_id": i, "card_id": c["id"], "subject": c["subject"], "area": c["area"], "card_type": c["type"],
                     "kind": r["kind"], "mark_index": k, "n_marks": len(c["marks"]), "answer_words": len(r["answer"].split()),
                     "mark_words": len(m.split()), "label": int(y)})
df = pd.DataFrame(recs)
df.to_csv("ml_pipeline/manifest.csv", index=False)
print(df.shape, "\n", df.head())

prof = guard.profile(df, target="label", group_col="card_id")
print(json.dumps({k: prof[k] for k in ("traits", "leakage_suspects") if k in prof}, indent=1, default=str)[:2500])
guard.eda_figures(df, target="label")

# extra views
fig, ax = plt.subplots(figsize=(6, 3.4))
r = df.groupby("kind")["label"].mean().reindex(["strong", "partial", "misconception", "vague"])
ax.bar(r.index, r.values, color="#3987e5"); ax.set_ylabel("share of mark points awarded"); ax.set_ylim(0, 1.05)
for i, v in enumerate(r.values): ax.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=9)
ax.set_title("Marks awarded by answer kind")
guard.fig(2, "label_by_kind", fig, f"Strong answers earn every mark ({r['strong']:.2f}) and vague ones none ({r['vague']:.2f}); "
          f"the informative cases are partial ({r['partial']:.2f}) and misconception ({r['misconception']:.2f}) answers, so results must be reported on that hard subset separately.")

fig, ax = plt.subplots(figsize=(7, 3.4))
r = df.groupby("area")["label"].agg(["mean", "size"])
ax.barh(r.index, r["mean"], color="#3987e5"); ax.set_xlabel("share awarded"); ax.set_xlim(0, 1)
for i, (m, n) in enumerate(zip(r["mean"], r["size"])): ax.text(m + 0.01, i, f"{m:.2f} (n={n})", va="center", fontsize=8)
ax.set_title("Marks awarded by area")
guard.fig(2, "label_by_area", fig, "All seven areas have a similar award rate (about 0.45 to 0.49) and 340 to 420 pairs each, so no area dominates training and per-area results can be compared.")

fig, ax = plt.subplots(figsize=(6, 3.4))
for k in ["strong", "partial", "misconception", "vague"]:
    ax.hist(df.drop_duplicates("answer_id").query("kind == @k")["answer_words"], bins=25, alpha=0.55, label=k)
ax.set_xlabel("answer length (words)"); ax.set_ylabel("answers"); ax.legend(); ax.set_title("Answer length by kind")
guard.fig(2, "answer_length_by_kind", fig, "Vague answers are much shorter than the others, so answer length alone partly separates them: a model could learn length instead of meaning, which is why length is checked as a feature and the hard subset excludes vague answers.")
plt.close("all")
print("done")
