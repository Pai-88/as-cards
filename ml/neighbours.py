"""Related-card recommender: for every card, the 5 cards closest in meaning (same subject), from MiniLM embeddings
of the question plus the model answer. Writes app/neighbours.json, which the app uses to queue related cards after a
miss and in the For you session.

There are no labels for "related", so the check is a proxy: how often a neighbour shares the card's specification
sub-topic (spec point without the last digit) or area, against random cards from the same subject.

  python3 ml/neighbours.py          # rebuild app/neighbours.json and ml/reports/neighbours_eval.json
Rebuild whenever the card bank changes (tools/build.py --check warns when a card has no entry).
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import features as F  # noqa: E402

K = 5


def main():
    cards = []
    for f in sorted(os.listdir(os.path.join(ROOT, "data", "cards"))):
        cards += json.load(open(os.path.join(ROOT, "data", "cards", f)))
    texts = [F.plain(c["front"]) + " " + F.plain(c["back"]) for c in cards]
    E = np.vstack([F.embed([t])[0] for t in texts])   # one at a time: no batch-padding effect on the int8 model
    out, ev, rng = {}, {"same_subtopic": [], "same_area": [], "rand_subtopic": [], "rand_area": []}, np.random.default_rng(0)
    sub = lambda c: c["spec"].rsplit(".", 1)[0]
    for subj in sorted({c["subject"] for c in cards}):
        idx = [i for i, c in enumerate(cards) if c["subject"] == subj]
        S = E[idx] @ E[idx].T
        np.fill_diagonal(S, -1)
        for a, i in enumerate(idx):
            nb = [idx[j] for j in np.argsort(-S[a])[:K]]
            out[cards[i]["id"]] = [cards[j]["id"] for j in nb]
            rnd = [idx[j] for j in rng.choice([b for b in range(len(idx)) if b != a], K, replace=False)]
            c = cards[i]
            ev["same_subtopic"] += [sub(cards[j]) == sub(c) for j in nb]; ev["same_area"] += [cards[j]["area"] == c["area"] for j in nb]
            ev["rand_subtopic"] += [sub(cards[j]) == sub(c) for j in rnd]; ev["rand_area"] += [cards[j]["area"] == c["area"] for j in rnd]
    json.dump(out, open(os.path.join(ROOT, "app", "neighbours.json"), "w"), separators=(",", ":"))
    res = {k: round(float(np.mean(v)), 4) for k, v in ev.items()}
    res.update(cards=len(cards), k=K)
    json.dump(res, open(os.path.join(HERE, "reports", "neighbours_eval.json"), "w"), indent=2)
    print(res)


if __name__ == "__main__":
    main()
