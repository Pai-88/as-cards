// Does the marks forecast's 80% range contain the real mark about 80% of the time? Simulated learners only.
// Development learners choose the one free parameter (topicSd); test learners are scored once with it.
// Run: node ml/forecast_eval.mjs   -> ml/reports/forecast_eval.json
import { readFileSync, readdirSync, writeFileSync } from "fs";
import { ML, simulate } from "./simulate.mjs";
const DAY = ML.DAY, cards = readdirSync("data/cards").flatMap(f => JSON.parse(readFileSync("data/cards/" + f))).filter(c => c.subject === "Chemistry");
const byId = Object.fromEntries(cards.map(c => [c.id, c])), weight = c => 0.6 + 0.2 * ((c.freq || 1) - 1);
const shuffle = (a, seed) => { const r = ML.rng(seed); const x = a.slice(); for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [x[i], x[j]] = [x[j], x[i]]; } return x; };

// one learner: how fast he forgets, how many days and cards; returns everything the forecast and the truth need
function learner(seed) {
  const r = ML.rng(seed * 31 + 7), forget = 0.8 + 2.4 * r(), days = 20 + Math.floor(60 * r()), perDay = 20 + Math.floor(30 * r()), newPerDay = 5 + Math.floor(10 * r());
  const topicEffect = {}; new Set(cards.map(c => c.topic)).forEach(t => { topicEffect[t] = 0.6 * (r() - 0.5) * 2; });   // hidden strengths and weaknesses
  const raw = simulate({ cards: shuffle(cards, seed), days, perDay, newPerDay, forget, seed });
  const log = raw.map(x => x.slice(0, 3)), now = Math.max(...log.map(x => x[1])) + 0.5 * DAY;
  return { seed, forget, log, now, topicEffect };
}
// what the app knows: FSRS states, knowledge-tracing predictions, his own calibration pairs; and the hidden truth
function prepare(L) {
  const groups = ML.byCard(L.log), personal = ML.evaluateFSRS(L.log); let w = ML.W_DEF;
  if (personal && personal.personal.logLoss < personal.general.logLoss) w = ML.fitFSRS(groups, { steps: 60 });
  const st = {}, pairs = [], prac = {};
  L.log.slice().sort((a, b) => a[1] - b[1]).forEach(([id, t, g]) => {
    const s = st[id]; if (s) { const dt = (t - s.last) / DAY; if (dt >= 0.5) pairs.push({ p: ML.retr(dt, s.s), y: g > 0 ? 1 : 0, t }); }
    st[id] = ML.fsrsStep(s, g + 1, t, w); const k = byId[id].subject + "|" + byId[id].topic; prac[k] = (prac[k] || 0) + 1;
  });
  const { rows, hist } = ML.ktRows(L.log, byId), kt = rows.length >= 30 ? ML.fitKT(rows) : null;
  const stTrue = {}; L.log.slice().sort((a, b) => a[1] - b[1]).forEach(([id, t, g]) => { stTrue[id] = ML.fsrsStep(stTrue[id], g + 1, t, ML.W_DEF); });
  const items = cards.map(c => {
    const s = st[c.id], k = c.subject + "|" + c.topic, base = c.type === "calculation" ? 0.3 : c.type === "definition" ? 0.7 : 0.55;
    const pt = s ? ML.retr((L.now - stTrue[c.id].last) / DAY, stTrue[c.id].s / L.forget) : Math.min(0.92, base + 0.25 * (1 - Math.exp(-(prac[k] || 0) / 6)));
    return { id: c.id, topic: c.topic, weight: weight(c), seen: !!s, p: s ? ML.retr((L.now - s.last) / DAY, s.s) : kt ? ML.predictKT(kt, ML.ktFeatures(c, L.now, hist)) : 0.5, pTrue: pt };
  });
  return { items, offset: ML.fitOffset(pairs.slice(-300)) };
}
function paper(items, L, seed) {   // the real mark on one paper
  const r = ML.rng(seed), pick = items.map((x, i) => [Math.log(Math.max(1e-12, r())) / x.weight, i]).sort((a, b) => b[0] - a[0]).slice(0, 40);
  return pick.reduce((m, [, i]) => { const x = items[i], o = Math.log(x.pTrue / (1 - x.pTrue)) + L.topicEffect[x.topic]; return m + (r() < 1 / (1 + Math.exp(-o)) ? 1 : 0); }, 0) / 40;
}
const NAIVE = { offset: { mean: 0, sd: 0 }, topicSd: 0, unseenSd: 0 };
function score(prep, opts) {
  let cover = 0, strict = 0, width = 0, err = 0, bias = 0, n = 0, marks = [];
  prep.forEach(({ L, items, offset }) => { const f = ML.forecast(items, Object.assign({ offset, seed: L.seed }, opts));
    for (let k = 0; k < 10; k++) { const m = paper(items, L, L.seed * 1000 + k); cover += m >= f.lo && m <= f.hi ? 1 : 0; strict += m > f.lo && m < f.hi ? 1 : 0; marks.push(m); err += Math.abs(m - f.mean); bias += f.mean - m; n++; } width += f.hi - f.lo; });
  const mm = marks.reduce((a, b) => a + b, 0) / n;
  return { coverage: +(cover / n).toFixed(3), coverageExcludingEnds: +(strict / n).toFixed(3), realMarkMean: +mm.toFixed(3), realMarkSd: +Math.sqrt(marks.reduce((a, b) => a + (b - mm) ** 2, 0) / n).toFixed(3), meanWidth: +(width / prep.length).toFixed(3), meanAbsError: +(err / n).toFixed(3), bias: +(bias / n).toFixed(3), learners: prep.length, papers: n };
}
const mk = (a, b) => { const o = []; for (let s = a; s <= b; s++) { const L = learner(s); o.push(Object.assign({ L }, prepare(L))); } return o; };
const dev = mk(1, 40); console.log("learners' forgetting speed", dev.slice(0, 8).map(d => d.L.forget.toFixed(2)).join(" "));
const tries = [0, 0.2, 0.4, 0.6, 0.8].map(topicSd => Object.assign({ topicSd }, score(dev, { topicSd })));
const best = tries.reduce((a, b) => Math.abs(b.coverage - 0.8) < Math.abs(a.coverage - 0.8) ? b : a);
const test = mk(201, 260);   // fresh learners: 101 to 160 were scored once with a broken random generator and are retired
const res = { what: "80% range of the marks forecast against real marks on simulated 40-card papers (10 per learner); hidden topic strengths, forgetting speed 0.8 to 3.2 times the default",
  development: tries, chosenTopicSd: best.topicSd,
  test: { naive: score(test, NAIVE), forecast: score(test, { topicSd: best.topicSd }) } };
writeFileSync("ml/reports/forecast_eval.json", JSON.stringify(res, null, 1)); console.log(JSON.stringify(res, null, 1));
