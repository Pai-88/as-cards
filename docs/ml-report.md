# Recall: machine-learning report

Recall uses machine learning in seven places, all on the phone (no server, nothing leaves the device):

| Model | Job in the app | Status | Evaluated on | Headline result |
|---|---|---|---|---|
| Auto-marker | Ticks the mark points a typed answer earns | **Live** (`app/marker.json`) | 2,644 labelled (answer, mark point) pairs, test set touched once | Hard-answer ROC-AUC 0.835; 90% of ticks correct; wrong ticks 6.7% vs 14.4% for the old rule |
| Memory model (FSRS-4.5) | Predicts recall probability and schedules reviews | **Live** (`ML.fitFSRS`) | Simulated learners, temporal hold-out | Personalising cuts calibration error from 0.104 to 0.045 |
| Weak-spot predictor (knowledge tracing) | Predicts success on cards not yet seen | **Live** (`ML.fitKT`) | Simulated learners, temporal hold-out | AUC 0.633 against an oracle ceiling of 0.649 |
| Exam planner | Cards a day needed to reach a target by the exam | **Live** (Progress) | Unit tests; simulation of the two models above | Readiness rises with workload when time is short |
| Mistake spotter | Highlights the examiner trap when a typed answer matches it | **Live** | 600 labelled answers, test cards scored once | Catches 33% of misconception answers; flags 6% of strong ones (2 of 33) |
| Related cards | Queues the closest cards in meaning after a miss | **Live** (`app/neighbours.json`) | Proxy: shared specification sub-topic | 68% of neighbours share the sub-topic vs 10% at random |
| "For you" session | Picks an adaptive 20-card session from the models above | **Live** (Today) | Unit tests of its ordering rules | Harder new cards as mastery rises |

Read the limits section before quoting any number: the auto-marker data is AI-written and AI-labelled, and the two
scheduling models have only been tested on simulated learners.

---

## 1. Auto-marker

### 1.1 Problem contract

- **Target:** label = 1 if a strict AQA examiner would award mark point k to answer a.
- **Unit:** one (typed answer, mark point) pair. A card has 2 to 6 mark points.
- **Available at prediction time:** the card's mark points and the typed answer. Not available: the label, how the
  answer was written ("kind"), any other answer.
- **Objective:** pre-tick earned mark points so self-marking is faster and more honest. The student confirms every
  tick. A false tick (crediting a mark not earned) is worse than a miss, because it hides a gap.
- **Primary metric:** ROC-AUC on the hard subset (partial and misconception answers). Strong answers earn every mark
  and vague answers earn none, so they make any model look good. Secondary: precision, recall and false-tick rate at
  the shipped threshold, expected calibration error (ECE), and the error in marks per answer.

### 1.2 Data

`ml/data/answers.jsonl`: 1,000 typed answers to 250 cards (four per card: strong, partial, misconception, vague),
written in a Year 12 student's voice, each mark point labelled 0/1 to a strict AQA examiner standard. A 10% re-check
changed 2 labels. Joined to the card bank this gives 2,644 pairs, 46.6% awarded.

The answers and labels were written by an AI model briefed as a student and as an examiner. They are not real
student answers and were not double-marked by a human examiner.

### 1.3 Features (`ml/features.py`, mirrored in `app/index.html`)

| Feature | Meaning |
|---|---|
| `sim_full` | Cosine similarity of the mark point to the whole answer (all-MiniLM-L6-v2, quantized ONNX, mean pooling, L2 norm) |
| `sim_max` | Best similarity of the mark point to any clause of the answer |
| `kw` | Share of the mark point's bold scoring words present in the answer (best phrase; 5-letter stems; abbreviations expanded) |
| `overlap` | Share of all the mark point's content words present |
| `num_frac`, `has_num` | Share of the mark point's numbers found in the answer; whether the mark point has numbers |
| `neg` | Answer contains a negation word |
| `sim_x_kw` | `sim_max * kw` |
| `log_len` | log(1 + answer length in tokens). Computed but **not used** by the shipped model (see 1.5) |

No statistic is learned from the data at this step: the embedding model is pretrained and frozen.

### 1.4 Protocol (`ml_pipeline/`)

The work followed a gated pipeline (`ml_pipeline/PIPELINE.md`), with four approval gates signed off by the project
owner and tagged in git (`gate-A` to `gate-D`).

1. **Split by card** (`guard.split`, seed 2027): train 1,580 pairs (151 cards), validation 532 (47), test 532 (52).
   No card is in two splits, so the test measures marking on questions the model has never seen. The test set is
   fingerprinted and can only be scored once (`guard.final_test`).
2. **Model selection** on train + validation (2,112 pairs, 198 cards) by 5-fold `StratifiedGroupKFold` grouped by
   card. Hyperparameters were chosen by a **nested** grouped 4-fold grid search inside each outer fold, so the
   reported cross-validation scores are not inflated by tuning. Every fold run is logged in `ml_pipeline/reports/runs.csv`.
3. **Threshold** chosen on out-of-fold predictions only: the lowest threshold whose precision is at least 0.90.
4. **Error analysis** on out-of-fold predictions, then **one** scoring of the test set.

### 1.5 Results: cross-validation (out-of-fold, threshold 0.5)

| Model | AUC hard (fold SD) | AUC all | Precision | Recall | False-tick rate | ECE |
|---|---|---|---|---|---|---|
| Majority class (dummy) | 0.500 | 0.500 | 0.000 | 0.000 | 0.000 | 0.466 |
| Old app rule (hand-set thresholds) | 0.800 (0.031) | 0.857 | 0.841 | 0.855 | 0.141 | 0.143 |
| Logistic regression, similarity only | 0.852 (0.022) | 0.910 | 0.831 | 0.831 | 0.148 | 0.031 |
| Logistic regression, lexical only | 0.861 (0.025) | 0.914 | 0.859 | 0.846 | 0.122 | 0.032 |
| Logistic regression, all 9 features | 0.868 (0.024) | 0.944 | 0.871 | 0.872 | 0.113 | 0.016 |
| **Logistic regression without length (shipped)** | **0.883 (0.019)** | 0.936 | 0.864 | 0.867 | 0.119 | 0.019 |
| Gradient boosting, depth up to 3 (reference) | 0.879 (0.024) | 0.946 | 0.872 | 0.876 | 0.113 | 0.019 |

Decisions:

- **Answer length removed.** It raises AUC on all pairs (it separates vague answers) but lowers it on the hard
  subset in all 5 paired folds (mean +0.013 from removing it). It is a shortcut: the synthetic strong answers are
  long, and real students' answer lengths will not follow that pattern.
- **Logistic regression over gradient boosting.** The 8-weight model matches the tree ensemble on the primary metric,
  is calibrated, and ships as a 1 KB JSON file.
- **C = 1** (grouped CV; the curve is flat from 0.3 to 10). **Threshold 0.65**: out-of-fold precision 0.90,
  recall 0.80, false-tick rate 0.077.

### 1.6 Error analysis (out-of-fold, threshold 0.65)

- 68 of the 88 false ticks are misconception answers; only 5 contain a negation word. The model is order-blind:
  "green to orange" is credited for "orange to green", "DNA has uracil, mRNA has thymine" for the reverse, and
  "PVR = tidal volume / breathing rate" for the product.
- A tokenizer bug: one-letter tokens are dropped, so chlorate(I) and chlorate(V) look the same.
- Misses come from formula vs name ("sulfur dioxide" for SO2), symbols ("M = I/A"), and calculation mark points
  that describe a method ("weighted mean equation with unknown mass") rather than content.
- By card type, calculation cards are weakest (AUC 0.84); explain, practical and data cards score 0.93 to 0.97.

Fixes were not made before the final test (they would reopen feature design); they are the v2 backlog (1.9).

### 1.7 Final test (52 unseen cards, scored once)

| Metric | Shipped marker | Old app rule |
|---|---|---|
| ROC-AUC, hard answers | **0.835** (CV said 0.883) | n/a (fixed rule) |
| ROC-AUC, all pairs | 0.919 | n/a |
| Precision at 0.65 | 0.898 | 0.821 |
| Recall at 0.65 | 0.676 | 0.761 |
| False-tick rate | **0.067** | 0.144 |
| ECE | 0.042 | n/a |
| Error in marks per answer | 0.42 | n/a |

The test score is below cross-validation. The test cards hold more of the weakest slices (calculation 14% vs 9% of
pairs, Physical chemistry 23% vs 11%) and fewer explain cards (22% vs 35%); with only 52 cards one draw moves the score
a lot. Nothing was retuned after the test. The marker halves wrong ticks and pays for it with fewer ticks on earned
marks, which is the trade the contract asked for.

### 1.8 Deployment and serving check

- `python3 ml_pipeline/04_eval.py export` fits the pipeline on train + validation and writes `app/marker.json`
  (feature names, scaler mean and scale, 8 weights, intercept, threshold, test metrics). Reloading the JSON reproduces
  scikit-learn's probabilities to 6e-7.
- In the browser, `autoMark()` embeds with transformers.js and computes the same features by name. With the embedding
  model not yet downloaded (offline first run) it falls back to a strict scoring-word rule.
- **Train/serve skew**, measured in the browser on 389 development pairs (`ml_pipeline/reports/serving_skew.json`):
  lexical features are identical; embedding similarities differ although both sides load the byte-identical model
  file, because onnxruntime-web (WASM) and onnxruntime (CPU) run the int8 kernels differently and the quantization
  scale depends on batch padding. Tick agreement is 99.0% (4 flips, all within 0.04 of the threshold); probability
  difference mean 0.0075, 95th percentile 0.032.
- **Personalisation:** each confirmed set of ticks is stored on the phone; after 20 marked answers `ML.tuneMarker`
  refits the weights on the student's own corrections with an L2 pull towards the shipped model.

### 1.9 Monitoring, retraining and backlog

The student's confirmed ticks are the live labels. Watch the share of model ticks he removes (alert above 15% over
50 pairs; the test said 10%), the share of earned marks he adds himself (alert above 45%), and drift in mean `sim_max`
and `kw` against the development set (0.58 and 0.44). On an alert, or at 200 confirmed pairs, rerun the pipeline from
step 1 with the real answers as a new dataset and a fresh, real-answer test set.

Backlog, each to be judged on new labelled data: compute training features with transformers.js in Node (removes the
skew); keep bracketed roman numerals as tokens; formula and name synonyms; a direction feature for "X to Y" and
equation operators; no pre-ticks on method-only calculation mark points.

### 1.10 Model card: `recall-marker` 1.0.0

| | |
|---|---|
| Type | L2 logistic regression on 8 standardised features, threshold 0.65 |
| Inputs | Card mark points (HTML) and a typed answer (text) |
| Output | Probability per mark point; tick if at least 0.65 |
| Training data | 2,112 synthetic (answer, mark point) pairs, 198 cards, AQA AS Biology 7401 and Chemistry 7404 |
| Intended use | Suggest ticks that the student confirms or changes before grading himself |
| Not for | Grading without a human check; any exam board or level other than AQA AS; claims about real-student accuracy |
| Known failure | Answers that reuse the mark point's words in a wrong or reversed statement |
| Size | 1 KB JSON plus the 23 MB MiniLM embedding model, cached for offline use |

---

## 2. Memory model (FSRS-4.5)

**What it does.** For each card it tracks stability S (days until recall drops to 90%) and difficulty D, updated
after every review by the FSRS-4.5 equations; recall probability after t days is (1 + 19t / 81S)^-0.5. The review is
scheduled when predicted recall falls to 0.9.

**What is live.** Once there are 100 reviews spaced at least half a day apart, `fitMemory` runs `ML.fitFSRS` (Adam on
central-difference gradients of log loss, L2 pull towards the defaults) on the first 80% of his review timeline and
scores it against the general model on the last 20%. The personal weights are used only if they predict those later
reviews better, and are then refitted on everything. It reruns every 20 reviews, after the screen has drawn (about
0.7 s for 2,000 reviews in a desktop browser). The Progress screen shows both held-out losses.

**Evaluation (`node ml/evaluate_sim.mjs`).** No real review log exists yet, so the models are tested on simulated
learners (`ml/simulate.mjs`): the Chemistry deck (581 cards), 90 days, 40 reviews and 12 new cards a day, a learner
who forgets 2.2 times faster than the default model assumes. The last 20% of the timeline is held out (temporal
split, no look-ahead). Five seeds, two study orders.

| Study order | Model | Log loss | Calibration RMSE (binned) |
|---|---|---|---|
| Mixed | Default FSRS weights | 0.560 | 0.104 |
| Mixed | Personalised (`fitFSRS`) | **0.526** | **0.045** |
| Spec order | Default FSRS weights | 0.553 | 0.106 |
| Spec order | Personalised (`fitFSRS`) | **0.522** | **0.035** |

Personalising more than halves the calibration error, so the "you will remember 90%" promise holds for a learner who
forgets faster than average. AUC barely moves (0.60 to 0.59): FSRS ranks reviews by elapsed time either way; the gain is
in the size of the intervals.

## 3. Weak-spot predictor (knowledge tracing)

**What it does.** Predicts first-attempt success on a card from item features (exam frequency, number of mark points,
answer length, card type) and practice history in windows of 1, 7, 30 days and all time (wins and attempts in the
same topic and area), a DAS3H-style logistic model (`ML.fitKT`). The app uses this for cards the student has not seen;
seen cards use the memory model.

**What is live.** After 30 first attempts, `fitWeak` fits `ML.fitKT` on his first attempts and predicts every unseen
card; before that it falls back to a smoothed per-topic success rate. On a simulated two-month history in the browser it
learned that calculation cards are harder (predicted 0.25 success for new calculation cards against 0.58 for the rest,
matching the simulator's built-in difficulty).

| Study order | Model | Log loss | AUC | Oracle AUC |
|---|---|---|---|---|
| Mixed | Base rate | 0.552 | 0.5 | |
| Mixed | `fitKT` | **0.515** | **0.633** | 0.649 |
| Spec order | Base rate | 0.680 | 0.5 | |
| Spec order | `fitKT` | **0.660** | **0.576** | 0.630 |

The oracle AUC uses the simulator's true success probabilities, so it is the best any model can do on these data.
In mixed order the model nearly reaches it. In spec order the held-out cards come from topics barely seen in training,
a distribution shift the model handles less well. Test sets are small (117 first attempts per seed).

## 4. Exam planner

`ML.simulatePlan` and `ML.planFor` replay FSRS forward to exam day for each daily workload (5 to 150 cards: due reviews
first, then unseen cards in risk order) and report the smallest workload that reaches the target readiness. Outcomes
are simulated rather than assumed: each review succeeds with the model's own predicted recall (an unseen card with its
knowledge-tracing prediction) and a miss returns the next day, averaged over three seeded runs. An earlier version that
assumed every review was answered correctly said 15 cards a day reached 95% on a simulated history; with simulated
outcomes the same history needs 30 a day for 80%. On the Progress screen he enters the exam date and a target (60 to
90%). Limits: it ignores days off, and its accuracy is only as good as the two models it replays.

## 5. Mistake spotter (`ml/spotter.py`)

**What it does.** For a typed answer it measures, with the same MiniLM embeddings, how close the closest clause is to
the card's examiner trap (`trap_sim`) and to the model answer (`back_sim`). It flags the answer when it is on topic,
close to the trap, and at least as close to the trap as to the right answer. The trap box on the card back is then
outlined and headed "Check this common mistake: your answer looks close to it". A caught mistake is saved only if he
then rates the card Again or Hard, and feeds the "For you" session for 14 days.

**Protocol.** 600 answers to the 150 sample cards that have a trap. Labels are noisy: answers written as misconceptions
count as positives, strong answers as clean negatives. The contract allowed at most 2% of strong answers to be flagged.
Three thresholds were chosen by grid search on the development cards (the marker's train and validation cards) to
maximise F1 on misconception answers, then scored once on the test cards.

| | Development cards (468 answers) | Test cards (132 answers, scored once) |
|---|---|---|
| Misconception answers flagged | {d['misconception_flagged']:.0%} | {t['misconception_flagged']:.0%} |
| Partial answers flagged | {d['partial_flagged']:.0%} | {t['partial_flagged']:.0%} |
| Vague answers flagged | {d['vague_flagged']:.0%} | {t['vague_flagged']:.0%} |
| Strong answers flagged | {d['strong_flagged']:.1%} | **{t['strong_flagged']:.1%}** (2 of 33; contract was 2%) |
| Flags that are misconception answers | {d['precision_vs_kind']:.0%} | {t['precision_vs_kind']:.0%} |

The test missed the 2% limit. Both false flags were correct answers to cards whose trap is written as advice ("use the
mass of 2 mol ethanol, not 1 mol"; "the name or formula of the acid must be correct"), so a correct answer sits close
to the trap text. The thresholds were not retuned on the test. Because of that failure mode, the flag is worded as a
check rather than an accusation and never changes the marks or the grade. Most misconception answers are not caught:
many make a different mistake from the one the examiners' report lists.

## 6. Related cards (`ml/neighbours.py`)

Each card is embedded (question plus model answer, one at a time so batch padding cannot change the int8 result) and
its 5 nearest cards in the same subject are stored in `app/neighbours.json` (108 KB, cached offline). When he rates a
card Again in a spaced session, the two closest neighbours that are not mastered and not already at 90% or higher
predicted recall are added a few cards later, tagged "related"; re-rating the card removes them again.

There are no labels for "related", so the check is a proxy over all 1,208 cards: {nb['same_subtopic']:.0%} of neighbours share
the card's specification sub-topic (against {nb['rand_subtopic']:.0%} for random cards of the same subject) and {nb['same_area']:.0%} share its area
(against {nb['rand_area']:.0%}). `tools/build.py --check` fails if a card has no entry, so the file is rebuilt with the card bank.

## 7. "For you" session (`ML.forYou`)

Replaces the old risk-ranked Smart session on the Today screen. It fills 20 slots in this order: due cards with the
lowest predicted recall (at most half), mistakes the spotter caught in the last 14 days, related cards of his misses in
the last 7 days, new cards whose predicted success is closest to a target, and finally the riskiest remaining cards.
The target for new cards falls from 0.85 to 0.60 as the share of mastered cards rises, so a stronger student is given
harder new cards. Unit tests check the ordering, the 14-day window, the related-card filters and that the target falls
with mastery. It is a rule built on the models above, not a trained model, and has not been evaluated against learning
outcomes.

## 8. Reproduce

```bash
python3 ml/get_model.py                 # download and hash-check the MiniLM ONNX files into ml/model/
python3 ml_pipeline/01_eda.py           # steps 1 to 3: profile and EDA figures
python3 ml_pipeline/02_prep.py          # steps 4 to 8: features and the card-grouped split
python3 ml_pipeline/03_model.py         # steps 9 to 12: baselines, nested CV, figures
python3 ml_pipeline/04_eval.py errors   # step 13
python3 ml_pipeline/04_eval.py export   # step 15: writes app/marker.json
node ml/evaluate_sim.mjs                # FSRS and knowledge tracing on simulated learners
python3 ml/spotter.py features && python3 ml/spotter.py select   # mistake spotter thresholds (development cards)
python3 ml/neighbours.py                # related cards: app/neighbours.json + proxy check
node --test tests/ml.test.mjs
```

`04_eval.py test` (step 14) is deliberately not listed: the guard refuses a second scoring of the test set.

## 9. Limits

- Auto-marker data is synthetic: AI-written answers, labelled by one AI examiner. The numbers show the marker learns
  that marking standard on unseen cards; accuracy on real students is unknown until real answers are labelled. The
  student's own confirmed ticks are collected for exactly that.
- The memory and weak-spot results come from a simulator built for this project; real learners are noisier.
- The mistake spotter missed its own false-alarm target on the test cards (6% of strong answers, 2 of 33).
- The planner and the "For you" session are built on models evaluated only on simulated learners.
