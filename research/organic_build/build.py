import json, re, collections, sys
import common
import p1_intro, p2_alkanes, p3_halo, p4_alkenes, p5_alcohols, p6_analysis, p7_extra
cards = common.CARDS
cnt = collections.Counter()
out = []
for c in cards:
    d = c["spec"].replace(".", "")
    cnt[d] += 1
    c2 = {"id": f"c-o-{d}-{cnt[d]:03d}"}
    c2.update(c)
    out.append(c2)
ok_tags = {"b", "i", "sub", "sup", "br"}
probs = []
imgs = set("bromo1propane bromo2propane bromoethane butane cation1 cation2 ebut2ene ethane ethene mepropan2ol methylpropane propan1ol propan2ol propanal propanone zbut2ene".split())
types = set("definition recall explain calculation mechanism practical test shape data equation".split())
for c in out:
    for k in ("front", "back", "trap"):
        txt = c[k]
        for m in c["marks"] if k == "front" else []:
            pass
    fields = [c["front"], c["back"], c["trap"]] + c["marks"]
    for t in fields:
        for tag in re.findall(r"</?([a-zA-Z]+)", t):
            if tag not in ok_tags: probs.append((c["id"], "tag", tag))
        if "—" in t: probs.append((c["id"], "emdash"))
        if "_" in t or "^" in t: probs.append((c["id"], "markup", t[:80]))
        if "$" in t or "\\" in t: probs.append((c["id"], "latex"))
        # balanced b/sub/sup
        for tag in ("b", "i", "sub", "sup"):
            if t.count(f"<{tag}>") != t.count(f"</{tag}>"): probs.append((c["id"], "unbalanced", tag, t[:60]))
    if c["img"] and c["img"] not in imgs: probs.append((c["id"], "img", c["img"]))
    if c["type"] not in types: probs.append((c["id"], "type", c["type"]))
    if c["freq"] not in (1, 2, 3): probs.append((c["id"], "freq"))
    if not c["marks"]: probs.append((c["id"], "nomarks"))
fronts = collections.Counter(c["front"] for c in out)
for f, n in fronts.items():
    if n > 1: probs.append(("dup front", f[:60]))
print("problems:", probs)
path = "/Users/paing/Documents/aqa_chem_cards/data/cards_organic.json"
with open(path, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
data = json.load(open(path, encoding="utf-8"))
print("cards:", len(data))
print("per spec:", dict(sorted(collections.Counter(c["spec"] for c in data).items())))
print("per type:", dict(collections.Counter(c["type"] for c in data)))
print("per freq:", dict(collections.Counter(c["freq"] for c in data)))
print("imgs:", sum(1 for c in data if c["img"]))
