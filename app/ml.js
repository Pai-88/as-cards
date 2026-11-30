/* Recall: on-device machine learning. Pure functions (no app state), so they can be unit-tested in Node.
 *
 * 1. FSRS memory model (Ye et al., KDD 2022; FSRS-4.5 parameterisation) with on-device personalisation:
 *    Adam on numerical gradients of the log loss, temporal train/validation split, early stopping.
 * 2. Knowledge tracing for cards not yet studied: a DAS3H-style logistic model (Choffin et al., EDM 2019):
 *    item-difficulty features plus per-topic and per-area win/attempt counts in time windows.
 * 3. Auto-marker scorer: logistic model over embedding similarity and lexical features, trained offline (ml/),
 *    with on-device human-in-the-loop fine-tuning from the student's corrections.
 * 4. Exam planner: simulates the review schedule up to the exam date and finds the daily workload that reaches a
 *    target readiness.
 * 5. "For you" picker: an adaptive session from due cards, caught mistakes, related cards and new cards at the
 *    right difficulty.
 */
(function (root) {
  "use strict";
  const DAY = 864e5;

  /* ---------------- shared ---------------- */
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const sigmoid = z => 1 / (1 + Math.exp(-z));
  const dot = (a, b) => { let s = 0; for (let k = 0; k < a.length; k++) s += a[k] * b[k]; return s; };
  function logLoss(ps, ys) { let L = 0; for (let k = 0; k < ps.length; k++) { const p = clamp(ps[k], 1e-6, 1 - 1e-6); L -= ys[k] * Math.log(p) + (1 - ys[k]) * Math.log(1 - p); } return ps.length ? L / ps.length : NaN; }
  function auc(ps, ys) {          // Mann-Whitney U
    const idx = ps.map((p, k) => k).sort((a, b) => ps[a] - ps[b]);
    let rank = 0, sumPos = 0, nPos = 0;
    for (let k = 0; k < idx.length;) { let j = k; while (j < idx.length && ps[idx[j]] === ps[idx[k]]) j++; const r = (k + j + 1) / 2; for (let m = k; m < j; m++) if (ys[idx[m]]) { sumPos += r; nPos++; } rank = j; k = j; }
    const nNeg = ys.length - nPos; return nPos && nNeg ? (sumPos - nPos * (nPos + 1) / 2) / (nPos * nNeg) : NaN;
  }
  function binnedRmse(ps, ys, bins = 10) {   // calibration error used by the FSRS benchmark
    const b = Array.from({ length: bins }, () => [0, 0, 0]);
    ps.forEach((p, k) => { const i = Math.min(bins - 1, Math.floor(p * bins)); b[i][0] += p; b[i][1] += ys[k]; b[i][2]++; });
    let se = 0, n = 0; b.forEach(([sp, sy, c]) => { if (c) { se += c * Math.pow(sp / c - sy / c, 2); n += c; } });
    return n ? Math.sqrt(se / n) : NaN;
  }

  /* ---------------- 1. FSRS ---------------- */
  const W_DEF = [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367, 1.0461, 2.1072, 0.0793, 0.3246, 1.587, 0.2272, 2.8755];
  const W_LO = [0.01, 0.01, 0.01, 0.01, 1, 0.1, 0.1, 0, 0, 0, 0.01, 0.1, 0.01, 0.01, 0.01, 0, 1];
  const W_HI = [100, 100, 100, 100, 10, 5, 5, 0.75, 4.5, 0.8, 3.5, 5, 0.25, 0.9, 4, 1, 6];
  const DECAY = -0.5, FACTOR = 19 / 81;
  const retr = (t, s) => Math.pow(1 + FACTOR * Math.max(0, t) / s, DECAY);
  const ivOf = (s, retention = 0.9) => Math.max(1, Math.round(s / FACTOR * (Math.pow(retention, 1 / DECAY) - 1)));
  const d0 = (w, G) => clamp(w[4] - (G - 3) * w[5], 1, 10);
  function fsrsStep(prev, G, now, w) {        // G: 1 Again, 2 Hard, 3 Good, 4 Easy
    let s, d, lapses = prev ? prev.lapses || 0 : 0;
    if (!prev || !prev.s) { s = w[G - 1]; d = d0(w, G); }
    else {
      const r = retr((now - prev.last) / DAY, prev.s);
      d = clamp(w[7] * d0(w, 3) + (1 - w[7]) * (prev.d - w[6] * (G - 3)), 1, 10);
      if (G === 1) { s = Math.min(prev.s, w[11] * Math.pow(prev.d, -w[12]) * (Math.pow(prev.s + 1, w[13]) - 1) * Math.exp(w[14] * (1 - r))); lapses++; }
      else s = prev.s * (Math.exp(w[8]) * (11 - prev.d) * Math.pow(prev.s, -w[9]) * (Math.exp(w[10] * (1 - r)) - 1) * (G === 2 ? w[15] : 1) * (G === 4 ? w[16] : 1) + 1);
    }
    return { s: clamp(s, 0.1, 36500), d, last: now, lapses, reps: (prev ? prev.reps || 0 : 0) + 1 };
  }
  /** Group a review log [[cardId, time, grade0to3], ...] by card, in time order. */
  function byCard(log) { const m = {}; log.slice().sort((a, b) => a[1] - b[1]).forEach(([id, t, g]) => (m[id] = m[id] || []).push([t, g])); return Object.values(m); }
  /** Predictions for every review that follows an earlier one by >= minGap days; keep(t) selects which to score. */
  function fsrsPredict(w, cards, keep = () => true, minGap = 0.5) {
    const ps = [], ys = [];
    for (const revs of cards) {
      let st = null;
      for (const [t, g] of revs) {
        if (st && keep(t)) { const dt = (t - st.last) / DAY; if (dt >= minGap) { ps.push(retr(dt, st.s)); ys.push(g > 0 ? 1 : 0); } }
        st = fsrsStep(st, g + 1, t, w);
      }
    }
    return { ps, ys };
  }
  function fsrsMetrics(w, cards, keep) { const { ps, ys } = fsrsPredict(w, cards, keep); return { n: ps.length, logLoss: logLoss(ps, ys), rmseBins: binnedRmse(ps, ys), auc: auc(ps, ys) }; }
  /** Fit FSRS parameters: Adam on central-difference gradients of log loss + L2 pull towards the defaults. */
  function fitFSRS(cards, { keep = () => true, steps = 120, lr = 0.02, l2 = 0.002 } = {}) {
    let w = W_DEF.slice();
    const loss = v => { const { ps, ys } = fsrsPredict(v, cards, keep); let L = logLoss(ps, ys); for (let k = 0; k < v.length; k++) L += l2 * Math.pow((v[k] - W_DEF[k]) / (W_DEF[k] + 0.1), 2); return L; };
    const m = new Array(17).fill(0), u = new Array(17).fill(0);
    let best = { w: w.slice(), L: loss(w) }, since = 0;
    for (let it = 1; it <= steps; it++) {
      const g = w.map((v, k) => { const h = 1e-3 * Math.max(1, Math.abs(v)); const a = w.slice(), b = w.slice(); a[k] += h; b[k] -= h; return (loss(a) - loss(b)) / (2 * h); });
      for (let k = 0; k < 17; k++) {
        m[k] = 0.9 * m[k] + 0.1 * g[k]; u[k] = 0.999 * u[k] + 0.001 * g[k] * g[k];
        const step = lr * (m[k] / (1 - Math.pow(0.9, it))) / (Math.sqrt(u[k] / (1 - Math.pow(0.999, it))) + 1e-8);
        w[k] = clamp(w[k] - step * Math.max(0.1, Math.abs(W_DEF[k])), W_LO[k], W_HI[k]);
      }
      const L = loss(w); if (L < best.L - 1e-6) { best = { w: w.slice(), L }; since = 0; } else if (++since >= 15) break;
    }
    return best.w;
  }
  /** Temporal validation: fit on the first (1 - holdout) of the timeline, score both models on the rest. */
  function evaluateFSRS(log, holdout = 0.2) {
    const times = log.map(r => r[1]).sort((a, b) => a - b); if (times.length < 50) return null;
    const cut = times[Math.floor(times.length * (1 - holdout))], cards = byCard(log);
    const wTrain = fitFSRS(cards, { keep: t => t < cut });
    const test = t => t >= cut;
    return { cut, general: fsrsMetrics(W_DEF, cards, test), personal: fsrsMetrics(wTrain, cards, test) };
  }

  /* ---------------- 2. knowledge tracing for unseen cards (DAS3H-style) ---------------- */
  const TYPES = ["definition", "recall", "explain", "calculation", "mechanism", "practical", "test", "shape", "data", "equation"];
  const WINDOWS = [1, 7, 30, Infinity];
  const plainLen = h => h.replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
  function itemFeatures(c) { const x = [1, (c.freq || 1) / 3, Math.min(6, (c.marks || []).length) / 6, Math.log1p(plainLen(c.back || "")) / 5]; TYPES.forEach(t => x.push(c.type === t ? 1 : 0)); return x; }
  /** Practice-history features at time t for card c: wins and attempts on its topic and area within time windows. */
  function historyFeatures(c, t, hist) {
    const out = [];
    for (const key of [c.subject + "|" + c.topic, c.subject + "|" + c.area]) {
      const h = hist[key] || [];
      for (const win of WINDOWS) { let w = 0, a = 0; for (const [tt, ok] of h) if (tt < t && t - tt <= win * DAY) { a++; w += ok; } out.push(Math.log1p(w), Math.log1p(a)); }
    }
    return out;
  }
  const ktFeatures = (c, t, hist) => itemFeatures(c).concat(historyFeatures(c, t, hist));
  /** Training rows: each card's FIRST attempt, described by item features and the practice history before it. */
  function ktRows(log, cardById) {
    const rows = [], hist = {}, seen = new Set();
    log.slice().sort((a, b) => a[1] - b[1]).forEach(([id, t, g]) => {
      const c = cardById[id]; if (!c) return;
      const ok = g > 0 ? 1 : 0;
      if (!seen.has(id)) { seen.add(id); rows.push({ x: ktFeatures(c, t, hist), y: ok, t }); }
      for (const key of [c.subject + "|" + c.topic, c.subject + "|" + c.area]) (hist[key] = hist[key] || []).push([t, ok]);
    });
    return { rows, hist };
  }
  function fitLogistic(X, Y, { l2 = 0.01, iters = 400, lr = 0.5, init = null, prior = null } = {}) {
    let b = init ? init.slice() : new Array(X[0].length).fill(0);
    for (let it = 0; it < iters; it++) {
      const g = new Array(b.length).fill(0);
      for (let j = 0; j < X.length; j++) { const e = sigmoid(dot(X[j], b)) - Y[j]; for (let k = 0; k < b.length; k++) g[k] += e * X[j][k]; }
      for (let k = 0; k < b.length; k++) b[k] -= lr * (g[k] / X.length + (k ? l2 * (b[k] - (prior ? prior[k] : 0)) : 0));
    }
    return b;
  }
  /** Standardise columns (except the bias column 0) using training statistics, then fit an L2 logistic model. */
  function fitKT(rows) {
    const X = rows.map(r => r.x), n = X.length, d = X[0].length, mean = new Array(d).fill(0), scale = new Array(d).fill(1);
    for (let k = 1; k < d; k++) { let m = 0; X.forEach(x => m += x[k]); m /= n; let v = 0; X.forEach(x => v += (x[k] - m) ** 2); mean[k] = m; scale[k] = Math.sqrt(v / n) || 1; }
    const Z = X.map(x => x.map((v, k) => k ? (v - mean[k]) / scale[k] : 1));
    return { b: fitLogistic(Z, rows.map(r => r.y), { l2: 0.05, iters: 300, lr: 0.3 }), mean, scale };
  }
  const predictKT = (m, x) => sigmoid(dot(x.map((v, k) => k ? (v - m.mean[k]) / m.scale[k] : 1), m.b));
  function evaluateKT(log, cardById, holdout = 0.2) {
    const { rows } = ktRows(log, cardById); if (rows.length < 60) return null;
    const ts = rows.map(r => r.t).sort((a, b) => a - b), cut = ts[Math.floor(ts.length * (1 - holdout))];
    const tr = rows.filter(r => r.t < cut), te = rows.filter(r => r.t >= cut);
    const m = fitKT(tr);
    const ys = te.map(r => r.y), ps = te.map(r => predictKT(m, r.x));
    const base = tr.reduce((a, r) => a + r.y, 0) / tr.length;
    return { nTrain: tr.length, nTest: te.length, model: { logLoss: logLoss(ps, ys), auc: auc(ps, ys) }, baseline: { logLoss: logLoss(ys.map(() => base), ys), auc: 0.5 } };
  }

  /* ---------------- 3. auto-marker scorer ---------------- */
  /** features: [sim_full, sim_max, kw, overlap, num_frac, has_num, neg, log_len, sim_x_kw] (see ml/features.py) */
  function markerProb(model, f) { const z = model.intercept + dot(model.coef, f.map((v, k) => (v - model.mean[k]) / model.scale[k])); return sigmoid(z); }
  /** Fine-tune on the student's own corrections, regularised towards the shipped model. */
  function tuneMarker(model, examples) {
    if (examples.length < 20) return model;
    const X = examples.map(e => [1].concat(e.f.map((v, k) => (v - model.mean[k]) / model.scale[k]))), Y = examples.map(e => e.y);
    const init = [model.intercept].concat(model.coef);
    const b = fitLogistic(X, Y, { l2: 0.5, iters: 200, lr: 0.3, init, prior: init });
    return Object.assign({}, model, { intercept: b[0], coef: b.slice(1), tunedOn: examples.length });
  }

  /* ---------------- 4. exam planner ---------------- */
  /**
   * Expected readiness on exam day if `perDay` cards are studied each day: due reviews first, then new cards in
   * risk order, with each review's success drawn from the model's own prediction (averaged over seeded runs).
   * Seen cards end at FSRS retrievability; unseen cards at the knowledge-tracing prediction.
   * cards: [{id, weight, state|null, pUnseen}]
   */
  function simulatePlan(cards, w, now, examTime, perDay, runs = 3) {
    const days = Math.max(0, Math.floor((examTime - now) / DAY));
    let total = 0;
    for (let run = 0; run < runs; run++) {
      // outcomes are simulated, not assumed: a review succeeds with the model's own predicted recall (a new card with
      // its knowledge-tracing prediction); a miss is rated Again and comes back the next day. Seeded, so repeatable.
      const rnd = rng(1 + run);
      const st = new Map(cards.map(c => [c.id, c.state ? Object.assign({}, c.state) : null]));
      const queue = cards.filter(c => !c.state).sort((a, b) => (1 - b.pUnseen) * b.weight - (1 - a.pUnseen) * a.weight);
      let qi = 0;
      const review = (c, s, t, p) => { const ok = rnd() < p; const n = fsrsStep(s, ok ? 3 : 1, t, w); n.due = t + (ok ? ivOf(n.s) : 1) * DAY; st.set(c.id, n); };
      for (let d = 0; d < days; d++) {
        const t = now + d * DAY; let cap = perDay;
        for (const c of cards) { const s = st.get(c.id); if (cap > 0 && s && s.due <= t) { review(c, s, t, retr((t - s.last) / DAY, s.s)); cap--; } }
        while (cap > 0 && qi < queue.length) { const c = queue[qi++]; review(c, null, t, c.pUnseen); cap--; }
      }
      let a = 0, b = 0;
      for (const c of cards) { const s = st.get(c.id); const p = s ? retr((examTime - s.last) / DAY, s.s) : c.pUnseen; a += p * c.weight; b += c.weight; }
      total += b ? a / b : 0;
    }
    return total / runs;
  }
  function planFor(cards, w, now, examTime, target) {
    const curve = [5, 10, 15, 20, 30, 40, 60, 80, 100, 150].map(n => [n, simulatePlan(cards, w, now, examTime, n)]);
    const hit = curve.find(([, r]) => r >= target);
    return { curve, perDay: hit ? hit[0] : null };
  }

  /* ---------------- 5. "For you" session picker ---------------- */
  /**
   * Picks the next n cards for an adaptive session. items: [{id, due, recall, seen, mastered, p, freq, risk, mistakeAt}]
   * (recall = FSRS recall now for seen cards; p = predicted first-attempt success for unseen cards; mistakeAt = time the
   * mistake spotter last caught a trap he then rated Again or Hard). recentMisses: card ids he rated Again lately.
   * Order: due cards with the lowest recall (up to half), recent mistakes, neighbours of recent misses (not mastered,
   * recall below 0.9),
   * then new cards whose predicted success is closest to a target that falls from 0.85 to 0.60 as mastery rises
   * (harder new cards as he gets stronger), then the riskiest remaining cards.
   */
  function forYou(items, { n = 20, now = Date.now(), neighbours = {}, recentMisses = [], mistakeDays = 14 } = {}) {
    const byId = new Map(items.map(x => [x.id, x])), picked = [], why = {}, has = new Set();
    const add = (x, reason) => { if (x && !has.has(x.id) && picked.length < n) { has.add(x.id); picked.push(x.id); why[x.id] = reason; } };
    items.filter(x => x.due).sort((a, b) => a.recall - b.recall).slice(0, Math.ceil(n / 2)).forEach(x => add(x, "due"));
    items.filter(x => x.mistakeAt && now - x.mistakeAt < mistakeDays * DAY).sort((a, b) => a.mistakeAt - b.mistakeAt).forEach(x => add(x, "mistake"));
    recentMisses.forEach(id => (neighbours[id] || []).map(j => byId.get(j)).filter(x => x && !x.mastered && !(x.seen && x.recall >= 0.9)).slice(0, 2).forEach(x => add(x, "related")));
    const mastery = items.length ? items.filter(x => x.mastered).length / items.length : 0;
    const target = 0.85 - 0.25 * Math.min(1, 2 * mastery);
    items.filter(x => !x.seen).map(x => [x, Math.abs(x.p - target) - 0.03 * (x.freq || 1)]).sort((a, b) => a[1] - b[1]).forEach(([x]) => add(x, "new"));
    items.slice().sort((a, b) => b.risk - a.risk).forEach(x => add(x, "risk"));
    return { ids: picked, why, target };
  }

  /* ---------------- 6. marks forecast with a range ---------------- */
  /** Seeded generator and a normal draw (Box-Muller). */
  function rng(seed) {   // mulberry32: well mixed from any seed (the plain LCG used before starts near 0 for small seeds)
    let a = (seed >>> 0) + 0x9E3779B9;
    return () => { a = (a + 0x6D2B79F5) >>> 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  const gauss = r => Math.sqrt(-2 * Math.log(Math.max(1e-12, r()))) * Math.cos(2 * Math.PI * r());
  const logit = p => { const q = clamp(p, 1e-4, 1 - 1e-4); return Math.log(q / (1 - q)); };
  /** One-parameter recalibration: how far his real results sit from the model's predictions, on the logit scale.
   *  MAP with a N(0, priorSd) prior; sd from the curvature (Laplace). pairs: [{p, y}] from spaced reviews. */
  function fitOffset(pairs, priorSd = 0.5) {
    let d = 0, H = 1 / (priorSd * priorSd);
    for (let it = 0; it < 25; it++) {
      let g = -d / (priorSd * priorSd); H = 1 / (priorSd * priorSd);
      for (const { p, y } of pairs) { const q = sigmoid(logit(p) + d); g += y - q; H += q * (1 - q); }
      const step = g / H; d += step; if (Math.abs(step) < 1e-8) break;
    }
    return { mean: d, sd: Math.sqrt(1 / H), n: pairs.length };
  }
  /**
   * Marks if a paper were sat now: draws a paper of nCards by exam weight, shifts every prediction by an uncertain
   * personal offset and an uncertain per-topic effect, then draws each card right or wrong.
   * items: [{p, weight, topic, seen}]. Returns {mean, lo, hi} (80% range) as shares.
   */
  function forecast(items, { offset = { mean: 0, sd: 0.5 }, topicSd = 0, unseenSd = 0.5, nCards = 40, runs = 400, seed = 1, level = 0.8 } = {}) {
    const r = rng(seed), L = items.map(x => logit(x.p)), topics = [...new Set(items.map(x => x.topic))], out = [], k = Math.min(nCards, items.length);
    for (let t = 0; t < runs; t++) {
      const d = offset.mean + offset.sd * gauss(r), du = unseenSd * gauss(r), te = {};
      topics.forEach(q => { te[q] = topicSd * gauss(r); });
      const keys = items.map((x, i) => [Math.log(Math.max(1e-12, r())) / x.weight, i]).sort((a, b) => b[0] - a[0]).slice(0, k);  // weighted, without replacement
      let m = 0;
      for (const [, i] of keys) { const x = items[i]; if (r() < sigmoid(L[i] + te[x.topic] + (x.seen ? d : du))) m++; }
      out.push(m / k);
    }
    out.sort((a, b) => a - b);
    const q = v => out[Math.min(out.length - 1, Math.max(0, Math.round(v * (out.length - 1))))];
    return { mean: out.reduce((a, b) => a + b, 0) / out.length, lo: q((1 - level) / 2), hi: q(1 - (1 - level) / 2) };
  }

  /* ---------------- 7. word search + rank fusion ---------------- */
  /** docs: arrays of stemmed tokens. BM25 (k1 1.2, b 0.75), the same scoring as ml/search_index.py. */
  function bm25Index(docs, k1 = 1.2, b = 0.75) {
    const n = docs.length, avg = docs.reduce((a, d) => a + d.length, 0) / Math.max(1, n), df = {}, tf = docs.map(d => { const t = {}; d.forEach(w => { t[w] = (t[w] || 0) + 1; }); Object.keys(t).forEach(w => { df[w] = (df[w] || 0) + 1; }); return t; });
    return { score(query) {
      const s = new Array(n).fill(0);
      for (const w of new Set(query)) { if (!df[w]) continue; const idf = Math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5));
        for (let i = 0; i < n; i++) { const f = tf[i][w]; if (f) s[i] += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * docs[i].length / avg)); } }
      return s;
    } };
  }
  /** Reciprocal rank fusion of several score arrays (constant 60). */
  function fuse(lists) {
    const n = lists[0].length, s = new Array(n).fill(0);
    lists.forEach(sc => {   // tied scores share the worst rank of their block, as in ml/search_index.py
      const o = sc.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]);
      for (let r = 0; r < n;) { let e = r; while (e + 1 < n && o[e + 1][0] === o[r][0]) e++; for (let k = r; k <= e; k++) s[o[k][1]] += 1 / (60 + e + 1); r = e + 1; }
    });
    return s;
  }

  const api = { DAY, W_DEF, retr, ivOf, fsrsStep, byCard, fsrsPredict, fsrsMetrics, fitFSRS, evaluateFSRS,
    TYPES, itemFeatures, historyFeatures, ktFeatures, ktRows, fitLogistic, fitKT, predictKT, evaluateKT, markerProb, tuneMarker,
    simulatePlan, planFor, forYou, rng, fitOffset, forecast, bm25Index, fuse, logLoss, auc, binnedRmse, sigmoid, dot, clamp };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.ML = api;
})(typeof self !== "undefined" ? self : this);
