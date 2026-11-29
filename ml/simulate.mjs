// Simulated learner used to test and evaluate the on-device models when no real review data exists yet.
// The learner forgets FORGET times faster than the general FSRS model expects, finds calculation cards hard,
// and gets better at a topic the more of it they have practised. Deterministic (seeded).
import { createRequire } from "module";
const require = createRequire(import.meta.url);
export const ML = require("../app/ml.js");
const { DAY, W_DEF, fsrsStep, ivOf, retr } = ML;

export function simulate({ cards, days = 90, perDay = 40, newPerDay = 12, forget = 2.2, seed = 7, start = Date.UTC(2026, 8, 1) }) {
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const st = {}, topicPractice = {}, log = [];
  const firstP = c => { const base = c.type === "calculation" ? 0.3 : c.type === "definition" ? 0.7 : 0.55;
    const k = c.subject + "|" + c.topic, n = topicPractice[k] || 0; return Math.min(0.92, base + 0.25 * (1 - Math.exp(-n / 6))); };
  for (let day = 0; day < days; day++) {
    const now = start + day * DAY;
    const due = cards.filter(c => st[c.id] && st[c.id].due <= now).slice(0, perDay);
    const nw = cards.filter(c => !st[c.id]).slice(0, newPerDay);
    for (const c of [...due, ...nw]) {
      const t = now + Math.floor(rnd() * 3600e3);
      const p = st[c.id] ? retr((t - st[c.id].last) / DAY, st[c.id].s / forget) : firstP(c);
      const g = rnd() < p ? (rnd() < 0.75 ? 2 : (rnd() < 0.5 ? 1 : 3)) : 0;
      log.push([c.id, t, g, p]);
      const n = fsrsStep(st[c.id], g + 1, t, W_DEF); n.due = t + (g === 0 ? DAY : ivOf(n.s) * DAY); st[c.id] = n;
      const k = c.subject + "|" + c.topic; topicPractice[k] = (topicPractice[k] || 0) + 1;
    }
  }
  return log;
}
