---
unique_name: heart_disease
name: Heart Disease
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 2
decision_markers:
- Outdated
tags:
- Tiny Data
- Non-IID (Grouped)
- 'Samples: Over Time'
- 'Time: Dated'
- Dated Event Log
collections:
- New (BeyondArena)
original_source: UCI
year: '1988'
collection_period: 1981-1987
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://archive.ics.uci.edu/dataset/45/heart-disease
- https://doi.org/10.24432/C52P4X
v2_path: datasets/_dev/tabarena-v0pt2/heart_disease/dataset.py
source_row: 113
type_adapter_id: curation-record-v1
---

## Comments

Duplicate of heart disease from PMLB above

CC (2026-10-21, Andrej): Why the three hospital datasets are merged into this one. The benchmark had three tasks from the same study, `heart_disease_cleveland`, `heart_disease_hungary` and `heart_disease_va_long_beach`; they are retired as duplicates of this dataset.
- **One study, one question:** Detrano et al. (1989) collected the same 13 findings (history, resting ECG, an exercise test and two imaging tests), coded the same way, from the patients of each hospital, and labelled them the same way: does angiography, an X-ray of the heart arteries, show more than 50% narrowing? UCI publishes the hospitals as one dataset ("Each database has the same instance format"). A file per hospital is a slice of one cohort, which the curation guidelines treat as a duplicate unless the slice adds a distinct task.
- **The slices are not distinct tasks:** the link between findings and disease holds across hospitals. A model trained on two hospitals ranks the third hospital's patients nearly as well as a model trained on that hospital itself (TabPFN 3.5, ROC AUC: Cleveland 0.888 against 0.913, Budapest 0.906 against 0.914), and in Long Beach better (0.739 against 0.708), whose own 200 patients are a smaller training set than the other hospitals' 597. Kept apart, one clinical question counted three times in the benchmark.
- **Merged, the data poses the source's own question:** the study built its model in Cleveland and tested whether it holds at the other hospitals. It found that the model ranks patients well but misjudges how common the disease is at a new hospital ("Both algorithms overpredicted the probability of disease at the Hungarian and American centers", abstract). No single-hospital dataset can pose that question; the merged one, split by hospital, does (next comment).
- **Against merging, the hospitals differ:** in how many of their patients have the disease (46%, 36%, 75%, reflecting whom each hospital sends to angiography) and in which tests they recorded (calcium on fluoroscopy and the thallium scan almost only in Cleveland; no exercise test for a quarter of the Long Beach patients). Not a reason to keep them apart: these are the differences a model meets at a new hospital, and the split by hospital makes them part of the task, not a shortcut.
- **Against merging, each hospital alone is a real task too** (a model built and used at one clinic). True, but it is the same task three times, each on 200 to 303 patients.
- **Reference:** Detrano R, Janosi A, Steinbrunn W, Pfisterer M, Schmid JJ, Sandhu S, Guppy KH, Lee S, Froelicher V. International application of a new probability algorithm for the diagnosis of coronary artery disease. Am J Cardiol. 1989;64(5):304-310. doi:10.1016/0002-9149(89)90524-9

CC (2026-10-21, Andrej): Switzerland is left out, and the split is by hospital (train on two, test on the third), replacing the random split with a hospital column first proposed on 2026-10-20.
- **Switzerland:** its UCI file keeps only 8 of the paper's 23 patients without disease (94% diseased against 84%), so its disease rate comes from the release, not the hospital; as a held-out hospital it would be scored on 8 patients without disease.
- **Split by hospital:** the source built its model in Cleveland and applied it in Budapest and Long Beach, which is the task here. A held-out hospital brings its own disease rate (36-75%, as in the paper) and test habits, and is scored on its own patients; a random split would compare patients of two hospitals in 68% of the positive-negative pairs, which no clinician does. The hospital's role in the random split looked like a selection artefact; this way it is part of the real task.
- **Referred patients only** (all were sent to angiography): not a reason to exclude, since pretest-probability models are built this way (Genders TS et al. A clinical prediction rule for the diagnosis of coronary artery disease: validation, updating, and extension. Eur Heart J. 2011;32(11):1316-1330. doi:10.1093/eurheartj/ehr014); `fit` stays `approximate`.
- **Verdict:** ship; `heart_disease_cleveland`, `heart_disease_hungary` and `heart_disease_va_long_beach` are retired as duplicates of this dataset.

CC (2026-10-21, Andrej): Why the split is by hospital. The data holds patients of three hospitals (Cleveland, Budapest, Long Beach) that differ in how many of their patients have the disease (46%, 36%, 75%) and in which tests they recorded. There are two ways to split them into training and test data:
| | Random split, hospital given as a feature | Split by hospital (chosen) |
|---|---|---|
| The test data stands for | New patients at the same three hospitals | The patients of a hospital the model has never seen |
| Matches | A model built at several hospitals and used there | The source study: a model built in Cleveland, then used in Budapest and Long Beach |
| What the score compares | Mostly patients from two different hospitals (68% of the pairs ROC AUC compares), which no doctor does | Only patients of the same hospital |
| The hospital's disease rate | Learned from that hospital's training patients | Unknown to the model, as at a new hospital (the source found its model off there too) |
| Tests recorded differently per hospital | Seen in training | A real hurdle: two tests were recorded almost only in Cleveland |
| Number of splits | 30 (10 repeats of 3 folds), stable scores | 3 (one per hospital), scores vary a lot |
| Weak point | Part of the score is knowing which hospital refers sicker patients | A hospital would usually adjust a model to its own disease rate; here the model cannot |

CC (2026-10-21, Andrej): The four `dataset check` warnings that come from having only three hospitals are accepted in `dataset.py`, each with its reason (few groups, one repeat, one hospital per test fold, Cleveland's 38% share); the check is clean.

**Assessment (AI, 2026-10-27):** review panel (full) on the merged definition: ship after changes. Applied: one Long Beach patient entered twice is dropped (raw ids 143 and 192 share the exercise and angiogram dates and all ten vessel readings; the equal Hungarian pair is two patients), 796 rows; codes labelled, target Yes/No; the use case restated as the check before a scheduled angiogram (every patient was referred; the exercise test came a median of 1, 4 and 11 days before the angiogram), the 30 exercise tests dated after the angiogram named and kept (LEAK-11); the metric reason names the 0.5 threshold, the test prices and Statlog's matrix; numbers updated. Corrections to the CC lines of 2026-10-21: the hospitals share the 13 attributes and their coding, not the same findings (`ca` and `thal` almost only in Cleveland); the TabPFN numbers were not reproduced (TabPFN is not installed here; logistic regression shows the same pattern); the abstract has the Cleveland model overpredicting by 5 points in Long Beach, where our models underpredict, so the data reproduces the paper in Budapest only, and "ranks patients well" is not in the abstract (the full text was not read). The first comment ("Duplicate of heart disease from PMLB above") is superseded: this record is the UCI original the merge builds on. UCI's raw 76-attribute files hold the same 294 Hungarian, 200 Long Beach and 123 Swiss patients as the processed files, so there is nothing to repair from (PROV-13). Open for the curator (the Review): the fit, the three-hospital split against covertype, the merge against the earlier duplicate calls, the paper's PDF. Priority 2: gap -, use case - (fit approximate, open), source +, shape - (796 patients), risk none.

CC (2026-10-27, Lennart): review of PR #20, marks on the Review. Fit `approximate` kept (issue 1): the referral for angiography is the setting of the restated use case, the check before a scheduled angiogram, and no longer the gap named in the CC of 2026-10-21; the gap is Cleveland's testing by study protocol and two inputs no longer used (the thallium-201 scan and calcium on fluoroscopy, replaced by CT). Split by hospital kept over the few-groups factor, unlike covertype (issue 2). The merge confirmed, against the earlier duplicate calls (issue 3). No amendment for `unstable` on grouped tasks for now (issue 5). Metric `roc_auc` (fallback) as declared. Shared the paper (issue 4).

**Assessment (AI, 2026-10-27):** Detrano et al. 1989, full text (Am J Cardiol 64:304-310) read. The model used the 13 variables of the UCI files, fitted as 352 logistic regressions, one per clinically relevant set of available tests (p. 305). In Cleveland the exercise test, thallium scan and fluoroscopy were a research protocol, read after the angiogram and without knowledge of it (p. 305); at the other hospitals the test results reached the physician (work-up bias), every test came within 6 weeks before the angiogram, and the thallium scan was done for a minority (41 patients in Long Beach, 33 in Budapest, Table II) with no fluoroscopy listed (p. 306), so the missing `ca` and `thal` there are the hospitals' practice, not the release. The 30 exercise tests dated after the angiogram in the raw files are then likely date errors; kept. Reliability is the mean predicted probability against the disease rate, overall and by quintiles (p. 306); accuracy was scored over the thresholds 0.2 to 0.8 (p. 307); neither "ranks patients well" nor a ROC analysis is in the paper. The paper's Table I gives the Swiss patients 81% diseased (85 in Basel at 85%, 58 in Zurich at 74%), about 27 without disease, not the 23 of the 84% in the abstract that the CC lines of 2026-10-21 use. The Hungarian 425 were all catheterizations of 1983 to 1987 without prior infarction or valve disease (p. 306); how UCI's 294 were chosen is not stated. Notes, metric reason and use case now cite the pages. Priority 2: gap -, use case - (fit approximate), source +, shape - (796 patients), risk none.

CC (2026-10-27, Lennart): verdict ship, nothing open after the review of PR #20. To be built on the curator's ask.

**Assessment (AI, 2026-10-30):** Dtype review (branch ordinal-and-censored-levels; the column decisions with their codebook evidence are on the review board): 1 ordinal scales typed as ordered categories in the codebook's order (CLEAN-14, amended): `slope` (the README lists their levels); left unordered: `cp` (asymptomatic is half the rows and the most diseased; the order is contested).

CC (2026-10-31, Lennart): marks on the review board of PR #37 (ordinal scales in the codebook's order, also when shipped as numbers; a state outside a scale missing when the column has no other missing value, else the lowest level; cycles ordered; codes shipped as numbers as categories): cp ordered by the typicality of angina (context and logic, not the outcome).

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found better data for the same task: `promise_cta_obstructive_cad` (TBD -> Yes, priority 3). Each is screened in its own record; this record's verdict stays the curator's.

CC (2026-11-25, Andrej): metric log loss for heart_disease, decided together with gusto_i_mi_mortality's Review issue 3 (b); this reverses the roc_auc fallback set on 2026-10-21 (Lennart).
- **What the source scored:** Detrano et al. 1989 tested the model "for reliability and clinical utility" (abstract): reliability is the mean predicted probability of disease against the observed rate, overall and by fifths of the patients (p. 306); clinical utility is the percent correctly classified over the thresholds 0.2 to 0.8 (p. 307). No ROC curve and no c statistic (ROC AUC) is in the paper.
- **Why log loss:** the study's main finding is that a model misjudges how common the disease is at a new hospital ("Both algorithms overpredicted the probability of disease at the Hungarian and American centers", abstract), which the split by hospital tests and ROC AUC ignores; log loss scores the predicted probability, so it scores that miss and the ranking together. Declared from context, since the source fixes no single metric.

**Assessment (AI, 2026-11-25):** metric changed to `Metric.from_context("log_loss", ...)` (Andrej's decision above). Evidence: on the three held-out hospitals a logistic regression (C 0.3) predicts a disease rate of 0.26 for Cleveland's 0.46 and 0.45 for Long Beach's 0.74; it is third of four models by ROC AUC (0.824, mean over the hospitals) but last by log loss (0.711; random forest 0.538, lightly tuned LightGBM 0.545). Check: 0 errors, 0 warnings (4 accepted), 1 info; metric `log_loss` (origin context). Task probe by log loss: linear 0.509, random forest 0.521, LightGBM 0.658, the training disease rate 0.746; flag `unstable` as before (standard error of the best family's mean skill 0.105, the curation notes' Long Beach note). The Decision on the split by hospital now says log loss scores the misjudged disease rate. Correction to the CC of 2026-10-21 ("found that the model ranks patients well"): the full text has no ROC analysis and no ranking claim; the study found its probabilities off at the new hospitals (overestimated by 10 points in Budapest and 5 in Long Beach, underestimated by 7 in Switzerland), as the assessment of 2026-10-27 noted. Other records with the same roc_auc fallback from Lennart's line of 2026-10-21: heart_disease_cleveland, heart_disease_hungary and heart_disease_va_long_beach, all retired as duplicates of this dataset; not changed.

CC (2026-11-29, Lennart): second round, Review issue 1, A: log loss from context stays; Andrej's change of 2026-11-25 is confirmed and replaces the roc_auc fallback set on 2026-10-21, because Detrano et al. 1989 scores reliability and accuracy over thresholds with no ROC analysis, and its finding, a disease rate misjudged at a new hospital, is what the split by hospital tests and ROC AUC ignores.

## Review

**Outcome:** added. Shipped since the review of PR #20 (verdict ship, Lennart, 2026-10-27); on 2026-11-25 its metric moved from the ROC AUC fallback to log loss from context (Andrej), decided together with gusto_i_mi_mortality's issue 3. This review holds the second round's question on that change.

**Main points:** Second round (2026-11-29, Lennart): log loss from context stays, confirming the change of 2026-11-25 (issue 1, A). Nothing open.

**Issues for Lennart:**

1. **Keep log loss, which replaced your ROC AUC on 2026-11-25, or go back to ROC AUC?**

   * **Problem:**
     - Andrej moved this dataset to log loss together with gusto_i_mi_mortality, where the AI had recommended deciding GUSTO-I alone and leaving this metric to you.
     - Your calls of 2026-10-21 (ROC AUC, "not log_loss") and 2026-10-27 (kept as declared) recorded no reason, so the change rests on a reading of the source you have not seen.
     - The source, Detrano et al. 1989, scores reliability (the predicted against the observed disease rate) and the share correctly classified over thresholds 0.2 to 0.8, and has no ROC analysis.
   * **Background:** gusto_i_mi_mortality's issue 3, second answer (2026-11-25): "heart_disease's right metric is a probability metric (log loss), not ROC AUC". Its options were a (GUSTO-I now, this metric in its own review; recommended), b (both together; chosen) and c (ROC AUC for both). This record's CC line of 2026-11-25 states the reversal.
   * **Effect on the task:** by log loss, logistic regression falls from third of four models to last, because it misjudges a new hospital's disease rate (0.26 predicted against 0.46 observed in Cleveland, 0.45 against 0.74 in Long Beach), the miscalibration the source measured; by ROC AUC it sits within 0.011 of the best.
   * **Experiments:** as shipped (796 patients, 13 inputs, each hospital held out in turn), means over the three hospitals (gusto_i_mi_mortality's issue 3, 2026-11-25):

     | Model | ROC AUC | Log loss | Brier |
     |---|---|---|---|
     | Training disease rate | 0.500 | 0.746 | 0.276 |
     | Logistic regression | 0.824 | 0.711 | 0.209 |
     | Random forest | 0.835 | 0.539 | 0.180 |
     | LightGBM, lightly tuned | 0.827 | 0.545 | 0.183 |
     | LightGBM, defaults | 0.795 | 0.661 | 0.207 |

   * **Consistency:** gallstone_disease sends a paper with several metrics to the fallback (Lennart, 2026-10-21); the rule on probabilities cites this very paper as a source that "asked for probabilities"[^h1a]; gusto_i_mi_mortality scores log loss on its source's own argument against the c statistic alone (its issue 5).
   * **Panel:** no review panel weighed this metric; the review of PR #20 settled it in one line.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Log loss from context (implemented) | scores the predicted risk; the source's reliability named as the original | scores the miscalibration at a new hospital the source found and the split by hospital poses | reverses your call; no published log loss to compare with |
     | B | ROC AUC, the fallback | your call of 2026-10-21 | the rule's default for a source with two measures side by side | blind to the reliability the source scores; the definition's own reason said ROC AUC does not score it |

   * **Recommendation:** A: the source scores calibration and its finding is miscalibration at new hospitals, which the split by hospital is built to test; B if you read the two measures side by side as the several-metrics case that goes to the fallback, as gallstone_disease. **Decision:** keep A, or back to B?

   **Notes for the AI:** on B, restore the `roc_auc` fallback the definition declared before 2026-11-25 (its git history), with its reason; a CC line and a CHANGELOG entry; `dataset check`. gusto_i_mi_mortality keeps its own metric (its issue 5).

   [^h1a]: **MET-8** (Should): with no unique metric, score by a strictly proper rule or a ranking metric, the fallback `roc_auc` for binary tasks; "A source that scores calibration together with hard-label accuracy (Detrano 1989's reliability and percent correctly classified) asked for probabilities." **MET-11** (Must), its context origin. **MET-5** (Should): several metrics side by side have no unique original.

   **Lennart (2026-11-29, ok):** As implemented (A).

   **Resolved (2026-11-29, Lennart):** A: log loss from context stays, on Detrano et al. 1989's reliability and the miscalibration at new hospitals it found; this confirms Andrej's change of 2026-11-25, which replaces the roc_auc fallback of 2026-10-21. Nothing changes in `dataset.py`.

## Reference

@article{detrano1989international,
  title={International application of a new probability algorithm for the diagnosis of coronary artery disease},
  author={Detrano, Robert and Janosi, Andras and Steinbrunn, Walter and Pfisterer, Matthias and Schmid, Johann-Jakob and Sandhu, Sarbjit and Guppy, Kern H and Lee, Stella and Froelicher, Victor},
  journal={The American journal of cardiology},
  volume={64},
  number={5},
  pages={304--310},
  year={1989},
  publisher={Elsevier}
}
