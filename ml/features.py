"""Features for the Recall auto-marker, computed exactly as the app computes them on the phone.

The app embeds text with Xenova/all-MiniLM-L6-v2 (quantized ONNX, mean pooling, L2 norm) through transformers.js;
here the same ONNX file runs through onnxruntime, and the lexical features are a line-by-line port of index.html.
"""
import json
import math
import os
import re

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

HERE = os.path.dirname(os.path.abspath(__file__))
_tok = Tokenizer.from_file(os.path.join(HERE, "model", "tokenizer.json"))
_tok.enable_truncation(max_length=256)
_sess = ort.InferenceSession(os.path.join(HERE, "model", "model_quantized.onnx"), providers=["CPUExecutionProvider"])
_inputs = {i.name for i in _sess.get_inputs()}


def embed(texts, batch=64):
    out = []
    for k in range(0, len(texts), batch):
        enc = _tok.encode_batch(texts[k:k + batch])
        n = max(len(e.ids) for e in enc)
        ids = np.array([e.ids + [0] * (n - len(e.ids)) for e in enc], dtype=np.int64)
        mask = np.array([e.attention_mask + [0] * (n - len(e.ids)) for e in enc], dtype=np.int64)
        feed = {"input_ids": ids, "attention_mask": mask}
        if "token_type_ids" in _inputs:
            feed["token_type_ids"] = np.zeros_like(ids)
        h = _sess.run(None, feed)[0]
        m = mask[..., None].astype(np.float32)
        v = (h * m).sum(1) / np.maximum(m.sum(1), 1e-9)
        out.append(v / np.linalg.norm(v, axis=1, keepdims=True))
    return np.vstack(out)


# ---- lexical features: port of the app's tokenizer and scoring-word match ----
STOP = set("the a an of to in on and or is are be by for with as at it its this that from into than then so which has have more".split())
ABBR = {"bp": "bonding pair", "bps": "bonding pairs", "lp": "lone pair", "lps": "lone pairs", "ie": "ionisation energy",
        "imf": "intermolecular forces", "vdw": "van der waals", "conc": "concentrated", "temp": "temperature",
        "ppt": "precipitate", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6",
        "degrees": "", "deg": ""}


def plain(h):
    h = re.sub(r"<[^>]+>", " ", h)
    h = re.sub(r"&[a-z]+;", " ", h)
    return re.sub(r"\s+", " ", h).strip()


def toks(t):
    t = plain(t).lower().replace("°", " ")
    t = re.sub(r"[^a-z0-9+−\s]", " ", t)
    out = []
    for w in t.split():
        out += (ABBR[w] if w in ABBR else w).split(" ")
    return [w for w in out if w and (len(w) > 1 or re.search(r"\d", w)) and w not in STOP]


def stem(w):
    return w[:5]


def kw_score(mark, ans):
    A = {stem(w) for w in toks(ans)}
    bold = re.findall(r"<b>(.*?)</b>", mark)
    best = 0.0
    for p in (bold or [mark]):
        t = toks(p)
        if t:
            best = max(best, sum(stem(w) in A for w in t) / len(t))
    return best


def all_word_overlap(mark, ans):
    A = {stem(w) for w in toks(ans)}
    t = toks(mark)
    return sum(stem(w) in A for w in t) / len(t) if t else 0.0


def numbers(t):
    return set(re.findall(r"\d+(?:\.\d+)?", plain(t)))


def chunks(ans):
    parts = re.split(r"[.;\n]|,\s|\band\b|\bso\b|\bbecause\b", ans)
    return [ans] + [p.strip() for p in parts if len(p.strip()) > 3]


NEG = re.compile(r"\b(not|no|never|isn't|doesn't|don't|cannot|can't|won't)\b", re.I)
FEATURES = ["sim_full", "sim_max", "kw", "overlap", "num_frac", "has_num", "neg", "log_len", "sim_x_kw"]


def features_for(marks, ans, emb_marks=None):
    """One feature row per mark point for one answer. emb_marks may be precomputed (n_marks x 384)."""
    ch = chunks(ans)
    E = embed(ch)
    M = emb_marks if emb_marks is not None else embed([plain(m) for m in marks])
    sims = M @ E.T                      # n_marks x n_chunks; column 0 is the full answer
    rows = []
    n_ans = numbers(ans)
    for k, m in enumerate(marks):
        kw = kw_score(m, ans)
        nm = numbers(m)
        num_frac = (len(nm & n_ans) / len(nm)) if nm else 0.0
        rows.append([float(sims[k, 0]), float(sims[k].max()), kw, all_word_overlap(m, ans), num_frac,
                     1.0 if nm else 0.0, 1.0 if NEG.search(ans) else 0.0, math.log1p(len(toks(ans))),
                     float(sims[k].max()) * kw])
    return rows


def load_cards():
    return {c["id"]: c for c in json.load(open(os.path.join(HERE, "..", "app", "cards.json")))}


if __name__ == "__main__":
    v = embed(["Trigonal pyramidal, 107 degrees", "lone pair repels more than bonding pairs"])
    print("dim", v.shape, "cos", float(v[0] @ v[1]))
    print("first 5", np.round(v[0][:5], 5).tolist())
