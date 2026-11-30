"""Library search by meaning: an int8 MiniLM vector per card, and an evaluation against word search.

  python3 ml/search_index.py build   # writes app/search.bin (int8, cards x 384) and app/search.json (ids in row order)
  python3 ml/search_index.py eval    # writes ml/reports/search_eval.json

Evaluation: the 1,000 synthetic typed answers are used as queries and the card each was written for is the target
(one correct card among the 581 Chemistry or 627 Biology cards). No parameters are fitted. Systems:
  substring  the Library's current search (every query character sequence must appear in the card)
  bm25       word search, k1 = 1.2, b = 0.75
  meaning    cosine similarity of int8 card vectors to the query embedding (as the app computes it)
  fused      reciprocal rank fusion of bm25 and meaning, constant 60 (the published default)
Reported by answer kind: strong answers are long and reuse card wording, vague ones are short and imprecise, which is
closest to how someone searches.
"""
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import features as F  # noqa: E402


def load():
    cards = []
    for f in sorted(os.listdir(os.path.join(ROOT, "data", "cards"))):
        cards += json.load(open(os.path.join(ROOT, "data", "cards", f)))
    return cards


def text(c):
    return F.plain(c["front"]) + " " + F.plain(c["back"])


def vectors(cards):
    E = np.vstack([F.embed([text(c)])[0] for c in cards])
    return np.clip(np.round(E * 127), -127, 127).astype(np.int8)


def build():
    cards = load()
    vectors(cards).tofile(os.path.join(ROOT, "app", "search.bin"))
    json.dump([c["id"] for c in cards], open(os.path.join(ROOT, "app", "search.json"), "w"), separators=(",", ":"))
    print(len(cards), "cards,", os.path.getsize(os.path.join(ROOT, "app", "search.bin")), "bytes")


def words(t):
    return [w[:5] for w in F.toks(t)]


class BM25:
    def __init__(self, docs, k1=1.2, b=0.75):
        self.docs = [words(d) for d in docs]
        self.len = np.array([len(d) for d in self.docs]); self.avg = self.len.mean(); self.k1, self.b = k1, b
        self.tf, df = [], {}
        for d in self.docs:
            t = {}
            for w in d:
                t[w] = t.get(w, 0) + 1
            self.tf.append(t)
            for w in t:
                df[w] = df.get(w, 0) + 1
        n = len(docs)
        self.idf = {w: math.log(1 + (n - k + 0.5) / (k + 0.5)) for w, k in df.items()}

    def scores(self, q):
        s = np.zeros(len(self.docs))
        for w in set(words(q)):
            if w in self.idf:
                tf = np.array([t.get(w, 0) for t in self.tf])
                s += self.idf[w] * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * self.len / self.avg))
        return s


def ranks(scores):
    """Rank of each item (1 = best); ties get the worst rank of the tied block, so ties are never flattering."""
    order = np.argsort(-scores, kind="stable")
    r = np.empty(len(scores))
    r[order] = np.arange(1, len(scores) + 1)
    for v in np.unique(scores):
        m = scores == v
        r[m] = r[m].max()
    return r


def evaluate():
    cards = load()
    V = np.fromfile(os.path.join(ROOT, "app", "search.bin"), dtype=np.int8).reshape(len(cards), -1).astype(np.float32)
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    idx = {c["id"]: i for i, c in enumerate(cards)}
    subj = np.array([c["subject"] for c in cards])
    bm = {s: BM25([text(cards[i]) for i in np.flatnonzero(subj == s)]) for s in set(subj)}
    low = [re.sub(r"\s+", " ", text(c).lower()) for c in cards]
    out = {}
    for line in open(os.path.join(HERE, "data", "answers.jsonl")):
        r = json.loads(line); i = idx[r["card_id"]]; pool = np.flatnonzero(subj == subj[i]); pos = int(np.flatnonzero(pool == i)[0])
        q = r["answer"]
        sem = V[pool] @ F.embed([q])[0]; lex = bm[subj[i]].scores(q)
        rs, rl = ranks(sem), ranks(lex)
        sysr = {"substring": ranks(np.array([1.0 if q.lower() in low[j] else 0.0 for j in pool]))[pos],
                "bm25": rl[pos], "meaning": rs[pos], "fused": ranks(1 / (60 + rs) + 1 / (60 + rl))[pos]}
        for k, v in sysr.items():
            out.setdefault(r["kind"], {}).setdefault(k, []).append(v); out.setdefault("all", {}).setdefault(k, []).append(v)
    res = {kind: {k: {"recall@1": round(float(np.mean(np.array(v) <= 1)), 3), "recall@5": round(float(np.mean(np.array(v) <= 5)), 3),
                      "mrr": round(float(np.mean(1 / np.array(v))), 3)} for k, v in d.items()} for kind, d in out.items()}
    json.dump(res, open(os.path.join(HERE, "reports", "search_eval.json"), "w"), indent=1)
    for kind in ("all", "strong", "partial", "misconception", "vague"):
        print(f"{kind:14s}", "  ".join(f"{k}: R@1 {v['recall@1']:.2f} R@5 {v['recall@5']:.2f} MRR {v['mrr']:.2f}" for k, v in res[kind].items()))


if __name__ == "__main__":
    {"build": build, "eval": evaluate}[sys.argv[1]]()
