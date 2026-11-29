// Evaluate the on-device models on simulated learners (5 seeds, two study orders) and write
// ml/reports/simulated_eval.json. Run: node ml/evaluate_sim.mjs
import { readFileSync, readdirSync, writeFileSync } from "fs";
import { ML, simulate } from "./simulate.mjs";
const cards = readdirSync("data/cards").flatMap(f => JSON.parse(readFileSync("data/cards/" + f)));
const byId = Object.fromEntries(cards.map(c => [c.id, c]));
const chem = cards.filter(c => c.subject === "Chemistry");
const mean = a => a.reduce((x, y) => x + y, 0) / a.length, sd = a => Math.sqrt(mean(a.map(x => (x - mean(a)) ** 2)));
const out = { setup: "Chemistry deck (581 cards), 90 simulated days, 40 reviews and 12 new cards a day; the learner forgets 2.2x faster than the general FSRS model; first-attempt success depends on card type and topic practice. Temporal split: last 20% of the timeline held out.", seeds: [1, 2, 3, 4, 5], results: {} };
for (const order of ["mixed", "spec"]) {
  const R = { fsrs: [], kt: [] };
  for (const seed of out.seeds) {
    let deck = chem.slice();
    if (order === "mixed") { let s = seed * 97; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; deck.sort(() => r() - 0.5); }
    const raw = simulate({ cards: deck, days: 90, seed }), log = raw.map(r => r.slice(0, 3));
    const f = ML.evaluateFSRS(log), k = ML.evaluateKT(log, byId);
    const first = new Map(); raw.slice().sort((a, b) => a[1] - b[1]).forEach(r => { if (!first.has(r[0])) first.set(r[0], r); });
    const rows = [...first.values()], ts = rows.map(r => r[1]).sort((a, b) => a - b), cut = ts[Math.floor(ts.length * 0.8)], te = rows.filter(r => r[1] >= cut);
    k.oracleAuc = ML.auc(te.map(r => r[3]), te.map(r => r[2] > 0 ? 1 : 0));
    R.fsrs.push(f); R.kt.push(k);
  }
  const s = (arr, path) => { const v = arr.map(path); return { mean: +mean(v).toFixed(4), sd: +sd(v).toFixed(4) }; };
  out.results[order] = {
    fsrs: { nTest: s(R.fsrs, r => r.general.n), general: { logLoss: s(R.fsrs, r => r.general.logLoss), rmseBins: s(R.fsrs, r => r.general.rmseBins), auc: s(R.fsrs, r => r.general.auc) },
            personal: { logLoss: s(R.fsrs, r => r.personal.logLoss), rmseBins: s(R.fsrs, r => r.personal.rmseBins), auc: s(R.fsrs, r => r.personal.auc) } },
    knowledgeTracing: { nTest: s(R.kt, r => r.nTest), model: { logLoss: s(R.kt, r => r.model.logLoss), auc: s(R.kt, r => r.model.auc) },
            baseRate: { logLoss: s(R.kt, r => r.baseline.logLoss) }, oracleAuc: s(R.kt, r => r.oracleAuc) } };
}
writeFileSync("ml/reports/simulated_eval.json", JSON.stringify(out, null, 2));
console.log(JSON.stringify(out.results, null, 1));
