# ML pipeline: Recall auto-marker

Task: predict whether a student's typed answer earns each AQA mark point on a flashcard, so the app can pre-tick
the mark points he got. Companion on-device models (FSRS memory model, knowledge tracing, exam planner) are
documented in docs/ml-report.md; they train on the student's own review log on the phone and are evaluated on
simulated learners until real data exists.

Tooling note: marimo is not installed on this machine, so the step notebooks are plain Python scripts
(ml_pipeline/01_eda.py, ...); every figure is saved in ml_pipeline/figures/ and explained below.

## Checklist
| # | Step | Status | Result |
|---|---|---|---|
| 1 | Data inspection | done | 2,644 (answer, mark point) pairs from 1,000 answers to 250 cards; 0 missing values; 0 leakage suspects; groups: card_id |
| 2 | EDA | done | 7 figures below; label balance 46.6% awarded; strong answers 100% awarded, vague 0%; answer length correlates 0.53 with the label (shortcut risk) |
| 3 | Define the prediction problem | done | contract below |
| A | Gate A | approved-gate | approved by the user 2026-11-29 |
| 4 | Data cleaning | done | 1,000 of 1,000 answers valid; 0 duplicate texts; whitespace normalised (0 changed); nothing deleted |
| 5 | Data engineering | done | one row per (answer, mark point): 2,644 rows; ids kept for grouping and slicing |
| 6 | Split | done | guard.split grouped by card, seed 2027: train 1,580 pairs/151 cards, val 532/47, test 532/52 (frozen) |
| 7 | Feature engineering | done | 9 features per pair (embedding similarity, scoring-word match, overlap, numbers, negation, length); no fitted statistics |
| 8 | Preprocessing | done | StandardScaler inside each sklearn Pipeline, fit on training folds only |
| B | Gate B | approved-gate | approved by the user 2026-11-29 |
| 9 | Baseline | done | dummy AUC 0.500; app hand-set rule hard AUC 0.800; similarity-only LR 0.852 |
| 10 | Training | done | 7 models, 5-fold card-grouped CV, 35 fold runs logged in reports/runs.csv |
| 11 | Tuning | done | nested grouped grid search; shipped LR C=1, tick threshold 0.65 (precision >= 0.90 on CV) |
| 12 | Evaluation | done | shipped = LR without length: hard AUC 0.883, all 0.936, ECE 0.019; GBM reference 0.879 |
| C | Gate C | approved-gate | approved by the user 2026-11-29 (shipped: LR without length, threshold 0.65) |
| 13 | Error analysis | done | 77% of false ticks are misconception answers that reuse the mark's words in a swapped or wrong statement; calculation cards weakest (AUC 0.84) |
| 14 | Final test | done | ONE touch: hard AUC 0.835 (CV 0.883), all 0.919, precision 0.898, false-tick rate 0.067 (app rule 0.144) |
| 15 | Deployment | done | app/marker.json (8 weights + scaler, threshold 0.65); reload check 6e-7; browser vs training tick agreement 99.0% on 389 pairs |
| 16 | Monitoring and retraining | done | plan below: his tick corrections are the live labels; override rates trigger a retrain on real answers |
| D | Gate D | approved-gate | wrap-up report approved by the user 2026-11-29; PR to main |

## Gate approvals
- Gate A: approved 2026-11-29
- Gate B: approved 2026-11-29
- Gate C: approved 2026-11-29
- Gate D: approved 2026-11-29

## Step 1: data inspection
- Source: ml/data/answers.jsonl (written for this project: four answers per card, strong, partial, misconception,
  vague, in a Year 12 student's voice, each mark point labelled 0/1 to a strict AQA examiner standard; 10% re-check
  changed 2 labels) joined to the card bank (app/cards.json). Manifest: ml_pipeline/manifest.csv.
- Rows x columns: 2,644 x 11. Column kinds: ids (answer_id, card_id), categorical (subject, area, card_type, kind),
  numeric (mark_index, n_marks, answer_words, mark_words), target (label). No missing values, no duplicate rows,
  no leakage suspects from the profiler. Cards have 2 to 6 mark points (133 with 2, 83 with 3, 25 with 4, 9 with 5+).
- Important caveat: answers and labels come from one author (an AI writer briefed as a strict examiner), not from
  real students and not double-marked. "kind" describes how an answer was written, so it is NOT available at
  prediction time and must never be a feature.

## Step 2: EDA findings and hypotheses
- Balanced target (46.6% awarded), so accuracy is meaningful, but a majority-class dummy already scores 53.4%.
- The easy kinds are trivially separable (strong all 1, vague all 0). Real difficulty is in partial and
  misconception answers: results must be reported on that hard subset too.
- Answer length correlates 0.53 with the label because strong answers are longer. A model could learn length
  instead of meaning; length is therefore checked in ablations and the hard subset is the main evidence.
- Label rates are similar across areas and card types, so a single model across both subjects is reasonable.

## Step 3: problem contract
- Target: label = 1 if a strict AQA examiner would award mark point k to answer a, else 0.
- Prediction unit and population: one (typed answer, mark point) pair, for AQA AS Biology 7401 and Chemistry 7404
  flashcards answered on a phone by a Year 12 student.
- Prediction time: right after he submits a typed answer. Available: the card's question, model answer and mark
  points, and his answer text. Not available: the label, the answer "kind", any other answer.
- Objective: pre-tick the mark points he earned so self-marking is faster and more honest; he confirms every tick.
  A false tick (crediting a mark he did not earn) is worse than a miss, because it hides a gap.
- Metric: primary ROC-AUC on the hard subset (threshold-free, robust to the easy kinds); secondary precision and
  F1 at the shipped threshold, calibration error (ECE), and the answer-level error in marks.
- Validation: split grouped by card (no card in two splits): about 20% of cards held out as a test set touched
  once; model selection by 5-fold grouped cross-validation on the rest.
- Constraints: runs in the browser on the phone after a one-off model download: features from the same quantized
  MiniLM embeddings plus lexical scoring-word features; the classifier must be tiny (logistic regression or a
  small tree ensemble exported to JSON); no network after the first download.

## Steps 4 to 8
- Cleaning rules: (1) normalise whitespace, 0 answers changed; (2) drop rows with an unknown card, a label list of
  the wrong length or non-binary labels: 0 dropped. Duplicate answer texts: 0. Nothing deleted.
- Data engineering: one row per (answer, mark point), keeping answer_id, card_id, area and card_type for grouping
  and slicing. "kind" is kept only for reporting the hard subset, never as a feature.
- Split (step 6) by card with ml_pipeline/guard.py: train 1,580 pairs (151 cards, 46.8% awarded), validation 532
  (47 cards, 46.2%), test 532 (52 cards, 46.4%). No card appears in two splits; the test set is fingerprinted and will
  be scored once at step 14. Model selection uses 5-fold cross-validation grouped by card on train + validation.
- Features (step 7), computed exactly as the phone computes them (ml/features.py, same quantized MiniLM ONNX file):
  sim_full, sim_max (cosine similarity of the mark point to the whole answer and to its best clause), kw (share of the
  bold scoring words present, best phrase), overlap (share of all mark words present), num_frac and has_num (numbers in
  the mark point found in the answer), neg (negation word present), log_len (answer length), sim_x_kw (interaction).
  Pretrained and frozen, so no statistic is learned from the data at this step.
- Check: 42 of 2,112 non-test pairs (2%) have similarity of 0.97 or more. Inspection shows short exact answers (a
  name such as "but-1-ene" or a value) that genuinely match the mark point, not copied mark-scheme wording.
- Preprocessing (step 8): StandardScaler inside an sklearn Pipeline, refit inside every training fold.

Model rationale:
- traits: binary, 2,644 rows (small), minority 46.6%, no datetime, groups (250 cards; split and CV by card)
- baseline: majority-class dummy; the app's first hand-set rule (kw >= 0.67 or sim >= 0.72 or sim >= 0.5 and kw >= 0.34); logistic regression on embedding similarity only
- candidates: L2 logistic regression on all 9 features (small, calibrated, ships to the phone as JSON); shallow gradient boosting (depth 3) as a reference ceiling
- ruled out: fine-tuning MiniLM or any neural net (2.6k synthetic pairs is too small and the phone needs a tiny model); k-NN (scale-sensitive, needs the training set on the phone); random row split (the same card would sit in train and test)
- metric: ROC-AUC on the hard subset (partial and misconception answers) primary; precision and F1 at threshold 0.5, ECE and the answer-level error in marks secondary

## Steps 9 to 12 (ml_pipeline/03_model.py; development set = train + validation, 2,112 pairs, 198 cards; test set NOT loaded)
- Protocol: 5-fold StratifiedGroupKFold by card (seed 2027). Tuned models use NESTED grouped 4-fold grid search inside
  each outer fold, so their out-of-fold scores are not optimistic. Every fold run is logged in ml_pipeline/reports/runs.csv;
  the summary is ml_pipeline/reports/cv_results.json.
- Out-of-fold results at threshold 0.5 (hard-subset AUC with fold SD in brackets):

| Model | AUC hard | AUC all | Precision | Recall | F1 | False-tick rate | ECE | Mark error per answer |
|---|---|---|---|---|---|---|---|---|
| dummy (majority) | 0.500 (0.000) | 0.500 | 0.000 | 0.000 | 0.000 | 0.000 | 0.466 | 1.244 |
| app rule (hand-set) | 0.800 (0.031) | 0.857 | 0.841 | 0.855 | 0.848 | 0.141 | 0.143 | 0.336 |
| LR similarity only | 0.852 (0.022) | 0.910 | 0.831 | 0.831 | 0.831 | 0.148 | 0.031 | 0.375 |
| LR lexical only | 0.861 (0.025) | 0.914 | 0.859 | 0.846 | 0.852 | 0.122 | 0.032 | 0.330 |
| LR all 9 features | 0.868 (0.024) | 0.944 | 0.871 | 0.872 | 0.872 | 0.113 | 0.016 | 0.292 |
| LR without length | 0.883 (0.019) | 0.936 | 0.864 | 0.867 | 0.866 | 0.119 | 0.019 | 0.299 |
| GBM depth<=3 (reference) | 0.879 (0.024) | 0.946 | 0.872 | 0.876 | 0.874 | 0.113 | 0.019 | 0.284 |

- Baseline (step 9): the majority dummy ticks nothing (AUC 0.5, 1.24 marks wrong per answer). The app's current hand-set
  rule is the real baseline to beat: hard AUC 0.800, false-tick rate 0.141.
- Selection (step 10): the contract's primary metric picks LR WITHOUT answer length. Adding length raises AUC on all pairs
  (it separates the easy vague answers) but LOWERS it on the hard subset in all 5 folds (mean paired gain from dropping it
  +0.013). Length is the shortcut flagged at EDA, and real students' answer lengths will not
  match the synthetic set, so dropping it is also the safer choice. It matches the gradient-boosting reference
  (0.879) on the hard subset, so nothing is lost by shipping the 8-weight model.
- Tuning (step 11): C chosen by grouped CV AUC on the whole development set = 1 (the curve is flat from 0.3 to 10).
  Threshold: the contract says a false tick is worse than a miss, so the shipped threshold is the lowest whose out-of-fold
  precision is at least 0.90: 0.65. There: precision 0.901, recall 0.801, false-tick rate
  0.077 (vs 0.141 for the app rule), mark error 0.337 per answer.
- Evaluation (step 12): calibration error 0.019, so the model's percentage can be shown to the student as is.
  Caveat on the weights: sim_full and sim_max are strongly correlated, so their individual signs (sim_full negative) are not
  meaningful on their own; only the combination is. The negation feature carries almost no weight: misconception answers
  that use the right words wrongly remain the main failure mode (step 13 will look at them).
- Honest limit: every number here is on AI-written answers marked by one AI examiner. They show the marker learns that
  marking standard; how well it transfers to real student answers is unknown until real answers are labelled.

## Step 13: error analysis (ml_pipeline/04_eval.py errors; out-of-fold predictions on the development set, threshold 0.65)
- Slices (reports/slices_*.csv): by kind, false-tick rate is 0% strong, 4% partial, 19% misconception, 2% vague; recall is
  84% strong, 74% partial, 77% misconception. By area, false-tick rate 0.03 (Cells) to 0.11 (Physical). By card type the
  weakest is calculation (AUC 0.84, recall 0.65); explain, practical, recall and data cards are 0.93 to 0.97.
- 88 false ticks: 68 misconception, 10 partial, 10 vague. Only 5 contain a negation word, so negation is NOT the failure.
  9.7% of answers get at least one wrong tick.
- Failure patterns in the worst false ticks, each with a hypothesis:
  1. Swapped order or direction: "green to orange" for "orange to green", "dna has uracil and mrna has thymine",
     "PVR = tidal volume / breathing rate" for "x". Embeddings and word matching are order-blind. Fix idea: a direction
     feature for "X to Y" pairs and for operators in equations.
  2. Right word, wrong attachment: "6 after meiosis II" credited for "6 after meiosis I"; "0.623" matched "32.1" in a
     mark that needs 623. Fix idea: compare the number next to its qualifier, and units/scale.
  3. Lost tokens: oxidation-state numerals vanish (the tokenizer drops 1-letter tokens, so chlorate(I) = chlorate(V)).
     Fix idea: keep roman numerals in brackets as tokens. This is a small, clear feature bug.
  4. Marking-policy cases: "silver mirror" credited after the wrong reagent (silver nitrate, not Tollens'); "the electron
     microscope has a shorter wavelength" for "electrons have a shorter wavelength". A strict examiner refuses both;
     the model cannot know the context rule.
- Failure patterns in the worst misses (197): formula vs name ("sulfur dioxide" for SO2), symbols ("M = I/A"), and mark
  points that describe a METHOD rather than content ("weighted mean equation with unknown mass", "no recurring dot"),
  which no similarity score can match. Fix ideas: formula-name synonyms; for calculation cards, do not pre-tick and let
  him self-mark.
- Decision: these fixes change features, so they would reopen steps 7 to 12. The Gate C model goes to the final test
  unchanged; the fixes are the v2 backlog (step 16), to be evaluated on a fresh labelled set, never on this test set.

## Step 14: final test (ml_pipeline/04_eval.py test; touched once through guard.final_test)
- Model: LR without length, C=1, fit on all 2,112 development pairs; threshold 0.65 fixed at Gate C. 532 pairs, 52 unseen cards.
- Hard-subset ROC-AUC 0.835 (cross-validation said 0.883); all pairs 0.919 (CV 0.936).
- At 0.65: precision 0.898 (the 0.90 target held), recall 0.676 (CV 0.80), false-tick rate 0.067,
  calibration error 0.042, mark error 0.42 per answer.
- Same rows, the app's current hand-set rule: precision 0.821, recall 0.761, false-tick rate
  0.144. The model halves wrong ticks; it ticks fewer earned marks (0.68 vs 0.76) because it is stricter.
- The test number is lower than cross-validation (about 2.5 fold-SDs). A likely part of the reason, checked on the card
  mix only (no predictions looked at): the 52 test cards hold more of the weakest slices found at step 13 (calculation 14%
  vs 9%, Physical 23% vs 11%) and fewer explain cards (22% vs 35%). With 52 cards, one card-mix draw moves the score a lot.
  Nothing was retuned after seeing this number.
- Incident, no test touch: the first call was refused by the guard (fingerprint mismatch) BEFORE any prediction, because
  pandas' fast CSV float parser changed the last bit of some values. 04_eval.py now reads every split with
  float_precision="round_trip"; the second call matched the frozen fingerprint and was the one touch.

## Step 15: deployment (asked for by the user: ML in the Recall app)
- Artifact: app/marker.json, written by `python3 ml_pipeline/04_eval.py export` from the Gate C pipeline (StandardScaler +
  logistic regression, C=1) fit on all 2,112 development pairs. It holds feature names, scaler mean/scale, 8 weights,
  intercept, threshold 0.65 and the final-test metrics. Reload check: JSON arithmetic reproduces sklearn to 6.3e-7.
- Inference contract (app/index.html autoMark): input = card mark points + typed answer. The app embeds the mark points and
  the answer's clauses with Xenova/all-MiniLM-L6-v2 (quantized, mean pooling, L2 norm) through transformers.js, computes
  the features by name exactly as ml/features.py does, and ticks a mark when ML.markerProb >= threshold. If the embedding
  model has never been downloaded (offline first run), it falls back to a strict scoring-word rule (kw >= 0.67).
- Train/serve skew, measured in the browser on 150 development answers (reports/serving_skew.json): the lexical features
  are identical; the embedding similarities differ (same model file, sha256 afdb6f1a...; onnxruntime-web WASM vs
  onnxruntime CPU int8 kernels, and quantization scales depend on batch padding). Tick agreement 98.97% (4 of 389 flips,
  all within 0.04 of the threshold); probability difference mean 0.0075, p95 0.032, max 0.073.
- Human in the loop: every confirmed set of ticks is stored on the phone (localStorage markEx, latest per card). Once there
  are 20 or more, ML.tuneMarker refits the weights on his own corrections with an L2 pull towards the shipped model.
  The final mark is always his: ticks are suggestions he can change before grading.
- Checked in the running app: a partial answer to the Period 3 ionisation-energy card got 2 of 4 ticks, the grade was
  pre-selected from the ticks, and the confirmed ticks were saved as labelled examples. No console errors.

## Step 16: monitoring and retraining plan
- Live labels: his confirmed ticks. For each marked answer the phone keeps the features and his final ticks, so the
  model's own predictions can be recomputed and compared.
- What to watch (all computed on the phone, nothing leaves it):
  1. Removal rate: share of model ticks he un-ticks (real false-tick rate). Alert if above 15% over the last 50 pairs
     (the final test said 10%: 1 - precision 0.90).
  2. Addition rate: share of earned marks he had to tick himself (1 - recall). Expected about 30% at threshold 0.65;
     above 45% over 50 pairs means the marker is too strict for his writing.
  3. Input drift: mean sim_max and kw of his answers against the development set (0.58 and 0.44). A shift of more than
     0.1 means his answers look unlike the training answers (for example, very short or symbol-heavy).
- Retraining trigger: any alert above, or 200 confirmed pairs, whichever comes first.
- Retraining reuses this pipeline from step 1 with his confirmed pairs as a NEW, real labelled dataset: profile and EDA,
  split by card, a fresh test set made only of real answers that no model has seen, the same gates. The synthetic set
  becomes extra training data, never the test.
- v2 backlog, in order: (1) compute training features with transformers.js in Node so training and serving share one
  runtime (removes the skew); (2) keep bracketed roman numerals as tokens (chlorate(I) vs chlorate(V)); (3) formula and
  name synonyms (SO2 = sulfur dioxide); (4) a direction feature for "X to Y" and operators in equations; (5) no
  pre-ticks on calculation cards whose mark points describe a method. Each is judged on a new labelled set.

## Figures
- Figure 01_missingness.png: No column has missing values.
- Figure 02_target_balance.png: label=0 is 53.4% of 2,644 rows, so a majority-class dummy scores 53.4%; the minority share is 46.6%.
- Figure 02_distributions.png: Histograms of 5 numeric features; 1 are strongly skewed (answer_words), which matters for scaling and outliers.
- Figure 02_correlations.png: Strongest correlation with label: answer_words (0.53); anything above 0.95 is a leakage suspect.
- Figure 02_label_by_kind.png: Strong answers earn every mark (1.00) and vague ones none (0.00); the informative cases are partial (0.55) and misconception (0.32) answers, so results must be reported on that hard subset separately.
- Figure 02_label_by_area.png: All seven areas have a similar award rate (0.45 to 0.49) and 328 to 428 pairs each, so no area dominates training and per-area results can be compared.
- Figure 02_answer_length_by_kind.png: Vague answers are much shorter than the others, so answer length alone partly separates them: a model could learn length instead of meaning, which is why length is checked as a feature and the hard subset excludes vague answers.
- Figure 04_feature_separation_train.png: On training rows only: awarded mark points (blue) sit higher on both embedding similarity and scoring-word match, but on the hard subset the two classes overlap a lot, so neither feature alone marks reliably and a combined model is needed.
- Figure 12_roc_cv.png: Out-of-fold ROC curves from card-grouped cross-validation. On the hard subset the shipped logistic regression without answer length reaches AUC 0.883 (all 9 features: 0.868), against 0.852 for similarity alone and 0.879 for the gradient-boosting reference, so the small phone model gives up little or nothing to the bigger one.
- Figure 12_calibration_cv.png: Predicted probabilities against how often the mark was really earned. The shipped model's calibration error is 0.019, so its percentages can be shown to the student as they are.
- Figure 12_threshold_confusion_cv.png: Raising the threshold from 0.5 to 0.65 brings out-of-fold precision to 0.90 (false-tick rate 0.077) while still ticking 80% of earned marks; the threshold was chosen on cross-validation only, never on the test set.
- Figure 12_coefficients.png: Standardised weights of the shipped logistic regression fit on the whole development set. The largest weight is on sim_max; orange bars lower the chance of a tick.
- Figure 13_slices.png: Out-of-fold errors at threshold 0.65. Misconception answers are where it fails: 19% of their unearned marks get ticked, against 2% for vague answers. Areas range from 0.03 to 0.11, with no area far outside the rest.
- Figure 13_scores_by_kind.png: Out-of-fold scores per answer kind. Strong and vague answers sit cleanly on either side of the dashed threshold; the orange (not earned) points above it are mostly misconception answers that reuse the mark point's own words, which a similarity-and-keyword model cannot tell apart from a correct statement.
- Step 14 final test: auc_hard=0.8353 (touch 1, 2026-11-29)
