// Unit and behaviour tests for app/ml.js. Run: node tests/ml.test.mjs
import assert from "assert/strict";
import { readFileSync, readdirSync } from "fs";
import { ML, simulate } from "../ml/simulate.mjs";

const cards = readdirSync("data/cards").flatMap(f => JSON.parse(readFileSync("data/cards/" + f)));
const chem = cards.filter(c => c.subject === "Chemistry");
const byId = Object.fromEntries(cards.map(c => [c.id, c]));
let passed = 0; const t = (name, fn) => { fn(); passed++; console.log("ok", name); };

t("auc on a tiny example", () => { assert.equal(ML.auc([0.1, 0.4, 0.35, 0.8], [0, 0, 1, 1]), 0.75); });
t("new card rated Good: stability w2 and ~90% recall at the interval", () => {
  const s = ML.fsrsStep(null, 3, 0, ML.W_DEF); assert.equal(s.s, ML.W_DEF[2]);
  const iv = ML.ivOf(s.s); assert.ok(Math.abs(ML.retr(iv, s.s) - 0.9) < 0.02);
});
t("Again lowers stability, Easy raises it more than Good", () => {
  const a = ML.fsrsStep(null, 3, 0, ML.W_DEF), later = 4 * ML.DAY;
  const again = ML.fsrsStep(a, 1, later, ML.W_DEF), good = ML.fsrsStep(a, 3, later, ML.W_DEF), easy = ML.fsrsStep(a, 4, later, ML.W_DEF);
  assert.ok(again.s < a.s && good.s > a.s && easy.s > good.s);
});
const mixed = chem.slice(); { let s = 3; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; mixed.sort(() => r() - 0.5); }
const log = simulate({ cards: mixed, days: 90 }).map(r => r.slice(0, 3));
t("personalised FSRS beats the general model on held-out later reviews", () => {
  const r = ML.evaluateFSRS(log); assert.ok(r.personal.logLoss < r.general.logLoss, JSON.stringify(r));
});
t("knowledge tracing beats the base rate on held-out first attempts", () => {
  const r = ML.evaluateKT(log, byId); assert.ok(r.model.auc > 0.6, JSON.stringify(r));
});
t("planner: when time is short, a bigger daily workload gives higher predicted readiness", () => {
  const items = chem.slice(0, 200).map(c => ({ id: c.id, weight: 1, state: null, pUnseen: 0.4 }));
  const now = Date.UTC(2027, 3, 15), exam = Date.UTC(2027, 4, 15);
  const r = [2, 5, 20].map(n => ML.simulatePlan(items, ML.W_DEF, now, exam, n));
  assert.ok(r[0] < r[1] && r[1] < r[2], r.join(","));
});

t("for you: due cards come first, lowest recall first, then caught mistakes and related cards", () => {
  const now = Date.UTC(2026, 10, 29), DAY = 864e5;
  const items = [
    { id: "a", due: true, recall: 0.8, seen: true, mastered: false, p: 0, risk: 0.2 },
    { id: "b", due: true, recall: 0.4, seen: true, mastered: false, p: 0, risk: 0.6 },
    { id: "m", due: false, recall: 0.9, seen: true, mastered: false, p: 0, risk: 0.1, mistakeAt: now - 2 * DAY },
    { id: "old", due: false, recall: 0.9, seen: true, mastered: false, p: 0, risk: 0.1, mistakeAt: now - 30 * DAY },
    { id: "nb", due: false, recall: 0.6, seen: true, mastered: false, p: 0, risk: 0.1 },
    { id: "nbsafe", due: false, recall: 0.95, seen: true, mastered: false, p: 0, risk: 0.05 },
    { id: "nbm", due: false, recall: 0.99, seen: true, mastered: true, p: 0, risk: 0.0 },
  ];
  const r = ML.forYou(items, { n: 4, now, neighbours: { b: ["nbm", "nbsafe", "nb"] }, recentMisses: ["b"] });
  assert.deepEqual(r.ids, ["b", "a", "m", "nb"]);
  assert.equal(r.why.m, "mistake"); assert.equal(r.why.nb, "related");
});

t("for you: new cards get harder as mastery rises", () => {
  const fresh = [0.9, 0.8, 0.7, 0.6, 0.5].map((p, k) => ({ id: "n" + k, due: false, recall: 0, seen: false, mastered: false, p, risk: 1 - p }));
  const weak = ML.forYou(fresh, { n: 1 });
  const strong = ML.forYou(fresh.concat([...Array(10).keys()].map(k => ({ id: "s" + k, due: false, recall: 1, seen: true, mastered: true, p: 1, risk: 0 }))), { n: 1 });
  assert.ok(weak.target > strong.target);
  const pOf = id => fresh.find(x => x.id === id).p;
  assert.ok(pOf(strong.ids[0]) < pOf(weak.ids[0]), "a stronger student is given a harder new card");
});

t("rng: well mixed from small seeds, repeatable", () => {
  const first = [1, 2, 3, 40].map(k => ML.rng(k)()); assert.ok(Math.max(...first) - Math.min(...first) > 0.3, "first draws must not cluster near 0");
  assert.equal(ML.rng(5)(), ML.rng(5)());
});
t("fitOffset finds a student who does worse than predicted, and shrinks with little data", () => {
  const r = ML.rng(3), pairs = [...Array(400)].map(() => { const p = 0.6 + 0.3 * r(); return { p, y: r() < ML.sigmoid(Math.log(p / (1 - p)) - 1) ? 1 : 0 }; });
  const big = ML.fitOffset(pairs), small = ML.fitOffset(pairs.slice(0, 5));
  assert.ok(big.mean < -0.6 && big.mean > -1.4, big.mean); assert.ok(small.sd > big.sd);
});
t("forecast: range is ordered, contains the mean, widens with more uncertainty", () => {
  const items = [...Array(200)].map((_, i) => ({ p: 0.7, weight: 1, topic: "t" + (i % 5), seen: true }));
  const a = ML.forecast(items, { offset: { mean: 0, sd: 0 } }), b = ML.forecast(items, { offset: { mean: 0, sd: 1 } });
  assert.ok(a.lo < a.mean && a.mean < a.hi && b.hi - b.lo > a.hi - a.lo); assert.ok(Math.abs(a.mean - 0.7) < 0.03);
});
t("bm25 ranks the document with the rarer shared word first; fuse rewards agreement", () => {
  const idx = ML.bm25Index([["acid", "base"], ["acid", "enzyme"], ["acid", "acid", "acid"]]), s = idx.score(["enzyme", "acid"]);
  assert.ok(s[1] > s[0] && s[1] > s[2]); assert.equal(idx.score(["zzz"]).reduce((a, b) => a + b, 0), 0);
  const f = ML.fuse([[3, 2, 1, 0], [3, 1, 2, 0]]); assert.ok(f[0] > f[1] && f[0] > f[2]);
});
console.log(`${passed} passed`);
