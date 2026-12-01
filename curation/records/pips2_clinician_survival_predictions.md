---
unique_name: pips2_clinician_survival_predictions
name: 'PiPS2: clinician predictions of survival in palliative care'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Class-dependent Recording
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
original_source: Other
year: '2021'
collection_period: Aug 2016 - Apr 2018
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://doi.org/10.5522/04/13726900
- https://doi.org/10.1371/journal.pone.0249763
- https://doi.org/10.5522/04/19212984
- https://doi.org/10.1371/journal.pone.0267050
- https://doi.org/10.5522/04/13117589
- https://doi.org/10.1371/journal.pone.0249297
v2_path: datasets/_dev/tabarena-v0pt2/pips2_clinician_survival_predictions/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: 1,833 adults with incurable cancer newly referred to palliative care in England and Wales (2016-2018), each with the clinician's survival estimate, labs, performance scales and symptoms, and NHS Digital death dates for everyone. A clinical decision correction task: a model starts from the clinician's estimate and the bedside data. The usable table is the 2021 release, not the 2022 one this record was found by.
- Source: PiPS2 (Prognosis in Palliative care Study II), UCL Research Data Repository, CC0, two releases of the same cohort (PROV-6). (a) doi 10.5522/04/13726900, published 2021-03-31 with Stone et al., "Prognostic tools or clinical predictions: Which are better in palliative care?", PLOS ONE 16(4):e0249763 (2021). One xls, 1,833 x 43: `Subject ID`, recruitment setting (inpatient unit 1,241 / community team 468 / hospital team 124), 10 blood values (WBC, lymphocytes, neutrophils, platelets, urea, albumin, ALP, ALT, CRP, LDH; about 233 missing each), pulse, oedema, delirium, oral intake, ECOG, a global health rating, KPS, PPS, time from diagnosis to terminal disease in months, AMTS, five symptoms, breast and prostate cancer, liver, bone and any metastases, `Patient died (1) or censored (0)`, `days from study entry until died or censored`, plus derived scores (the PaP 30-day group, FPN predictions at 15/30/60 days, PPI groups) and the clinicians' estimate (3 bands, 10 week bands, P(survive 30 days) rounded to tens). Measured on the file: 1,697 deaths; 1,040 by day 60 (56.7%), 727 by day 30; one patient censored before day 60. (b) doi 10.5522/04/19212984, published 2022-04-05 with Stone et al., "The accuracy of clinician predictions of survival in the Prognosis in Palliative care Study II (PiPS2): a prospective observational study", PLOS ONE (doi 10.1371/journal.pone.0267050). One xlsx, 1,833 x 40: the doctor's and nurse's estimates kept separate (days/weeks/months, week bands, P(survive 1/3/7/15/30/60 days)), the clinicians' own characteristics, the agreed MDT estimate and `actual_died_3groups` (<14, 14-55, 56+ days). It has no patient features, no survival days and no id. Its rows are in a different order from (a): the 3-group outcome agrees on 36% of rows, chance level. So (b) cannot be joined to (a) by key; a match on content was not tried. The 2022 paper: "Recruitment occurred between August 2016 and April 2018"; 27 sites; "Dates of death were obtained from NHS Digital"; "minimum follow up of three months".
- Use case: the treating palliative team, shortly after referral, refines its survival estimate (days, weeks or months; P(alive at 30 or 60 days)) to plan care and its place: "prioritising hospice admissions, assessing eligibility for certain benefits, arranging community care" (2022 paper, Discussion, given as general uses). Fit approximate: the papers use the clinicians' estimates as "a benchmark against which to judge the performance of the various prognostic scores", and the correction framing is the curation's. The estimate in (a) is the 2021 paper's CPS: the doctor's estimate, else the nurse's. It was made "shortly after patients were enrolled", by "the attending doctor and nurse", independently. Collection: `Samples: Over Time` (recruited Aug 2016 - Apr 2018), `Time: Lost`. No date ships, and `Subject ID` is sorted by setting (inpatient units on IDs 1-1,241, community teams last), so it gives no recruitment order. `Target: Fixed Delay` (death within a fixed horizon from entry, death dates for all). One row per patient. Type `Clinical Study`.
- Split: by Clinical study [CLI.meets]: the use case is other palliative services, so the Place step. [PLACE.several]: no, because the 27 sites do not ship (setting is a service type, not a place). [PLACE.units]: one row per patient. So leaf L-PLACE.random (Random, `ForcedIIDFromGrouped`, the transfer to another site untested). Open: if the use case is later patients of the same services, [CLI.dated] says no date, the order is lost, and the Forced step applies; whether UCL would release site or recruitment date.
- Siblings and duplicates: found as better data for `support_physician_survival_estimate` (SUPPORT 1989-1994, 8,967 seriously ill inpatients, the physician's 2-month estimate). PiPS2 is smaller but newer, cancer-only and palliative, has death dates for all and two professions' estimates. `2_month_survival_rate_prediction` (`Yes`) keeps the physicians' estimates out by use case. No record of PiPS2 itself (grep for palliative, PiPS and the DOIs). External collections: none found.
- Better data: none found (quick look: the UCL repository's PiPS2 deposits; the PiPS2 HTA report is the same cohort).
- Papers and pages: the two PLOS ONE papers above. 2021 paper: PaP C-statistic 0.771 (n=1,592), FPN C-index 0.684 (n=1,432), PPS 0.757, PPI 0.675 (3 weeks) and 0.655 (6 weeks); PPI 54.2% against CPS 62.5% correct (p<0.001); "none showed superiority to CPS". 2022 paper: MDT categories "accurate on 61.9% of occasions"; for death within a week, PPV 77% (doctors) and 79% (nurses), sensitivity 37% and 35%. Measured here on (a), one column each, no training: the clinician's P(30 days) has ROC AUC 0.816 for death by day 30 and 0.801 for day 60; PPS 0.759 and KPS 0.758 for day 30; FPN 30-day 0.750. In (b) the doctor's P(30 days) scores 0.798 for death before day 56, the nurse's 0.763.
- Metric: one of several. 2022: % correct in 3 categories, PPV and sensitivity, Brier/IPA for the probabilities (its Table 5). 2021: C-statistics and % correct. So the fallback: roc_auc for a binary horizon, log_loss for the source's 3 classes (MET-1, MET-5, MET-8). Inputs: none.
- Risks for /add-dataset:
  - Target: 30 days, 60 days (beside SUPPORT) or the source's 3 classes (days <14 / weeks 14-55 / months 56+; multiclass is thin in the benchmark). The curator chooses.
  - Composites: PaP includes the clinician's prediction and the FPN columns are a published model's output (LEAK-27 does not apply: not fitted on these rows). Drop them or keep them as scores, and say which. PPI is built from PPS and symptoms in the file.
  - The CPS P(30 days) in (a) is rounded to tens. The finer doctor and nurse probabilities are only in (b), which cannot be joined.
  - Blood values are missing for 233 patients, and those died by day 60 more often (73.8% against 54.2%). Plausibly too ill to be bled: check as class-dependent recording, not a leak.
  - `Time to terminal disease` and the symptoms cover the past week or month: they are known at entry.
- Priority: gap 0 (medical, binary; + if the 3-class target is chosen), use case 0 (uses named only in general, the correction framing is ours), source + (two PLOS ONE papers, variable sheets, CC0), shape + (1,833 patients, about 35 mixed features), no known risk.
- Not checked: the PiPS2 HTA report and protocol (sites, why bloods are missing); a content match of the 2022 file to the 2021 rows; no model trained.

Found as better data for `support_physician_survival_estimate` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's survival estimate as an input, death known for everyone). The secondary-outcomes file (doi:10.5522/04/13726900) is a second release of the same cohort. Not screened yet.

CC (2026-11-30, Andrej): log loss from context instead of the ROC AUC fallback, as the use case acts on the absolute probability; the metric rules to be refined later (review issue 2, option B). The forced random split stays with its limitation noted (issue 4, option A). The treatment flag and the agreed estimate are added from the PiPS2 validation release (issue 5, option B).

**Assessment (AI, 2026-11-30):** applied issues 2, 4 and 5: log loss from context (the fourth such case, for the later rule refinement); the split's limitation in `splits_comment` and the summary; the content join of the validation release (1,824 patients, 38 features; 5 unplaceable patients dropped, 4 of them died); TP-4 after the join 11.0-13.2% below the clinicians' levels (30 of 30). Issues 1 and 3 answered (a 72-hour landmark as option D; three bands recommended), still open.

CC (2026-11-30, Andrej): the prediction is made at a 72-hour landmark, for patients alive on day 3 (review issue 1, option D), and the target is the survival band, days, weeks or months (issue 3, option C).

CC (2026-11-30, Andrej): the declared split (random patients, stratified, 3 x 3, both forced tags) is checked and kept.

CC (2026-11-30, Andrej): the declared metric (log loss from context over the three bands) is checked and kept.

CC (2026-11-30, Andrej): verdict ship; every review issue resolved, the split and the metric checked.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: LEAK-10 (keep the blood results, missing for 210 patients who die sooner and drawn up to 72 hours after entry, with a late-pull note: the traceable part shows no gain, flag +0.0004 ROC AUC, indicators +0.0144 log loss, while dropping the bloods costs 0.014 log loss and 0.016-0.024 ROC AUC; SUPPORT's drops are the precedent against), MET-8 and MET-11 (log loss from the context over the ROC AUC fallback, as for gusto_i_mi_mortality and heart_disease); for the curator: issues 1-4. Applied without a decision: three impossible LDH values (1.3, 3.1, 3.2 U/L), their FPN survival and a white count of 0 set missing (CLEAN-11); the blood-gap note rewritten under LEAK-10's late-pull clause with the measured sizes and the `Class-dependent Recording` marker added; the log-loss test of TP-4 in the notes (logistic regression 7.7-10.5% below the clinician's level rates, 29 of 30 splits); `use_case` names a service like those in the study (USE-1); the group basis gives the site overlap (SPLIT-35); `fit_reason` and `known` name the missing age, sex and primary site, the doctor's-else-nurse's estimate and its 0-90 scale (USE-8); text fixes (follow-up at least 90 days, ID 1754 a hospital team's patient, the actor as the difference from 2_month_survival_rate_prediction); record: the 2021 data DOI and paper first in `source_links`, the column named as time from diagnosis to terminal disease, `problem_type` filled. Priority 3: gap 0, use case 0, source +, shape +, risk 0 (use case 0: the papers name uses only in general and the correction framing is ours; risk 0: issue 1's late bloods were measured without a traceable gain and the recommendation is to ship).

## Review

**Outcome:** added. 1,829 adults with incurable cancer newly referred to 27 palliative care services in England and Wales (PiPS2, 2016-2018), each with the clinician's survival estimate and the findings at referral, predicting death within 30 days (39.3%), random split, ROC AUC as the fallback metric; the AI recommends shipping it. The fixes the panel agreed on (the impossible labs, the blood-gap note and marker, the text and use-case wording, the overlap clause) are applied; the changes the issues recommend (log loss in issue 2, the request to UCL in issue 4) are not, and wait for the curator, while issues 1 and 3 recommend what is implemented. Verdict: ship after changes. Validity: the selection rules hold (CC0, anonymised); USE-1 holds with an approximate fit (USE-8: the correction framing is ours, age, sex and primary site are not in the file, the estimate is the doctor's else the nurse's); USE-6 and LEAK-37 hold (the clinician's estimate is the input the model corrects; PaP, FPN and PPI are published scores computed from entry data, LEAK-27 does not apply); LEAK-10 triggered by the blood gap and bloods drawn up to 72 hours after entry, measured: the traceable part shows no gain, kept with a note under the clause for values read at a later pull and the `Class-dependent Recording` marker, the curator's case-by-case call (issue 1); SPLIT-35 and SPLIT-36 hold (leaf L-PLACE.random, both forced tags, the overlap clause added). Value: TP-4 holds on log loss too (logistic regression 7.7% to 10.5% below the death rates of the clinician's ten levels, ahead on 29 of 30 splits), TP-11 holds (0.867 against the clinician's 0.816 ROC AUC); these model results were measured before the impossible labs were set missing (seven cells: three LDH values, their FPN and one white count). Quality: CLEAN-11 triggered and fixed (three impossible LDH values, their FPN, and a white count of 0 set missing). Weighed: size neutral, source a plus, gap neutral, approximate use case a minus. For the curator: the blood gap (issue 1), the metric (issue 2), the target horizon (issue 3), the forced split and a request to the data owner (issue 4).

**Main points:** Keep the bloods with the late-pull note (issue 1); score log loss instead of ROC AUC (issue 2); keep death within 30 days as the target (issue 3); sign off the forced random split and decide whether to ask UCL for site, dates, age, sex and primary site (issue 4); add the treatment flag and the agreed estimate from the third release (issue 5).

**Issues for the curator:**

1. **Keep the blood results, missing for a ninth of the patients and drawn up to 72 hours after entry?**

   * **Problem:**
     - Blood results count when available within 72 hours of entry, so for some of the 33 patients with bloods who died within 72 hours the values come after the prediction point, and the file does not say which.
     - 210 patients have no bloods at all, mostly in inpatient units, and they died on days 0-2 ten times as often as the others, so the gap carries some of the outcome.
     - A drop of the bloods also drops the PaP and FPN scores built from them, so the decision is whether the small late part justifies losing the patient's main lab state.
   * **Background:** For patients without capacity, bloods were recorded only when taken for routine care within 72 hours (2018 protocol); the 212 of the file's patients without bloods are about as many as the 223 enrolled without capacity (2021 paper), so most of the gap is fixed before entry. Capacity is not in the file. The definition rewrites the earlier "kept on purpose" note under the rule for values read at a later pull, which keeps such values with a note only when the part that can be traced shows no gain[^leak10], and adds the `Class-dependent Recording` marker as on other datasets whose classes were recorded differently[^p4].
   * **Effect on the task:** If the gap or the late values helped, a model would score better here than a team could at referral; the traceable part shows no such gain, while dropping the bloods makes every model worse on every patient.
   * **Experiments:** 30 splits (3 folds x 10), all 1,829 patients unless said; log loss lower is better, ROC AUC higher is better; logistic regression (LR) and untuned LightGBM. The model results in the first table were run before the impossible labs were set missing (then 1,620 patients with bloods, 209 without); the counts in the second table are of the shipped data.

     | Test | Log loss change | ROC AUC change | Splits ahead |
     |---|---|---|---|
     | No-bloods flag added to LR on the clinician's estimate and PPS | | +0.0004 | 26 of 30 |
     | Missing-value indicators added to LR on all features | +0.0144 (worse) | -0.0067 | 1 of 30 |
     | Drop bloods, PaP and FPN, LR | +0.0143 (worse) | -0.0160 | 28 (log loss), 30 (ROC AUC) of 30 |
     | Drop bloods, PaP and FPN, LightGBM | | -0.0240 | 30 of 30 |

     | Patients (kept) | Count | Died on days 0-2 | Clinician's estimate 0% |
     |---|---|---|---|
     | Without bloods | 210 (174 inpatient) | 20.5% | 80 |
     | With bloods | 1,619 | 2.0% (33 patients) | |

   * **Consistency:** `support_physician_survival_estimate` dropped education and income, gaps that also followed deaths after the prediction point, and `adlp`, whose gain was about 0.0035 ROC AUC, nine times this gap's[^support]; here the gap is mostly set before entry by capacity, its traceable gain is nil, and the bloods are core inputs of two published scores. `heart_failure_followup_survival`, `gusto_i_mi_mortality`, `gallstone_disease` and `danish_ed_triage_30day_mortality` carry the same marker for kept recording differences.
   * **Panel:** the critic holds that once the mechanism is measured the leak rule governs and the curator must decide, citing SUPPORT; the advocate holds that the smallest fix keeps the task, since dropping bloods for all 1,829 patients to remove a few late values loses more than it fixes; both agree on the rewritten note and the marker, and the mediator recommends A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the late-pull note and marker (implemented) | 1,829 patients, 36 features; the note gives the measured sizes; `Class-dependent Recording` on the record | the patient's lab state at referral stays for everyone; the traceable part of the gap shows no gain; PaP and FPN stay | some values postdate entry for a few patients who died early; departs from SUPPORT's drops, with the reason stated |
     | B | Drop the bloods, PaP and FPN | 1,829 patients, 24 features | no value after entry, no gap | LR 0.014 log loss and 0.016 ROC AUC worse, LightGBM 0.024 ROC AUC worse; removes about 40% of LR's gain over the clinician |
     | C | Only patients with bloods | 1,619 patients, 36 features | the gap is gone; the gain over the clinician holds (LR 6.9% to 10.9% on log loss, measured on 1,620 before the white count of 0 was set missing) | loses the 210 sickest patients, whom a team also sees; late values for early deaths remain |

   * **Recommendation:** A: the gap is mostly fixed before entry by capacity, the part that can be traced adds nothing, and B or C costs more signal or patients than the few late values could add. **Decision:** A, B or C?

   **Notes for the AI:** on B, add the ten `BLOODS` columns, `pap_risk_group` and `fpn_survival_30d` to `DROPPED_COLUMNS` with the reason, remove the "Patients without bloods" decision or keep it as evidence, rewrite the bloods bullet and `known`; on C, filter `df[BLOODS].notna().any(axis=1)` in `_clean` after the cohort filter and update the counts (1,619 patients) in `row`, `predicted` and the notes; on either, remove `Class-dependent Recording` from the record if no recording difference remains. Re-run `dataset check` and the leak and task probes; add a `CC` line.

   [^leak10]: **LEAK-10** (Must), the clause on values read at a later pull: late cells are blanked where they can be located; where they cannot be located row by row the values go when they may carry a gain and stay with a note only when the part that can be traced shows none; each clause a case-by-case judgment of the curator, never a default. **LEAK-6** (Must) measure before acting. **LEAK-7** (Should) the smallest fix that keeps a valid signal beats dropping. **LEAK-38** (Should) "Potential leak, kept on purpose" is for fields of a data owner's own competition whose timing no test can establish, so it did not fit here.
   [^p4]: **P4** of the verification checklist and LEAK-13 to LEAK-15: classes measured, formatted or filled differently get the `Class-dependent Recording` marker and one note, also when the artefact is kept.
   [^support]: `support_physician_survival_estimate`, Lennart, 2026-10-26: education, income and `adlp` dropped under LEAK-10.

   **Andrej (2026-11-30, as implemented):** The 210 patients in question died ten times more often and were also estimated by clinicians to be more likely to die, so these are valuable samples for us. If we go with A we implicitly assume that the blood tests taken later do not differ from the result if they would have been taken a few days earlier (up to 72h). Furthermore, the missing blood tests are in any way a hint at an earlier death. On the other hand this is clearly a relevant information for the prediction. Therefore, it is hard to tell for me what weighs higher for this decision. Is A safe enough in terms of leakage? Would B or C fully safe while only changing the task definition and available information? Is there another way to construct a safe but fully realistic task?

   **Answer (AI, 2026-11-30):**
   * **Asked:** whether A is safe enough, whether B or C would be fully safe, and whether a safe and fully realistic task can be built.
   * **Where the late values can be:** the validation paper narrows it: "For patients with capacity, blood specimens were obtained. For patients without capacity, if relevant results were available within ±72 hours of study enrolment, then they were included" (Methods). So the 1,610 patients with capacity had bloods taken for the study, and only the 223 without capacity could carry a routine value from up to 72 hours after entry (or before it).
   * **What the gap is:** a state at entry, not a later event. 130 of the 205 patients without bloods score under 4 on the mental test, against 77 of the 1,619 with bloods: the gap follows capacity, which the team sees at referral. That the gap hints at an early death is the patient's condition, which a team also knows; it becomes a leak only where a death caused the gap (died before routine bloods were drawn) or a value was drawn after entry. Both can happen only among early deaths: 76 died on days 0-2, 43 of them without bloods.
   * **A, safe enough?** The part that can be traced shows no gain (no-bloods flag +0.0004 ROC AUC; missing-value indicators worse, 1 of 30 splits). What cannot be traced is bounded by the 33 patients with bloods who died within 72 hours (1.8% of patients). Small, but not zero.
   * **B and C:** B (drop the bloods) is fully safe, but every model loses 0.014-0.024. C (only patients with bloods) is not fully safe: patients without capacity but with routine bloods keep their possibly late values. It also changes the population, removing the sickest patients.
   * **A safe and realistic construction (new option D): a 72-hour landmark.** Predict death on days 3-29 for the patients alive on day 3. Every blood value the study counts is then known at the prediction point. No gap can come from a death before the draw, and the inputs from entry stay as they are. This is also how a deployed model would run: when the bloods are back. Shared splits, 3 folds x 10:

     | Task | Patients | Deaths | LR log loss | LR ROC AUC | Without bloods, PaP and FPN | + no-bloods flag |
     |---|---|---|---|---|---|---|
     | current (from entry, 30 days) | 1,829 | 719 | 0.447 | 0.868 | | |
     | D: alive on day 3, death on days 3-29 | 1,753 | 643 | 0.463 | 0.852 | 0.486 (worse on 29 of 30) | 0.464 (better on 8 of 30) |

   * **What D shows:** the bloods still carry the patient's state (dropping them costs 0.023 log loss), and the gap still adds nothing. Without bloods, deaths on days 3-29 run at 56% against 35%, a real difference in illness, which the model takes from the other inputs.
   * **Cost of D:** the 76 deaths on days 0-2 leave the task (11% of deaths). The clinician's estimate was made at entry, three days before this prediction point, so the model corrects a slightly older forecast. For the very sickest patients, a team acts before day 3.
   * **Options (A-C as above):**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the late-pull note (implemented) | as now | all patients; traceable part shows no gain | up to 33 patients may carry a value from after entry |
     | D | 72-hour landmark | patients alive on day 3 (1,753), death on days 3-29; bloods and the gap kept | no value after the prediction point, no gap caused by death; realistic (bloods back); bloods and PaP and FPN stay | drops the 76 earliest deaths; the target becomes conditional on surviving 72 hours |

   * **Recommendation:** D if the task must be safe by construction; A stays defensible on the measurements. I lean to D (medium confidence): it removes the leak without dropping any input. **Decision:** A, B, C or D?

   **Notes for the AI:** On D: in `_clean`, drop patients with `died == 1` and `days_followed < 3` (the target then needs `days_followed >= 3`), keep `HORIZON_DAYS = 30` from entry; rewrite `predicted` ("dies on days 3-29 of study entry, given alive on day 3"), the prediction point bullet (the bloods' 72 hours), the bloods bullet (no late value can follow the prediction point), `row` and the counts; remove `Class-dependent Recording` only if no recording difference remains (the gap stays, so it stays); re-run `dataset check` and the leak and task probes. Evidence: LR (C 0.3, median imputation, scaled), shared 3 x 10 folds, before the join.

   **Andrej (2026-11-30, reply):** Reply (D): 72-hour landmark.

   **Resolved (2026-11-30, Andrej):** D: the prediction point is day 3 after entry; the 76 patients who died on days 0-2 (13 on the day of entry) leave the task; every blood result counted (within 72 hours) now precedes the prediction point, and the bloods, the gap, the PaP and the FPN stay. `Class-dependent Recording` stays (the missing bloods still follow capacity; missing flags alone now 0.55 at most). `dataset check` 0 errors, 0 warnings; leak probe: no copies.

2. **Score log loss instead of ROC AUC?**

   * **Problem:**
     - The definition declares the fallback ROC AUC because the papers report several metrics without choosing one (C-statistics in 2021; Brier scores and the IPA beside percent correct in 2022).
     - The use case acts on the absolute probability (telling a family, a hospice priority, fast-track funding), which ROC AUC does not score.
     - Two recent clinical datasets whose sources also scored calibration moved to log loss from the context, and no fact sets this one apart.
   * **Background:** ROC AUC only ranks patients; log loss scores how close each probability is to what happened. The 2021 paper's headline numbers are C-statistics (ROC AUC for a binary outcome), so ROC AUC would stay as the original named in the notes[^met].
   * **Effect on the task:** Under ROC AUC a method that ranks well but gives overconfident probabilities scores well; under log loss it is penalised, as the team acting on the number would be misled.
   * **Experiments:** 30 splits (3 folds x 10), all 1,829 patients, run before the impossible labs were set missing (seven cells); log loss lower is better, ROC AUC higher is better.

     | Model | Log loss | ROC AUC |
     |---|---|---|
     | Death rate of each of the clinician's ten weeks levels | 0.4979 | 0.8245 |
     | Logistic regression, all features | 0.4598 | 0.8623 |
     | Logistic regression, no missing-value indicators | 0.4454 | 0.8691 |
     | LightGBM, untuned | 0.5624 | 0.8501 |

     Untuned LightGBM is worse than the clinician's level rates on log loss (ahead on 1 of 30) though better on ROC AUC: its probabilities are overconfident on about 1,200 training rows. Under log loss, tuned or calibrated methods are needed to beat the clinician.
   * **Consistency:** `gusto_i_mi_mortality` (Andrej, 2026-11-25) and `heart_disease` (Lennart, 2026-11-29) moved to log loss from the context for the same reason[^prec]; keeping ROC AUC here would depart from them without a distinguishing fact.
   * **Panel:** the domain practitioner, the precedent checker and the critic recommend log loss; the advocate conceded it as more consistent.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | ROC AUC, fallback (implemented) | `Metric.fallback`, ROC AUC | the papers' C-statistic; robust to untuned models | ignores calibration, which the use case acts on; departs from two recent precedents |
     | B | Log loss from the context | `log_loss`, origin context, the C-statistic named as the original | scores the probability the team acts on; matches gusto_i and heart_disease; the 2022 paper scores calibration (Brier, IPA) | untuned trees score worse than the clinician's level rates |

   * **Recommendation:** B: the decision turns on the absolute risk and the source scores calibration, as in the two precedents. **Decision:** A or B?

   **Notes for the AI:** on B, follow `gusto_i_mi_mortality`'s metric spec: `Metric` with name `log_loss`, origin context, the reason (the use case acts on absolute probability; the 2022 paper reports Brier and IPA) and the original (the 2021 C-statistic, ROC AUC); update the metric bullet of the notes and re-run `dataset check` and the task probe.

   [^met]: **MET-8** (Should): for the same goal prefer the probabilities; a source that scores calibration together with other metrics points to a proper scoring rule. **MET-11** (Must): every metric has one origin and the notes name the original when the declared metric is not exactly it. **MET-5** (Should): a paper reporting several metrics side by side has no unique original.
   [^prec]: `gusto_i_mi_mortality` review issue 3 b (Andrej, 2026-11-25); `heart_disease` (Lennart, 2026-11-29): log loss from the context, the source's C-statistic as the original.

   **Andrej (2026-11-30, change):** Option B: Log loss from the context. Since the use case acts on the absolute probability, the right metric clearly is logloss and we need to refine our rules, but we will do that at a later point independently.

   **Resolved (2026-11-30, Andrej):** B: log loss from context; `metric` is `Metric.from_context("log_loss", ...)`, its reason naming the absolute-probability decisions and the 2022 paper's Brier score and IPA; the rule refinement is left for later; `dataset check` 0 errors, 0 warnings.

3. **Keep death within 30 days as the target?**

   * **Problem:**
     - The definition predicts death within 30 days of entry, the horizon of the clinician's probability, of the PaP score and of the FPN column kept.
     - A team plans by days, weeks or months, which the 2022 paper's three bands match more closely, and SUPPORT's sibling task uses two months.
     - The papers do not say whether a death on day 30 counts; the definition counts it as No (7 patients), following SUPPORT.
   * **Effect on the task:** A different horizon changes which patients are positive; the clinician's probability column would then estimate another quantity than the target, so the model would correct a neighbouring forecast rather than its own; the target should be what the team acts on, at the resolution it acts on[^use5].
   * **Experiments:** patients with a clinician's estimate and a known outcome.

     | Target | Patients | Positives or classes |
     |---|---|---|
     | Death within 30 days (implemented) | 1,829 | 719 (39.3%) |
     | Death within 60 days | 1,829 | 1,031 |
     | Three bands: days 0-13 / 14-55 / later | 1,829 | 403 / 601 / 825 |

   * **Consistency:** `support_physician_survival_estimate` counts days under the horizon; `heart_failure_followup_survival` counts "day 60 or earlier", so precedents differ on the horizon day.
   * **Panel:** no panelist argued for a change; the domain practitioner calls 30 days fair and the three bands closer to how teams plan.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 30 days, day 30 counts as No (implemented) | binary target, 719 positives | the horizon of the clinician's probability, PaP and FPN | the decision uses bands, not one cut |
     | B | 60 days | binary target, 1,031 positives | beside SUPPORT's 2-month task | the clinician's probability is for 30 days; PaP and FPN no longer match |
     | C | Three bands | multiclass target, log loss | how teams plan; a multiclass task, thin in the benchmark | the clinician's probability is for 30 days; the bands are the 2022 paper's outcome, not this file's estimate |
     | D | 30 days, day 30 counts as Yes | binary target, 726 positives | "within 30 days" read inclusively | 7 patients change label; departs from SUPPORT |

   * **Recommendation:** A: the clinician's estimate, the PaP and the FPN are all for 30 days, so the model corrects a forecast of its own target. **Decision:** A, B, C or D?

   **Notes for the AI:** set `HORIZON_DAYS` (60 for B) or, for C, map days 0-13, 14-55 and later to three classes in `_clean`, set `problem_type = "multiclass_classification"` and the record's `problem_type`; for D change `lt` to `le` in the target and the decision; rewrite the target bullet, `predicted` and the decision table; re-run `dataset check` and the task probe.

   [^use5]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it.

   **Andrej (2026-11-30, discuss):** It sounds like A might not reflect the use case the best, would the bands or maybe even a regression target make more sense?

   **Answer (AI, 2026-11-30):**
   * **Asked:** whether the three bands or a regression target would fit the use case better.
   * **The bands (days 0-13, weeks 14-55, months 56+)** are the format the team plans in and the outcome of the PiPS2 validation paper. They are also the form of the agreed estimate now added (issue 5) and of the PiPS-A and PiPS-B categories. Every patient's band is known: the shortest follow-up of a survivor is 90 days.
   * **A regression target:** survival in days is censored for the 135 survivors, so it cannot be a plain regression. Capped at 90 days it is fully observed, but a third of the patients (33%) sit at the cap, and the team does not act on exact days. LightGBM reaches R² 0.51 (RMSE 24 against 34 days for the mean).
   * **Signal beyond the clinician, measured** (log loss, 3 folds x 10, before the join; LR = logistic regression):

     | Target | Classes | LR | LightGBM | Clinician's own levels | LR below the clinician |
     |---|---|---|---|---|---|
     | death within 30 days (implemented) | 719 / 1,110 | 0.447 | 0.450 | 0.510 (30-day probability levels) | 12.3%, 30 of 30 |
     | three bands | 403 / 601 / 825 | 0.764 | 0.745 | 0.832 (weeks levels) | 8.2%, 30 of 30 |

   * **What it shows:** both targets leave room beyond the clinician. The bands keep the information that matters for planning, days against weeks against months, while the 30-day cut splits the weeks band in two.
   * **Options (A, B, D as in the issue):**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 30 days (implemented) | binary | the clinician's probability, PaP and FPN are for 30 days | one cut, not the bands the team plans in |
     | C | Three bands | ordered multiclass, log loss | the team's planning format, the validation paper's outcome, the agreed estimate's form; fully observed; a multiclass task | the clinician's 30-day probability then forecasts a neighbouring quantity (still a useful input) |
     | E | Days survived, capped at 90 | regression | the finest resolution | a third at the cap; censoring forces the cap; not how the team acts; RMSE dominated by the cap |

   * **Recommendation:** C: it matches how the team plans, and the agreed estimate (issue 5) is a forecast of exactly this target. **Decision:** A, B, C, D or E?

   **Notes for the AI:** On C: target `survival_band` with ordered classes `days (0-13)` < `weeks (14-55)` < `months or more (56+)` from `days_followed` and `died` (every survivor followed 90+ days, so the band is known; the patient censored on day 4 stays dropped), `problem_type = "multiclass_classification"`, log loss (issue 2's reason holds), the record's `problem_type` to Multiclass Classification; rewrite `question`, `predicted`, the target decision and the TP-4 bullet (against the agreed estimate's and the weeks levels); re-run `dataset check` and the task probe. If D of issue 1 is also chosen, the days band starts at day 3.

   **Andrej (2026-11-30, reply):** Reply (C): Three bands.

   **Resolved (2026-11-30, Andrej):** C, with D: target `survival_band`, days (3-13), weeks (14-55), months or more (56+) from entry, worst first; 323, 600 and 825 of 1,748 patients; multiclass, log loss. Logistic regression 0.771 and LightGBM 0.759 against the band shares of the clinician's weeks levels 0.847 (8.9%, 10.3% lower), of the agreed estimate 0.854 (9.7%, 11.1%) and of both crossed 0.832 (7.3%, 8.7%), 30 of 30 splits; task probe: random forest beats the dummy on 30 of 30 (26% of its loss); smallest class in a test fold 107.

4. **Sign off the forced random split, and ask UCL for site, dates, age, sex and primary site?**

   * **Problem:**
     - The use case is other palliative services, which whole sites held out would test, but the 27 sites and the recruitment dates are not in the file, so the split is random over patients and carries both forced tags.
     - Almost every site has patients on both sides, so the score may be optimistic for a new service by an amount no test can measure.
     - The data owner may hold the site, the recruitment date, age, sex and primary site, which would allow a grouped or dated split and add core prognostic inputs.
   * **Background:** No site can be rebuilt from the file: the IDs are sorted by setting and shuffled within it, and the laboratories' decimal patterns agree between neighbouring IDs no more than at random[^split]. The setting (inpatient unit, community team, hospital team) is a feature, three kinds of service, not places.
   * **Experiments:** each setting held out against random rows of the same size, one repeat, ROC AUC.

     | Held-out setting | LR held out | LR random | LightGBM held out | LightGBM random |
     |---|---|---|---|---|
     | Inpatient units | 0.802 | 0.819 | 0.784 | 0.798 |
     | Community teams | 0.890 | 0.864 | 0.853 | 0.822 |
     | Hospital teams | 0.802 | 0.760 | 0.775 | 0.797 |

     No systematic drop: the transfer to another kind of service does not lose much, though that is not a new site.
   * **Consistency:** the leaf's other definitions, `deafness_gene_carrier_hearing_loss` and `pheochromocytoma_paraganglioma_metastasis`, ship the same random split with the forced tags.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Sign off the forced random split (implemented) | random patients, stratified, both forced tags and the overlap note | the only split the file supports; matches the leaf's other definitions | a new site is untested |
     | B | Sign off and ask UCL for the five fields | as A now; a request for site, recruitment date, age, sex and primary site | could allow a site-grouped or dated split and add inputs a team holds | an answer may not come; a new release needs a rebuild |

   * **Recommendation:** B: the split stays as the file allows, and the request costs little and could fix the split and the missing inputs at once. **Decision:** A or B?

   **Notes for the AI:** on B, draft a short request to the UCL Research Data Repository contact of doi:10.5522/04/13726900 (PiPS2, Prof. Patrick Stone's group) for site ID, recruitment date, age, sex and primary site, keyed by `Subject ID`; record the request in a `CC` line. On a release, sites give leaf L-PLACE.groups (3 x 3 grouped folds), dates give windows over Aug 2016-Apr 2018.

   [^split]: **SPLIT-35** (Should): when the use case holds out a group the data cannot key, the split is random with `ForcedIIDFromGrouped`, and the group basis names the group, why it cannot be keyed and the overlap left. **SPLIT-36** (Should): the split follows the decision tree; a forced leaf needs the reviewer's sign-off.

   **Andrej (2026-11-30, as implemented):** Let's do random splits, but note that as a limitation.

   **Resolved (2026-11-30, Andrej):** A: the forced random split stays, signed off; `splits_comment` and the summary's split line name the limitation (the score stands for new patients of the 27 services, not a new service or a later period), and that a later version could ask UCL for the site, recruitment date, age, sex and primary site. No request now.

5. **Add the treatment flag and the team's agreed estimate from the third PiPS2 release?**

   * **Problem:**
     - A third CC0 release of the same 1,833 patients (doi:10.5522/04/13117589, with the PiPS2 validation paper, PLOS ONE 0249297) holds four kinds of column our file lacks: whether the patient was receiving non-hormonal anticancer treatment (230 yes), the doctor's and nurse's agreed survival estimate (days 0-13, weeks 14-55, months 56+), the published PiPS-A and PiPS-B scores, and the observed survival bands.
     - Its patient IDs were shuffled separately, so it joins our file only by content: the ten blood values, pulse and 14 shared findings match 1,828 of 1,833 patients one to one, with the same setting and survival band on every linked patient.
     - Five task patients share every value with another patient and cannot be placed; four of them died.
   * **Known to the decision maker before the prediction:**
     - Treatment: collected at enrolment with the cancer history ("Data were collected on the site of primary tumor and metastases, and the nature of on-going cancer treatment", Methods); an ongoing treatment is in the team's notes at referral. Known. The paper analyses it as a subgroup, not an exclusion ("in all eligible participants and in the sub-group who were no longer receiving non-hormonal SACT").
     - Agreed estimate: "The attending doctor and nurse independently estimated survival. When they agreed, this was deemed as the AMPES. When estimates were initially discordant, the doctor and nurse discussed, and the consensus prediction was regarded as the AMPES" (Methods); the 2022 paper places the estimates shortly after enrolment. Known: it is the team's own judgement at the same point as the clinician estimate the task already uses, and like it, an input the model refines.
     - PiPS-A and PiPS-B scores: computed from the entry findings and bloods (the bloods up to 72 hours after entry, issue 1). Known as far as the bloods are, and not fitted on these patients (the models come from PiPS1).
     - The survival bands are the outcome: never features.
   * **Effect on the target:** none on its definition (death within 30 days, from the NHS death records); the linked survival bands agree with our days on every patient. Treatment marks a fitter group: 20% died within 30 days against 42% without it, lower in every setting (community 1.7% against 12.7%; inpatient units 41% against 51%). The agreed estimate orders death steeply (days 92%, weeks 59%, months 15%), and its weeks band straddles the 30-day cut.
   * **Experiments:** the 1,824 linked task patients, 3 folds x 10 repeats; logistic regression and LightGBM (200 trees, 7 leaves); log loss lower is better, ROC AUC higher is better; wins against the current features.

     | Inputs | LR log loss | LR ROC AUC | LightGBM log loss | LightGBM ROC AUC | Log loss wins (LR / LightGBM) |
     |---|---|---|---|---|---|
     | current features | 0.4456 | 0.8681 | 0.4480 | 0.8646 | |
     | + treatment | 0.4445 | 0.8687 | 0.4476 | 0.8647 | 22 / 21 of 30 |
     | + agreed estimate | 0.4415 | 0.8716 | 0.4411 | 0.8695 | 25 / 28 |
     | + PiPS-A and PiPS-B scores | 0.4459 | 0.8680 | 0.4486 | 0.8643 | 15 / 12 |
     | + all three | 0.4405 | 0.8720 | 0.4416 | 0.8690 | 24 / 26 |

   * **Consistency:** published prognostic scores were kept when known at entry (the PaP, FPN and PPI here)[^use6]; the PiPS scores qualify the same way but add nothing. Joining two releases of one cohort by content is new; the join uses only inputs, never the outcome.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave the third release out (implemented) | as now | one source file; no join | misses an input the team holds (treatment) and the team's own agreed estimate |
     | B | Add treatment and the agreed estimate | join by content; drop the 5 patients who cannot be placed (1,824 rows) | both known at referral; the agreed estimate is the team's final call, the input a correction task should hold; gains on both models (agreed estimate 25-28 of 30) | a join of two files; the treatment gain is small (21-22 of 30) |
     | C | B plus the PiPS-A and PiPS-B scores | as B, four score columns | completes the published scores | no gain (12-15 of 30); the scores need the bloods, so they inherit issue 1's late values |

   * **Recommendation:** B: both columns are known to the team at referral, and the agreed estimate is the decision this task corrects; the five unplaceable patients are dropped rather than left with missing values, since four of them died. **Decision:** A, B or C?

   **Notes for the AI:** On B: add `extra_13117589/pips2_plos_2020.xls` (sha256 899c42d2bac20abec1345fb1fb77da1e2070a03de94ca7ac32862a0e480ffa65, https://ndownloader.figshare.com/files/25162724) to `sources` and `_load_raw`; join on the ten blood values (rounded to 3 decimals), pulse and the 14 shared findings (setting, ECOG, overall health, AMTS, five symptoms, breast, prostate, liver, bone and any metastases), keep 1:1 keys only; new features `on_anticancer_treatment` (therapies_excl 1, else no) and `agreed_survival_estimate` (ordinal days < weeks < months); the survival bands and PiPS scores as dropped columns with reasons; update `task_summary`, `curation_comments` (rows 1,824; the join; the TP-4 baseline may use the agreed estimate's levels) and the README; re-run `dataset check` and the leak, task and group probes. Evidence script: one LR (C 0.3, median imputation, scaled) and one LightGBM per split.

   [^use6]: **USE-6** (Must): anything known at the prediction point is a legitimate input.

   **Andrej (2026-11-30, change):** Option B: Add treatment and the agreed estimate.

   **Resolved (2026-11-30, Andrej):** B: `on_anticancer_treatment` and `agreed_survival_estimate` (ordinal days < weeks < months or more) join from `PiPS2_validation_PLOS_ONE_20-Oct-2020.xls` (doi:10.5522/04/13117589, md5 b641385c..., a `part` source) on the raw values of the ten bloods, pulse and 14 coded findings: 1,826 of 1,833 match one to one; 1,824 patients kept (715 deaths), the 5 that cannot be placed dropped (raw IDs 406, 449, 512, 828, 909; 4 died). Setting and survival bands agree on every kept patient. After the join, logistic regression is 12.6% below the weeks levels' rates, 13.2% below the agreed estimate's and 11.0% below the two crossed (30 of 30 splits). `dataset check` 0 errors, 0 warnings; task probe: linear beats the dummy on 100% of splits (log loss 0.443 against 0.670); leak probe: no copies, no leak (probe 23's "period" is the delirium symptom, not a period).

**Review panel:** ship after changes (mediator). Claim audit: 2 claims refuted (text: follow-up minimum 90 days, not 115; ID 1754 a hospital team's patient; both fixed), 3 untested (the 72-hour blood window and capacity link, the recruitment dates, the timing of the estimate), the rest hold. Blind review: include with changes; main concern which clinician's estimate the columns hold (the doctor's, else the nurse's). Task gamer: no exploit; nothing beats the honest baseline beyond random-column noise. Debate: agreed on the impossible labs, the text fixes, the marker, the log-loss test of TP-4 (run: passes) and the split; disputed: LEAK-10, keep the blood results with a note (issue 1), and MET-8, log loss over ROC AUC (issue 2). Full tier: eleven agents and two rebuttal turns; the blind reviewer and the task gamer saw only their own materials.

<details><summary>Claim audit</summary>

**Claim auditor (PiPS2), 2026-11-30 — 2021 paper read verbatim to start of Discussion**
Totals: 2 refuted (text), 3 untested, rest hold.
Holds: 1,833 x 43 -> 1,829 (37 cols), 1110/719; raw v1 md5 matches, CC0, 2021-03-31; 3 without estimate (IDs 54, 314, 1469; weeks estimate also missing; USE-7); 13 day-0 deaths, 11 at 0%; days < 30 (7 deaths on day 30 labelled No; 18 on day 29); _band and _3_groups copies (no disagreement); FPN 15/60 = FPN 30 (Spearman 1.000, n=1432); subject_id ranges by setting (monotonic); PaP missing 238 (236 lacking WBC/lymph + 2), FPN missing 397 exactly when an input missing; PPI recomputed (Morita 1999) 100% agreement: exact function of shipped features (redundant, LEAK-27 n/a); PaP B = 30-70% ("predicted 30% to 70%"); CPS = doctor's else nurse's (quote); 27 services, 223 without capacity (quotes); 211 without bloods, 209 kept, 173 inpatients, 20.6% vs 2.0% died days 0-2, 80 with 0% estimate (also 33 with bloods died days 0-2); CRP decimals 86/424 community, 24/1021 inpatients, hospital 44/118; months 0-468; single-column AUCs identical; published C PaP 0.771, PPS 0.757, FPN 0.684, CPS 62.5% vs PPI 54.2% verbatim; no duplicates; 2022 release (1833 x 40, no ID/days/features) bands agree 0.357 (chance ~0.36), CPS matches in row order 9.8%: unjoinable; builder's exp numbers as reported (LR imputer missing-indicators means "all" model already sees blood gaps); metric fallback ROC AUC, every fold 609-610 test rows, ~240 positives (MET-1/2/5).
Refuted: 1. "every other survivor followed >= 115 days": min 90 days (one community patient), next >= 115; validity unaffected (no censoring between day 30 and 89). Fix text. 2. ID 1754 is a hospital team's patient (IDs 1710-1833), not community. Fix word.
Unstated checked: implausible labs (LDH 1.3, 3.1, 3.2 U/L; lymph = neut = 68.51 with WBC 135; WBC 0): not class-dependent, <= 5 rows: column auditor; mildest: note or LDH < 5 missing. PPI exact function: redundant not leaky. All features known at prediction except bloods up to 72 h (disclosed; 33 with bloods died within 72 h).
Untested: 72-hour blood window and capacity link (2018 protocol BMC Palliat Care 17:101); recruitment dates Aug 2016-Apr 2018 (time_basis text only); estimate timing vs enrolment (2021 paper: "at baseline, shortly after referral").

</details>

<details><summary>Column audit</summary>

**Column auditor (PiPS2), 2026-11-30 — read-only**
Files: figshare 13726900 holds one file PiPS_Secondaryoutcomes_Nov2020_Plos.xls (read); Variables sheet = codebook; 2022 release out with reason.
Shipped 1,829 rows, 36 features + target; prediction point = entry, bloods counted within 72 h.
Fine: setting; lymphocyte/neutrophil (one row lymph = neut = 68.51 with WBC 135; 11 rows neut + lymph > WBC, one neut 22.87 > WBC 14.4: note as published); platelets, urea, albumin, ALP plausible; ALT floor 7 (124 rows), CRP floor 4 (140; 89 community) = assay "<x", lab tied to setting: note; LDH capped 3001 (14, ">3000") fine; symptoms past week / weight loss past month decoded, <= 1 missing; oral intake ordinal (death 60/36/22% matches order); pulse 36-150 (14 missing); ECOG monotone; global health 1-7; KPS & PPS Spearman 0.92 (related, not copies); months diagnosis->terminal 0-468, 58% zero, 10 missing (inpatient); AMTS ordinal (<4 first), 5 missing all inpatients without bloods (4 of 5 died): entry state; breast/prostate/metastases consistent; PaP ordinal C<B<A, B relabel 30-70% right, missing 238 = no WBC/lymph + 2; FPN 30d missing 397 = rows missing an FPN input, uses the 3 bad LDH values; PPI 2 missing; clinician_survival_weeks 10 bands ordered, consistent with 30-day probability (LEAK-37/USE-6); clinician_survival_30d 0-90; target from died/days_followed (dropped); dropped columns reasons correct. Dtype probe 3 open_end flags = open end levels by meaning (fine). Temporal checks n/a.
Problems: 1. Bloods after prediction point / blood gap (LEAK-10 Weigh): already "Potential leak, kept on purpose"; confirms size: death 63% missing WBC vs 36%; missing indicators alone 0.57-0.58; builder +0.0004 over clinician + PPS. Keep as noted.
2. Impossible LDH (CLEAN Should): three inpatient rows 1.3, 3.1, 3.2 U/L (likely µkat/L; 3.2 ≈ 190 U/L); their FPN computed from them. Set to NaN in _clean + note (x60 only if unit confirmed).
3. WBC 0.0 stand-in for missing (CLEAN Should): one row, all other labs missing: NaN.
4. Lab floors/caps as published (note only).
5. Differential-count inconsistencies (minor, as published).
Leak search: nothing else after entry; outcome-derived columns and copies dropped; subject_id (encodes setting) dropped; PaP/FPN/PPI external published formulas from entry data.

</details>

<details><summary>Split audit</summary>

**Split auditor (PiPS2), 2026-11-30 — verdict right with notes**
Tree (SPLIT-36): Clinical Study; CLI.meets: model used by palliative services generally -> another site; place+time rule -> Place step; PLACE.several no (27 sites not in file; setting 3 types too few; covertype precedent); PLACE.units no -> L-PLACE.random (= definition; siblings deafness_gene_carrier_hearing_loss, pheochromocytoma same ForcedIIDFromTemporal). Other branch (later patients same services): CLI.dated no; no order to rebuild; FORCED.test nothing to measure; FORCED.reason none; FORCED.risk agent no; FORCED.groups none -> L-FORCED.random. splits_comment's "both branches end there" holds.
Hidden time order none: order/id drift (p 3.8e-37) entirely from IDs sorted by setting (inpatient 1-1,241, community 1,242-1,709, hospital 1,710-1,833; death 50.4%, 9.9%, 39.0%); within blocks ID vs died Spearman inpatient 0.049 (p 0.08), community -0.026, hospital 0.030; decile rates no trend (inpatient 0.43-0.60); community ID vs clinician estimate 0.146 (p 0.002) but no target/KPS trend: noise. Time: Lost correct.
Hidden groups (sites) none recoverable: lab decimal patterns (site fingerprint) neighbour agreement = shuffled baseline (11-column pattern 0.153 vs 0.152 inpatient; 0.129 vs 0.112 community; 0.074 vs 0.085 hospital; only hospital CRP 0.615 vs 0.529 from one ~10-row run); IDs shuffled within setting; hidden-groups probe nothing (near copies 2.2% at 0.85). ForcedIIDFromGrouped justified (SPLIT-35); ~1,829 rows over 27 sites: almost every site both sides.
Setting as group: no (tests service-type transfer, not new site; setting is a feature, alone AUC 0.669; hospital fold 123 rows / 48 positives; too few groups for SPLIT-33 repeats). Stress test (held out vs random same rows, single repeat): inpatient LR 0.802 vs 0.819, GB 0.784 vs 0.798; community LR 0.890 vs 0.864, GB 0.853 vs 0.822; hospital LR 0.802 vs 0.760, GB 0.775 vs 0.797; overall random LR 0.866, GB 0.853: no systematic drop.
Problems (none blocks): 1. Group basis gives no overlap number (SPLIT-35 Should): add clause (27 sites almost surely both sides; IDs shuffled within setting, no site rebuildable (decimal test); leave-one-setting-out moves AUC -0.02..+0.04 vs random). 2. Use-case wording pulls two ways (USE-1 Weigh): use_case "the palliative care team that has just estimated" (same service) vs splits_comment other services; add "a service like those in the study". 3. Both forced tags stay a reviewer item: ask UCL for site and recruitment-date fields (sites -> L-PLACE.groups; dates -> windows Aug 2016-Apr 2018).
Other: no labels in flight (survivors >= 115 days; day-4 censored dropped); no patient repeats; 2022 release unjoinable.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner (PiPS2), 2026-11-30 — UK palliative consultant / CNS; no models**
Fit approximate (USE-8): one row per referral, death known for all; correction is our framing (source used estimate as benchmark); binary 30-day label stands in for days/weeks/months categories.
Gaps: 1. Age, sex, primary site missing (only breast/prostate flags): core PiPS-A/B inputs; ask UCL with the site/date request (draft issue 4). 2. Inputs arrive after the clock starts: bloods up to 72 h; ~76 of 719 deaths on days 0-2 (README table 3); deployment runs refinement at "bloods back"; clinicians already put most at 0% (USE-3); fits under existing missing-bloods note. 3. Target close not exact: plans by days/weeks/months (last-days care, hospice priority, fast-track funding, SR1); 30 days fair (clinician probability, PaP, FPN target it; USE-5); 2022 three bands closer; supports draft issue 1, 30 days default. 4. Estimate mixes professions: doctor's else nurse's, rounded to tens; doctor's ranks better (0.798 vs 0.763 in 2022 release); who-estimated flag not in file; note. 5. Test = new patients of same services; use case = other services; 27 sites not in file; setting carries base-rate shift (30-day death 10% community vs 47-75% inpatient units), is an input; forced random acceptable, noted.
Would use as second opinion if calibrated: +0.049 AUC over own estimate (0.816 -> 0.867, 30/30) clinically meaningful; published scores never beat clinicians (2021: "none showed superiority to CPS"). Distrust: bloods-as-signal (+0.0004, negligible); anchoring.
PaP, FPN, PPI available at entry: keep (USE-6, LEAK-37).
Changes: ask source for age, sex, primary site, site ID; offer three-band target (issue 1); note professions mix; score calibration.
Metric partly: AUC ranks; decision acts on absolute probability (families, benefit/hospice thresholds); source scores Brier and IPA (2022 Table 5) beside C-statistics, none the single criterion (MET-5). Declare log_loss from context with the C-statistic as original (MET-1, MET-8, MET-11; precedents gusto_i_mi_mortality, heart_disease); Brier also fine; no threshold metric (MET-6, MET-7); no AUPRC (39% positives; MET-9). Curator item: keep roc_auc fallback or log_loss from context.

</details>

<details><summary>Blind review</summary>

**Blind reviewer (PiPS2), 2026-11-30 — clean room only**
Verdict: include with changes (real prospective cohort, meaningful 30-day target, honest features; settle which clinician's estimate the columns hold).
Task: PiPS2, 1,833 adults with incurable cancer, newly referred to palliative care, 27 sites England/Wales, 2016-18 (Stone 2022, CC BY 4.0); decisions: prognosis talk, place of death, fast-track funding, invasive treatment; all columns at first assessment; follow-up >= 3 months (NHS Digital): no censoring.
1. Clinician columns ambiguous: paper "the attending doctor and nurse independently estimated their prognosis" + agreed estimate; table has one pair; 125 rows "1 week or less" closest to doctors' 122 (nurses 111): likely doctor's, unconfirmed. Document; include both if available. (Builder: doctor's, else nurse's.)
2. clinician_survival_30d takes only 0..90, never 100; paper defines 100% "certain to survive"; 274 patients estimated >12 weeks sit at 90: check whether 100 recoded/merged into 90.
3. Missing bloods carry signal: 198 rows (11%) lack all bloods, 30-day death 63% vs 36%; missing FPN 57% vs 34%; real (too ill to draw); available at prediction; keep NaNs; state it.
4. Published scores (pap_risk_group, ppi_group, fpn_survival_30d) built from others (PaP uses clinician estimate); derived on other cohorts: not a leak. OOF LightGBM 3x3: all 0.847; without clinician columns 0.838; without clinician + scores 0.833; clinician 30-day alone 0.816 untrained; FPN alone 0.750. Signal present, modest headroom over clinician (~+0.03). Keeping scores acceptable.
5. Split ignores sites/clinicians: no site ID; setting alone AUC 0.66 (inpatient units 50% deaths, community 10%); 431 doctors / 777 nurses: mild clustering; random IID acceptable; site-grouped better if ID exists.
6. Age (mean 70.2), sex, primary tumour site reported but absent (only breast/prostate flags): add if public file has them.
7. Implausible: 5 rows LDH < 50 (min 1.3); 2 rows WBC < 0.5 incl. 0; lymphocyte max (68.51) equals neutrophil max (entry error?): NaN or check.
Preparation fine: no duplicates; categoricals sensible; ECOG-KPS crosstab coherent; clinician weeks vs 30-day probability coherent; 1,829 rows, 719 deaths (39%); no weight.
Could not check: UCL pages 403 (variable list, licence, whose estimate, 100% coding, 1,829 vs 1,833, availability of age/sex/site/site ID); 2021 companion paper.

</details>

<details><summary>Task gamer</summary>

**Task gamer (PiPS2), 2026-11-30 — kit only**
Verdict: no exploit; nothing beats honest baseline beyond random-column noise.
Honest: untuned LightGBM 30 splits AUC 0.8501 (SD 0.0133); random column -0.012..+0.010 per split (mean -0.0008). Better honest: L2 LR (C=0.1, median impute + indicators, one-hot) 0.8672; regularised small-leaf LightGBM 0.8658.
Exploits: none. Flaws hurting honest model: none.
Strong features = signal: clinician_survival_weeks alone 0.8245; clinician_survival_30d 0.8151 (raw rule 0.8156); death 94% ("1 week or less") -> 10% (>12 weeks); dropping both clinician columns costs 0.010 (0.8401); also dropping PaP/FPN/PPI costs 0.019 (0.8311); PaP contains clinician estimate by design (not a leak). Missing bloods: 12.5% of rows, death 61.5% vs 36.1%; missingness alone 0.5746; missing-count feature +0.0003; signal (too ill to bleed known at assessment); FPN missing whenever blood missing plus 166 more rows (LDH input).
Nothing found: row position alone 0.479, next-row agreement 0.523 vs 0.523, neighbour sums ~0.50, position feature +0.001; no exact duplicate rows/vectors/panels; nearest training label 0.68-0.71, no near copies; decimal features alone 0.614 (mostly missingness 0.575 + value info; FPN digit count = float-printing artefact); whole-number CRP flag marks community labs (86 of 154), +0.0002; all decimals -0.0005; train-vs-test classifier 0.515; value counts over all rows 0.8490; no global transforms; no post-prediction columns; follow-up >= 3 months: no censoring of 30-day label.
Data quality: 2 rows lymph = neut (68.51); 11 rows WBC < lymph + neut; LDH 1.3 vs IQR 251-571 (wrong unit); global_health 1-7 (scale unchecked).
Web: PLOS ONE 0267050: doctor and nurse independent estimates shortly after enrolment, joint when differed; NHS Digital death dates; no AUC reported; UCL figshare 403; no leak threads.
Could not check: preparation vs source; whether clinician_survival_30d is agreed or one clinician's (doesn't change verdict).

</details>

<details><summary>Precedent check</summary>

**Precedent checker (PiPS2), 2026-11-30 — no edits**
Follows: clinician estimate as input (USE-6, LEAK-37): hepatitis_survival_prediction (physician_prognosis kept, Andrej 2026-11-10); breast_cancer_prediction outcome 2026-11-30 ("the read is a valid input… a task where models refine an expert's reading is still wanted"); 2_month_survival_rate_prediction kept physicians' estimates out (Lennart 2026-10-26) as a use-case choice (actor = user of an objective estimate). Text fix: record's distinction ("here the team holds the estimate at the prediction point") wrong — SUPPORT's physicians held theirs on day 3 too; real distinction is the actor: reword curation note and use_case.
USE-7: 3 without estimate dropped (bias_correction_r 2026-10-15; taxi <100 m 2026-10-26). Censored before day 30 dropped (heart_failure_followup drops 8 survivors <60 days); 13 day-0 deaths kept (SUPPORT dropped day-3 deaths dead at its prediction point; PiPS2 day-0 alive when assessed). Death on day 30: precedents disagree (SUPPORT < horizon; heart_failure "day 60 or earlier"); PiPS2 follows SUPPORT and says so; rule could be set once.
PaP/FPN/PPI kept: LEAK-27 n/a (none fitted on these rows; amended for ecoli_proteins 2026-11-11); TP-4: methods beat PaP alone (0.772 vs 0.867), unlike ljubljana NPI.
Split: random + both forced tags matches leaf's other definitions (deafness_gene_carrier_hearing_loss, pheochromocytoma_paraganglioma_metastasis) and forced temporal tag on hepatitis, heart_failure, gallstone; wrinkle: leaf assumes "one place", PiPS2 has 27 unshipped sites (group basis says so).
Departures: 1. Metric ROC AUC fallback with no distinguishing reason: gusto_i_mi_mortality and heart_disease moved to log loss from context (Andrej 2026-11-25, Lennart 2026-11-29) because sources score calibration; 2022 PiPS2 paper reports Brier and IPA; use case turns on absolute risk; MET-5 "several metrics" held for GUSTO too.
2. Blood gap kept with "kept on purpose" note: near-exact precedent SUPPORT 2026-10-26 dropped edu, income (gaps from deaths after prediction point, 31% vs 16%) and adlp (0.0035 AUC) under LEAK-10; LEAK-38 conditional-test clause says drop (flag +0.0004, 26/30); LEAK-38 "kept on purpose" format is for owner-competition data. Distinguishing: capacity (pre-entry) explains most (211 without bloods vs 223 without capacity); bloods core inputs (also of PaP, FPN); gain a tenth of adlp's. Kept datasets with differently recorded classes carry Class-dependent Recording (heart_failure, gusto_i, danish_ed_triage, gallstone): PiPS2 lacks it.
3. TP-4 step 2 has no log-loss test: breast retired Trivial on log loss vs read category rates; support_physician_survival_estimate 2nd Tier for 1.6-4.2% log-loss gain; PiPS2 reports only +0.049 AUC (vs breast 0.017; will probably pass). Run: models vs rates of each of the clinician's 10 levels, log loss, paired over 30 splits.
Prompts: A log loss from context (rec. b) vs keep ROC AUC (2021 C-statistic headline) [MET-5, MET-8, MET-11; gusto issue 3 b]. B blood gap: a keep with note + Class-dependent Recording, state capacity explains most (rec.) / b drop bloods (and PaP, FPN) as SUPPORT / c only patients with bloods (~1,620) [LEAK-10, LEAK-38, LEAK-13; 2_month issues 7 and 10].

</details>

<details><summary>Advocate</summary>

**Advocate opening brief (PiPS2): ship as defined with small fixes**
1. Real, non-trivial, no exploit (TP-4, TP-11): LR all 0.867 vs clinician 30-day alone 0.816 (+0.049, SE 0.002, 30/30); PaP 0.771; gamer: row position 0.479, train-vs-test 0.515, random column -0.0008; dropping clinician columns costs 0.010. Breast precedent "a task where models refine an expert's reading is still wanted". Concedes TP-4 step 2 log-loss test missing (models vs 10 clinician-level death rates, 30 splits): run it (AUC gain ~3x breast's 0.017).
2. Clinician estimate as input correct (USE-6, LEAK-37; hepatitis_survival, breast); distinguishing fact vs SUPPORT is the actor not timing: reword curation note and use_case; 2_month was a use-case choice.
3. Blood gap keep with note, not LEAK-10 drop: flag +0.0004 over clinician + PPS (26/30), -0.0003 at 60 days; indicators alone 0.57; most from before entry (211 without bloods vs 223 without capacity); clinicians gave 80 of 209 a 0% estimate; SUPPORT adlp 0.0035 (~9x); bloods core (also PaP, FPN): dropping loses WBC, albumin, LDH for all (P3 over P7; remedy ladder). Concedes: add Class-dependent Recording marker (as heart_failure, gusto_i, gallstone, danish); note that missing capacity explains most. Fallback option c (patients with bloods, ~1,620).
4. Split only valid leaf (SPLIT-35, SPLIT-36): no site ID, unrebuildable (decimal agreement = shuffled); order follows setting only (within-setting Spearman <= 0.05); leave-one-setting-out -0.02..+0.04; matches leaf-mates. Text fixes: site-overlap clause in group basis; "a service like those in the study" in use_case (USE-1). Asking UCL a reviewer item.
5. Target clean: survivors followed >= 90 days (no censoring of 30-day label); day-4 censored dropped; 13 day-0 deaths kept (alive at assessment); day 30 = horizon of clinician probability, PaP, FPN (USE-5); "< horizon" follows SUPPORT. Two text refutations (90 not 115 days; ID 1754 hospital) don't change validity.
6. Cleaning cheap: LDH 1.3, 3.1, 3.2 U/L and WBC 0.0 -> NaN in _clean + note (CLEAN Should); their 3 FPN values NaN or noted; <= 5 rows; not class-dependent. Whose estimate: doctor's else nurse's (quote): answers blind.
7. Metric not a blocker: ROC AUC fallback matches 2021 C-statistics; 2022 reports Brier and IPA; gusto, heart_disease moved to log loss (MET-5, MET-8, MET-11); accepts log loss as more consistent; curator's call.
Missing age/sex/primary site/site/date = source omissions: ask UCL.
Net: ship after marker, text fixes, LDH/WBC NaN, log-loss TP-4 test, metric decision.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal (PiPS2)**
Verdict agreed; six of seven remedies agreed.
1. Blood gap: concedes framing (LEAK-38 format wrong; LEAK-10 governs once measured): rewrite note under LEAK-10 with size (+0.0004, 26/30), capacity explains most (211 vs 223), add Class-dependent Recording. Disputes that LEAK-10 forces a drop: principles' tension "a real task against a leak" -> fix leak, keep task, smallest fix (LEAK-7); SUPPORT adlp 0.0035 (~9x), edu/income minor; here bloods feed PaP/FPN, main labs; 33 with bloods died within 72 h: values still state at entry, not outcome record; dropping removes bloods for all 1,829 to fix a few. Keep with note (rec.); offer drop / bloods-only (~1,620) as curator options (weighing call).
2. Metric conceded: log_loss from context, C-statistic as original (MET-8, MET-11; gusto 11-25, heart_disease 11-29).
3. TP-4 log-loss test conceded (expects pass; test decides).
4. Impossible labs conceded (LDH x3 and WBC 0.0 NaN; FPN of those 3 rows NaN; note; x60 only if unit confirmed) (CLEAN-11).
5. Use case vs split comment conceded ("a service like those in the study"; SPLIT-35 overlap clause).
6. Text errors conceded (90 days; ID 1754 hospital; distinction = actor); record source links to main session (2021 figshare DOI as publication, add 2021 paper, column is diagnosis-to-terminal time).
7. Missing context conceded as note, not block (age, sex, primary site absent; doctor's else nurse's); UCL request; models still beat clinicians +0.049 on 30/30.
Net: no factual dispute; one weighing call (blood gap; rec keep with LEAK-10 note + marker); changes now: log_loss, run TP-4 log-loss test, bad labs/FPN NaN, text fixes, marker.

</details>

<details><summary>Critic</summary>

**Critic opening brief (PiPS2): ship only after changes; none argues exclusion**
1. Blood gap filed under wrong rule; 72-h window not dealt with (LEAK-10 Must, LEAK-38 Should): "Potential leak, kept on purpose" format belongs to LEAK-38 (owner-competition data with untestable timing); here mechanism measured (flag +0.0004, 26/30; 20.6% vs 2.0% died days 0-2); LEAK-38: once a conditional test measures it, LEAK-10 applies; blood values up to 72 h after entry (33 with bloods died within 72 h: values postdate prediction point for some rows); SUPPORT (2026-10-26) dropped edu/income. Remedy: rewrite note under LEAK-10 case-by-case clause with measured size, capacity explains most (211 vs 223); add Class-dependent Recording marker (heart_failure, gusto_i, gallstone); curator decision: keep with note / drop bloods (and PaP, FPN) / only ~1,620 with bloods.
2. Metric departs from recent precedent without reason (MET-8 Should, MET-11 Must): use case acts on absolute probability; 2022 paper reports Brier, IPA; gusto_i, heart_disease moved to log loss (2026-11-25, 11-29). Remedy: log_loss from context, C-statistic as original; or state distinguishing fact.
3. Trivial test only in ROC AUC (TP-4 Must): clinician 10-level estimate is a ready rule; breast retired on log loss vs category rates; support_physician 2nd Tier on 1.6-4.2% log-loss gain; PiPS2 only +0.049 AUC. Remedy: models vs each of 10 level death rates, log loss, 30 splits.
4. Impossible labs and a score from them (CLEAN-11 Should): LDH 1.3, 3.1, 3.2 U/L (µkat/L?) vs IQR 251-571; WBC 0.0 on all-labs-missing row; fpn_survival_30d computed from the 3 LDH. Remedy: four values NaN in _clean, FPN of those 3 rows NaN, note; x60 only if unit confirmed.
5. Use case and split comment describe different tests (USE-1 Must): use_case "the palliative care team that has just estimated" (same service) vs splits_comment/group_basis "other palliative services". Remedy: "a service like those in the study". Also SPLIT-35 overlap clause in group basis (27 sites both sides; decimal test; leave-one-setting-out -0.02..+0.04).
6. Text errors: 115 -> 90 days; ID 1754 hospital; 2_month distinction wrong (SUPPORT physicians held estimates too; real difference is the actor); record source_links lists 2022 DOI first, lacks 2021 paper. Remedy: fix definition wording; record metadata to main session.
7. Missing context (USE-8 approximate): age, sex, primary site absent (core PiPS inputs); estimate mixes professions (doctor's else nurse's; doctor's ranks better 0.798 vs 0.763 in 2022 release; no who-estimated flag). Remedy: name in fit_reason/known; add age, sex, primary site, site ID, recruitment dates to UCL request.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal (PiPS2)**
Conceded: A1 real/non-trivial (+0.049, 30/30); log-loss TP-4 test to run before ship (decides whether TP-4 step 2 arises). A2 clinician estimate valid input (USE-6, LEAK-37); distinction = actor. A4 split only valid leaf; overlap clause + "a service like those in the study" accepted (settles point 5). A5 target clean; 90 days / ID 1754 text fixes (settles point 6). A6 LDH x3, WBC 0.0, their FPN -> NaN (settles point 4). Missing age/sex/site/dates: source omissions; ask UCL; name in fit_reason.
Disputed: A3 blood gap: not asking a drop; asking right rule and curator decision: (1) "kept on purpose" is LEAK-38's format, scoped to owner-competition data; once a conditional test measures the mechanism, LEAK-10 (Must) applies; here +0.0004, 26/30; small size = reason to weigh keeping, not to file under an uncovered rule. (2) SUPPORT also dropped edu and income under LEAK-10 (gaps from deaths after the prediction point = same mechanism): nearer precedent; note must name distinguishing facts (capacity explains most: 211 vs 223; bloods core inputs). (3) 72-h window unanswered: some values arrive after entry; 33 with bloods died within 72 h: values postdate prediction point for those rows (LEAK-10): state with size. Remedy: LEAK-10 case-by-case note, Class-dependent Recording marker, three curator options (keep with note / drop bloods / only ~1,620 with bloods).
A7 metric: advocate calls log loss "more consistent" but leaves it open; under MET-8 and gusto_i/heart_disease, ROC AUC needs a distinguishing fact, none found: curator gets a reflection question with log loss recommended.
Net agreed: marker, text fixes, LDH/WBC NaN, log-loss TP-4 test, overlap clause, use_case wording. Open for curator: blood-gap option (under LEAK-10) and metric (log loss rec.).

</details>

<details><summary>Mediator</summary>

**Mediator (PiPS2), 2026-11-30**
Judgment record: Verdict ship after changes. Validity: SEL holds (CC0, anonymised); USE-1 holds (approximate, USE-8; use_case wording fixed); USE-6/LEAK-37 hold (clinician estimate as input; PaP/FPN/PPI published scores; LEAK-27 n/a); LEAK-10 triggered by blood gap and 72-h bloods, measured: traceable part no gain, kept with note under late-pull clause (curator's case-by-case call, issue 1); SPLIT-35/36 hold (L-PLACE.random, both forced tags, overlap clause added). Value: TP-4 step 1 methods beat clinician level rates on log loss 29/30; step 2 gain real (7.7-10.5%), keep. Quality: CLEAN-11 impossible LDH/WBC -> NaN (fix now). Weighed: size 0, source +, gap 0, use case approximate -. For the curator: 1 blood gap (LEAK-10 clause); 2 metric (MET-8/MET-11); 3 horizon; 4 forced split / UCL request.
Experiment TP-4 log loss (30 shipped splits; baseline = training death rate of each of 10 clinician_survival_weeks levels; dLL positive = model better):
weeks level rate: LL 0.4979, AUC 0.8245, within-level 0.500
30-day probability level rate: 0.5085, 0.8151, 0.593, dLL -0.0107 (0.0019), wins 4, -2.1%
LR impute + missing indicators: 0.4598, 0.8623, 0.736, +0.0381 (0.0040), 29, +7.7%
LR no missing indicators: 0.4454, 0.8691, 0.752, +0.0524 (0.0034), 29, +10.5%
LR no bloods/PaP/FPN: 0.4741, 0.8464, 0.687, +0.0238 (0.0021), 30, +4.8%
LightGBM untuned: 0.5624, 0.8501, 0.710, -0.0646, 1, -13.0%
LightGBM no bloods/PaP/FPN: 0.5538, 0.8261, 0.655, -0.0560, 0, -11.2%
Option c (1,620 with bloods): LR +6.9% with indicators (27/30), +10.9% without (29/30); no-bloods LR +4.5%. Dropping bloods/PaP/FPN: LR log loss 0.0143 worse (28/30), AUC 0.016 lower (30/30); LightGBM AUC 0.024 lower (30/30); removes ~40% of LR's gain over clinician. Missing indicators make LR worse by 0.0144 log loss (ahead 1/30), AUC -0.0067: blood-gap signal no measurable gain. Untuned LightGBM loses on log loss from overconfidence on ~1,200 training rows (within-level AUC 0.71: signal there): metric matter, not validity.
Changes now (both sides agree): 1 CLEAN-11: LDH 1.3, 3.1, 3.2 and WBC 0.0 -> NaN in _clean; fpn_survival_30d NaN on the 3 LDH rows; note; x60 only if unit confirmed. 2 Blood-gap note under LEAK-10 late-pull clause (replace LEAK-38-style framing): flag +0.0004 AUC 26/30; indicators -0.0144 log loss; capacity explains most (211 vs 223); 33 with bloods died within 72 h; add Class-dependent Recording marker (heart_failure, gusto_i, gallstone, danish_ed_triage). 3 TP-4 log-loss result in notes (Decision table optional). 4 Text: follow-up min 90 days not 115; ID 1754 hospital; distinction from 2_month = actor; use_case "a service like those in the study" (USE-1); SPLIT-35 overlap clause in group_basis (27 sites both sides; no site rebuildable (decimal test at shuffled baseline); leave-one-setting-out -0.02..+0.04). 5 fit_reason/known (USE-8): missing age, sex, primary site; estimate doctor's else nurse's; 30-day probability scale 0-90 by the source's own column label (answers "no 100"). 6 Record metadata (main session): 2021 figshare DOI as publication; add 2021 paper (10.1371/journal.pone.0249763); column = time from diagnosis to terminal disease.
Issues: 1 Blood gap and 72-h bloods (LEAK-10 Must; case-by-case = curator). Problem: missing bloods go with early death (20.6% vs 2.0% days 0-2); some values after entry. Keep (advocate): traceable signal nil/negative; capacity before entry explains most; bloods core (PaP, FPN); late-pull clause keeps late values with note when traceable part shows no gain. Decision (critic): SUPPORT dropped edu/income on similar mechanism (2026-10-26); adlp 0.0035 ~9x. Options a keep with LEAK-10 note + marker (rec.) / b drop bloods, PaP, FPN (costs 0.014 log loss, 0.016-0.024 AUC) / c only 1,620 with bloods (gain holds).
2 Metric (MET-8 Should, MET-11): log loss: use case acts on absolute risk; 2022 paper Brier, IPA; gusto_i (11-25), heart_disease (11-29). ROC AUC: no distinguishing fact beyond 2021 C-statistics; advocate conceded. Rec log_loss from context, C-statistic as original; untuned trees score badly on log loss here.
3 Horizon (USE-5 Weigh): day 30 = horizon of clinician probability, PaP, FPN; alternatives 60 days (1,031 deaths), 2022 three bands (multiclass); no panelist argued change; death on day 30 = No (7 rows), following SUPPORT.
4 Forced split (SPLIT-35/36, reviewer sign-off): sites and dates unreleased; ask UCL for site, date, age, sex, primary site.
Agreed facts: 1,829 patients, 36 features, 719 deaths (39.3%); 3 without estimate and 1 censored day 4 dropped; 13 day-0 deaths kept; no censoring of 30-day label; LR 0.867 vs clinician 30-day 0.816 (+0.049, 30/30); derived scores -0.0008; lab decimals +0.0001; PPI exact function of shipped features; 2022 release unjoinable; no hidden order or site groups; ID drift = sorted by setting; leave-one-setting-out no systematic drop.
Gamer findings mapped (no exploits): missing bloods (0.575, +0.0003) LEAK-10 blood-gap note (+0.0004) matches; CRP decimal flags (+0.0002/-0.0005) LEAK-13 decimals note (+0.0001) matches; row position 0.479 subject_id dropped; PaP contains clinician estimate USE-6/LEAK-37/LEAK-27 note known; train-vs-test 0.515 SPLIT-35 no signal.
Consistency: followed hepatitis_survival, breast (expert reading as input), USE-7 drops, heart_failure (censored dropped), leaf siblings deafness, pheochromocytoma. TP-4: breast retired (matched category rates); support_physician 2nd Tier (1.6-4.2%); PiPS2 7.7-10.5% 29/30: keep consistent. Departures: blood gap vs SUPPORT (capacity before entry; traceable gain <= 0 vs +0.0035; bloods core) else reflection question; ROC AUC fallback vs gusto_i/heart_disease no distinguishing fact -> log-loss rec. Rule gap: horizon-day death counted differently by SUPPORT vs heart_failure; could be set once.

</details>
