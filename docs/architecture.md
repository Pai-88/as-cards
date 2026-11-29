# Architecture

- **Single-page app** (`app/index.html`): vanilla JavaScript, no framework, no build step beyond `tools/build.py`.
  Views: Today, study session, Library, Progress. State lives in `localStorage` on the device (scheduling state,
  review log, history, bookmarks, preferences); there is no server and no account.
- **Offline**: a generated service worker precaches the app shell, the card bank and the images. The page and the
  cards are fetched network-first so updates appear immediately, with the cache as the offline fallback; images are
  cache-first. Cross-origin model files (for the auto-marker) are cached at runtime.
- **Build** (`tools/build.py`): merges and validates the card bank, copies only the images in use, stamps a version
  and regenerates the service worker with a content-hash cache name.
- **Deploy**: GitHub Actions builds `app/` and publishes it to GitHub Pages on every merge to `main`.
- **Data portability**: backup and restore of all on-device state as JSON; a plain-text progress report can be sent
  by message.
