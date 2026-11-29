# Changelog

## Unreleased
- On-device ML: FSRS-4.5 memory model personalised on the review log, knowledge-tracing weak-spot predictor, exam
  planner (`app/ml.js`, tested in `tests/ml.test.mjs`).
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
