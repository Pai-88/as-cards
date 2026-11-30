# Changelog

## Unreleased
- Marks forecast on Progress: a likely range for a paper sat today, with its coverage checked on simulated learners.
- Library search ranks sentences by wording and meaning (`app/search.bin`, BM25 plus MiniLM, fused).
- Fixed: the random generator used by the planner and the simulator started near zero for small seeds. Replaced by
  `ML.rng`. Re-evaluated on 24 learners: the memory model gain holds; the knowledge-tracing gain is smaller than first
  reported (see docs/ml-report.md, section 3).
- Fixed: unfilled template placeholders in the spotter and related-cards sections of the ML report.
- The app now runs the evaluated models: FSRS personalised with `ML.fitFSRS` (kept only if it predicts his later
  reviews better) and knowledge tracing (`ML.fitKT`) for unseen cards.
- Exam plan on Progress: enter the exam date and a target; it simulates both models forward (with simulated successes
  and misses) and shows the cards a day needed.
- Mistake spotter: outlines the examiner trap when a typed answer matches it (test cards: 33% of misconception answers
  caught, 6% of strong answers flagged); caught mistakes feed the For you session.
- Related cards: after a miss, the two closest cards in meaning are queued (`app/neighbours.json`, `ml/neighbours.py`).
- "For you" replaces Smart session: due cards with the lowest recall, caught mistakes, related cards and new cards at
  the right difficulty, harder as mastery rises.
- Backups now include marker corrections and caught mistakes.
- ML report (`docs/ml-report.md`) with protocol, results, limits and a model card; `ml/README.md`; `ml/get_model.py`
  downloads the embedding model and checks it is byte-identical to the one the marker was built with.
- Type-and-auto-mark now uses a trained marker (`app/marker.json`): logistic regression on MiniLM similarity and
  scoring-word features, built through the gated pipeline in `ml_pipeline/` (card-grouped nested CV, test set touched
  once: hard-subset ROC-AUC 0.835, precision 0.90, wrong ticks 6.7% vs 14.4% for the old hand-set rule). Ticks at 0.65
  confidence, personalises on the student's own corrections after 20 answers.
- CI fails on JS test failures (it previously ignored them).
- Repository restructured into `app/`, `data/`, `ml/`, `tools/`, `tests/`, `docs/`; CI and Pages deployment via
  GitHub Actions; generated files no longer committed.

## v1.0.0 (2026-11-29)
- 1,208 cards (Chemistry 581, Biology 627) researched from AQA mark schemes, examiners' reports and specifications.
- Offline web app: spaced repetition, self-marking, bookmarks, back and forth navigation, progress charts,
  backup and restore, shareable progress report, iPhone and iPad layouts. Named Recall, new icon.
