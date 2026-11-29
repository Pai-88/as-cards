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
console.log(`${passed} passed`);
