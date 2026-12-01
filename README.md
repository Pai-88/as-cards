# Recall

Offline revision flashcards for AQA AS Biology (7401) and AQA AS Chemistry (7404), built for a Year 12 student and installed on iPhone and iPad as a web app.

**Live:** https://paingheinhtet.com/as-cards/ (open in Safari, then Share > Add to Home Screen)

## At a glance

| | |
|---|---|
| Cards | 1,208 (627 Biology, 581 Chemistry), each tied to a specification point |
| Card images | 73 labelled 3D renders |
| On-device models | 9, all in the browser; nothing leaves the phone |
| Auto-marker | 90% of ticks correct; wrong ticks 6.7% vs 14.4% for the old hand-set rule |
| Stack | Single-file vanilla JavaScript app, service worker, transformers.js, Python build and ML tooling |

**Status:** live on GitHub Pages; the auto-marker is trained on synthetic answers and the scheduling models have only been tested on simulated learners.

## How it works

- At AS level most lost marks are about wording, not ideas, so each card shows the wording AQA mark schemes credit, split into numbered mark points, plus the mistake examiners' reports say students make.
- The student marks themselves, or types an answer that a trained auto-marker scores mark point by mark point.
- A personalised FSRS-4.5 memory model schedules the next review; an exam planner turns the exam date into cards a day.
- A mistake spotter points out the examiner trap when a typed answer falls into it, and a "For you" session adapts to the student's level.
- Everything is cached by a service worker, so the app works with no connection.

<details>
<summary>Machine learning summary</summary>

A trained auto-marker ticks the mark points a typed answer earns (on 52 unseen cards: 90% of ticks correct, wrong ticks halved against the old hand-set rule), a personalised FSRS memory model schedules reviews, an exam planner turns the exam date into cards a day, a mistake spotter points out the examiners' trap when an answer falls into it, and a "For you" session adapts to his level. Protocol, results and limits, including that the marker was trained on synthetic answers, are in [docs/ml-report.md](docs/ml-report.md). Code is described in [ml/README.md](ml/README.md) and the gated auto-marker pipeline in [ml_pipeline/PIPELINE.md](ml_pipeline/PIPELINE.md).

</details>

## Repository layout

| Path | What it holds |
|---|---|
| `app/` | The web app: `index.html` (single file, no framework), manifest, icons. Built outputs (`cards.json`, `img/`, `sw.js`, `version.js`) are generated, not committed |
| `data/cards/` | The card bank, one JSON file per area (schema in [docs/card-schema.md](docs/card-schema.md)) |
| `research/` | Source logs for every card set (which mark schemes and examiners' reports were read) and the generator scripts |
| `assets/card_images/` | Labelled 3D renders used on card backs |
| `ml/`, `ml_pipeline/` | Features, training, evaluation and exported models |
| `tools/` | `build.py` (validate cards, build `app/`), `brand/` (icon generator) |
| `tests/` | Data-integrity and model tests, run in CI |
| `docs/` | [Architecture](docs/architecture.md), [ML report](docs/ml-report.md), card schema, design context, research brief |

## Getting started

```bash
python3 tools/build.py --check
python3 -m http.server 8823 --directory app
```

Then open http://localhost:8823. Run the tests with `python -m pytest -q tests` and `node --test tests/*.test.mjs`.

`main` is what is deployed. Changes go through a branch and a pull request that must pass CI; merging to `main` deploys to GitHub Pages. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Content notes

Questions are paraphrased from the style of AQA papers, never copied. Answers are written in the style of mark
schemes but are not official AQA mark schemes. The cards were drafted by AI research agents briefed to read AQA mark
schemes (2016 to 2023), examiners' reports and the specifications, and were spot-checked against those sources.

## Licence

MIT. See [LICENSE](LICENSE).

By Paing Hein Htet ([paingheinhtet.com](https://paingheinhtet.com)).
