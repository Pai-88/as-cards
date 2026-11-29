# Contributing

## Branching model

- `main`: always deployable. Every push to `main` builds and deploys the app to GitHub Pages.
- Work happens on short-lived branches cut from `main`, named by type:
  - `feat/<short-name>` for features (e.g. `feat/fsrs-memory-model`)
  - `fix/<short-name>` for bug fixes
  - `data/<short-name>` for card-bank changes
  - `ml/<short-name>` for model training and evaluation changes
  - `docs/<short-name>`, `chore/<short-name>` for documentation and housekeeping
- Open a pull request into `main`. CI (`.github/workflows/ci.yml`) must pass: card validation, the app build and
  all tests. Squash-merge, then delete the branch.
- Releases are tagged `vMAJOR.MINOR.PATCH` and summarised in [CHANGELOG.md](CHANGELOG.md).

## Commit messages

Imperative mood, one line summary under 72 characters, optional body explaining why.
Examples: `Add FSRS memory model`, `Fix Back button showing the answer side`.

## Before opening a pull request

```bash
python3 tools/build.py --check
python3 -m pytest -q tests
for t in tests/*.test.mjs; do node "$t"; done
```

Model changes must update the metrics in [docs/ml-report.md](docs/ml-report.md) and the relevant model card.
