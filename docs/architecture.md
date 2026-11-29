# Architecture

- **Single-page app** (`app/index.html`): vanilla JavaScript, no framework, no build step beyond `tools/build.py`.
  Views: Today, study session, Library, Progress. State lives in `localStorage` on the device (scheduling state,
  review log, history, bookmarks, preferences); there is no server and no account.
- **Offline**: a generated service worker precaches the app shell, the card bank and the images. The page and the
  cards are fetched network-first so updates appear immediately, with the cache as the offline fallback; images are
  cache-first. Cross-origin model files (for the auto-marker) are cached at runtime.
- **Machine learning, on the device** (details and results in [ml-report.md](ml-report.md)): `app/ml.js` holds the
  model code (FSRS-4.5 memory model, knowledge tracing, exam planner, marker scoring and personal tuning) as pure
  functions, tested in Node. `app/marker.json` is the exported auto-marker; the MiniLM embedding model is fetched once
  from Hugging Face by transformers.js (`app/vendor/`) and cached for offline use. Training and evaluation code lives in
  `ml/` and `ml_pipeline/`; nothing trains on a server.
- **Build** (`tools/build.py`): merges and validates the card bank, copies only the images in use, stamps a version
  and regenerates the service worker with a content-hash cache name.
- **Deploy**: GitHub Actions builds `app/` and publishes it to GitHub Pages on every merge to `main`.
- **Data portability**: backup and restore of all on-device state as JSON; a plain-text progress report can be sent
  by message.
