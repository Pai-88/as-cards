"""Steps 4 to 8: cleaning, data engineering, card-grouped split, features, preprocessing.

Run from the repo root: python3 ml_pipeline/02_prep.py
Writes ml_pipeline/data/{train,val,test}.csv (features + label + ids) and the step-4 figure.
"""
import json
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "ml"))
sys.path.insert(0, os.path.join(ROOT, "ml_pipeline"))
import features as F  # noqa: E402
import guard  # noqa: E402

os.chdir(ROOT)
cards = {c["id"]: c for c in json.load(open("app/cards.json"))}
raw = [json.loads(l) for l in open("ml/data/answers.jsonl")]

# ---- step 4: cleaning (rules reported before/after; nothing is deleted unless invalid) ----
log = {"answers_in": len(raw)}
clean = []
for r in raw:
    a = re.sub(r"\s+", " ", r["answer"]).strip()                       # rule 1: normalise whitespace
    ok = r["card_id"] in cards and len(r["labels"]) == len(cards[r["card_id"]]["marks"]) and set(r["labels"]) <= {0, 1}
    if ok and a:                                                       # rule 2: drop invalid rows (none expected)
        clean.append(dict(r, answer=a))
texts = [r["answer"].lower() for r in clean]
log.update(answers_valid=len(clean), duplicate_answer_texts=len(texts) - len(set(texts)), whitespace_normalised=sum(r["answer"] != c["answer"] for r, c in zip(raw, clean)))
print("cleaning:", log)

# ---- step 5: data engineering: one row per (answer, mark point), with ids kept for grouping and slicing ----
# ---- step 7: features (no statistics learned from data; the embedding model is pretrained and frozen) ----
rows, mark_emb = [], {}
for i, r in enumerate(clean):
    c = cards[r["card_id"]]
    if c["id"] not in mark_emb:
        mark_emb[c["id"]] = F.embed([F.plain(m) for m in c["marks"]])
    for k, f in enumerate(F.features_for(c["marks"], r["answer"], mark_emb[c["id"]])):
        rows.append(dict(zip(F.FEATURES, f), answer_id=i, card_id=c["id"], area=c["area"], card_type=c["type"],
                         kind=r["kind"], label=r["labels"][k]))
df = pd.DataFrame(rows)
assert df[F.FEATURES].notna().all().all() and df["label"].isin([0, 1]).all() and len(df) == 2644
print("feature table:", df.shape)

# ---- step 6: split grouped by card (60/20/20 of cards); the test set is frozen by the guard ----
train, val, test = guard.split(df, target="label", group_col="card_id", test_size=0.2, val_size=0.2, seed=2027)
for name, part in (("train", train), ("val", val), ("test", test)):
    print(f"{name}: {len(part)} pairs, {part.card_id.nunique()} cards, positive rate {part.label.mean():.3f}")
assert not (set(train.card_id) & set(test.card_id)) and not (set(val.card_id) & set(test.card_id))
os.makedirs("ml_pipeline/data", exist_ok=True)
train.to_csv("ml_pipeline/data/train.csv", index=False)
val.to_csv("ml_pipeline/data/val.csv", index=False)
test.to_csv("ml_pipeline/data/test.csv", index=False)

# ---- step 8: preprocessing is a StandardScaler inside each sklearn Pipeline, fit on training folds only (03_model.py) ----

# step-4 figure (TRAIN rows only): how well the two main features separate awarded from not-awarded mark points
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
hard = train[train.kind.isin(["partial", "misconception"])]
for ax, d, title in ((axes[0], train, "all training pairs"), (axes[1], hard, "hard subset (partial, misconception)")):
    for y, col in ((0, "#d95926"), (1, "#3987e5")):
        s = d[d.label == y]
        ax.scatter(s.sim_max, s.kw, s=7, alpha=0.45, c=col, label="awarded" if y else "not awarded")
    ax.set_xlabel("embedding similarity (best chunk)"); ax.set_ylabel("scoring-word match"); ax.set_title(title); ax.legend(fontsize=8)
guard.fig(4, "feature_separation_train", fig,
          "On training rows only: awarded mark points (blue) sit higher on both embedding similarity and scoring-word match, "
          "but on the hard subset the two classes overlap a lot, so neither feature alone marks reliably and a combined model is needed.")
plt.close("all")
json.dump(log, open("ml_pipeline/data/cleaning_log.json", "w"), indent=2)
