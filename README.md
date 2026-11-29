# Recall

Offline revision flashcards for **AQA AS Biology (7401)** and **AQA AS Chemistry (7404)**, built for a Year 12
student and installed on iPhone and iPad as a web app.

**Live:** https://paingheinhtet.com/as-cards/ (open in Safari, then Share > Add to Home Screen)

At AS level most lost marks are about wording, not ideas. Each of the 1,208 cards is tied to a specification
point and shows the wording AQA mark schemes credit, split into numbered mark points, plus the mistake the
examiners' reports say students make. The student marks themselves (or types an answer that is auto-marked), and
a spaced-repetition model schedules the next review.

## Machine learning

Everything runs on the phone. A trained auto-marker ticks the mark points a typed answer earns (on 52 unseen cards:
90% of ticks correct, wrong ticks halved against the old hand-set rule), a personalised FSRS memory model schedules
reviews, an exam planner turns the exam date into cards a day, a mistake spotter points out the examiners' trap
when an answer falls into it, and a "For you" session adapts to his level. Protocol, results and limits, including that the marker was trained on synthetic answers, are in
[docs/ml-report.md](docs/ml-report.md).

## Repository layout

| Path | What it holds |
|---|---|
| `app/` | The web app: `index.html` (single file, no framework), manifest, icons. Built outputs (`cards.json`, `img/`, `sw.js`, `version.js`) are generated, not committed |
| `data/cards/` | The card bank, one JSON file per area (schema in [docs/card-schema.md](docs/card-schema.md)) |
| `research/` | Source logs for every card set (which mark schemes and examiners' reports were read) and the generator scripts |
| `assets/card_images/` | Labelled 3D renders used on card backs |
| `ml/` | Machine-learning code: features, training, evaluation, exported models ([ml/README.md](ml/README.md)) |
| `tools/` | `build.py` (validate cards, build `app/`), `brand/` (icon generator) |
| `tests/` | Data-integrity and model tests, run in CI |
| `docs/` | Architecture, ML report, model cards, design context, research brief |

## Build and run locally

```bash
python3 tools/build.py --check
python3 -m http.server 8823 --directory app
```

## Development workflow

`main` is what is deployed. All changes go through a branch and a pull request that must pass CI; merging to
`main` deploys to GitHub Pages. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Honesty notes

Questions are paraphrased from the style of AQA papers, never copied. Answers are written in the style of mark
schemes but are not official AQA mark schemes. The cards were drafted by AI research agents briefed to read AQA mark
schemes (2016 to 2023), examiners' reports and the specifications, and were spot-checked against those sources.
