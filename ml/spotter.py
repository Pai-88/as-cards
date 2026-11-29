"""Mistake spotter: flag a typed answer that matches the card's known examiner trap.

Score features per answer (same MiniLM embeddings as the marker):
  trap_sim  = best similarity of any answer clause to the card's trap text
  back_sim  = best similarity of any answer clause to the model answer
  margin    = trap_sim - back_sim   (closer to the trap than to the right answer)

Labels are noisy: answers written as "misconception" are treated as positives, "strong" answers as clean negatives
(a strong answer must never be flagged). The rule's thresholds are chosen on the development cards (train + val of
the marker's card split) and scored once on the test cards.

  python3 ml/spotter.py features   # writes ml/reports/spotter_features.csv
  python3 ml/spotter.py select     # chooses thresholds on development cards only
  python3 ml/spotter.py test       # scores the chosen rule once on the test cards
"""
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "reports")
FEAT = os.path.join(OUT, "spotter_features.csv")
RULE = os.path.join(OUT, "spotter_rule.json")
MAX_STRONG_FLAG = 0.02      # contract: at most 2% of strong answers may be flagged


def features():
    import features as F
    cards = {c["id"]: c for c in json.load(open(os.path.join(ROOT, "app", "cards.json")))}
    rows = []
    for i, line in enumerate(open(os.path.join(HERE, "data", "answers.jsonl"))):
        r = json.loads(line); c = cards[r["card_id"]]
        if not c.get("trap"):
            continue
        ch = F.chunks(r["answer"])
        E = F.embed(ch)
        T = F.embed([F.plain(c["trap"]), F.plain(c["back"])])
        s = T @ E.T
        rows.append({"answer_id": i, "card_id": c["id"], "kind": r["kind"], "trap_sim": float(s[0].max()),
                     "back_sim": float(s[1].max()), "margin": float(s[0].max() - s[1].max())})
    pd.DataFrame(rows).to_csv(FEAT, index=False)
    print(len(rows), "answers with a trap")


def split_cards():
    rd = lambda n: set(pd.read_csv(os.path.join(ROOT, "ml_pipeline", "data", f"{n}.csv")).card_id)
    return rd("train") | rd("val"), rd("test")


def rates(d, flag):
    k = d.kind.to_numpy()
    return {"misconception_flagged": float(flag[k == "misconception"].mean()), "strong_flagged": float(flag[k == "strong"].mean()),
            "partial_flagged": float(flag[k == "partial"].mean()), "vague_flagged": float(flag[k == "vague"].mean()),
            "precision_vs_kind": float((k[flag] == "misconception").mean()) if flag.any() else float("nan"), "n": int(len(d))}


def select():
    d = pd.read_csv(FEAT); dev_cards, _ = split_cards(); d = d[d.card_id.isin(dev_cards)]
    best, y = None, (d.kind == "misconception").to_numpy()
    for tm in np.round(np.arange(0.30, 0.81, 0.02), 2):
        for mm in np.round(np.arange(-0.30, 0.31, 0.02), 2):
            for bm in np.round(np.arange(0.30, 0.81, 0.05), 2):     # on topic: close enough to the model answer
                flag = ((d.trap_sim >= tm) & (d.margin >= mm) & (d.back_sim >= bm)).to_numpy()
                r = rates(d, flag)
                tp = (flag & y).sum(); f1 = 2 * tp / (flag.sum() + y.sum()) if flag.any() else 0.0
                if r["strong_flagged"] <= MAX_STRONG_FLAG and (best is None or f1 > best[3]):
                    best = (float(tm), float(mm), float(bm), f1, r)
    tm, mm, bm, f1, r = best
    r["f1_misconception"] = f1
    json.dump({"trap_sim_min": tm, "margin_min": mm, "back_sim_min": bm, "dev": r,
               "contract": f"strong answers flagged <= {MAX_STRONG_FLAG}; maximise F1 for misconception answers"}, open(RULE, "w"), indent=2)
    print("chosen on development cards:", tm, mm, bm, json.dumps(r, indent=1))


def test():
    rule = json.load(open(RULE))
    if "test" in rule:
        raise SystemExit("the spotter's test cards were already scored once; agree a new test before scoring again")
    d = pd.read_csv(FEAT); _, test_cards = split_cards(); d = d[d.card_id.isin(test_cards)]
    flag = ((d.trap_sim >= rule["trap_sim_min"]) & (d.margin >= rule["margin_min"]) & (d.back_sim >= rule["back_sim_min"])).to_numpy()
    rule["test"] = rates(d, flag)
    y = (d.kind == "misconception").to_numpy(); rule["test"]["f1_misconception"] = float(2 * (flag & y).sum() / (flag.sum() + y.sum()))
    json.dump(rule, open(RULE, "w"), indent=2)
    print(json.dumps(rule["test"], indent=1))


if __name__ == "__main__":
    {"features": features, "select": select, "test": test}[sys.argv[1]]()
