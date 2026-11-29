"""Card data integrity: every card is well formed, unique and traceable to a specification point and a source."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = [c for f in sorted(glob.glob(os.path.join(ROOT, "data", "cards", "cards_*.json"))) for c in json.load(open(f))]
ALLOWED = re.compile(r"</?(?!(b|i|sub|sup|br)\b)[a-z][^>]*>", re.I)


def test_count_and_unique_ids():
    ids = [c["id"] for c in CARDS]
    assert len(ids) == len(set(ids))
    assert len(CARDS) >= 1200


def test_required_fields():
    for c in CARDS:
        for k in ("subject", "area", "spec", "topic", "type", "front", "back", "marks", "source"):
            assert c.get(k), (c["id"], k)
        assert c["subject"] in ("Chemistry", "Biology")
        assert 1 <= int(c.get("freq", 1)) <= 3


def test_markup_and_style():
    for c in CARDS:
        text = " ".join([c["front"], c["back"], c.get("trap", "")] + c["marks"])
        assert not ALLOWED.search(text), c["id"]
        assert "—" not in text, c["id"]          # house style: no em dashes


def test_images_exist():
    for c in CARDS:
        if c.get("img"):
            assert os.path.exists(os.path.join(ROOT, "assets", "card_images", c["img"] + ".jpg")), c["id"]
