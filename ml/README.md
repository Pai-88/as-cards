# ml/

Code and data for Recall's on-device models. Results, protocol and limits are in
[docs/ml-report.md](../docs/ml-report.md); the gated auto-marker pipeline and its approvals are in
[ml_pipeline/PIPELINE.md](../ml_pipeline/PIPELINE.md).

| Path | What it is |
|---|---|
| `get_model.py` | Downloads the MiniLM ONNX model, tokenizer and config into `model/` and checks their sha256 against the files the shipped marker was built with |
| `model/` | The downloaded model (gitignored, about 23 MB) |
| `features.py` | Auto-marker features, computed exactly as `app/index.html` computes them on the phone |
| `data/answers.jsonl` | 1,000 labelled typed answers (see below) |
| `data/sample_cards.json` | The 250 cards those answers belong to |
| `spotter.py` | Mistake spotter: features, threshold choice on development cards, one test scoring (`reports/spotter_rule.json`) |
| `neighbours.py` | Related cards: writes `app/neighbours.json` and a proxy check (`reports/neighbours_eval.json`) |
| `search_index.py` | Library search vectors (`app/search.bin`) and a comparison with word search (`reports/search_eval.json`) |
| `forecast_eval.mjs` | Coverage of the marks forecast on simulated learners (`reports/forecast_eval.json`) |
| `simulate.mjs` | Seeded simulated learner used to test the memory and weak-spot models before real review data exists |
| `evaluate_sim.mjs` | Evaluates FSRS and knowledge tracing on simulated learners; writes `reports/simulated_eval.json` |
| `reports/` | Saved evaluation outputs |

The models themselves run in the browser from `app/ml.js` (FSRS-4.5, knowledge tracing, planner, marker scoring and
personal tuning) and `app/marker.json` (the exported auto-marker).

## answers.jsonl

One JSON object per line:

```json
{"card_id": "b-m-3151-101", "kind": "partial", "answer": "two polynucleotide chains coiled into a double helix ...", "labels": [1, 0, 0, 1]}
```

- `labels[k]` is 1 if a strict AQA examiner would award mark point k of the card (`marks[k]` in the card bank).
- `kind` (strong, partial, misconception, vague) records how the answer was written. It is used to report results
  on the hard subset and is never a model feature.
- Provenance: answers and labels were written by an AI model briefed as a Year 12 student and as a strict examiner,
  four answers per card, with a 10% re-check. They are synthetic, not real student work.

## Setup

```bash
python3 -m pip install numpy pandas scikit-learn matplotlib onnxruntime tokenizers
python3 ml/get_model.py
python3 ml/features.py        # smoke test: prints an embedding and a similarity
```
