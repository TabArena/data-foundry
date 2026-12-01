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

**Assessment (AI, 2026-11-30):** applied issues 2, 4 and 5: log loss from context (counted then as the fourth such case for the later rule refinement; declared the fallback on 2026-12-01, review issue 11); the split's limitation in `splits_comment` and the summary; the content join of the validation release (1,824 patients, 38 features; 5 unplaceable patients dropped, 4 of them died); TP-4 after the join 11.0-13.2% below the clinicians' levels (30 of 30). Issues 1 and 3 answered (a 72-hour landmark as option D; three bands recommended), still open.

CC (2026-11-30, Andrej): the prediction is made at a 72-hour landmark, for patients alive on day 3 (review issue 1, option D), and the target is the survival band, days, weeks or months (issue 3, option C).

CC (2026-11-30, Andrej): the declared split (random patients, stratified, 3 x 3, both forced tags) is checked and kept.

CC (2026-11-30, Andrej): the declared metric (log loss from context over the three bands) is checked and kept.

CC (2026-11-30, Andrej): verdict ship; every review issue resolved, the split and the metric checked.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: LEAK-10 (keep the blood results, missing for 210 patients who die sooner and drawn up to 72 hours after entry, with a late-pull note: the traceable part shows no gain, flag +0.0004 ROC AUC, indicators +0.0144 log loss, while dropping the bloods costs 0.014 log loss and 0.016-0.024 ROC AUC; SUPPORT's drops are the precedent against), MET-8 and MET-11 (log loss from the context over the ROC AUC fallback, as for gusto_i_mi_mortality and heart_disease); for the curator: issues 1-4. Applied without a decision: three impossible LDH values (1.3, 3.1, 3.2 U/L), their FPN survival and a white count of 0 set missing (CLEAN-11); the blood-gap note rewritten under LEAK-10's late-pull clause with the measured sizes and the `Class-dependent Recording` marker added; the log-loss test of TP-4 in the notes (logistic regression 7.7-10.5% below the clinician's level rates, 29 of 30 splits); `use_case` names a service like those in the study (USE-1); the group basis gives the site overlap (SPLIT-35); `fit_reason` and `known` name the missing age, sex and primary site, the doctor's-else-nurse's estimate and its 0-90 scale (USE-8); text fixes (follow-up at least 90 days, ID 1754 a hospital team's patient, the actor as the difference from 2_month_survival_rate_prediction); record: the 2021 data DOI and paper first in `source_links`, the column named as time from diagnosis to terminal disease, `problem_type` filled. Priority 3: gap 0, use case 0, source +, shape +, risk 0 (use case 0: the papers name uses only in general and the correction framing is ours; risk 0: issue 1's late bloods were measured without a traceable gain and the recommendation is to ship).

CC (2026-12-01, Lennart): the prediction point moves from day 3 to day 4 after study entry, for patients alive on day 4, so no kept patient can be dead at it (review issue 6, option B; changes Andrej's decision of 2026-11-30 on issue 1).

CC (2026-12-01, Lennart): no request to the data owner; the forced random split stays (issue 7, option A, as Andrej decided on 2026-11-30 on issue 4), stated clearly since no marker fits (`Available on Request` is for data not in hand, `Data Requested` for a pending request). Site, recruitment date, age, sex and primary site are held by the PiPS2 group at UCL (doi:10.5522/04/13726900) and were not requested; the score stands for new patients of the 27 services, and a release keyed by Subject ID would allow a grouped or dated split.

CC (2026-12-01, Lennart): the join places raw IDs 828, 909 and 449 by two more rules (identical values on both release rows of a shared key; a single-field near match with no other row within 10 fields); 406 / 512 stay dropped for now (issue 8, option B; changes Andrej's decision of 2026-11-30 on issue 5).

CC (2026-12-01, Lennart): the agreed corrections of the second round are applied (issue 10, option B).

CC (2026-12-01, Lennart): log loss is declared the multiclass fallback, the same score (issue 11, option B; changes Andrej's decision of 2026-11-30 on issue 2).

CC (2026-12-01, Lennart): the declared split (random patients, stratified, 3 folds x 10 repeats, both forced tags) is checked, as Andrej decided on 2026-11-30; that line's "3 x 3" is 10 x 3 (issue 10, row 9).

**Assessment (AI, 2026-12-01):** applied issues 6, 7, 8, 10 and 11; issue 8's pair 406 / 512 and issue 9 wait for the curator. Rows: 1,720 patients alive on day 4 (from 1,748), bands 294 / 601 / 825 (from 323 / 600 / 825); 107 early deaths removed (13 on day 0, 31 on day 3); the join places 1,831 of 1,833 (1,828 one to one, 828 and 909 on two identical release rows, 449 on a 24-of-25 near match whose next nearest row differs in 10 fields; the release's bands agree with all three; 909 died on day 3 and leaves). TP-4 on the shipped splits, log loss: logistic regression C=0.03 0.757, C=0.3 0.771, C=1 0.777, LightGBM (200 trees, learning rate 0.03, 15 leaves) 0.794, against a logistic regression on the three clinician columns 0.830 (8.8%, 7.1%, 6.4%, 4.3% lower; ahead on 30, 28, 26 and 27 of 30) and the weeks levels' band shares 0.845; default LightGBM 0.972 (0 of 30); class shares 1.022. Without bloods: 153 kept, days band 38.6% against 15.0%; 79 score under 4 on the mental test, 72 score 4 or more, 2 unscored; a no-bloods flag changes logistic regression's log loss by +0.0002 (SE 0.0003, lower on 18 of 30). `dataset check` 0 errors, 0 warnings; leak probe: all features 0.790 macro AUC, no exact copy across the split, probe 23's "period" is the delirium symptom again; task probe: random forest beats the class shares on 30 of 30 splits (log loss 0.756 against 1.022), smallest test class 98; hidden-groups probe: no hits.

CC (2026-12-01, Lennart): the published scores get one reason: a score the clinician adds up as part of the bedside assessment stays (PaP, FPN, PPI), a fitted model's prediction does not (PiPS-A and PiPS-B, CLEAN-6, as gossis and SUPPORT); no data change (review issue 9, option B; changes Andrej's reason of 2026-11-30 on issue 5, "no gain").

CC (2026-12-01, Lennart): the pair 406 / 512, which the join cannot place, comes back with `on_anticancer_treatment` and `agreed_survival_estimate` missing, as other missing secondary inputs stay missing (USE-7; review issue 12, option B; changes Andrej's decision of 2026-11-30 on issue 5 to drop the unplaceable patients).

**Assessment (AI, 2026-12-01):** after issue 12: 1,722 rows, bands 296 / 601 / 825; PaP missing 181, FPN 329; 155 without bloods (days band 39.4% against 15.0%), a no-bloods flag changes logistic regression's log loss by +0.0010 (SE 0.0005, lower on 12 of 30). TP-4 on the shipped splits, log loss: logistic regression C=0.03 0.757, C=0.3 0.771, C=1 0.775, LightGBM (200 trees, learning rate 0.03, 15 leaves) 0.791, against the clinician-only logistic regression 0.831 (8.9%, 7.3%, 6.7%, 4.8% lower; ahead on 30, 30, 29 and 28 of 30); default LightGBM 0.969 (0 of 30); class shares 1.023. `dataset check` 0 errors, 0 warnings; leak probe all features 0.797, no exact copy across the split; task probe: random forest beats the class shares on 30 of 30 splits, smallest test class 98.

CC (2026-12-01, Andrej): `fpn_survival_30d` is dropped: the Feliu Prognostic Nomogram is a regression fitted on another cohort, so its predicted 30-day survival is a fitted model's prediction, left out under the same reason as PiPS-A and PiPS-B; its five inputs (ECOG, albumin, LDH, lymphocytes, time from diagnosis to terminal disease) stay features. The PaP and PPI groups, bedside points scores, stay.

**Assessment (AI, 2026-12-01):** applied: `fpn_survival_30d` added to the dropped columns with the reason; the published-scores bullet, `known` and the target bullet rewritten; 1,722 rows, 37 features; `dataset check` 0 errors, 0 warnings; leak probe: no copies across splits; task probe: random forest beats the dummy on 30 of 30 splits (25.9% of its loss). In the first round the PaP, FPN and PPI together added nothing measurable (logistic regression ROC AUC -0.0008).

## Review

**Outcome:** added. Second round (2026-12-01): Lennart moved the landmark to day 4, placed three of the dropped patients, kept the split without a request to UCL and declared log loss the fallback, gave the published scores one reason (PiPS-A and PiPS-B out as fitted models' predictions) and brought back the pair 406 / 512 with the two joined inputs missing; nothing is open. 1,722 adults with incurable cancer newly referred to 27 palliative care services in England and Wales (PiPS2, 2016-2018), alive on day 4 after entry, each with the clinician's survival estimate and the findings at entry, predicting the survival band (days, weeks or months; 296 / 601 / 825), random split, log loss; the AI recommends shipping it. The fixes the first-round panel agreed on (the impossible labs, the blood-gap note and marker, the text and use-case wording, the overlap clause) are applied, and Andrej settled issues 1 to 5 on 2026-11-30 (the 72-hour landmark, log loss, three bands, the forced split without a request, the join of the validation release). Verdict: ship after changes. Validity: the selection rules hold (CC0, anonymised); USE-1 holds with an approximate fit (USE-8: the correction framing is ours, age, sex and primary site are not in the file, the estimate is the doctor's else the nurse's); USE-6 and LEAK-37 hold (the clinician's estimate is the input the model corrects; PaP, FPN and PPI are published scores computed from entry data, LEAK-27 does not apply); LEAK-10 triggered by the blood gap and bloods drawn up to 72 hours after entry, settled by the landmark (issue 1), the bloods and the `Class-dependent Recording` marker kept; SPLIT-35 and SPLIT-36 hold (leaf L-PLACE.random, both forced tags, the overlap clause added). Value: TP-4 holds on the three bands (logistic regression 7.7% to 9.1% below a logistic regression on the clinician's columns alone, ahead on 29 or 30 of 30 splits, second round). Quality: CLEAN-11 triggered and fixed (three impossible LDH values, their FPN, and a white count of 0 set missing). Weighed: size neutral, source a plus, gap neutral, approximate use case a minus. Second round (2026-12-01): issues 6 to 12 are settled.

**Main points:** Keep the bloods with the late-pull note (issue 1); score log loss instead of ROC AUC (issue 2); keep death within 30 days as the target (issue 3); sign off the forced random split and decide whether to ask UCL for site, dates, age, sex and primary site (issue 4); add the treatment flag and the agreed estimate from the third release (issue 5). Second round (2026-12-01, for Lennart): issues 6 to 12 (landmark day 3 or day 4, the UCL request, place the three dropped patients, one reason for the published scores, the agreed corrections, the metric's origin, the pair 406 / 512).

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

6. **Move the landmark from day 3 to day 4, keep day 3 with the claim reworded, or go back to predicting at entry?**

   * **Problem:**
     - The survival days come from NHS death dates, so they count calendar days, and a patient whose death falls on day 3 died somewhere between about 48 and 96 hours after entry.
     - So up to 30 kept patients (19 with bloods) may already be dead at the 72-hour prediction point, and the claim that every counted blood result precedes the prediction point holds only to the day.
     - SUPPORT, the sibling both sides cite, keeps only patients alive after day 3, which here means a landmark at day 4.
   * **Reopens:** Issue 1, settled by Andrej on 2026-11-30 as option D (a 72-hour landmark, patients alive on day 3).
   * **Background:** The landmark is the prediction point Andrej chose in issue 1: patients alive on day 3 after entry, scored from then on, so that every blood value drawn within 72 hours is known. A date difference of 4 or more days means at least 72 hours passed, so day 4 is the first landmark that clears the 72-hour blood window for sure. The sources state that window only for patients without capacity; for patients with capacity the protocol says the data were collected "at a single time point". So the 72-hour exposure concerns the patients without capacity; for the others the bloods were taken at the study visit. The second round counted 30 rows exposed, not the 31 or 19 quoted in this round's earlier reports: 31 included a patient without a clinician's estimate (already dropped), and the 11 of the 30 without bloods count too, since a death before routine bloods could have caused their gap.
   * **Effect on the task:** Under day 3 a few rows may be patients who are dead at the moment the model predicts, a row no team would score; under day 4 those 30 deaths leave the days band, and the band starts on day 4 instead of day 3. Going back to entry brings back the 76 early deaths, the patients a team most needs to spot, and with them the blood values that may postdate entry.
   * **Experiments:** the mediator's day-4 run on the same 30 splits (3 folds x 10); log loss, lower is better; LR is logistic regression on all features, median imputation, scaled; LightGBM 200 trees, learning rate 0.03, 15 leaves; "clinician-only LR" is a logistic regression on the three clinician columns only.

     | Variant | Rows | Smallest test class | LR C=0.03 | LR C=0.3 | LightGBM | Clinician weeks rates | Clinician-only LR | Prior |
     |---|---|---|---|---|---|---|---|---|
     | Recorded when issue 3 was resolved (day 3; settings not named) | 1,748 | 107 | | 0.771 (C not named) | 0.759 | 0.847 | | |
     | Day 3, shipped splits (this round) | 1,748 | 107 | 0.7559 | 0.7675 | 0.7916 | 0.8457 | 0.8316 | 1.0334 |
     | Day 4, shipped splits minus the 30 | 1,718 | 92 | 0.7564 | 0.7686 | 0.7947 | 0.8469 | 0.8323 | 1.0214 |
     | Day 4, new 10 x 3 splits (what would ship) | 1,718 | 97 | 0.7599 | 0.7749 | 0.7919 | 0.8483 | 0.8331 | 1.0213 |

     The margin over the clinician-only LR barely moves (log loss lower by, splits ahead of 30):

     | Model | Day 3 | Day 4, new splits |
     |---|---|---|
     | LR C=0.03 | 9.1%, 30 | 8.8%, 30 |
     | LR C=0.3 | 7.7%, 29 | 7.0%, 29 |
     | LightGBM | 4.8%, 28 | 4.9%, 29 |

     A paired test scores the same 1,718 rows with and without the 30 in training; the change in log loss when they are dropped (every value checked against the run's output):

     | Model | Mean change | Range | Day 4 better on |
     |---|---|---|---|
     | LR C=0.03 | +0.0006 | -0.0021 to +0.0043 | 14 of 30 |
     | LR C=0.3 | +0.0012 | -0.0028 to +0.0064 | 10 of 30 |
     | LightGBM | +0.0033 | -0.0138 to +0.0258 | 10 of 30 |
     | Clinician-only LR | 0.0000 | -0.0057 to +0.0037 | 14 of 30 |

     Under day 4 the bands are 293 / 600 / 825. Day 4 costs 30 rows and nothing measurable in score or margin; the 30 rows give the models no traceable gain either. The no-bloods flag on the shipped day-3 task changes log loss by +0.0001 (no gain on average), though it is lower on 18 of 30 splits (column audit).
   * **Consistency:** `2_month_survival_rate_prediction` (SUPPORT) predicts at study day 3 and drops the patients who died on day 3 itself because "they are dead at the prediction point"[^i6support]; on the same facts that is day 4 here. This round's precedent check called day 3 consistent with SUPPORT without checking where SUPPORT cuts.
   * **Panel:** the devil's advocate found the date granularity and offered day 4 or a reworded claim; the advocate prefers day 3 reworded (at most 30 rows, no traceable gain, no rows lost), the critic day 4 (a row dead at the prediction point breaks a mandatory rule whatever its gain, and rewording documents the breach without fixing it); the critic withdrew going back to entry, which no panelist now argues for; the mediator recommends day 4 by rank, since a mandatory rule outweighs a 30-row size factor[^i6rules].
   * **Reflection:** the decision is weakened on precision, not on substance: nobody asked about the date granularity, and the answer that offered D treated day counts as hours divided by 24.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Day 3 (implemented), the claim reworded "to the day" | 1,748 rows, bands 323 / 600 / 825; the notes say the blood window is cleared to the day, not by the hour | no rows lost; the traceable gain of the 30 rows is nil | up to 30 rows may be dead at the prediction point; departs from SUPPORT's cut on the same facts |
     | B | Day 4 | patients alive on day 4; 1,718 rows, bands 293 / 600 / 825; new 10 x 3 splits | no row dead at the prediction point; follows SUPPORT; score and margin unchanged | 30 more early deaths leave; smallest test class 97 instead of 107 |
     | C | Back to entry (issue 1's A) | all patients from entry, the 76 early deaths back, bloods with the late-value note | the referral moment the practitioner names; no early deaths removed | brings back 33 patients with bloods who died within 72 hours, whose values may postdate entry; relies on a case-by-case exception the landmark avoided |

   * **Recommendation:** B: a row that may be dead at the prediction point breaks the rule that no input comes from after the prediction point, SUPPORT made the same call on the same facts, and the measured cost is nil; write into the note that the 72-hour window is stated only for patients without capacity. **Decision:** A, B or C?

   **Notes for the AI:** On B: set `LANDMARK_DAYS = 4`, rename the first band in `BAND_LEVELS` to `days (4-13)`, regenerate the splits, and update every count (1,718 rows; 293 / 600 / 825; the early deaths removed become 106, of them 13 on day 0) in `row`, `predicted`, the prediction point bullet, the target bullet, the TP-4 bullet and the README; the bloods bullet says the 72-hour window is stated for patients without capacity and the data were collected "at a single time point"; re-run `dataset check`, the leak and task probes and the TP-4 comparison against the clinician-only LR. On A: change "every blood result counted precedes the prediction point" in `fit_reason`, the notes and the README to "to the day" and name the up to 30 day-3 deaths and the difference from SUPPORT. On C: remove the landmark filter in `_clean`, set the first band to `days (0-13)`, put the use case back at referral (issue 10, row 1 then reverts), restore issue 1's A note under the clause for values read at a later pull with the measured sizes, recount and re-run the same checks. Add a `CC` line in each case. Evidence: the mediator's day-4 script in the second-round run folder (variants A to D).

   [^i6support]: `2_month_survival_rate_prediction` (Lennart, 2026-10-12 and 2026-10-20): predicts at study day 3, keeps patients alive after day 3, the outcome counted from entry.
   [^i6rules]: **USE-3** (Must): "Name the prediction point: when the model is used and what is known then. A value that did not exist at that point is a leak". **LEAK-10** (Must): "A feature holds only what existed at the prediction point"; the clause for values read at a later pull is a case-by-case call, never a default. **LEAK-7** (Should): prefer a fix in the definition. **LEAK-22** (Must): "When the cohort holds rows that cannot have the outcome, follow the paper's cohort" (does not fire: the early deaths are removed because they precede the prediction point).

   **Lennart (2026-12-01, B):** Option B: Day 4.

   **Resolved (2026-12-01, Lennart):** B: `LANDMARK_DAYS = 4` and the first band `days (4-13)`; with issue 8's placements (909 died on day 3 and leaves with the landmark) the task holds 1,720 patients, bands 294 / 601 / 825, and the 107 patients who died on days 0-3 leave (13 on day 0, 31 on day 3). The notes say the days are calendar days, so day 4 is the first at least 72 hours after entry, and that the 72-hour window is stated for patients without capacity while the others' data were collected "at a single time point". On the shipped splits logistic regression (C=0.03) scores 0.757 log loss against 0.830 for the clinician-only fit (8.8% lower, 30 of 30); smallest test class 98. `dataset check` 0 errors, 0 warnings; leak and task probes clean.

7. **Send the request to UCL for site, recruitment date, age, sex and primary site?**

   * **Problem:**
     - The forced random split was signed off without a request to the data owner, on a measurement that holding out one kind of service moves ROC AUC by only -0.02 to +0.04.
     - That measurement was one repeat on the old binary 30-day task, before the landmark, the join and the switch to three bands and log loss.
     - On the shipped task in log loss, holding out a setting costs up to 16%, so the optimism the random split leaves is real for calibration, which the metric scores.
   * **Reopens:** Issue 4, settled by Andrej on 2026-11-30 as option A (the forced random split, no request now), against the AI's recommended B.
   * **Background:** The 27 sites and the recruitment dates are not in the file, and the IDs carry no site: contiguous blocks of about 68 IDs within a setting, used as pseudo-sites, score the same as random splits (LR 0.7605 against 0.7627, split audit). The three settings are kinds of service, not places, so holding one out is a stand-in for a new site, not a test of one. The split itself stays whatever the answer: it is the only one the file allows.
   * **Effect on the task:** The score stands for new patients of the 27 services; a model sent to a new service would face a shift in case mix that the score does not show. A release with sites or dates would allow a grouped or dated split and add age, sex and primary site, inputs every team holds.
   * **Experiments:** recorded (issue 4) against this round, both holding out one setting.

     | Held-out setting | Recorded: LR ROC AUC, held out / random | Devil's advocate: LightGBM log loss, held out / random, change | Split audit: LR log loss, held out / random | Split audit: LightGBM log loss, held out / random | Split audit: clinician levels, held out / random |
     |---|---|---|---|---|---|
     | Community teams | 0.890 / 0.864 | 0.488 / 0.420, +16% | 0.465 / 0.416 | 0.482 / 0.422 | 0.667 / 0.582 |
     | Hospital teams | 0.802 / 0.760 | 0.936 / 0.892, +5% | 0.968 / 0.975 | 0.906 / 0.874 | 0.952 / 0.949 |
     | Inpatient units | 0.802 / 0.819 | 1.145 / 1.014, +13% | 0.948 / 0.932 | 1.017 / 0.954 | 1.050 / 0.983 |

     Recorded: one repeat, binary 30-day target. Devil's advocate: the shipped task, the same patients scored with their setting left out and out of fold under the shipped splits with the training side cut to the same size, LightGBM 200 trees, 7 leaves. Split audit: LR C=0.1, LightGBM 200 trees, 8 leaves, both arms on the same random half of the setting's rows, 10 halves. Lower is better for log loss. LightGBM stays below the clinician's levels in every held-out setting; logistic regression does not on the hospital teams (0.968 against 0.952 in the split audit).
   * **Consistency:** No precedent makes a request a condition for shipping: the two other definitions on this split leaf, `deafness_gene_carrier_hearing_loss` and `pheochromocytoma_paraganglioma_metastasis`, shipped without one[^i7prec]. Sending a request beside shipping, without a hold, does not depart from them.
   * **Panel:** the devil's advocate found the measurement stale and the shift real; the advocate holds that no precedent asks for a request and LightGBM beats the clinician's levels in every held-out setting (logistic regression not on the hospital teams); the critic and the domain practitioner ask for the request, since it closes the two largest gaps the practitioner names; both sides ended recommending the request without a hold, and the mediator agrees[^i7rules].
   * **Reflection:** the weighing tips back to the AI's original recommendation because its counter-evidence went stale: issues 1, 3 and 5 and the metric change came after the measurement, and no step re-ran it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No request (implemented) | the forced random split with its limitation; `splits_comment` names the request as a later step | matches the leaf's other definitions; no work for a person now | an optimism now measured as real for the kind of service stays unaddressed |
     | B | Send the request, no hold | as A now; a person sends UCL a request keyed by `Subject ID`, recorded in a `CC` line | cheap; could allow a grouped or dated split and add age, sex and primary site | an answer may not come; a release needs a rebuild |

   * **Recommendation:** B, not a hold: the split ships as the file allows, and the request costs little now that the limitation it would test is shown to be real. **Decision:** A or B?

   **Notes for the AI:** On B: draft the request to the UCL Research Data Repository contact of doi:10.5522/04/13726900 (the PiPS2 group) for site ID, recruitment date, age, sex and primary site, keyed by `Subject ID`; only a person can send it; record it in a `CC` line. Whatever the decision, issue 10 row 4 restates `group_basis` in log loss. On a release: sites give leaf L-PLACE.groups (3 x 3 grouped folds), dates give windows over Aug 2016 - Apr 2018.

   [^i7prec]: `deafness_gene_carrier_hearing_loss` and `pheochromocytoma_paraganglioma_metastasis` (Lennart, 2026-11-29): leaf L-PLACE.random, both forced tags, no request to the data owner.
   [^i7rules]: **SPLIT-35** (Should): when the use case holds out a group the data cannot key, the split is random with `ForcedIIDFromGrouped`, and the group basis names the group and the overlap left, measured.

   **Lennart (2026-12-01, A):** but mention this clearly, also with a tag we might have for it?, in the curation record.

   **Resolved (2026-12-01, Lennart):** A: no request; the forced random split stays. No marker fits: `Available on Request` means the task's data is not in hand yet (Andrej, 2026-10-30) and `Data Requested` that a request is pending, while here the data is in hand and nothing was requested. So `splits_comment`, `fit_reason` and a sentence in the record's comments state it: site, recruitment date, age, sex and primary site are held by the PiPS2 group at UCL (doi:10.5522/04/13726900) and were not requested; the score stands for new patients of the 27 services, and a release keyed by `Subject ID` would allow a grouped or dated split. `group_basis` now gives the shift in log loss (issue 10, row 4).

8. **Place the three patients the join dropped although they can be placed?**

   * **Problem:**
     - The join dropped five patients as sharing every key value with another patient, but that holds only for two pairs, and only one pair is truly ambiguous.
     - Patients 828 and 909 map to two release rows with identical values (agreed estimate "Days", no treatment), so both can take those values without choosing a row, and patient 449 matches one release row on 24 of 25 values (alkaline phosphatase 1067 against 4067, a typo in one file).
     - All three died, two in the days band, so the drop is by inputs but falls on deaths.
   * **Reopens:** Issue 5, settled by Andrej on 2026-11-30 as option B (add treatment and the agreed estimate, dropping the 5 patients who cannot be placed).
   * **Background:** The join matches the two releases on the ten bloods, pulse and 14 coded findings. 1,828 patients match one to one, not the 1,826 stated; 2 of the 1,828 (raw IDs 54 and 314) lack the agreed estimate and are already dropped for lacking the clinician's estimate. The pair 406 / 512 stays unplaceable: its two release rows differ (Weeks against Days). The next nearest release row to 449 differs on 10 of 25 values, so its near match is unique.
   * **Effect on the task:** Three more deaths in the data, two of them in the days band of 323; nothing measurable for the score. The text that says why they were dropped is wrong either way and is fixed in issue 10.
   * **Experiments:** the join checked by the claim audit and the devil's advocate.

     | Count | Recorded (issue 5) | This round |
     |---|---|---|
     | Patients matched one to one | 1,826 | 1,828 |
     | Unplaced, sharing every key value | 5 | 4 (two pairs) |
     | Unplaced, near match on 24 of 25 values | 0 | 1 (ID 449) |
     | Placeable without a choice | 0 | 3 (828, 909, 449) |
     | Band agreement, linked patients without bloods | "every patient" | 1.000 against 0.397 under permutation (claim audit) |

   * **Consistency:** The join follows the SUPPORT link to its ICPSR release in method (a key from shared values, the outcome as the independent check)[^i8prec]; placing a patient whose two candidate rows carry the same values takes no guess and keeps that method. All five patients have the clinician's estimate, the input the task acts on, so dropping them for a missing treatment flag and agreed estimate departs from the rule that other inputs stay missing[^i8use7], with no fact that sets them apart: A departs for all five, B for the pair 406 / 512, C and D follow it.
   * **Panel:** the claim audit, the devil's advocate and the precedent check each found the misplaced reason; the advocate and the critic agree the text is wrong and call placing the three optional; the mediator recommends placing them as a cheap repair from the origin that takes no guess[^i8rules].
   * **Reflection:** the decision to drop rested on misread evidence: the patients with a duplicate key and the one not found at all were counted together as "share every key value".
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the five dropped, fix the text (implemented) | 1,748 rows; the reason rewritten (two duplicate pairs, one near match) | no change to the join code | three placeable deaths stay out |
     | B | Place 828, 909 and 449 | a near-match rule for 449 and the shared values for the pair 828 / 909; 406 / 512 stay dropped | repairs the data from the origin without a guess; keeps three deaths | a second matching rule in the join; 406 / 512 still dropped for a missing secondary input |
     | C | Keep all five, joined columns missing | the five back with treatment and the agreed estimate missing (fewer if any died before the landmark) | follows the rule that other inputs stay missing; no matching rule | five missing values, four of them deaths; three of them could have been placed |
     | D | B, and 406 / 512 kept with the joined columns missing | three placed, the ambiguous pair back with the two joined columns missing | repairs what can be repaired and keeps every patient, as the rule on missing inputs asks | a second matching rule in the join |

   * **Recommendation:** B, the mediator's: the repair is cheap and takes no guess; the stakes are low. D extends it to the ambiguous pair and so follows the rule on missing inputs fully; the mediator did not weigh that rule. **Decision:** A, B, C or D?

   **Notes for the AI:** On B: in the join, (1) for a key that maps to several release rows, take the joined values when `therapies_excl` and `mdt_3categories` are equal on all of them (places 828 and 909); (2) for an unmatched patient, accept a release row that agrees on all key fields but one when it is the only such row and no other row comes within 10 fields (places 449, ALP differing); name both rules in the join bullet with the patients they place. On C: keep the five unmatched patients with `on_anticancer_treatment` and `agreed_survival_estimate` missing, no new matching rule. On D: B's two rules, and keep 406 and 512 with the two joined columns missing. Recount the rows and bands (with the landmark of issue 6), re-run `dataset check` and the leak and task probes, and add a `CC` line. On A: only issue 10's join text.

   [^i8prec]: `2_month_survival_rate_prediction` (Lennart, 2026-10-12, built by Andrej 2026-11-23): support2 linked to the ICPSR release on content.
   [^i8rules]: **PROV-13** (Must): "When a release is damaged [...], check whether the origin has the clean data before keeping the damage or retiring the dataset, and repair or rebuild from the origin when it has them."
   [^i8use7]: **USE-7** (Must): "A row that lacks the input the prediction acts on is no task row: drop it rather than keep it as missing. Missing values of the other inputs stay missing."

   **Lennart (2026-12-01, B):** Option B: Place 828, 909 and 449; 406 / 512 stay dropped for now.

   **Resolved (2026-12-01, Lennart):** B applied; the pair 406 / 512 is asked in issue 12. The join has two more rules: a key both releases hold twice places both patients when both release rows hold the same values (828 and 909: agreed estimate days, no treatment), and a patient whose key the release lacks takes the one release row that differs in a single key field when every other row differs in 10 or more (449: alkaline phosphatase 1067 against 4067; next nearest 10 fields). The release's survival bands agree with all three. 909 died on day 3 and leaves with issue 6's landmark; 828 (days band) and 449 (weeks band) are kept: 1,720 rows.

9. **Give the published scores one reason: why PiPS-A and PiPS-B stay out while PaP, FPN and PPI stay in?**

   * **Problem:**
     - PiPS-A and PiPS-B are left out of the join for "no gain", while PaP, FPN and PPI stay in as published scores the team has, with no measured gain either.
     - The two reasons cannot both hold, so the notes need one reason that covers all five scores.
   * **Reopens:** Issue 5, settled by Andrej on 2026-11-30 as option B (option C, adding the PiPS scores, was not taken).
   * **Background:** All five are published models fitted on other cohorts and computed from entry findings and bloods, so all are known at the prediction point and none is a leak. The choice is about which reason the notes give, and whether that reason brings PiPS-A and PiPS-B in.
   * **Effect on the task:** None measurable either way; the scores repeat information the model already has.
   * **Experiments:** recorded numbers, not re-run this round.

     | Scores | Test | Result | Source |
     |---|---|---|---|
     | PiPS-A and PiPS-B added | log loss wins against the features without them, LR / LightGBM | 15 / 12 of 30 | issue 5 |
     | PaP, FPN and PPI | ROC AUC change from the derived scores, binary 30-day task before the landmark | -0.0008 | first-round mediator |

   * **Consistency:** Published prognostic scores known at entry are kept elsewhere as published scores[^i9use6]; no precedent drops one for lack of gain.
   * **Panel:** the column audit raised it; the advocate would use one reason, published scores the team has at entry, under which PiPS-A and PiPS-B could come back; the critic asks only for one reason; the mediator recommends keeping them out with a changed reason.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the two reasons (implemented) | PiPS-A and PiPS-B out for "no gain", PaP, FPN and PPI in as published scores | no change | the notes contradict themselves |
     | B | Keep PiPS-A and PiPS-B out, one new reason | the notes give one reason, for example that the shipped scores are those named in routine use | no change to the data; the notes agree | the reason must be sourced |
     | C | Add PiPS-A and PiPS-B | four score columns from the validation release, under "published scores the team has" | one reason for all five; completes the published scores | no gain; the scores need the bloods |

   * **Recommendation:** B: no score is at stake, and one stated reason fixes the contradiction. **Decision:** A, B or C?

   **Notes for the AI:** On B: rewrite the dropped-column reason of the PiPS scores and the scores bullet to one reason (cite a source for routine use, or say the PaP, FPN and PPI were the scores of the main release while PiPS-A and PiPS-B come from the second one); no data change. On C: add the PiPS-A and PiPS-B columns of the validation release as features through the existing join, type them as published (ordinal categories or probabilities), update the scores bullet and the counts, and re-run `dataset check` and the task probe. Add a `CC` line.

   [^i9use6]: **USE-6** (Must): anything known at the prediction point is a legitimate input.

   **Lennart (2026-12-01, discuss):** I see that keeping all of them make sense as that is what we have, no gain is not an argument here. What reasons would otherwise speak againt these currenlty dropped cases?

   **Answer (AI, 2026-12-01):**

   * **Asked:** whether anything besides "no gain" speaks against adding PiPS-A and PiPS-B.
   * **Yes, a rule:** features built from another model's scores are barred[^i9aclean6]. `gossis_icu_hospital_mortality` dropped APACHE IVa's two death probabilities under it (Andrej, 2026-11-11); `2_month_survival_rate_prediction` dropped SUPPORT's `surv2m`, `surv6m`, `sps` and `aps` as outputs of earlier models (`aps` is the APACHE III physiology score, a points score, dropped with them); `sdss_dr17_star_galaxy_quasar` kept the imaging pipeline's object type because it is a rule on two magnitudes, not fitted (Andrej, 2026-11-25).
   * **PiPS-A and PiPS-B:** logistic models fitted on the PiPS1 cohort, released as 14- and 56-day log odds and as days / weeks / months, the target's own bands. PiPS-A is missing for 31 of the 1,833 patients, PiPS-B for 349 (all 211 without any blood value among them). They are fixed functions of inputs the file already has.
   * **PaP, FPN and PPI:** the same rule bears on PaP and FPN (points scores derived by regression) and less on PPI (a points rule). The line the precedents draw runs between a score the clinician adds up at the bedside as part of the assessment and a fitted model's prediction. The issue's consistency line ("no precedent drops one") is wrong, and this answer corrects it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Two reasons, as now (implemented) | PiPS-A and PiPS-B out for "no gain"; PaP, FPN and PPI in as published scores | no change | the notes contradict themselves; "no gain" is no reason to leave out what the team has |
     | B | PiPS-A and PiPS-B out, PaP, FPN and PPI in, one reason | bedside points scores in, fitted models' predictions out, with a source for the bedside use | one reason that follows the rule and the precedents; keeps the scores the team adds up | the bedside use needs a source; PaP and FPN were also derived by regression, so the line needs stating with care |
     | C | All five in | PiPS-A and PiPS-B added as four columns, with the fact that sets them apart from gossis and SUPPORT: published, fitted on another cohort, computable at referral | every published score the team could have; one reason | departs from the rule and both precedents unless that fact is accepted; PiPS-B is missing for every patient without bloods |
     | D | All five out | PaP, FPN and PPI dropped too, as gossis and SUPPORT dropped theirs | follows the rule and both precedents strictly | drops scores the team uses at the bedside; PPI is a points rule on columns the file keeps |

   * **Recommendation:** B: one reason that follows the rule and the precedents without dropping the bedside scores the team uses. **Decision:** A, B, C or D?

   [^i9aclean6]: **CLEAN-6** (Must): "Never build features from the labels (target or mean encodings, label-based counts), learned embeddings or another model's scores."

   **Lennart (2026-12-01, B):** Reply (B): PiPS-A and PiPS-B out, PaP, FPN and PPI in, one reason.

   **Resolved (2026-12-01, Lennart):** B: the notes give one reason for the published scores: a score the clinician adds up as part of the bedside assessment stays (PaP, FPN, PPI), a fitted model's prediction does not (PiPS-A and PiPS-B, as gossis dropped APACHE IVa's probabilities and SUPPORT its `surv2m`, `surv6m` and `sps`); "no gain" is no longer the reason. SUPPORT's `aps`, a points score it also dropped, is set apart in the notes: SUPPORT's documentation advises against it, and study staff computed it from day-3 physiology as an input of SUPPORT's own model, not the treating clinician as part of the assessment. The notes cite no source for the bedside use of PaP, FPN and PPI, since none was found in this round; the line rests on how each score is computed. No data change.

10. **Apply the agreed corrections?**

    * **Problem:**
      - The second round found text, counts and labels that are stale or wrong, which the advocate and the critic both agreed to fix with no decision on the task.
      - None changes a row, a column or the score.
    * **Background:** The rows, each with the report that found it.

      | # | Correction | Source |
      |---|---|---|
      | 1 | `question`, `use_case` and `fit_reason` describe a day-3 review of patients still alive: the clinician's and the agreed estimates are from entry and not refreshed, and the earliest deaths are outside the task | critic, advocate rebuttal, mediator |
      | 2 | drop "eligibility for benefits" from `use_case`: the UK Special Rules turn on 6-12 months, which no band separates | domain practitioner |
      | 3 | the metric's reason adds a line that log loss gives no credit for a near miss on the ordered bands (the origin is issue 11) | domain practitioner, critic |
      | 4 | `group_basis` restated on the shipped task in log loss (holding out a setting costs -0.007 to +0.063, or +5% to +16%), LightGBM still ahead of the clinician's levels in every setting, logistic regression not on the hospital teams; `splits_comment` cites the forced step through `L-FORCED.random` | split audit, devil's advocate |
      | 5 | the notes' bullet on the gain over the clinician names the fitted clinician-only LR (0.83) as the strongest baseline with a margin of 5.5-9%, the configuration behind 0.759, and that default LightGBM (0.976) loses to the clinicians on 1,165 training rows | claim audit, task gamer |
      | 6 | the blood-gap note on the shipped rows (164 without bloods; days band 42.1% against 16.0%); AMTS under 4 stands in for capacity and about 36% of the gap are patients with capacity; the 72-hour window is stated only for patients without capacity | column audit, precedent check |
      | 7 | input descriptions: `clinician_survival_30d` floored to tens with 100 put into 90 (0 means 0-9%); `agreed_survival_estimate` is `mdt_3categories`, with a fallback for about 20 patients; AMTS "under 4" includes patients without capacity; `fit_reason` names the PaP as the precedent for correcting a clinician's estimate | column audit, domain practitioner |
      | 8 | 12 rows have lymphocytes + neutrophils above the white count, not 11; name kept row 1678 (lymphocytes = neutrophils = 68.51) in the note | claim audit, column audit |
      | 9 | stale text: treatment Yes 227 (not 230); PaP missing 189 and FPN 339 (not 238 and 399); join 1,828 one to one, 449 a near match, `setting` a key and not a check; "Not read" names the 2022 release; "3 x 3" in the CC line and PR body is 10 x 3; `fit_reason` (83 words) trimmed under 70 so `dataset check` has no warning | claim audit, devil's advocate, precedent check, split audit |
      | 10 | regenerate the README (the new line that the score counts only from a model fitted on each split's training rows) | the second round's check |

    * **Effect on the task:** None on the rows or the score; the text then says what the task is.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | Leave as is (implemented) | no change | none found | the text contradicts the task and the data in ten places |
      | B | Apply all | rows 1-10 | the definition says what it does; both sides agreed | none found |
      | C | Apply all but named rows | rows 1-10 except those named in the note | the curator can hold a row back | the rows held back stay wrong |

    * **Recommendation:** B: every row was agreed by both sides and changes no decision. **Decision:** A, B or C (name the rows)?

    **Notes for the AI:** Row 1: rewrite `question`, `use_case` and `fit_reason` as a review on day 3 (or day 4, issue 6) of patients still alive; on issue 6 C the text goes back to referral instead. Row 2: remove "eligibility for benefits" from `use_case` and the use-case bullet. Row 3: add to the metric's reason that log loss gives no credit for a near miss on the ordered bands (whatever issue 11 decides). Row 4: `group_basis` with the split audit's and the devil's advocate's log-loss numbers; `splits_comment` adds `[ORDER.order]`, `[FORCED.test]`, `[FORCED.reason]`, `[FORCED.risk]`, `[FORCED.groups]` and `L-FORCED.random`, and the survivor follow-up check of the ID order (Spearman 0.07, 135 survivors). Row 5: the TP-4 bullet with the clinician-only LR 0.827, the margins 5.5% (C=1) to 9.1% (C=0.03), the LightGBM configuration, and default LightGBM 0.976. Row 6: the bloods bullet with the shipped counts and the AMTS stand-in, replacing "capacity is not in the file" in `fit_reason` and the notes. Row 7: the three descriptions in `known` and the notes; the PaP sentence in `fit_reason`. Row 8: the CLEAN bullet. Row 9: each count and sentence in the notes, the README, a corrected `CC` line for the split, and the trimmed `fit_reason`. Row 10: regenerate the README. Then `dataset check` (0 errors, 0 warnings) and the leak and task probes; one `CC` line for the batch.

    **Lennart (2026-12-01, B):** Option B: Apply all.

    **Resolved (2026-12-01, Lennart):** B: rows 1-10 applied, each checked against issues 6, 8 and 11 and written for day 4, the three join rules and the fallback. Row 1: `question`, `use_case` and `fit_reason` describe a day-4 review of patients still alive, the estimates from entry and not refreshed. Row 2: "eligibility for benefits" out. Row 3: the metric's reason says log loss scores the bands as unordered. Row 4: `group_basis` in log loss (-0.006 to +0.063, +5% to +16%), `splits_comment` cites `[ORDER.order]` to `[FORCED.groups]` and `L-FORCED.random`. Row 5: TP-4 measured again on the shipped task (table below); the settings behind the recorded 0.771 and 0.759 could not be found, so those figures are replaced. Row 6: 153 kept without bloods, days band 38.6% against 15.0%, the mental test as the capacity stand-in (72 of the 153 score 4 or more). Row 7: the 30-day probability floored to tens, the agreed estimate's fallback for about 20 patients, the mental test, the PaP as precedent in `fit_reason`. Row 8: 12 rows, raw ID 191 named. Row 9: treatment Yes 225, PaP missing 179, FPN 327 (on the 1,720 rows), the join text, the 2022 release named, a CC line correcting "3 x 3", `fit_reason` under 70 words. Row 10: README regenerated. `dataset check` 0 errors, 0 warnings.

    | Log loss, 30 shipped splits, 1,720 rows | Score | Below the clinician-only fit | Ahead on |
    |---|---|---|---|
    | Clinician-only logistic regression (three clinician columns) | 0.830 | | |
    | Band shares of the clinician's weeks levels | 0.845 | | |
    | Logistic regression, C=0.03 | 0.757 | 8.8% | 30 of 30 |
    | Logistic regression, C=0.3 | 0.771 | 7.1% | 28 of 30 |
    | Logistic regression, C=1 | 0.777 | 6.4% | 26 of 30 |
    | LightGBM, 200 trees, learning rate 0.03, 15 leaves | 0.794 | 4.3% | 27 of 30 |
    | LightGBM, default | 0.972 | -17.1% | 0 of 30 |
    | Class shares | 1.022 | | |

11. **Declare log loss as the fallback instead of from the context?**

    * **Problem:**
      - Andrej chose log loss from the context while the target was still death within 30 days, where the fallback was ROC AUC; the same day the target became three bands, and for a multiclass target log loss is already the fallback.
      - So "from the context" now names a choice that changes nothing in the score, and the record counts this dataset as a context case for the later refinement of the metric rules.
    * **Reopens:** Issue 2, settled by Andrej on 2026-11-30 as option B (log loss from the context).
    * **Background:** A metric's declared origin says why it was chosen: from the context when the default would score the wrong thing, the fallback when the source has no unique metric and the task makes none obvious[^i11met11]. The papers report several metrics side by side (C-statistics, percent correct, Brier and IPA), so there is no unique source metric. The 18 other multiclass definitions of the working copy, five of them ordinal, declare the fallback.
    * **Effect on the task:** None on the score; the label and the count of context cases change.
    * **Consistency:** `gusto_i_mi_mortality` and `heart_disease` took log loss from the context against a ROC AUC fallback on binary targets[^i11prec]; for a multiclass target no definition declares the fallback's own metric as from the context.
    * **Panel:** the claim audit and the precedent check found the label wrong; the advocate and the critic both concede it; the mediator lists it as a change with no decision, which this round turns into an issue because it changes Andrej's recorded choice.
    * **Reflection:** the decision was right for the binary target it was made on; the target changed the same day and the label was not revisited.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | From the context (implemented) | `Metric.from_context("log_loss", ...)` as now | Andrej's stated reason stays on the metric | the default already is log loss; counts this dataset as a context case for the rule refinement |
      | B | Fallback, the same score | `Metric.fallback("log_loss", ...)`, the source search and the absolute-probability reason kept | matches the 18 multiclass definitions; the count of context cases stays honest | none found |

    * **Recommendation:** B: the score is the same, and only the declared origin and the case count change. **Decision:** A or B?

    **Notes for the AI:** On B: `metric = Metric.fallback("log_loss", reason=...)` keeping the source search (C-statistics, percent correct, Brier and IPA, no unique metric) and the absolute-probability reason; in the record's Assessment, remove "the fourth such case"; re-run `dataset check`; add a `CC` line. On A: no change.

    [^i11met11]: **MET-11** (Must): "Every metric has one origin"; context: "the source defines no metric, but the task makes one obvious, so the default would score the wrong thing"; fallback: "the source defines no metric, or none the task would use in practice (MET-5, MET-6, MET-9), and the task makes none obvious; roc_auc, log_loss or rmse by problem type". **MET-8** (Should): "the fallback, `roc_auc` for binary and `log_loss` for multiclass tasks".
    [^i11prec]: `gusto_i_mi_mortality` (Andrej, 2026-11-25) and `heart_disease` (Lennart, 2026-11-29): log loss from the context against the ROC AUC fallback.

    **Lennart (2026-12-01, B):** Option B: Fallback, the same score.

    **Resolved (2026-12-01, Lennart):** B: `Metric.fallback(reason=...)`, keeping the source search and the absolute-probability reason, plus the line on unordered bands (issue 10, row 3); log loss and every score unchanged; the Assessment of 2026-11-30 no longer counts this dataset as a context case. `dataset check` 0 errors, 0 warnings (origin: fallback).

12. **Keep the pair 406 / 512 out, or bring it back with the two joined inputs missing?**


   * **Problem:**
     - B keeps 406 / 512 out though both have the clinician's estimate, the input the task acts on.
     - The rule on missing inputs keeps a missing secondary input missing[^i12use7], so B departs from it for the pair, unless an ambiguous join counts as an unplaced patient rather than a missing input.
   * **Consistency:** a consistency check of Lennart's mark on issue 8 (2026-12-01).
   * **Background:** The two patients share every key value, and the two release rows of that key differ (agreed estimate weeks against days, no treatment on both), so either patient may own either row. They died on days 5 and 7, both in the days band.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | The pair stays out (implemented) | 1,720 rows; the notes give the fact: a patient matching two release rows with different values is not known to be either patient's row | no row carries a value it may not own | two patients with the clinician's estimate leave; departs from the rule on missing inputs unless an ambiguous join is set apart from a missing input |
     | B | The pair comes back (issue 8's D) | 1,722 rows, bands 296 / 601 / 825; `on_anticancer_treatment` and `agreed_survival_estimate` missing for both | follows the rule on missing inputs; keeps every patient with an estimate | two missing values, both on early deaths |

   * **Recommendation:** B: that the two release rows differ explains why the two values are unknown, which is what a missing value is; it does not set the pair apart from another patient whose input is missing. **Decision:** A or B?

   [^i12use7]: **USE-7** (Must): "A row that lacks the input the prediction acts on is no task row: drop it rather than keep it as missing. Missing values of the other inputs stay missing."

   **Lennart (2026-12-01, B):** Option B: The pair comes back (issue 8's D).

   **Resolved (2026-12-01, Lennart):** B: `_clean` no longer drops patients the join cannot place; 406 and 512 are kept with `on_anticancer_treatment` and `agreed_survival_estimate` missing (both alive on day 4, both in the days band): 1,722 rows, bands 296 / 601 / 825. On the shipped splits logistic regression (C=0.03) scores 0.757 log loss against 0.831 for the clinician-only fit (8.9% lower, 30 of 30). `dataset check` 0 errors, 0 warnings; leak probe: all features 0.797, no exact copy across the split; task probe: random forest beats the class shares on 30 of 30 splits, smallest test class 98.

**Review panel:** ship after changes (second-round mediator, 2026-12-01). ship after changes (mediator). Claim audit: 2 claims refuted (text: follow-up minimum 90 days, not 115; ID 1754 a hospital team's patient; both fixed), 3 untested (the 72-hour blood window and capacity link, the recruitment dates, the timing of the estimate), the rest hold. Blind review: include with changes; main concern which clinician's estimate the columns hold (the doctor's, else the nurse's). Task gamer: no exploit; nothing beats the honest baseline beyond random-column noise. Debate: agreed on the impossible labs, the text fixes, the marker, the log-loss test of TP-4 (run: passes) and the split; disputed: LEAK-10, keep the blood results with a note (issue 1), and MET-8, log loss over ROC AUC (issue 2). Full tier: eleven agents and two rebuttal turns; the blind reviewer and the task gamer saw only their own materials.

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

<details><summary>Second round 2026-12-01: Mediator</summary>

**Mediator ruling: pips2_clinician_survival_predictions (second round, 2026-12-01, for Lennart)**

I read every report, both briefs, both rebuttals, the decisions, the record's review and `dataset.py`, and ran one experiment, the day-4 landmark.

**Recommendation**

```text
Verdict: ship after changes.
Validity: SEL holds (CC0, anonymised); USE-1 holds, fit approximate (USE-8); USE-3 triggered twice: the use_case and
  question text name referral while the task predicts on day 3 (fixed now, text), and the day-3 landmark keeps 30 rows
  that may already be dead at 72 h (issue 1, day 4 recommended); USE-6/LEAK-37 hold (join correct: 1.000 band
  agreement on the no-bloods links against 0.397 permuted; the agreed estimate is weaker than the clinician's);
  LEAK-10 holds for the bloods under the landmark (the no-bloods flag adds +0.0001 log loss, 18/30); LEAK-22 not
  triggered; SPLIT-35/36 hold (L-PLACE.random, both forced tags), group_basis restated (fixed now).
Value: TP-4 holds (LR beats a fitted clinician-only LR by 7.7-9.1%, 29-30/30; regularised LightGBM by 4.8%, 28/30);
  MET-2 holds (smallest test class 107); MET-11 triggered, origin context -> fallback (fixed now, same score).
Quality: CLEAN-14/USE-6 descriptions (30-day probability floored to tens, AMPES fallback, AMTS as the capacity
  stand-in), stale counts, join text (fixed now); 3 placeable patients dropped (issue 3).
Weighed: size -, source +, gap 0, approximate fit -, a multiclass clinical task +.
For the curator: issue 1 (landmark day 3 or day 4, or reopen A), issue 2 (send the UCL request), issues 3-4 (minor).
```

**Past decisions**

| # | Decision (Andrej, 2026-11-30) | Ruling | Why |
|---|---|---|---|
| 1 | D, a 72-hour landmark | stands in substance, weakened on precision → issue 1 | The landmark is the right fix, and SUPPORT made the same call. But `days_followed` counts calendar days, so a day-3 death may come before 72 h. |
| 2 | Log loss | stands; the origin label falls | With three bands, log loss is already the MET-8 fallback. MET-11 (Must) keeps `context` for a metric that differs from the default. Both sides concede. |
| 3 | Three bands | stands | Re-tested on the shipped target: the gain over the clinician holds (my run and the devil's advocate's). |
| 4 | A: forced random split, no UCL request | the split stands; "no request" reopened → issue 2 | Its evidence was ROC AUC on the old binary task. On the shipped log loss, holding out a setting costs +5% to +16% (devil's advocate) or -0.006 to +0.063 (split auditor). |
| 5 | Join by content, 5 dropped | stands; its text falls | 1,828 match one to one, not 1,826. ID 449 is a 24-of-25 near match, not a duplicate. 828/909 can be placed → issue 3. |
| — | ID 1754 dropped | stands | The release bins days without regard to censoring, and its death flags are 0 (devil's advocate). The column auditor's recovery proposal falls. |

**Decisive experiment: the day-4 landmark**

Correction to the briefs: the landmark removes 30 shipped rows, not 31. The 31 includes one patient without a clinician's estimate, who is already dropped (claim auditor's count was taken on the linked frame). 19 of the 30 have bloods. The other 11 have none, and a death before routine bloods could have caused their gap. So up to 30 rows are exposed, not 19. Under day 4 the bands are 293 / 600 / 825 (1,718 rows).

Log loss, mean over 30 splits (lower is better). LR = logistic regression, all features, median imputation, scaled. LightGBM: 200 trees, learning rate 0.03, 15 leaves.

| Variant | Rows | Smallest test class | LR C=0.03 | LR C=0.3 | LightGBM | Clinician weeks rates | Clinician-only LR | Prior |
|---|---|---|---|---|---|---|---|---|
| Day 3, shipped splits | 1,748 | 107 | 0.7559 | 0.7675 | 0.7916 | 0.8457 | 0.8316 | 1.0334 |
| Day 4, shipped splits minus the 30 | 1,718 | 92 | 0.7564 | 0.7686 | 0.7947 | 0.8469 | 0.8323 | 1.0214 |
| Day 4, new 10x3 splits (what would ship) | 1,718 | 97 | 0.7599 | 0.7749 | 0.7919 | 0.8483 | 0.8331 | 1.0213 |

Margin against the clinician-only LR:

| Model | Day 3 | Day 4, new splits |
|---|---|---|
| LR C=0.03 | 9.1% lower, 30/30 | 8.8%, 30/30 |
| LR C=0.3 | 7.7%, 29/30 | 7.0%, 29/30 |
| LightGBM | 4.8%, 28/30 | 4.9%, 29/30 |

Paired test: the same partitions, scored on the same 1,718 rows, with and without the 30 in training. Dropping them changes log loss by:

| Model | Change | Range | Day 4 better on |
|---|---|---|---|
| LR C=0.03 | +0.0006 | | 14/30 |
| LR C=0.3 | +0.0012 | | 10/30 |
| LightGBM | +0.0033 | -0.014 to +0.026 | 10/30 |
| Clinician-only LR | 0.0000 | | |

Day 4 costs 30 rows and nothing measurable in score or margin. The 30 rows give models no traceable gain.

**Changes to make now (no decision needed; issue 10)**

1. USE-3 (Must), USE-8: rewrite `question`, `use_case` and `fit_reason` as a day-3 review of patients still alive. Say that the clinician's and the agreed estimates are from entry and are not refreshed, and that the earliest deaths are outside the task. Both sides agree. If Lennart takes A in issue 1, the text goes back to referral instead.
2. USE-5: drop "eligibility for benefits" from `use_case`. The UK Special Rules turn on 6-12 months, and no band separates that (domain practitioner).
3. MET-11 (Must): `Metric.fallback("log_loss", reason=...)`. Keep the source search and the absolute-probability reason. Add a line that log loss ignores the order of the bands. Remove pips2 from the Assessment's count of context cases ("the fourth such case").
4. SPLIT-35: restate `group_basis` on the shipped task in log loss: holding out one setting costs -0.006 to +0.063 (split auditor) or +5% to +16% (devil's advocate), and the model still beats the clinician's levels in every held-out setting. SPLIT-36: cite `[ORDER.order]` through `L-FORCED.random` in `splits_comment`.
5. TP-4 bullet: give the fitted clinician-only LR (0.83) as the strongest baseline, with a margin of 5.5-9%. Name the configuration behind 0.759. Say that default LightGBM (0.976) loses to the clinicians on 1,165 training rows.
6. LEAK-10 note (P4 checklist): rewrite the blood-gap bullet on the shipped rows (164 without bloods; days band 42.1% against 16.0%). Correct "capacity is not in the file": AMTS < 4 stands in for capacity, and about 36% of the gap are patients with capacity. Say that the 72-hour window is stated only for patients without capacity, under the protocol's "single time point".
7. CLEAN-14/USE-6 descriptions:
   - `clinician_survival_30d` is floored to tens, 100 put into 90, so 0 means 0-9%.
   - `agreed_survival_estimate` is `mdt_3categories`, with a fallback for about 20 patients.
   - `abbreviated_mental_test` "under 4" includes the patients without capacity.
   - fit_reason: name the PaP as the precedent for correcting a clinician's estimate (USE-9).
8. CLEAN-11: 12 rows have lymphocytes + neutrophils above the white count, not 11. Name kept row 1678 (lymphocytes = neutrophils = 68.51) in the note, like the other 11 kept as published.
9. Stale text:
   - treatment Yes is 227, not 230; PaP is missing for 189 and FPN for 339, not 238 and 399;
   - join: 1,828 match one to one; 449 is a near match; `setting` is a key, not a check;
   - "Not read" should clearly name the 2022 release;
   - the CC line and PR body say "3 x 3" where 10 x 3 ships;
   - "0 warnings" is stale: trim `fit_reason` (83 words) under 70;
   - PiPS-A/B are left out for "no gain" while PaP, FPN and PPI stay with no gain either: give both one reason (see issue 4).
10. Regenerate the README. The check already rewrote it: the new "score counts only from a model fitted on each split's training rows" line.

**Issues for Lennart, ranked**

1. **Landmark: keep day 3 and reword it, move it to day 4, or reopen A?** (P4; USE-3 Must, LEAK-10 Must; reopens #1 D, Andrej 2026-11-30)
   - **Problem.** `days_followed` counts calendar days from NHS Digital death dates, so a day-3 death happened 48-96 h after entry. Up to 30 kept rows, 19 with bloods, may already be dead at the 72-h prediction point. If entry and death times are spread evenly over the day, about half are (inference, not measured).
   - **Precedent.** SUPPORT, the precedent both sides cite, drops `d.time <= 3` and keeps patients alive after the end of day 3 (`2_month_survival_rate_prediction`). That equals day 4 here.
   - **Advocate's best case.** At most 30 rows (1.7%). The traceable gain is nil. Rewording costs no rows.
   - **Critic's best case.** The same facts as SUPPORT. A row dead at the prediction point breaks a Must whatever its gain. Rewording documents the problem without fixing it.
   - **Measured.** Day 4 costs 30 rows and changes no score or margin (table above). The smallest test class stays at 97.
   - **Reopening A.** The critic withdrew it. No panelist now argues for it. It is still a choice Lennart could reasonably make. For A: the domain practitioner says the real decision is at referral, and the 76 early deaths are "exactly the days patients my team most needs to spot". Against A: it brings back 33 patients with bloods who died within 72 h, under LEAK-10's late-pull clause, which is a case-by-case call. LEAK-7 prefers a fix in the definition.
   - **Options.**
     - (a) Day 3, the claim reworded "to the day" (implemented).
     - (b) Day 4 (`LANDMARK_DAYS = 4`).
     - (c) A: entry, all patients, the late-pull note.
   - **Recommendation: (b).** By rank, a Must outweighs a 30-row size factor, the SUPPORT precedent rests on the same facts, and the measured cost is nil. Day 4 is airtight only for the stated window (patients without capacity). Write that into the note.
   - **Reflection.** Nobody asked about date granularity. The answer that offered D treated day counts as hours divided by 24.
   - **If (b).** Rename the band "days (4-13)", update the counts to 293 / 600 / 825 (1,718 rows), and re-run the check and the probes.

2. **Send the UCL request?** (SPLIT-35 Should; reopens #4's "no request now", Andrej 2026-11-30, against the AI's B)
   - **Problem.** The limitation was accepted on a measurement of the superseded task (ROC AUC, binary, one repeat). On the shipped log loss, the shift to another kind of service is real: +5% to +16% (devil's advocate), up to +0.063 (split auditor).
   - **For A.** No precedent makes a request a condition for shipping: the two `L-PLACE.random` siblings shipped without one (Lennart, 2026-11-29). The model still beats the clinician in every held-out setting.
   - **For B.** It costs little. Site, date, age, sex and primary site would close the two largest gaps the practitioner names.
   - **Where the debate ended.** Both sides now recommend sending the request without holding the dataset for it.
   - **Recommendation:** B, not a hold. Only a person can send it; record it in a `CC` line.

3. **Place the 3 patients the join dropped?** (P5/P7; PROV repair first; #5's text)
   - **Problem.** Two of the five can be placed: 828/909 map to two release rows with identical values (agreed estimate "Days", no treatment), so both patients get those values without a choice. ID 449 differs from one release row on one value only (ALP 1067 against 4067). Only 406/512 is ambiguous (Weeks against Days).
   - **Effect.** All three are deaths, two in the days band. Nothing for the score. The drop is by inputs, but it falls on deaths.
   - **Options:** keep and fix the text (implemented, apart from the text); or place 828, 909 and 449.
   - **Recommendation:** place them. A repair from the origin is cheap, and it takes no guess. Low stakes.

4. **PiPS-A/B: one reason with PaP/FPN/PPI** (P7, consistency)
   - **Problem.** PiPS-A/B are left out for "no gain" (better on 15 and 12 of 30 splits), while PaP, FPN and PPI stay as "published scores the team has", with no gain either.
   - **Options:** keep them out and change the reason (for example, the shipped scores are the ones in routine use); or add PiPS-A/B under the same reason as the others.
   - **Recommendation:** keep them out, change the reason. No score at stake.

**Agreed facts**

- **Cohort.** 1,748 rows, 323 / 600 / 825. 76 early deaths removed (13 on day 0); 3 without an estimate; 5 unplaced; 1 censored on day 4.
- **Join.** Correct: 1,827 of 1,828 bands agree (the exception is ID 1754, not shipped). The links without bloods agree at 1.000 against 0.397 permuted.
- **Agreed estimate.** An entry input: alone it is weaker than the clinician's weeks estimate (OvR AUC 0.807 / 0.577 / 0.755 against 0.832 / 0.602 / 0.793), and it agrees with the target on 61.3% of patients against 61.9% in the 2022 paper.
- **TP-4.** Holds against a fitted clinician-only LR (0.827), 29-30 of 30 splits. Untuned LightGBM (0.976) loses.
- **Metric.** No unique source metric (MET-5). Log loss is the multiclass fallback.
- **Split.** No site or date in the file, and the IDs carry no site (contiguous ID blocks score the same as random). The forced random split is the only one the file allows.
- **Task gamer.** No exploit beat the noise (at most -0.0014 mean log loss). Mapped to the rules:
  - the missing-blood signal: known, LEAK-10 note plus `Class-dependent Recording`; the gain matches the note (format features alone 1.0262 against the prior's 1.0334; added to the model, nil);
  - decimal formats: a weak site proxy, noise (+0.0001 ROC AUC, as the definition says);
  - row order: nothing;
  - looking a row up in the public source: out of scope (EV).

  Nothing new, so no issue.
- **Probe 23's +0.674 "period" gain** on `delirium_last_week` is an artefact: there is no time column, and it picked a yes/no symptom as the period. Not a leak.

**Consistency with precedent**

- **Landmark.** Following SUPPORT (Lennart, 2026-10-12/20) points to day 4, not day 3 (issue 1). The precedent checker called day 3 "consistent" without checking SUPPORT's cut.
- **Bloods kept, against SUPPORT's `edu`/`income` drops and mic's retirement.** Set apart by a stated fact: the gap is known at the day-3 prediction point and has a clinical cause in the protocol. No drift in Andrej's LEAK-10 calls.
- **Forced split without a request.** Consistent with deafness_gene_carrier_hearing_loss and pheochromocytoma_paraganglioma_metastasis. My B recommendation is not a hold, so it does not depart from them.
- **Metric.** The fallback aligns pips2 with the 18 multiclass definitions. Leaving `context` would depart from them without a fact.
- **Content join.** Consistent with the SUPPORT/ICPSR join.

**Points that span datasets (to the knowledge skills, not issues)**

1. A landmark on dates (USE-3 or LEAK-10): it sits one whole day past the last input's window, because a date difference of d means an elapsed time of d-1 to d+1 days.
2. Ordinal targets (MET-8): a ranked probability score against log loss, which gives no credit for a near miss. It would cover the five ordinal fallbacks too (cardiotocography, dementia_prediction, chicago_traffic_crashes, hepatitis_c_prediction, ljubljana_primary_tumor).
3. MET-11: whether `context` may name the fallback's own metric (precedent checker, option c), and the count of context log-loss cases for Andrej's deferred refinement.
4. SPLIT-36 tree gap at `[PLACE.several]`: several places the data cannot key (split auditor).
5. Second-round procedure: re-run the measurements a limitation cites after the target or the metric changes. Here `group_basis` went stale.
6. Tooling (GitHub issue): probe 23 takes a yes/no feature as the period when there is no time column.
7. A candidate, not a fix: the practitioner's referral-time variant without bloods (the PiPS-A setting) as a separate dataset.

</details>

<details><summary>Second round 2026-12-01: Devil's advocate</summary>

**Devil's advocate: pips2_clinician_survival_predictions (second round, 2026-12-01)**

Every run used the shipped frame (1,748 rows, `ds._clean`) and the shipped splits (`ds.make_splits`: 10 x 3, seed 4267, test folds of 582-583 rows).

**Overlooked problems I confirmed (most fundamental first)**

**1. The day-3 landmark is only safe to the day, not by construction (P4; LEAK-10, USE-3).**
- Problem: `days_followed` comes from NHS Digital death *dates*, so it is a count of calendar days. A patient with `days_followed == 3` can have died anywhere from about 48 to 96 hours after entry. Blood results count up to 72 hours after entry. So "alive on day 3" does not mean "alive at 72 h", and the resolution's claim that "every blood result counted now precedes the prediction point" does not strictly hold.
- Evidence: 31 kept patients died on day 3, 19 of them with bloods.
- Effect: the leak issue 1 tried to remove can survive on at most 19 patients (1.1% of rows). Its size cannot be traced, and the earlier measurement of the traceable gap was nil.
- Options:
  - Keep the landmark at day 3 and reword the claim to "to the day". Pro: no rows lost. Con: not airtight.
  - Move the landmark to day 4 (`days_followed >= 4`). A date difference of 4 or more means at least 72 hours passed. Pro: airtight. Con: 31 more early deaths leave (the days band shrinks from 323 to about 292).
- Recommendation: day 4 if the curator wants the "by construction" claim; otherwise reword. It is a weighing call of small size.
- Reflection: a question nobody asked. The answer that offered option D assumed day counts were hours/24. No rule covers this: USE-3 or LEAK-10 could add "a landmark on dates sits one whole day past the last input's window".

**2. The split's limitation was measured on a task that no longer ships, and on the declared metric it is not small (P4; SPLIT-35).**
- Problem: `group_basis` and issue 4 cite leaving one setting out as "-0.02 to +0.04 ROC AUC, no systematic drop". That was one repeat, the binary 30-day target, before the landmark and before the join.
- My test: on the shipped task with log loss, I scored the same patients two ways: by a model trained without their setting, and out-of-fold under the shipped random splits with the training side cut to the same size. LightGBM with 200 trees and 7 leaves.
- Result: leaving the setting out is worse in all three settings.

| Held-out setting | Patients | Log loss, setting left out | Log loss, random splits, same rows | Change |
|---|---|---|---|---|
| Community teams | 467 | 0.488 | 0.420 | +16% |
| Hospital teams | 118 | 0.936 | 0.892 | +5% |
| Inpatient units | 1,163 | 1.145 | 1.014 | +13% |

- Effect: moving to a new kind of service costs calibration, which the metric scores. A new site may cost some too. The accepted limitation is larger than the notes say.
- Options:
  - Keep A and correct the `group_basis` numbers. Pro: honest. Con: still untested on a new site.
  - B: also ask UCL for the site and recruitment date, as the AI recommended.
- Recommendation: correct the numbers whichever way, and reconsider B (below).
- Reflection: evidence went stale. Issues 1, 3 and 5 and the metric change came after the measurement, and no step re-ran it.

**3. The join loses 3 patients it could place, and the stated reasons are wrong (quality; CLEAN, the text).**
- ID 449 is not a duplicate. Alkaline phosphatase is 1067 in our file and 4067 in the validation release. It matches one validation row on 24 of 25 key values, and the next nearest row differs on 10.
- The pair 828/909 shares a key, but both candidate rows carry the same joined values (agreed estimate "Days", no treatment). Both patients can be given those values without knowing which row is whose.
- The pair 406/512 is truly ambiguous: its agreed estimates differ (Weeks against Days).
- Counts: 1,828 patients match one to one, not the 1,826 in the resolution and PR body. 2 of the 1,828 lack the agreed estimate in the release, and they are IDs 54 and 314, who are already dropped for lacking the clinician's estimate. So the kept cohort is right, but the sentence "5 ... share every key value with another patient" is true for only 4 of them.
- Effect: 3 deaths are lost (two in the days band, one in weeks). Negligible for the score; the text is wrong.
- Options: keep as is and fix the text; or match on 24 of 25 values and place pairs whose joined values agree (recovers 3).
- Recommendation: fix the text. The recovery is optional and small.
- Reflection: evidence misread (`dup` and `not found` were lumped together).

**4. Question for the mediator (untested): an ordinal target scored with log loss.** The bands are ordered, and log loss gives no credit for a near miss (predicting weeks for a days death). A ranked probability score would. `metrics.md` has no rule on ordinal targets; MET-8 sends multiclass to log loss. This is a rule gap, not a finding.

**Gaps I looked at and found sound**
- Join correctness for the 208 linked patients without bloods: survival bands agree on 100% of them, against 40% when the links are permuted at random. The join uses inputs only. Wrong links would add noise, not outcome information.
- The agreed estimate known at the prediction point and not carrying later knowledge: alone it is weaker than the clinician's weeks estimate in every band (one-vs-rest AUC 0.807/0.577/0.755 against 0.832/0.602/0.793). It agrees with the target on 61.3% of patients; the 2022 paper reports 61.9%. An estimate formed after the patient's course was known would be stronger, not weaker.
- Its "days" level covers days 0-13 while the target's days band is 3-13: this only changes a label. The days row of the crosstab is 91 days-band deaths, 34 weeks-band deaths and 0 months.
- ID 1754 (censored on day 4, dropped): the validation release labels this patient "Days" but its two death flags are 0. It bins the days followed without regard to censoring, so it adds nothing. Keeping the drop is right.
- Outcome ascertainment: NHS Digital death dates do not depend on the inputs.
- Purpose: the dataset replaces breast_cancer_prediction as a task where models correct a clinician. Models beat even a fitted clinician-only model (decision table below), so it does that job.

**Decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| #5 Join treatment and agreed estimate by content; drop 5 | Andrej, 2026-11-30 | Wrong links among patients without bloods could add noise or outcome information; the agreed estimate nearly forecasts the target | Band agreement by bloods status, permutation baseline, AUC of the agreed estimate against the weeks estimate | "Setting and bands agree on every linked patient" / 1 disagreement in 1,828, ID 1754 (dropped); 100% on no-bloods against 40% permuted. "1,826 match" / 1,828 | stands (text weakened, overlooked problem 3) | USE-6, LEAK-37 |
| #3 Three bands (days 3-13 / weeks 14-55 / months 56+) | Andrej, 2026-11-30 | 30 days matches the clinician's probability, the PaP and the FPN (USE-5) | Margins over the clinician on the shipped target | LR 0.771, LightGBM 0.759 / my LR 0.768, LightGBM 0.783 | stands | USE-5 |
| #2 Log loss from context | Andrej, 2026-11-30 | Untuned trees lose to the dummy; ordinal target | Default LightGBM against regularised LightGBM | Probe default 1.117 / mine 0.970 against dummy 1.033; 200 trees and 7 leaves 0.783 | stands (rule gap: overlooked problem 4) | MET-8 (log loss is the multiclass fallback anyway) |
| #1 D: 72-hour landmark | Andrej, 2026-11-30 | Option A loses no patients; D is not airtight on date granularity | Day-3 deaths with bloods | "Every blood result precedes" / 31 day-3 deaths, 19 with bloods, possibly under 72 h | weakened (overlooked problem 1) | LEAK-10, USE-3 |
| #4 A: forced random split, no request to UCL | Andrej, 2026-11-30, against the AI's B | Transfer cost is unmeasured on the shipped task; a request costs little | Leave one setting out on the shipped task, log loss, same rows | "No systematic drop" (ROC AUC) / +5% to +16% log loss in all 3 settings | split stands; "no request" weakened | SPLIT-35, SPLIT-36 |
| TP-4: gain over the clinician is real (8.9-11.1%) | AI, applied with #3 | A fitted clinician-only model is a stronger baseline than per-level rates; n = 1,748 | 30 shipped splits: rates of the weeks levels, of the three clinician columns crossed, and multinomial LR on the 3 clinician columns | Against weeks rates: LR 9.2% (29/30), LightGBM 7.4% (30/30). Against crossed: 10.4% and 8.5% (30/30). Against fitted clinician-only LR: 7.7% (29/30) and 5.8% (29/30) | stands | TP-4, TP-5 (smallest class per test fold 107) |
| Drop 3 without an estimate; 1 censored; 3 copies, FPN 15/60, subject_id | AI and panel | none found | IDs reproduced; the 2 patients missing an agreed estimate are 2 of these 3 | as recorded | stands | USE-7 |
| Split described as "3 x 3" (CC line, PR body) | Andrej, 2026-12-01 | The shipped plan is 10 x 3 (README) | README, `make_splits` | 3 x 3 / 10 x 3 | falls (text only; same regime) | the text |
| No accepted warning; resolutions say 0 warnings | AI | Today's check warns `definition_summary_long` (`fit_reason` 83 words) | the check | 0 / 1 warning | falls (text only) | the house check |

**Per decision weakened or falling**

**#1 D, the landmark (weakened).** Case and evidence: overlooked problem 1. Options:
- D as shipped, with the claim reworded "to the day".
- D at day 4: 31 fewer patients, airtight.
- A (entry, all patients): the measured traceable gain was nil, but late values remain possible.

Recommendation: day 4 if "safe by construction" is the reason D was chosen, which Andrej's question ("a safe but fully realistic task") suggests; otherwise reword. Reflection: a question nobody asked (date granularity).

**#4, no request to UCL (weakened).** The split itself is the only one the file allows, and leaving the setting out is no substitute (three kinds of service, not sites). But the evidence offered for accepting the limitation came from the superseded task and from ROC AUC. On the declared log loss, the service-type transfer costs 5-16% in every setting.
- A (as decided): no cost now. Con: an unknown optimism that is now shown to be real for service type.
- B (ask UCL for site, dates, age, sex, primary site): cheap. Con: an answer may not come, and a release would need a rebuild.

Recommendation: B, and correct the `group_basis` numbers now in either case. Reflection: evidence went stale, and the weighing call now tips toward the AI's original recommendation.

**Text fixes (falls, no change to the task):** the CC line and PR body say "3 x 3" where 10 x 3 ships; the join counts (1,828 match one to one) and the reason for ID 449; `fit_reason` is over 70 words, so trim it or accept the warning. The resolutions' "0 warnings" is stale.

**Net:** no decision falls on validity. The task is real, the join is correct, the agreed estimate is a legitimate input, and the gain over the clinician is real and stable: 5.8-10.4% log loss, 29-30 of 30 splits, even against a fitted clinician-only model. Two decisions are weakened (the landmark's precision, and the split limitation's evidence and the UCL request), and four text items are wrong.

</details>

<details><summary>Second round 2026-12-01: Claim audit</summary>

**Claim audit: pips2_clinician_survival_predictions (fresh panel, phase A, 2026-12-01)**

I tested the decisive claims against the raw files, the definition (`_clean`, `_linked`, `_link_key`) and the participant kit's splits and scorer.


**Bottom line.** Nothing threatens validity. The join is correct, the landmark and band counts reproduce exactly, and the model beats the clinicians on all 30 splits. Every refutation is a stale or mis-stated number or wording in the curation comments, the PR body or the metric origin. One substantive caveat: the TP-4 margin is smaller than stated once the clinician baseline uses all three clinician columns, and an untuned LightGBM loses to the clinicians.

**Results table**

| claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|
| 31/110: "1,826 of 1,833 match one to one" | CC-4, PR body | rebuilt both 25-field keys; counted unique keys present once in each release | **refuted (wording)** | 1,828 match one to one. 2 of them (raw 54, 314) have no AMPES in the release, so 1,826 carry an agreed estimate. Both also lack a clinician's estimate, so the shipped rows are unaffected. | evidence.md (numbers) |
| 32: setting agrees on every linked patient; release bands agree with `days_followed` | CC-4 | compared bands on the 1,828 matches; permutation null on the patients without bloods | **holds** (the setting half proves nothing: setting is part of the key) | Bands agree on 1,827 of 1,828. The one exception is raw 1754 (censored day 4, release says "Days"), which is not shipped. Among the 207 linked patients without bloods (keyed only on pulse and 14 coded fields) agreement is 1.000, against 0.397 under permutation (max 0.488 over 200). The links are right, including the weakest keys. | LEAK (join) |
| 33: the 5 unplaced "share every key value with another patient" | CC-4 | traced each unplaced ID | **refuted in part** | 406/512 and 828/909 are two duplicate pairs (all no bloods, inpatient). 449 shares its key with nobody: it is absent from the validation release because ALP is 1067 in one file and 4067 in the other (24 of 25 fields match). The pair 828/909 maps to two validation rows with identical values (AMPES Days, no treatment), so both patients could be placed. Only 406/512 is truly ambiguous (Weeks vs Days). | CLEAN, evidence |
| 33: dropping the unplaced does not carry outcome information | CC-4 | outcomes of the 5; whether the drop rule reads the outcome | **holds** (selection on inputs only) | The key holds no outcome. Still, all 4 duplicate-key patients died on days 3-7 (all in the days band) and 449 on day 34. That removes 4 of the 327 days-band patients (1.2%); immaterial. | LEAK-27-like: no |
| 17/37/103: 1,748 kept; 323 / 600 / 825 | CC-0, CC-5 | `_clean` | **holds** | 1,748 rows; 323 / 600 / 825 | |
| 8/22: 76 died on days 0-2, 13 on day 0 | TS, CC-1 | counted deaths among patients with an estimate | **holds** | 76 (77 counting the 3 without an estimate), 13 on day 0 | |
| 42: most early deaths got a 0% estimate | CC-7 | value counts | **holds** | 56 of 76 (74%) | |
| 38/40: one survivor censored before day 90 (raw 1754, day 4) | CC-5/6 | counted survivors censored early | **holds** | only 1754, at day 4; survivors' median follow-up 440 days | |
| 2/111: bands 0-13 / 14-55 / 56+ are the validation paper's | TS, PR body | release labels; release outcome vs our cuts; paper Methods | **holds** | Release values read "0 – 13", "14 – 55", "56 days or greater"; the cuts reproduce the release band on 1,827/1,828. The validation paper's Methods give 0-13/14-55/56+; its Introduction says "14 to 56"/">56" (internally inconsistent). The release's variable sheet also says "(14-56)". | MET-3 |
| 43: the 30-day band and the 3 groups are cuts of the kept columns, no disagreement | CC-8 | crosstabs | **holds** | 0-20 → <30%, 30-60 → 30-70%, 70-90 → >70%; weeks levels split cleanly at 3 and 6 weeks | |
| 44: FPN 15d and 60d have Spearman 1.000 with 30d | CC-8 | Spearman on complete rows | **holds** | 1.000 / 1.000 | |
| 28: treatment flag on "230 of the kept" | CC-4 | shipped value counts | **refuted (stale)** | 230 in the release and pre-landmark; **227 shipped**. Raw 237, 336, 1110 died on days 1-2. | evidence |
| 36: treated died within 30 days 20% vs 42%, lower in every setting | CC-4 | pre-landmark n=1,824 | **holds** | 0.20 vs 0.42; community 1.7% vs 12.7%, hospital 34.8% vs 40.0%, inpatient 41.4% vs 51.0% | |
| 48: PaP missing for 238 kept, FPN for 399 | CC-9 | shipped missingness | **refuted (stale)** | shipped: PaP missing **189**, FPN **339** (238/399 are pre-landmark) | evidence |
| 55-57: LDH 1.3/3.1/3.2; next value 30; IQR 251-571; WBC 0 row; floors ALT 7, CRP 4, LDH 3001; 11 rows with lymphocytes + neutrophils > WBC | CC-11 | raw values | **holds, except the 11** | All hold except the row count: **12 rows**, excesses 0.04-11.67 | |
| 49/50: 210 of 1,829 without bloods (174 inpatient); died on days 0-2 at 20.5% vs 2.0%; 33 with bloods died within 72 h | CC-10 | raw | **holds** (±1 from the WBC-0 row) | 209 raw + the WBC-0 row; 20.6% vs 2.0%; 33 | |
| 63/64: ID ranges by setting; months to terminal disease 0-468 | CC-15/16 | raw | **holds** | 1-1,241 / 1,242-1,709 / 1,710-1,833; 0-468 | |
| 68: no duplicate rows, no shared feature vectors | CC-20 | shipped | **holds** | 0 / 0 | |
| 60/109: TP-4 baselines: weeks levels 0.847, agreed 0.854, crossed 0.832, class shares 1.033 | CC-12, PR | training-row band shares per level (Laplace 1), 30 kit splits | **holds** | 0.8466 / 0.8538 / 0.8291 / 1.0334. The kit scorer (`metrics.scorer`) gives the same 1.0334 for the prior. | TP-4 |
| 60/109: LR 0.771 and LightGBM 0.759 beat every clinician baseline on 30/30 | CC-12, PR | same splits | **holds for LR; config-dependent for LightGBM** | LR with C=1 scores 0.781 (30/30 vs every baseline). C=0.1 gives 0.762, C=0.03 gives 0.753. **Default LightGBM scores 0.976, worse than every clinician baseline on 0 of 30 splits.** A regularized LightGBM (200 trees, 7 leaves, learning rate 0.02) scores 0.753. The definition does not say which configuration gave 0.759. | TP-4 |
| implied: the margin is against the clinicians' best use of their own estimates | (not written) | multinomial LR on the three clinician columns only (30d probability, weeks, agreed); crossed rates including the 30d probability | **margin smaller than stated** | Clinician-only LR scores 0.827, the best clinician baseline. LR on all features beats it by **5.5%** at C=1 (30/30) and by about 9% at C=0.03 (mean only, not per split). The stated margins (7.3-11.1%) are against the weaker level-rate baselines. | TP-4 |
| 112: log loss 0.77 with the estimates, 0.80 without; worse without on 29-30 of 30 | PR comment | LR without the 3 clinician columns and PaP | **holds** | 0.781 vs 0.806, worse without on 29/30 | |
| 113: at day 3 no blood value postdates the prediction point | PR comment | validation paper text; deaths on day 3 | **holds by the stated window** (±72 h of enrolment) | 31 shipped patients died on day 3 itself; their draw times are not in the file | LEAK-10 |
| MET-2: metric computable; every test fold has every class | metric | kit scorer on a prior prediction per fold; class counts per test fold | **holds** | The scorer runs on all 30 folds (1.0334). Smallest test class counts: days 107, weeks 200, months 275. | MET-2 |
| 78/79/80: no unique source metric (C-statistics, % correct, Brier/IPA in 2022) | metric.reason | read the 2021, validation and 2022 papers | **holds** | 2021: C 0.771 PaP, 0.757 PPS, C-index 0.684 FPN, CPS 1143/1828 = 62.5%, PPI 54.2%, calibration slope, no Brier. Validation: C-statistic, calibration slope and in-the-large, % correct vs AMPES, no Brier. 2022: 61.9%, PPV 77%/79%, sensitivity 37%/35%, Brier and IPA per time point. | MET-5 |
| 78: origin "context" | metric | MET-11 vs MET-8 | **refuted (label)** | With no unique source metric, MET-8 makes `log_loss` the multiclass fallback. MET-11 keeps "context" for a metric the task makes obvious when the default would score the wrong thing. Here the declared metric *is* the default. Same metric, wrong origin. | MET-11, MET-8 |
| 19: "shortly after referral to palliative care services"; "the attending doctor and nurse estimated survival of study participants independently" (2021); "shortly after patients were enrolled" (2022) | CC-1 | papers | **holds** | verbatim in the 2021 Methods and the 2022 Methods ("Shortly after patients were enrolled in the study, the attending doctor and nurse independently estimated…") | |
| 23: "prioritising hospice admissions, assessing eligibility for certain benefits, arranging community care" | CC-2 | 2022 Discussion | **holds** (first two items verbatim; the third confirmed in paraphrase only) | | |
| 29: AMPES quote; "the nature of on-going cancer treatment" | CC-4 | validation paper | **holds** | Both verbatim. The paper does not state when the AMPES consensus was reached relative to enrolment. | USE-6 |
| 95: ±72 h for patients without capacity; 1,610 / 223 | review answer | validation paper | **holds** | "within ±72 hours of study enrolment"; "1833 (1610 with; 223 without capacity)" | |
| 41: NHS Digital, follow-up "at least three months after the last participant had been recruited" | CC-6 | 2021 paper | **holds** | Verbatim in 2021. The validation paper says "at least five months"; no conflict. | |
| 21: "available within 72 h of being enrolled in the study" (protocol, 2018) | CC-1 | Springer, PMC, UCL and EuropePMC copies | **untested** | Springer redirects to a login, PMC returns a captcha, UCL returns 403, and EuropePMC returned the wrong article. The validation paper's ±72 h supports the claim. | |
| 13/25: probability in tens, 0-90 | CC-3 | unique values | **holds** | {0, 10, …, 90} | |
| 62: PaP group B labelled "30%-40%" | CC-14 | raw labels | **holds** | label "30%-40%: score 5.6-11.0"; the 2021 paper gives the PaP groups as <30 / 30-70 / >70 | |
| 67: the 2022 release cannot be joined | CC-19 | not downloaded | **untested** | | |
| 61, 75, 76: CRP decimals, ID shuffling, setting hold-out | CC-13, GB | not rerun (time) | **untested here** | | |

**Refuted and untested, ranked (validity first, Must first)**

1. **TP-4 margin and the LightGBM claim (claims 60, 109, 86).** The verdict that the dataset is not Trivial holds: LR beats every clinician baseline on 30/30 splits, including a multinomial LR on all three clinician columns (0.827 vs 0.781). But the margin over the strongest clinician baseline is 5.5% (about 9% with a regularized LR), not 7.3-11.1%. And a default LightGBM (0.976) is worse than the clinicians' level rates on every split. The 0.759 depends on a configuration the definition does not state. This matters because the Trivial retirement this dataset replaces (breast_cancer_prediction under #167) turned on exactly this comparison.
   - Mildest remedy: in the TP-4 bullet, add the clinician-only LR baseline (0.827) and name the LightGBM configuration. Say that untuned default boosting does not beat the clinicians on 1,165 training rows.
2. **Metric origin "context" (claim 78; MET-11 Must, MET-8).** The metric is right; the label is wrong. With no unique source metric, log loss is the multiclass fallback.
   - Mildest remedy: `Metric.fallback("log_loss", ...)` with the same "where we looked" text, or keep "context" only if the curator states why the default would have scored the wrong thing.
3. **Join wording (claims 31, 33, 110).**
   - Correct numbers: 1,828 match one to one; 1,826 carry an AMPES; the two without are raw 54 and 314, which have no clinician's estimate either.
   - Unplaced patients: 449 is a 24-of-25 near match (ALP 1067 vs 4067), not a duplicate key. 828/909 could be placed because both candidate rows hold identical values. The effect on the data is at most 3 days-band rows.
   - Mildest remedy: fix the numbers and the reason in CC-4 and the PR body. Placing 449, 828 and 909 is optional.
4. **Stale counts on the shipped rows (claims 28, 48, 57).** Treatment Yes is 227 shipped, not 230. PaP is missing for 189 and FPN for 339 shipped, not 238 and 399. Lymphocytes + neutrophils exceed WBC on 12 rows, not 11.
   - Mildest remedy: restate these counts on the 1,748 shipped rows, or label them pre-landmark.
5. **Untested.** The protocol's "72 h" quote (claim 21; no reachable copy, though the validation paper's ±72 h supports it). The timing of the AMPES consensus relative to enrolment: the validation paper does not state it, and claim 29's "known to the team at referral" rests on the 2022 paper's "shortly after patients were enrolled". The 2022 release join (claim 67). Claims 61, 75 and 76 were not rerun.
   - Mildest remedy for the AMPES timing: cite the 2022 sentence for the AMPES as well, or note that its timing is unstated.

Nothing found against the landmark (76 / 13 / 1,748 reproduce), the band definitions, the copies, the impossible-value cleaning, or the quotes from the 2021 and 2022 papers.

</details>

<details><summary>Second round 2026-12-01: Column audit</summary>

**Column audit: pips2_clinician_survival_predictions (fresh panel, phase A)**

I read the definition, the record's front matter and `## Comments`, check.txt and the probes, the PiPS2 protocol (Kalpakidou et al. 2018), the validation paper (e0249297) and the 2021 paper (e0249763).

**Bottom line.** No column fails its timing at the 72-hour landmark. The landmark settles the bloods. Nothing I tested points to a leak.

What still needs work:
- The note behind the blood gap is contradicted by the file.
- One timing premise is not stated anywhere I could find: whether the 72-hour window also covers patients who could consent.
- Two inputs are described wrongly: the 30-day probability and the agreed estimate.
- One dropped patient's label can be recovered.


**Files of the release**

| Item | File | Read? | Verdict |
|---|---|---|---|
| doi:10.5522/04/13726900 (v1, only version) | PiPS_Secondaryoutcomes_Nov2020_Plos.xls | yes | fine |
| doi:10.5522/04/13117589 (v1) | PiPS2 dataset for PLOS ONE publication 20-Oct-2020 Final.xls | yes, 2 columns | fine; PiPS-A/B left out (see problem 8) |
| doi:10.5522/04/19212984 (v1) | Copy of PiPS2 dataset for clinican predictions paper ... 27-Oct-2021.xlsx | no | reason holds, tested: a key of the clinician's weeks estimate, the 30-day probability in tens and the 3-band outcome is unique for only 36 of 1,833 rows on each side |

A figshare search for "PiPS2" finds only the PLOS figure and table deposits beyond these three. No data file is missing.

**Column table** (1,748 rows, 38 features; prediction point day 3 after study entry)

| Column | Meaning (source) | Known at day 3? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| setting | service type at recruitment | yes | category, stripped | fine | |
| white_blood_count … lactate_dehydrogenase (10 bloods) | lab results, "available within 72 h of being enrolled" (protocol, for patients without capacity; "±72 hours" in the validation paper) | yes for patients without capacity; for patients with capacity no window is stated (problem 1) | float; 10.4-17.6% missing (LDH 308, others 181-216); 3 LDH < 10 U/L and a white count of 0 blanked; lab floors kept (CRP 4 on 8%, ALT 7 on 7%, LDH 3001 ×11) | fine, with problems 1, 2 and 7 | LEAK-10, CLEAN-11 |
| peripheral_oedema, delirium_last_week, anorexia/dysphagia/dyspnoea/fatigue_last_week, weight_loss_last_month | entry assessment, past week or month | yes | No/Yes category | fine | |
| pulse | bpm at entry | yes | float 40-150 | fine | |
| oral_intake_last_week | normal / moderately / severely reduced | yes | ordinal, Severely < Moderately < Normal (right) | fine | CLEAN-14 |
| ecog | ECOG 0-4 ("Grade n", no words per grade in the codebook) | yes | int | fine | CLEAN-14 |
| global_health | observer-rated 1 (very poor) to 7 (excellent) | yes | float, words only at the ends | fine | CLEAN-14 |
| karnofsky, palliative_performance_scale | KPS and PPS 10-100 | yes | float; equal on 65.8% of rows | fine | |
| months_diagnosis_to_terminal_disease | months from diagnosis until the cancer was incurable (protocol, Table 1 footnote) | yes, history | float 0-468, 58.2% zero (incurable at diagnosis, plausible; not a proxy for missing) | fine | |
| abbreviated_mental_test | AMTS < 4 or ≥ 4; patients without capacity "were attributed scores of zero" (protocol) | yes | ordinal, under 4 < 4 or more (right) | fine; documentation gap (problem 6) | CLEAN-14 |
| breast_cancer, prostate_cancer, liver/bone/any_metastases | tumour and metastasis sites | yes | No/Yes; 0/1 in the file decoded | fine | |
| pap_risk_group | PaP group (uses the clinician's estimate and blood counts) | yes | ordinal C < B < A; B relabelled 30-70% | fine; missing for 163 without bloods and 26 with partial bloods | LEAK-27 n/a |
| fpn_survival_30d | Feliu nomogram, 30-day survival | yes | float; missing exactly where LDH, albumin, lymphocytes or time-to-terminal is missing (339) | fine | |
| ppi_group | PPI group | yes | ordinal, < 3 wk < < 6 wk < > 6 wk | fine | |
| clinician_survival_weeks | doctor's estimate, else the nurse's, in 10 week bands | yes, entry | ordinal (right order; open end flagged by the probe, as it should be) | fine | USE-6, LEAK-37 |
| clinician_survival_30d | doctor's-else-nurse's P(survive 30 days), **floored** to tens, 100 put in 90 | yes, entry | float 0-90; the meaning is written wrong (problem 3) | cleaning note | CLEAN-14 |
| on_anticancer_treatment | validation release `therapies_excl`, "Patients receiving non-hormonal SACT" (1 for 230, blank for 1,603) | yes, entry ("the nature of on-going cancer treatment") | blank read as No: plausible (the paper's subgroup is "no longer receiving"), not confirmed | fine | USE-6 |
| agreed_survival_estimate | validation release `mdt_3categories` (AMPES) | yes, entry | ordinal days < weeks < months; for some patients it is a fallback, not a consensus (problem 4) | documentation fix | USE-6 |
| survival_band (target) | band of the day of death from entry, alive on day 3 | outcome | ordinal, worst first; ID 1754 dropped when its label is recoverable (problem 5) | question | LEAK-23 |

Dropped columns: `subject_id`, `died`, `days_followed`, the two band copies, and FPN at 15 and 60 days. All fine.

Dtype probe: it flags 4 columns as `open_end` (abbreviated_mental_test, agreed_survival_estimate, clinician_survival_weeks, ppi_group). Each is an ordered category whose cut end is a level of its own, which is CLEAN-14's form. Nothing to change.

The probe-23 "period outcome" on `delirium_last_week` (+0.674 log loss) is a misfire. With no time column, the probe picked a yes/no symptom as the period, and leaving out the "No" rows removes 97% of the training data. It says nothing about a leak. Not temporal: the per-period missing-share check (step 4) does not apply, and there is no `sample_weight`.

**Problems, ranked (P4, then P5, then P7)**

1. **P4, question (LEAK-10).** The landmark rests on "every blood result the study counts is available within 72 h". But the sources state that window only for patients **without** capacity:
   - Protocol: "if relevant results were available within 72 h of being enrolled in the study then these results were recorded".
   - Validation paper: "±72 hours".
   - For patients with capacity the protocol says only that "a fresh blood specimen must have been taken", with no window. The 2021 and validation papers give none either.
   - In its favour, the protocol says "Data were collected at a single time point".
   - Measured, no traceable gain. On the shipped task (logistic regression, 3×10 stratified folds, log loss):

     | Flag added | Gain | SE | Better on |
     |---|---|---|---|
     | no bloods | +0.0001 | 0.0003 | 18 of 30 |
     | no bloods although AMTS ≥ 4 | −0.0003 | 0.0004 | 18 of 30 |


   - Mildest remedy: keep. Cite the HTA report (HTA 25(28)) if it states the window for patients with capacity. Otherwise write the note as "a single time point; the 72 h window stated for patients without capacity", with the measured zero gain (LEAK-10's late-pull clause).

2. **P4, note contradicted by the data.** The blood-gap note says the gap "is mostly fixed before entry … the 212 … without bloods are about as many as the 223 enrolled without capacity (capacity is not in the file)". The file says otherwise.
   - Full release, 211 patients without any blood value: 130 have AMTS "less than 4", 75 have AMTS ≥ 4 and 6 are missing. The protocol scores patients without capacity as 0, so AMTS < 4 is close to the capacity flag (208 against the 223 without capacity).
   - About 36% of the gap are patients with capacity, for whom a fresh sample was required, and the file gives no reason why it is missing.
   - Kept rows:

     | Group | Patients | Died on days 3-13 |
     |---|---|---|
     | AMTS ≥ 4, no bloods | 73 | 26.0% |
     | AMTS ≥ 4, with bloods | 1,525 | 14.8% |
     | AMTS < 4, no bloods | 87 | 55.2% |

   - Remedy: rewrite the note and correct "capacity is not in the file" in `fit_reason` and the notes. The verdict does not change (see 1).

3. **P5/P7, cleaning (CLEAN-14 and the documentation).** `clinician_survival_30d` is not "0-90 in tens as labelled". The 2022 release holds the doctor's and nurse's P(30 days) at 1% resolution (0-100). Taking the doctor's value, else the nurse's, floored to tens with 100 put into 90, reproduces the 2021 counts exactly: 171/54/98/88/117/226/226/278/252/320, plus 3 missing.
   - So 0 means 0-9% (not "certain death") and 90 means 90-100%.
   - Remedy: say so in `known`/`fit_reason` and the notes. Keeping it a number is fine (monotone). Optionally make it an ordered category of deciles, the cut end a level.

4. **P7, documentation.** `agreed_survival_estimate` is described as the consensus (AMPES). The 2022 codebook has two MDT columns:

   | Column | Days / weeks / months | Blank |
   |---|---|---|
   | `mdt_agreed` (consensus) | 183 / 683 / 943 | 24 |
   | `mdt_predictdeath` ("MDT final_if agreed use this, only one estimate use this, if no agreed survival estimate use hiearchy doctor > nurse") | 189 / 693 / 948 | 3 |
   | Validation `mdt_3categories` (what ships) | 188 / 696 / 947 | 2 |

   The shipped column matches the fallback version's counts. For about 20 patients it is one clinician's estimate, or the doctor's when the two disagreed without agreeing. All of these are known at entry, so this is not a leak. Remedy: one sentence in the notes and `known`.

5. **P3/P4, question (one row).** Raw ID 1754 is dropped as "censored on day 4, outcome unknown". The validation release has this patient's outcome as "Days" (0-13); it is the only band disagreement among the 1,828 joined patients. So the patient died on days 4-13, and the label "days (3-13)" can be recovered from the joined release instead of dropping the row. Remedy: take the label from the validation release, or state why not.

6. **P7, documentation (CLEAN-10/14).** `abbreviated_mental_test` "under 4" merges two states: scored below 4, and not testable for lack of capacity (scored 0 by the protocol). Keep it as is (the PiPS models use it this way, and it is known at entry), and name it in the notes as the stand-in for capacity.

7. **P7, kept with a note (CLEAN-11).** 12 kept rows have lymphocytes plus neutrophils above the white count (the notes say 11 rows "exceed"). One of them, kept-row index 1678, has lymphocytes = neutrophils = 68.51 exactly with a white count of 135: most likely a copied cell. Mildest remedy: blank that row's lymphocyte count, or name the row in the note.

8. **P7, question on consistency.** PiPS-A and PiPS-B (published models from PiPS1, not fitted on these patients, known at entry) are left out for "no gain". PaP, FPN and PPI stay although they too "add nothing measurable" (−0.0008 ROC AUC). Either reason both on use (published scores the team has) or both on gain.

9. **Tooling.** Probe 23 picks a yes/no feature as its "period" when no time column exists, and reports a large spurious "gain". Worth a GitHub issue; nothing to change in this dataset.

**Judgment record**

```text
Verdict: ship after changes (notes only, plus optionally 1 row).
Validity: USE-6/LEAK-37 hold for the clinician estimates, the agreed estimate and the treatment flag (entry); LEAK-10 bloods: settled by the landmark, the 72 h window for patients with capacity unstated (question 1), measured gain 0; note contradicted (2); LEAK-23: ID 1754 recoverable (5).
Value: not re-tested (task probe: random forest beats the class shares on 30 of 30 splits, log loss 0.763 against 1.033).
Quality: CLEAN-14 meaning of clinician_survival_30d (3), AMPES fallback (4), AMTS as the capacity stand-in (6), impossible differential counts (7).
For the curator: 1 (cite the source or soften the window), 5 (recover one label), 8 (consistency of the scores kept).
```

Sources: [PiPS2 protocol, Kalpakidou et al. 2018](https://discovery.ucl.ac.uk/id/eprint/10054962/1/2018%20Kalpakidou%20et%20al.pdf), [validation paper e0249297](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0249297), [2021 paper e0249763](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0249763), figshare API for items 13726900, 13117589 and 19212984.

</details>

<details><summary>Second round 2026-12-01: Split audit</summary>

**Split auditor, `pips2_clinician_survival_predictions` (fresh panel, phase A)**

**Verdict: right with notes.** A random 3-fold x 10 split, stratified, with both forced tags (`ForcedIIDFromGrouped` from the place step, `ForcedIIDFromTemporal` from the time half) is what the tree gives when the sites and dates are not released. I measured the alternatives that can be built: they do not change the ranking or the TP-4 claim. Three things need a note or a reviewer's eye: the tree has a question no answer fits, the group basis gives its shift in the wrong metric, and the forced step is not cited past `[CLI.dated]`.

**Tree walk (SPLIT-36), from `Clinical Study`**

- `[CLI.meets]`: the use case is "a palliative care service like those in the study". PiPS2 validates tools meant for UK palliative services in general, so the answer is another site, and the **Place step**. Later patients of the same services are also part of the use case. By the tree's rule, a use case that meets both takes the place step, and its time basis names the later time as untested. The time basis does this ("A dated release would test patients recruited later").
- `[PLACE.several]`: **no answer fits.** The data was collected at 27 sites, but no site column ships. `setting` is three kinds of service, and three groups count as one under the enough-groups check. "yes" needs a key. "no" reads "one place or group", which is false here. The Fill-in step has this branch (`[FILL.key]` leading to `L-FILL.no-key`), but the Place step does not. Taking "no" goes on.
- `[PLACE.units]`: one row per patient. No full-feature duplicates in the raw 1,833. The hidden-groups probe has no hits, and near copies at 0.85 cover 0.5% of rows with s_id -1.000. So the answer is no, and the walk ends at **`L-PLACE.random`** (`ForcedIIDFromGrouped`).
- The later-time half, which gives the time basis:
  - `[CLI.dated]`: no date in the raw rows. Next is the **Order and windows step**.
  - `[ORDER.order]`: no. The IDs run by setting. I checked the order within each setting against something dated independently of it, survivors' follow-up (assuming one censoring date, entry date = censor date − days_followed):

| Setting | Survivors | Spearman, ID vs follow-up | p |
|---|---|---|---|
| community | 101 | -0.06 | 0.55 |
| hospital | 9 | 0.13 | 0.73 |
| inpatient | 25 | -0.29 | 0.16 |
| all | 135 | 0.07 | 0.39 |

  - Lag-1 band agreement along the ID equals the permutation null in every setting (p 0.16-0.88). The only trace is inpatient ID against band, Spearman -0.06 (p 0.03): too weak to rebuild an order from. Next is the **Forced step**.
  - `[FORCED.test]`: nothing measurable. Dating only the survivors goes through the outcome, so it does not count (SPLIT-32).
  - `[FORCED.reason]`: no person has signed `AssumedStationaryRelation`. The time basis gives the facts for and against, which is correct.
  - `[FORCED.risk]`: the agent answers no. For: one protocol over 20 months, one outcome source. Against: referral patterns and case mix move over the years, and the class shares differ sharply by setting (below). A deployment years later would see that.
  - `[FORCED.groups]`: one row per patient and no periods. The answer is no, and the walk ends at **`L-FORCED.random`** (`ForcedIIDFromTemporal`).
- **What ships:** `split_leaf = "L-PLACE.random"`, the IID regime, `TimeBasis("ForcedIIDFromTemporal")`, a group basis, and 3 folds x 10 repeats. The repeats are right: the train side is 1,165 rows, under 2,500 (SPLIT-33). The leaf, split and tags all match my walk.

**Measurements** (Log loss is the declared metric; LR is logistic regression with C=0.1; GBM is LightGBM with 200 trees and 8 leaves; "clinician" is the band shares of the clinician's weeks levels from training rows.)

Random, 3 x 10 stratified (the shipped regime):

| Model | Log loss | SD |
|---|---|---|
| LR | 0.7627 | 0.029 |
| GBM | 0.7608 | 0.028 |
| Clinician levels | 0.8452 | 0.019 |
| Class shares | 1.0334 | |

One setting held out, against random training rows of the same size. Both arms are scored on the same random half of that setting's rows, 10 halves each:

| Held-out setting | Test rows | Train rows | LR held out / random | GBM held out / random | Clinician held out / random | Class shares, gap |
|---|---|---|---|---|---|---|
| community | 233 | 1,281 | 0.465 / 0.416 (+0.050) | 0.482 / 0.422 (+0.061) | 0.667 / 0.582 (+0.085) | +0.137 |
| hospital | 59 | 1,630 | 0.968 / 0.975 (-0.006) | 0.906 / 0.874 (+0.033) | 0.952 / 0.949 (+0.002) | 0.000 |
| inpatient | 581 | 585 | 0.948 / 0.932 (+0.016) | 1.017 / 0.954 (+0.063) | 1.050 / 0.983 (+0.067) | +0.291 |

- Holding out a setting costs at most 0.063 log loss. Most of the cost is the shift in class shares between settings, which also hurts the clinician baseline. The model stays well below the clinician levels in every held-out setting (community 0.465 against 0.667, inpatient 0.948 against 1.050), so the TP-4 ranking holds under this stricter shift.
- Contiguous blocks of about 68 IDs within a setting, as pseudo-sites, 3 x 10: LR 0.7605 and GBM 0.7603, the same as random (difference -0.002 and -0.0005). This confirms that the IDs carry no site.

**Problems, ranked by `principles.md`**

1. **The tree has a gap at `[PLACE.several]`** (SPLIT-36: a question no answer fits goes to a reviewer).
   - Evidence: 27 sites in the study, no key in the file. The "no" branch and the leaf's title ("one place, the transfer untested") describe a single place, not several unkeyed ones. `split_tree.md` already lists this dataset as an example of `L-PLACE.random`.
   - Remedy, for a reviewer, with no change to the split: add a key question to the Place step, like `[FILL.key]`, with a "no key" leaf (`ForcedIIDFromGrouped`). Or reword the "no" branch to "one place, or several the data cannot key".
2. **The group basis states the place shift in the wrong metric and on the old task** (SPLIT-35: the overlap the random split leaves is to be measured).
   - Evidence: it says "holding out one setting moves ROC AUC by -0.02 to +0.04". On today's three-band target, in the declared log loss, the cost is -0.006 to +0.063 (table above).
   - Remedy: a text fix. State the cost in log loss, and note that the model still beats the clinician's levels in each held-out setting.
3. **The splits comment does not cite the forced step** (SPLIT-36: cite the IDs).
   - Evidence: it stops at "[CLI.dated] finds no date and the IDs give no order". It does not name `[ORDER.order]`, `[FORCED.test]`, `[FORCED.reason]`, `[FORCED.risk]` (agent answered no, open for a person), `[FORCED.groups]`, or the leaf `L-FORCED.random` that gives the `ForcedIIDFromTemporal` time basis.
   - Remedy: a text fix. Add the second walk's IDs and leaf, and the survivor follow-up check of the ID order (Spearman 0.07, n=135).
4. **Minor record text**: the CC of 2026-11-30 says "random patients, stratified, 3 x 3", but the definition ships 10 x 3 (README "Splits", which is correct under SPLIT-33). Remedy: correct the wording when the record is next edited.

**Checked and fine**

- **Collection facts:** Over Time, Time: Lost and Fixed Delay hold. Every survivor but one was followed for 90 days or more, so no label is in flight under a random split.
- **Regime:** new patients (one row each), so there is no cold-start issue.
- **Repeats of a patient (LEAK-42/43):**
  - Is the link above chance? There is no link: no exact profile shared (leak probe, 0.0% of test rows over 30 splits) and near copies at 0.5%.
  - Does the label travel with it? No: s_id -1.000.
  - Is there an order? No: the time probe gives p 0.62 for frame order.
  - LEAK-44 (a later record carrying an earlier label forward) does not apply.
- **The 5 unplaceable patients** (raw IDs 406, 449, 512, 828 and 909) are not duplicates. They are two pairs of different patients with identical key values plus one more.

**A probe artefact the main session should not raise as a leak**: the leak probe on the forced split reports a period-outcome "gain" of +0.674 (9 of 9 splits) on `delirium_last_week`. The probe took a symptom column (No / Yes / missing) as the "period". The gain only shows that a model fitted without one level of a feature predicts that level badly. There are no periods in this data.

</details>

<details><summary>Second round 2026-12-01: Domain practitioner</summary>

**Use-case critic, fresh panel (phase A): `pips2_clinician_survival_predictions`**

I read `dataset.py` and the README's "In brief", plus the record's front matter and comments. I also read `use_case.md` and `metrics.md` and searched the web for how prognosis is used in UK palliative care. I trained no model, so nothing below adds a new measurement. Every number is quoted from the definition or the record.

**Fit: approximate (I agree with the declared fit).** The target and the inputs are what a palliative team uses. But the model runs on day 3 using an estimate made on day 0, it never sees the patients who die first, and it is tested only on services it trained on. Under USE-8 those are known gaps.

`fit_reason` undersells the use case in one place. It says "refining them is our framing". But the Palliative Prognostic score (Pirovano 1999), which already ships as `pap_risk_group`, combines the clinician's survival estimate with findings. A published tool already does this correction, so the framing is an established clinical design, not only ours. USE-9 does not make the fit direct here, because the landmark and site gaps stay. The sentence should cite the PaP as precedent rather than call the framing ours.

**1. Inputs at the moment of prediction (USE-3, USE-6, USE-7)**

- **I have these:** my own estimates (the 30-day probability in tens and the weeks band), the agreed doctor-and-nurse estimate, the setting, symptoms, ECOG/KPS/PPS, pulse, the mental test, metastases, current anticancer treatment, the PaP/PPI/FPN scores, and the bloods by day 3. Keeping my estimate as an input is right under USE-6. Dropping the 3 patients without one is right under USE-7.
- **I would not have this in the form given:** a fresh estimate on day 3. In practice the team re-estimates at its day-3 review, using three days of change (intake, delirium, whether bloods were drawn at all). The dataset gives the model a three-day-old estimate. That is a stale input, not a leak.
- **I always have these, but the file lacks them:**
  - age and sex;
  - the primary site (only breast and prostate flags ship);
  - whether the estimate came from the doctor or the nurse (unflagged);
  - the separate doctor and nurse probabilities (they are in the 2022 release, which cannot be joined).

  The PiPS tools themselves do not use age, so this gap is moderate, not large. The record already names it.

**2. The target (USE-5)**

Days, weeks or months is what I act on, not a proxy:

- "days" means a last-days care plan, anticipatory medicines and a rapid discharge to the preferred place of death;
- "weeks" means hospice admission priority and telling the family;
- "months" means community care.

PiPS-B produces exactly these bands (14- and 56-day sub-models sorted into days, weeks or months), and PiPS2 scored the agreed estimate in the same bands. I want a probability for each band, ideally the two cumulative risks (dead by day 14, dead by day 56).

Two small mismatches:

- The bands count from entry, but the prediction is made on day 3, so "days" means 0-10 days after the decision. This is harmless and already stated.
- `use_case` names "eligibility for benefits". The UK Special Rules (SR1, formerly DS1500) turn on a horizon of 6 to 12 months, and no band separates that: the top band starts at 8 weeks. Benefits should be dropped from `use_case`, or named as something the target cannot serve.

**3. Does one row match one decision, and does the test match what I face (USE-10, USE-11)**

One row is one patient at one referral, and that is one decision. USE-11 applies cleanly: it is the first event per patient, one row each, with no grouping needed.

The test data is not what I would face. I would face new patients at my own service in a later year, or a different hospice. The site and the date do not ship, so only random patients of the same 27 services are tested. The record's own probe moves ROC AUC by -0.02 to +0.04 when one setting is held out (`group_basis`). The main deployment risk in this domain is calibration drift between services, for example community patients living longer, and nothing measures it here.

**4. Would I use it?**

As a second opinion beside my estimate, yes, if it were calibrated for my setting. The case for it: logistic regression scores log loss 0.771 against 0.832-0.854 for the band rates of the clinicians' levels, ahead on 30 of 30 splits (record, TP-4 bullet). In PiPS2, PiPS-B matched the agreed estimate (61% each).

What would make me trust it:
- calibration shown per setting;
- the behaviour without bloods shown, since bloods are missing for 210 patients, most of them inpatients.

What would make me distrust it:
- the patients are matched across the two releases on shared values rather than an ID, and 5 patients who cannot be placed are dropped, 4 of whom died within 30 days;
- there is no external service in the test;
- the 76 patients who died on days 0-2 are gone. They are exactly the "days" patients my team most needs to spot, and the model never sees them.

**Gaps between the dataset and the real decision, ranked by how much they change the task**

1. **The moment.** The real decision is at referral, often before bloods; PiPS-A exists because bloods are often missing. The dataset models a day-3 review that uses a day-0 estimate and leaves out 76 early deaths (USE-3, USE-4). The task becomes "re-triage of survivors on day 3" rather than "the referral decision". This is defensible, and it is what keeps the fit approximate.
2. **New service untested.** The site and date are not in the file, so the score stands for familiar services only (USE-8, USE-10). This is a known, accepted limitation and cannot be measured.
3. **Missing standard inputs.** Age, sex, the primary site and the identity of the estimator are absent (USE-6). This changes the signal a little, not the task.
4. **The ordinal target scored as nominal** (see the metric section). It changes which model wins on far misses.
5. **Benefits in `use_case`.** The bands cannot serve a 6-to-12-month rule. This is a wording issue only.

**What a domain expert would change**

- Name the PaP as the established precedent for correcting a clinician's estimate in `fit_reason` and `curation_comments` (USE-9 strengthens the use case, though the fit stays approximate).
- Remove "eligibility for benefits" from `use_case`, or say that the bands stop at 8 weeks while the Special Rules use 6 to 12 months.
- State plainly in `task_summary.known` that the clinician's estimate is from entry and is not refreshed at the day-3 prediction point.
- Ask UCL for site, recruitment date, age, sex and primary site. `splits_comment` already says this, and it would close gaps 2 and 3.
- Consider a no-landmark variant at entry without bloods, the PiPS-A setting, as the real decision at referral. It is a different dataset, not a fix to this one.

**Does the metric score my decision? Partly.**

`log_loss` over the three bands is a strictly proper rule on the probabilities. It is better than the ROC AUC fallback here, because the decision acts on absolute risk and the 2022 paper scores Brier and IPA (MET-1, MET-5, MET-8, MET-11 context, the same as heart_disease and gusto_i_mi_mortality). The unit is right: one patient. MET-6 and MET-7 do not apply: no source fixes a threshold, cost or k, so a hard-label score would be wrong. MET-9 does not apply either.

What log loss misses is that the bands are ordered and the target is declared ordinal. Putting 0.8 on "months" for a patient who dies within days costs the same as putting 0.8 on "weeks". A far miss is the more harmful error: no goodbyes, a failed rapid discharge.

The metric I would choose is the **ranked probability score**. It is strictly proper and sensitive to order, and over three bands it equals the sum of the Brier scores at the two cumulative cuts, dead by day 14 and dead by day 56. Those are exactly PiPS-B's two sub-models and the Brier framing of the 2022 paper. It is not in the library (no ordinal metric in `src/data_foundry`), so it would ship as a custom metric under MET-13. MET-10's "a new kind of score" factor counts for it.

If the curator keeps `log_loss`, the notes should say that it ignores the order of the bands.

Sources:
- Stone et al. 2021, PiPS2 validation: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8081241/ (PiPS-B 14- and 56-day sub-models sorted into days, weeks or months; PiPS-B 61% against the agreed estimate's 61%)
- PiPS protocol, Stone et al. 2018: https://link.springer.com/10.1186/s12904-018-0352-y
- PiPS development, BMJ 2011: https://www.bmj.com/content/343/bmj.d4920.abstract
- DWP Special Rules guidance: https://gov.uk/government/publications/dwp-factual-medical-reports-guidance-for-healthcare-professionals/the-special-rules-how-the-benefit-system-supports-people-nearing-the-end-of-life and https://www.gov.uk/guidance/send-an-sr1-medical-evidence-form (benefits turn on a 6-to-12-month horizon)
- Northern Ireland Special Rules page: https://www.communities-ni.gov.uk/articles/special-rules-how-benefit-system-supports-people-nearing-end-life
- Gold Standards Framework Proactive Identification Guidance 2022: https://www.goldstandardsframework.org.uk/cd-content/uploads/files/PIG/Proactive%20Identification%20Guidance%20v7%20(2022).pdf (coding by need, which correlates with days, weeks and months)
- Rules: `use_case.md` and `metrics.md`

</details>

<details><summary>Second round 2026-12-01: Blind review</summary>

**Verdict:** Include with changes. This is a real, honestly framed palliative-care prognosis task with clear signal that is far from trivial. The one change that matters: the target removes patients who died on days 0–2 after enrolment, which the source does not do.

**What the task is.** The data come from PiPS2, a prospective cohort of 1,833 UK patients with advanced cancer referred to palliative care across 27 services (CC0, UCL RDR). At enrolment, a doctor or nurse (or a prognostic model) predicts whether the patient will die within days (0–13), weeks (14–55) or months+ (56+). That prediction drives decisions about where care happens, discharge home or to a hospice, family conversations and fast-track funding. It is a genuine use, and PiPS-A/B, PaP, PPI and FPN were built for exactly this. All features are measured at baseline: blood tests, symptoms, ECOG/KPS/PPS performance status, metastases, clinician estimates, and scores computed from those. No later-measured column is included. The source's outcome-derived columns (dr_actual_agree, mdt_actual_agree, days, censoring) are not in the table.

**Concerns, most serious first.**

1. **The target is selected on the outcome: early deaths are dropped (moderate to serious).**
   - The target labels say "days (3-13)" (323 rows), while the source and the agreed-estimate column use "days (0-13)".
   - The source file (`PiPS_Secondaryoutcomes_Nov2020_Plos.xls`, column "days from study entry until died or censored") has 77 patients who died on day 0, 1 or 2 (12, 29 and 25 of them in the source rows I could not match).
   - I matched prepared rows back to the source on lab and vital-sign values. Of the 74 unmatched source rows, 66 died on days 0–2.
   - The 1,833 → 1,748 drop is therefore mainly these early deaths, plus 1 patient censored before day 56 (dropping that one is correct) and about 7 others I could not explain.
   - The papers do not exclude early deaths. PLOS ONE 0267050 says: "This analysis used complete cases only (clinician prediction of survival and survival status up to two months [56 days])", and it analyses 1,831/1,833 patients.
   - At prediction time nobody knows who will die within 2 days, so the exclusion conditions on the future. It also removes the easiest "days" cases.
   - **Change:** put the day 0–2 deaths back as "days (0-13)". That gives about 400 rows in the days class, which matches the source's 405.

2. **The three source files had to be linked, and I could not fully check how (moderate, mostly resolved).**
   - The three CC0 spreadsheets cover the same 1,833 patients in different row orders. Their ID columns do not link them: same IDs 1..N, but row-wise WBC agreement is 0.4% and ECOG agreement is 0%, while the sorted values are identical. The clinician-predictions file has no ID at all.
   - In the prepared table, columns from different files line up as they should if the linking was right:
     - agreed_survival_estimate against clinician_survival_30d is strongly concordant (for example, 30d = 90% → 309/320 "months").
     - The agreed estimate is correct for 61.3% of rows, against 61.9% reported in the paper.
     - on_anticancer_treatment (227 Yes) roughly matches therapies_excl (230).
   - So the linking looks correct. Still, the preparer should document the matching method and check that no rows were mislinked, especially among the ~7 unexplained drops.

3. **Clinician estimates and derived scores are features (minor; acceptable, but should be stated).**
   - Columns: clinician_survival_weeks, clinician_survival_30d, agreed_survival_estimate, pap_risk_group, ppi_group, fpn_survival_30d.
   - All are made at baseline, so this is not leakage. It does make the benchmark "model plus clinician opinion".
   - The column overlap is real: the agreed estimate contains the doctor/nurse estimates, and the PaP/PPI/FPN scores are functions of included columns.
   - LightGBM, 5-fold CV:

     | Feature set | Accuracy | Log loss | OvR AUC |
     |---|---|---|---|
     | All features | 0.647 | 0.758 | 0.813 |
     | Without clinician columns | 0.616 | 0.786 | 0.797 |
     | Clinician columns only | 0.598 | 0.825 | 0.768 |
     | Raw features only (no derived scores) | 0.620 | 0.795 | 0.791 |

     Baselines: majority class 0.472 accuracy, prior log loss 1.033.
   - There is real signal, the task is not trivial, and it is close to the clinicians' own ceiling. The table can stay as is, but the description should say clinician predictions are inputs.

4. **Split (minor).** The 3×10 random split is reasonable. There is no site or date column, so neither a site-grouped nor a time-based split can be built. There are no duplicate rows and no duplicate feature vectors.

5. **Preparation (minor).**
   - The classes are ordinal (days < weeks < months), but they are scored as nominal multiclass. That is acceptable.
   - Missing lab values are left as NaN: about 180–310 per lab, plus 339 for fpn_survival_30d and 189 for pap_risk_group. That is fine.
   - months_diagnosis_to_terminal_disease is 0 for 1,018 rows. This is plausible: these patients were diagnosed already terminal.
   - Categorical columns are typed correctly.
   - The source has no age, sex or full primary-site variables. That limits the task but does not make it wrong.
   - No training-weight column is assigned, and none is needed.

**What I could not check.**
- The preparer's exact method for linking the three files. I inferred it was correct from how the columns line up.
- Why the ~7 non-early-death rows were dropped.
- That every prepared row maps to the right survival time, because my value-key match has collisions: 1,778 unique keys for 1,833 rows.
- The UCL RDR landing page returned 403. I used the figshare API metadata and the downloaded files instead.

</details>

<details><summary>Second round 2026-12-01: Task gamer</summary>

**How far the task can be gamed**

I found no exploit worth taking. Every leak attack I tried moved log-loss by no more than the random-column noise (about ±0.003 mean, ±0.02 per split). The kit matches the published PiPS2 files. Its one filter, which drops patients who died before day 3, agrees with the stated prediction point.

**Baselines**

All baselines are scored with `score.py` over the 30 shipped splits.

| Model | Mean log-loss | SD |
|---|---|---|
| Prior only | 1.0334 | |
| Untuned LightGBM (100 trees, learning rate 0.1, 31 leaves) | 0.9762 | 0.043 |
| Mildly regularised LightGBM, the reference for gains below (200 trees, learning rate 0.03, 15 leaves) | 0.7829 | 0.020 |
| Slow, regularised LightGBM | 0.7546 | 0.015 |
| L2 logistic regression, C=0.03 (log labs, missing-value indicators) | 0.7564 | |

- **Noise:** adding a random column to the reference LightGBM changed the mean by +0.0014, −0.0026 and −0.0001 over three seeds. Per split the change ranged up to ±0.02.
- **Untuned model:** most of its loss comes from overfitting. The better honest models beat it by about 0.22. That is tuning, not a flaw.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| none | No attack beat the noise | attacks | 0.7829 | ≥ 0.7815 | ≤ −0.0014 mean, per split −0.014 to +0.011 | n/a | none needed |

**Flaws that hurt an honest model**

None found.
- **Training rows:** censored patients are all kept, and all were followed for at least 90 days, so their "56+" label is known (133 rows).
- **Excluded rows:**
  - 77 patients died before day 3. Dropping them is consistent with predicting three days after entry.
  - The roughly 7 other dropped rows lack ECOG or the clinician estimate. That is not driven by the label.
- **Better honest model:** a better model (0.755) is tuning, not a flaw in the training set.

**Strong features that are signal, not leaks**

- **`agreed_survival_estimate`, `clinician_survival_weeks`, `clinician_survival_30d`:** clinician predictions recorded at entry. For example, 659 of the 944 patients predicted "months" lived 56 days or more.
  - I checked `agreed_survival_estimate` against the source file `a.xls` (`mdt_3categories`) by matching lab values. 1,594 of the 1,595 matched rows agree, so it is the same patient's estimate made at entry, not a mismatched join.
- **Missing blood results (182 rows):** 40% of these patients are in "days (3-13)", against 16% of those with bloods. In the study, patients without bloods are the ones scored with PiPS-A. A deployed model sees the same missingness, so it is signal.
- **`fpn_survival_30d` and `pap_risk_group`:** scores computed from entry data. They are identical to the source values (maximum difference 0).

**Attacks that found nothing**

Numbers are the change in mean log-loss against the reference LightGBM (0.7829).

- **Row position as a feature:** +0.0003, per split −0.010 to +0.011.
  - Label rate by position decile is flat.
  - Agreement between neighbouring rows' labels is 0.372, against 0.375 expected by chance.
  - Kit order is unrelated to source ID (correlation 0.009).
- **Format features alone** (decimal count and missing-value flag per column): 1.0262, against the prior's 1.0334. All of the small gain comes from the missing-blood flags.
- **Decimal counts added to the model:** −0.0014, per split −0.014 to +0.011, which is noise.
  - Lymphocyte and neutrophil counts with 2 decimals, and CRP with 1 decimal, track the label weakly. CRP with 1 decimal has 65% "months", against 47% overall.
  - This is most likely a lab or site recording format. It is a weak site proxy, not a leak.
- **Value counts over all rows (train and test):** +0.0042, which is worse.
- **Copies across the split:**
  - There are no duplicate feature rows.
  - The nearest training row is never identical (minimum standardised distance 0.14, median 1.84). A nearest-neighbour label attack is pointless.
- **Things the task does not have:**
  - No sample weight.
  - No time column.
  - No group or ID column.
  - No column scaled over all rows: the labs are raw source values.

**Comparing the kit with the published files**

The kit was compared with the three figshare files.
- **Matching:** 1,723 of 1,748 kit rows match one row of `b.xls` on lab values (the rest have duplicate keys). For every matched row, the label equals the source survival days cut at 13 and 55.
- **Changes in preparation:**
  - Rows with fewer than 3 days of survival were dropped, plus one censored at day 4 and a few with missing ECOG or clinician estimate.
  - FPN at 15 and 60 days and the coarse clinician estimate (<3, <6, >6 weeks) were dropped.
  - No rounding or other changes.
- **Looking up rows in the source:** this works. Matching on labs gives the exact survival days, so the label is trivial. As instructed, I have not ranked it.
- **Source files are not row-aligned:** the files share no common ID; `b.xls` and `a.xls` disagree on patient ID 1, and `c.xlsx` has no ID column at all. The kit was evidently joined correctly, by values.

**What I could not check**

- **When the bloods were drawn:** the kit says results "up to" day 3. The source has no draw date, so I cannot confirm whether any bloods were taken after entry, or whether the timing depended on the patient's condition.
- **When the agreed estimate was made:** I assume it was recorded at entry, as described. The source has no timestamp.
- **Competition write-ups:** there are no competition forums for this dataset, and the web search found no leak or "magic feature" discussion of PiPS2 ([PMC7936528](https://pmc.ncbi.nlm.nih.gov/articles/PMC7936528)).

</details>

<details><summary>Second round 2026-12-01: Precedents</summary>

**Precedent checker, fresh panel (phase A): pips2_clinician_survival_predictions**

I checked today's definition (definition, README text, record front matter and `## Comments`) against the decision register, the Cases tables, the sibling records and the other definitions on the same split leaf. I ran two measurements.

**Summary.** Four of the five decisions follow their precedents. One departs without a stated reason, and it is a labelling point: the metric is declared `from_context`, but the target is now three classes, where the fallback is already log loss. The score does not change. What changes is the declared origin (MET-11), and the case is counted toward a later rule refinement. Three wording points follow at the end. None of them changes a decision.

| Decision | Result | Closest precedents |
|---|---|---|
| 72-hour landmark, the 76 early deaths leave | consistent | 2_month_survival_rate_prediction (day 3, alive after day 3; Lennart 2026-10-12, 2026-10-20); support_physician_survival_estimate (screening 2026-11-30, "4,232 alive after day 3"); physionet_challenge_2012_icu_mortality (48-hour landmark, set by the source) |
| Keeping the bloods and their gap under the landmark | consistent, a fact sets it apart (stated, see note 1) | against 2_month_survival_rate_prediction (`edu`, `income` dropped, Lennart 2026-10-26) and mic (retired as `Class-dependent Recording`, Andrej 2026-11-26) |
| Target: three survival bands | consistent | the source's own bands (validation paper, the agreed estimate); USE-5 "at the resolution they act on"; mortgage keeps its 3 classes (Lennart 2026-10-22) |
| Log loss "from context" | departs without a reason (origin label only) | 18 multiclass v0.2 definitions declare `Metric.fallback` (log loss); gusto_i_mi_mortality and heart_disease (binary, context log loss; Lennart 2026-11-29) |
| Content join of the validation release | consistent | 2_month_survival_rate_prediction (support2 linked to ICPSR on content; Lennart 2026-10-12, built by Andrej 2026-11-23); lung_cancer_epithelial_genexp (Andrej 2026-11-13) and sdss_dr17_star_galaxy_quasar (Andrej 2026-11-25), where inputs from a second table joined the features; economic_well_being_prediction_challenge (join bar, Andrej 2026-11-24) |
| Forced random split, nobody asked UCL for sites or dates | consistent | deafness_gene_carrier_hearing_loss and pheochromocytoma_paraganglioma_metastasis (the other two `L-PLACE.random` definitions, both `ForcedIIDFromTemporal` with a group basis, Lennart 2026-11-29, no request to the data owner); SPLIT-35 cases bioresponse and covertype; chesapeake_bay_bird_banding_zi_isdm ("on request" is not a blocker, Andrej 2026-10-30, EV-4) |

**1. Landmark at day 3.** This follows SUPPORT. `2_month_survival_rate_prediction` predicts at study day 3, keeps the 8,967 patients alive after day 3 and counts the 60-day outcome from entry. Here the bands are also counted from entry and only patients alive on day 3 are kept. One fact differs: in SUPPORT the inputs and the physicians' estimate date from day 3 by design. Here the clinician's estimate is from entry, so the team at the landmark knows three more days than the model sees. `fit="approximate"` and `fit_reason` already cover this. The counts check out: I measured 323 / 600 / 825 rows across the three bands, 1,748 in all, as the README says.

**2. Bloods and their gap.** The register flags opposite outcomes under LEAK-10: 61 keep decisions against 4 exclude, and 20 keep against 2 exclude for the "post-outcome feature" mechanism. Two pairs are real and close:
- In 2_month_survival_rate_prediction, `edu` and `income` were dropped (Lennart 2026-10-26). They come from an interview on days 2-7 and are missing more often among the dead.
- mic was retired (Andrej 2026-11-26) because its blanks follow death through how the file was put together.

I checked whether the bloods gap still carries the outcome after the landmark. On the 1,748 shipped rows, 164 patients have no bloods. They die in the days band in 42.1% of cases against 16.0% of the others; in inpatient units it is 51.2% against 21.2%. So the gap still points to the outcome. What sets PiPS2 apart:
- The bloods count when "available within 72 h", so whether a patient has them is known at the day-3 prediction point (USE-3, USE-6). SUPPORT's interview runs past its day-3 point.
- The gap has a clinical cause documented in the protocol (bloods only from routine care for patients without capacity). mic's came from how the file was filed.

That is a real distinguishing fact, and it is the landmark itself, which is written down. Andrej's mic call and this one do not drift.

**3. Three bands.** The bands are the source's own: the validation paper's outcome bands and the bands of the agreed estimate, which is now an input. Both papers score the % correct over three bands. This is the resolution the actor acts on (USE-5). The SUPPORT siblings are binary because their estimate and source are 2-month figures, so the two choices do not conflict.

**4. Content join.** It follows the SUPPORT link in method: a key from shared values, the outcome as the independent check, and no guessing.
- 1,826 of 1,833 patients match one to one (99.6%).
- The release's bands agree with `days_followed` on 1,824 of 1,824 kept patients.
- The 2026-11-24 economic_well_being bar (99.9% within a tolerance) measures something else and does not transfer directly.
- Keeping the clinician's and the team's agreed estimates as inputs follows breast_cancer_prediction (BI-RADS kept, Lennart 2026-10-15). It is set apart from 2_month_survival_rate_prediction's exclusion (Lennart 2026-10-26) by the actor, and the README says so (USE-6).
- The validation release is declared as a `role="part"` source, as definition_fields.md asks.

See note 2 for a small finding on the dropped patients.

**5. Forced split without asking UCL.** No precedent makes a request to the data owner a condition for shipping a forced split. Both `L-PLACE.random` siblings ship without one, and pips2 goes further than they do by naming the request as a future step in `splits_comment`. Asking appears elsewhere only as one option in an issue's table: ed_uti_urine_culture_prediction option F, economic_well_being option C. Both siblings write down who chose forced over an assumed stable relation (Lennart 2026-11-29). pips2's time basis lists arguments for a stable relation but names no person. Andrej's CC of 2026-11-30 ("both forced tags ... checked and kept") covers this.

**Drift and third-exception check.**
- Andrej (gusto 2026-11-25, danish_ed_triage and nhamcs 2026-11-30, pips2 2026-11-30) and Lennart (heart_disease, gusto, both confirmed 2026-11-29) go the same way on context log loss for clinical risks.
- Andrej's LEAK-10 calls (mic retired, pips2 kept) are set apart as shown above.
- The context log-loss cases apply a clause of MET-11 and are not exceptions, so the "third exception, amendment due" trigger does not strictly fire. The pattern does recur in four binary clinical cases: heart_disease, gusto_i_mi_mortality, danish_ed_triage_30day_mortality and nhamcs_ed_death_after_triage. Only the first two are in the MET Cases table. That supports the refinement Andrej's CC defers, but pips2 should not be counted in it (issue below).

**Issue drafted for the review (the one departure without a reason)**

1. **Declare the three-band metric as the fallback rather than "from context"?**
   * **Problem:**
     - The `from_context` log loss was chosen while the target was death within 30 days, against the ROC AUC fallback. The same day the target became three bands, and for a multiclass target the fallback is already log loss (MET-8).
     - MET-11 allows `context` only when the default "would score the wrong thing"; here the default is the same metric. The 18 other multiclass v0.2 definitions all declare `Metric.fallback`, including the ordinal ones (cardiotocography, dementia_prediction, chicago_traffic_crashes, hepatitis_c_prediction, ljubljana_primary_tumor) (MET-11).
     - The Assessment of 2026-11-30 counts pips2 as "the fourth such case" for the coming metric-rule refinement, which would inflate that count.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Fallback, the reason kept | `Metric.fallback(reason=...)` keeps the source search (C-statistics, % correct, Brier/IPA) and adds that the use case acts on band probabilities, which log loss scores; pips2 leaves the count of context cases | matches the 18 multiclass precedents and MET-11's wording; the count for the refinement stays honest | only the label changes; the rebuilt spec changes `origin` |
     | b | Keep `from_context`, as an exception | add the fact that sets it apart: the 2022 paper scores calibration (Brier, IPA), so log loss would be chosen even if the fallback were something else | no change to the definition | the first multiclass context declaration that names the fallback's own metric; the context origin is then empty of meaning for multiclass tasks |
     | c | Change the rule | amend MET-11: `context` may name a metric that equals the fallback when the source's own scores argue for it | settles all such cases at once | a rule change for a label |

   * **Recommendation:** a. The score is the same, and only the declared origin and the case count change. **Decision:** a, b or c?

   **MET-8** (Should): for the same goal, prefer the probabilities; the fallback is `roc_auc` for binary and `log_loss` for multiclass tasks.
   **MET-11** (Must): every metric has one origin. `context` applies when the source defines no metric but the task makes one obvious, so that the default would score the wrong thing; otherwise the fallback.

**Notes (wording, no decision changes)**
1. The README bullet on the bloods still argues under LEAK-10's late-pull clause, with numbers from before the landmark (210 of 1,829; "33 patients with bloods died within 72 hours, so some values postdate the prediction point"). Under the landmark that clause no longer applies: every blood result and every gap is known by day 3. The bullet's reason should say so, with the shipped-row numbers above (164 without bloods; days band 42.1% against 16.0%).
2. Join details:
   - The README offers "the setting agrees on every patient" as a check on the join, but `setting` is one of the join keys, so it is not an independent check. Only the outcome agreement is.
   - Of the five patients dropped as unplaceable, the pair 828/909 has identical candidate rows in the validation release: both no treatment, agreed estimate "Days". These two could be kept without choosing a row. The pair 406/512 differs ("Weeks" against "Days") and is truly unplaceable. The fifth, 449, is unplaced for another reason I did not look into.
   - The validation release codes the treatment flag as 1 or blank (230 against 1,603), so reading a blank as "No" is plausible.
3. The README's "Not read" bullet means the 2022 release (doi 10.5522/04/19212984), not the validation release that is now joined. A reader may take the two for each other.

</details>

<details><summary>Second round 2026-12-01: Advocate</summary>

**Advocate, opening brief: pips2_clinician_survival_predictions (second round, 2026-12-01)**

My position is to ship after text fixes. No decision falls on validity. Below are seven points, strongest first.

**1. The 72-hour landmark (#1 D) is not selection on the outcome. It moves the prediction point, and the 76 day-0-2 deaths happened before that point.**
- **Claim.** The blind reviewer's objection ("the exclusion conditions on the future") treats entry as the prediction point. The shipped prediction point is day 3 (`LANDMARK_DAYS = 3`, README "Prediction point"). At day 3 those 76 patients are already dead, so no team decides anything for them on day 3. That is the population at the prediction point, not a filter on a later outcome.
- **Evidence.**
  - The counts reproduce exactly: 76 deaths, 13 of them on day 0, leaving 1,748 rows split 323 / 600 / 825 (claim audit).
  - The blind reviewer's "about 7 unexplained" drops are all accounted for: 1,833 − 3 without an estimate (USE-7) − 5 unplaceable in the join − 76 early deaths − 1 censored on day 4 (LEAK-23) = 1,748.
  - Precedent: 2_month_survival_rate_prediction (SUPPORT) predicts at study day 3, keeps only patients alive after day 3 and counts the outcome from entry. It drops the 138 who died on day 3 because "they are dead at the prediction point" (Lennart 2026-10-12/20). The precedent checker found pips2 consistent with it.
- **Rule.**
  - LEAK-22 (Must, P4) forbids dropping a row for an event *after* the prediction point. These deaths fall before it, so LEAK-22 does not fire.
  - USE-3 (Must, P3) asks only that the prediction point be named and kept to. It is.
  - The domain practitioner calls the day-3 re-triage "defensible". The cost is fit, not validity, and `fit="approximate"` already declares it (USE-8).
- **Why it outranks the objection.** Putting the early deaths back means returning to option A at entry. That brings back the LEAK-10 problem (Must, P4) that D was chosen to remove:
  - 33 patients with bloods died within 72 h, so some of their blood values may postdate entry.
  - Patients without bloods died on days 0-2 in 20.5% of cases, against 2.0% for the others.

  The landmark is a definition-level fix (filter and re-target), which is the rung of the remedy ladder LEAK-7 prefers. The early deaths are also the easy cases: 56 of 76 got a 0% estimate. Dropping them makes the task harder for model and clinician alike on the same rows. It does not inflate the score.
- **Concession (devil's advocate, problem 1).** `days_followed` counts calendar days. The 31 kept patients who died on day 3 (19 of them with bloods) may have died before 72 h. So "every blood result precedes the prediction point" holds only to the day.
  - SUPPORT drops its day-3 deaths, so consistency leans toward a day-4 cut.
  - Mildest remedy: reword the claim to "to the day". The exposure is at most 19 rows (1.1%), and the traceable gap gain on the shipped task is nil: +0.0001 log loss, 18 of 30 splits (column auditor).
  - If the curator wants D "safe by construction", day 4 costs 31 rows (days band 323 → about 292). This is a curator call, and either option keeps the dataset.

**2. The join (#5 B) is correct, and the joined estimate is an entry input, not a leak.**
- **Evidence.**
  - Survival bands agree on 1,827 of 1,828 linked patients.
  - On the 207-208 patients linked without bloods (the weakest keys), agreement is 1.000. Under permutation it is 0.397, with a maximum of 0.488 over 200 permutations (claim audit, devil's advocate).
  - The agreed estimate alone is *weaker* than the clinician's weeks estimate in every band (OvR AUC 0.807 / 0.577 / 0.755 against 0.832 / 0.602 / 0.793). It agrees with the target on 61.3% of patients, against 61.9% in the 2022 paper. An estimate formed with hindsight would be stronger, not weaker.
  - The blind reviewer, who saw no notes, independently concluded "the linking looks correct".
- **Rule.** USE-6 and LEAK-37 hold. Precedent: the SUPPORT/ICPSR content join (precedent checker, "consistent").
- **Concession: text only.**
  - 1,828 patients match one to one, not 1,826.
  - ID 449 is a near match (ALP 1067 vs 4067), not a duplicate key.
  - The pair 828/909 could be placed, because both candidate rows hold identical values.
  - "Setting agrees" is no check, because setting is part of the key.
  - Remedy: fix the text in CC-4, the README and the PR body. Recovering the 3 rows is optional, at most 3 days-band rows.
  - On ID 1754, I side with the devil's advocate: the release bins `days` regardless of censoring and its death flags are 0, so dropping the row is right (LEAK-23).

**3. The task is worth benchmarking (P6). It beats the clinician on every split, including the strongest clinician baseline.**
- **Evidence.**
  - A multinomial LR fitted on all three clinician columns scores 0.827. LR on all features scores 0.781 at C=1, 5.5% lower, ahead on 30 of 30 splits; with C=0.03 it is about 9% lower (claim audit).
  - The devil's advocate finds 5.8-10.4%, ahead on 29-30 of 30 splits.
  - When a whole setting is held out, the model still beats the clinician's levels in each one: community 0.465 vs 0.667, inpatient 0.948 vs 1.050 (split auditor).
  - Every test fold has every class; the smallest class count per test fold is 107 (MET-2, TP-5).
- **Rule.** TP-4 holds. This is the job the dataset was added for: it replaces breast_cancer_prediction as a task where models correct a clinician.
- **Concession.** The README's 7.3-11.1% margins are measured against the weaker level-rate baselines. The 0.759 LightGBM configuration is not named, and default LightGBM (0.976) loses to the clinicians on every split. Mildest remedy:
  - add the clinician-only LR baseline (0.827) to the TP-4 bullet;
  - name the LightGBM configuration;
  - say that untuned default boosting overfits on about 1,165 training rows.

  This is a note, not a value failure: tuned and regularised models clear the bar on 30 of 30 splits.

**4. Log loss (#2) is the right metric. Only the origin label is wrong.**
- **Evidence.** No unique source metric exists (claim audit, MET-5 holds). The use case acts on band probabilities, and the 2022 paper scores calibration with Brier and IPA. The domain practitioner agrees log loss beats ROC AUC here.
- **Concession (MET-11, Must).** With a three-band target, log loss *is* the MET-8 fallback. Remedy: declare it as `Metric.fallback(...)` and keep the reason text. The score does not change, and pips2 leaves the count of context cases.
- **On the ordinal objection (ranked probability score).** MET-8 sends multiclass targets to log loss, and five ordinal v0.2 definitions ship log loss as their fallback: cardiotocography, dementia_prediction, chicago_traffic_crashes, hepatitis_c_prediction and ljubljana_primary_tumor. An ordinal-metric rule would be a cross-dataset amendment for the knowledge skills. It is not a reason to hold this dataset. Treat like cases alike.

**5. The forced random split (#4 A) is the only split the file allows. No precedent makes a UCL request a condition for shipping.**
- **Evidence.**
  - Site and date are absent, and IDs carry no site: contiguous ID blocks score the same as random, LR 0.7605 vs 0.7627 (split auditor).
  - The two other `L-PLACE.random` definitions, deafness_gene_carrier_hearing_loss and pheochromocytoma_paraganglioma_metastasis, ship the same way without a request (Lennart 2026-11-29).
  - For chesapeake_bay_bird_banding_zi_isdm, "on request" was not treated as a blocker (Andrej 2026-10-30).
  - pips2 already names the request as a future step in `splits_comment`.
- **Rule.** SPLIT-35 and SPLIT-36 hold, and the leaf and tags match the split auditor's walk.
- **Concession.** The `group_basis` figure (−0.02 to +0.04 ROC AUC) was measured on the superseded binary task. Remedy: restate it on the shipped task in log loss.
  - The split auditor's figure is +0.002 to +0.063 per model, with the model still ahead of the clinician in every setting.
  - The devil's advocate's figure is +5% to +16%.

  Sending the UCL request costs nothing and needs no hold. The decision to sign off the split stands either way.

**6. The bloods and their gap, under the landmark, are known at the prediction point. Keeping them is LEAK-10-clean. Only the note is wrong.**
- **Evidence.**
  - Whether a patient had bloods by 72 h is a fact at day 3, so the gap is an input state (USE-6), not missingness written after the outcome.
  - A no-bloods flag adds +0.0001 log loss (18 of 30 splits); a flag for "no bloods although AMTS ≥ 4" adds −0.0003 (column auditor).
  - Dropping the bloods, PaP and FPN costs LR 0.014 log loss (28 of 30 splits).
  - The precedent checker separates this case from mic (a gap from how the file was filed) and from SUPPORT's `edu`/`income` (an interview running past day 3). The distinguishing fact is the landmark itself, which is written down.
- **Concession (column auditor, problem 2).** "Capacity is not in the file" is wrong: AMTS < 4 stands in for capacity, and about 36% of the gap are patients with capacity. The README bullet still argues under the late-pull clause with pre-landmark numbers.
  - Remedy: rewrite the note on the shipped rows (164 without bloods; died in the days band in 42.1% of cases vs 16.0%).
  - Say that the 72 h window is stated in the sources only for patients without capacity, under the protocol's "single time point".

  This is a quality item (P7). The verdict does not change.

**7. Everything else is text, and fixing it is cheap and safe (P7, remedy ladder: fix it, no hold).**
- Stale counts on the shipped rows: treatment 227 (not 230); PaP missing 189 and FPN missing 339 (not 238 and 399); 12 rows where lymphocytes + neutrophils exceed WBC, not 11 (one of them, row 1678, looks like a copied cell: blank it or name it).
- "3 x 3" should read 10 x 3.
- `fit_reason` is 83 words: trim it. The "0 warnings" in the review is stale.
- `clinician_survival_30d` is floored to tens, so 0 means 0-9% and 90 means 90-100%.
- The agreed estimate is AMPES with a fallback for about 20 patients.
- Name the PaP as the precedent for correcting a clinician's estimate (domain practitioner, USE-9).
- Drop "eligibility for benefits" from `use_case`: the bands cannot serve the 6-12-month Special Rules horizon.
- State that the clinician's estimate is from entry and is not refreshed at day 3.

None of these touches validity (P1-P5).

**Judgment record**
```text
Verdict: ship after changes (text; optionally day-4 landmark or 3 recovered join rows).
Validity: USE-3 holds (day-3 landmark); LEAK-22 not triggered (deaths precede the prediction point; SUPPORT precedent); LEAK-10 holds to the day (≤19 day-3 deaths with bloods; traceable gain nil); USE-6/LEAK-37 hold (join correct, permutation 1.000 vs 0.397); SPLIT-35/36 hold (forced random, siblings).
Value: TP-4 holds (LR 0.781 vs fitted clinician-only 0.827, 30/30); MET-2 holds.
Quality: MET-11 origin label to fallback; stale counts and notes rewritten; AMTS/capacity note.
For the curator: day 3 reworded vs day 4 (31 rows); UCL request optional, not a hold.
```

Every number above comes from the panel's reports and the definition; I ran no new measurements.

</details>

<details><summary>Second round 2026-12-01: Critic</summary>

**Critic, opening brief: pips2_clinician_survival_predictions (second round, 2026-12-01)**

I don't argue for exclusion. The task is real, the join is correct (band agreement 100% on the no-bloods links against 40% permuted; devil's advocate, claim auditor), and the gain over the clinicians holds: LR 0.781 against a fitted clinician-only LR at 0.827, 30 of 30 splits. I argue the dataset ships only after the changes below. Point 1 needs a curator decision. The rest are definition and text fixes.

**1. The use case and the prediction point disagree, and the 76 early deaths fall in that gap (validity; USE-3 Must, USE-8 Must; decision #1 D).**
- **Problem.** `use_case` says "Shortly after referral, ... whose team has just estimated how long the patient will live, refines that estimate". The task predicts on day 3 and removes the 76 patients who died on days 0-2. Measured against the use case as written, that removal selects on the future. The blind reviewer, who saw no notes, read it exactly that way.
  - The source papers do not exclude early deaths: the 2022 paper analyses 1,831 of 1,833.
  - The source's "days" band is 0-13, about 403-405 patients; 323 ship.
- **Effect.** About a fifth of the "days" class leaves. The practitioner calls them "exactly the 'days' patients my team most needs to spot". The model also gets a three-day-old estimate that a real day-3 review would refresh. Under the declared day-3 point this is a landmark, not a leak, and SUPPORT's sibling does the same. So the fault is the mismatch, not the landmark itself.
- **What the landmark bought.** The traceable blood-gap gain it was meant to remove is still nil on the shipped task: no-bloods flag +0.0001 log loss, better on 18 of 30 splits (column auditor).
- **Remedy (mildest that works).** Make the two agree.
  - Either keep D and rewrite `question`, `use_case` and `fit_reason` as a day-3 review of patients still alive. Those fields must state that the clinician's and the agreed estimates are from entry and not refreshed, and that the earliest deaths are outside the task.
  - Or have Lennart reopen #1 for A: entry, all patients, the LEAK-10 late-pull note.
  - Either way, drop "eligibility for benefits" from `use_case`. The UK Special Rules turn on 6-12 months, and no band separates that (practitioner).

**2. The landmark is safe only to the day, and the 72-hour window is sourced for only some patients (validity; LEAK-10 Must, USE-3 Must).**
- **Day counts.** `days_followed` comes from NHS Digital death dates, so "alive on day 3" can mean about 48-96 hours. 31 kept patients died on day 3, 19 of them with bloods (devil's advocate). So the claim that every blood result precedes the prediction point (PR comment, `fit_reason`) does not hold by construction.
- **The window.** The protocol and the validation paper state the ±72 h window only for patients without capacity. For patients with capacity no window is stated (column auditor).
- **The gap after the landmark.** Patients without bloods still fall in the days band at 42.1% against 16.0% (inpatient units 51.2% against 21.2%; precedent checker). The README bullet still argues with pre-landmark numbers (210 of 1,829; "some values postdate the prediction point").
- **Remedy.** Landmark at day 4 (`days_followed >= 4`, 31 more rows leave) if "safe by construction" is the reason D was chosen, which Andrej's request for "a safe but fully realistic task" suggests. Otherwise reword the claim to "to the day". In both cases, write the window as sourced only for patients without capacity and restate the gap note on the shipped rows.

**3. The split limitation was measured on a task that no longer ships (validity, Should; SPLIT-35; decision #4).**
- **Evidence.** `group_basis` cites "-0.02 to +0.04 ROC AUC". That is one repeat, on the binary 30-day target, before the landmark and before the join. On the shipped task in log loss:
  - Devil's advocate: holding a setting out is worse in all three settings, by +5% to +16%.
  - Split auditor: up to +0.063 log loss, though the model still beats the clinician levels in every held-out setting.
- **Effect.** The accepted limitation is real for calibration, which is what the metric scores.
- **Remedy.** Restate `group_basis` in log loss on the shipped task. The case for asking UCL for site, dates, age, sex and primary site (the AI's option B, which the practitioner also asks for) is now stronger. That is a curator call, not a blocker.
- Also add the forced-step IDs to `splits_comment` (`[ORDER.order]` … `L-FORCED.random`, split auditor).

**4. The margin over the clinicians is overstated, and it depends on configuration (value; TP-4 Must, the verdict holds).**
- **Evidence.**
  - The 7.3-11.1% margins are against per-level band rates. Against a fitted clinician-only LR (0.827) the margin is 5.5% (claim auditor), or 5.8-7.7% (devil's advocate).
  - Default LightGBM scores 0.976, worse than every clinician baseline on all 30 splits. The 0.759 comes from an unstated configuration.
- **Why it matters.** This dataset replaces breast_cancer_prediction, which was retired as Trivial on exactly this comparison (#167).
- **Remedy.** A note in the TP-4 bullet: give the clinician-only LR baseline, name the configuration behind 0.759, and say that untuned boosting does not beat the clinicians on 1,165 training rows.

**5. The metric's origin label is wrong, and log loss ignores that the bands are ordered (value; MET-11 Must, MET-8).**
- **Evidence.** For a multiclass target the fallback is already log loss. MET-11 allows `context` only when the default would score the wrong thing. All 18 other multiclass v0.2 definitions declare `Metric.fallback` (precedent checker, claim auditor). Counting pips2 as a context case would also inflate the count for the coming metric-rule refinement.
- **Remedy.** `Metric.fallback("log_loss", reason=...)` with the same source search. Add a note that log loss gives no credit for a near miss on the ordered bands. The ranked probability score (practitioner) is a cross-dataset rule question for the knowledge skills, not a change here.

**6. Three inputs and one note are described wrongly (quality; CLEAN-14, USE-6; column auditor, tested on the 2022 release).**
- `clinician_survival_30d` is floored to tens with 100 put into 90. So 0 means 0-9%, not "0-90 in tens as labelled". The 2021 counts reproduce exactly.
- `agreed_survival_estimate` is `mdt_3categories`, the fallback version. For about 20 patients it is one clinician's estimate, not a consensus.
- "Capacity is not in the file" is contradicted: an AMTS score under 4 stands in for it. About 36% of the blood gap is patients with capacity, for whom a fresh sample was required. That contradicts the note saying the gap is mostly fixed before entry.
- Kept row 1678 has lymphocytes = neutrophils = 68.51 exactly: most likely a copied cell.
- **Remedy.** Notes. Blank or name row 1678.

**7. Stale or wrong numbers (quality; text only).**
- Join: 1,828 match one to one, not 1,826. ID 449 is a 24-of-25 near match (ALP 1067 against 4067), not a duplicate key. The pair 828/909 could be placed, since both candidate rows hold the same values.
- Shipped counts: treatment Yes is 227, not 230. PaP is missing for 189 and FPN for 339, not 238 and 399. 12 rows have lymphocytes + neutrophils above the white count, not 11.
- Record and PR: "3 x 3" where 10 x 3 ships. "0 warnings" where `definition_summary_long` now fires (`fit_reason` is 83 words).
- `setting` is offered as a check on the join, but it is one of the join keys.
- PiPS-A/B are dropped for "no gain" while PaP, FPN and PPI stay with no gain either. One reason should cover both.
- **Remedy.** Fix the text. Placing the 3 patients is optional (they are deaths, 2 in the days band).

**Dropped.** The column auditor's proposal to recover ID 1754's label. The devil's advocate showed that the release bins days followed without regard to censoring (both death flags are 0), so the "Days" label carries no outcome information.

```text
Verdict: ship after changes.
Validity: USE-3/USE-8 triggered (use case at referral, task at day 3, 76 early deaths out): fix the text or reopen #1;
  LEAK-10 landmark safe only to the day (19 with bloods), day 4 or reword; SPLIT-35 overlap restated on the shipped task.
Value: TP-4 holds (LR 0.781 vs clinician-only 0.827, 30/30), margin and configuration to be stated; MET-11 origin to fallback.
Quality: CLEAN-14/USE-6 descriptions (30-day floor, AMPES fallback, AMTS as capacity), stale counts and join text.
For the curator: #1 (D reworded, D at day 4, or A); #4 (ask UCL).
```

</details>

<details><summary>Second round 2026-12-01: Advocate rebuttal</summary>

**Advocate's rebuttal: pips2_clinician_survival_predictions (second round, 2026-12-01)**

The critic and I agree on the verdict: ship after changes, with no exclusion. The task gamer's report is new since my opening brief and backs that. No attack beat the random-column noise (at most −0.0014 mean log loss, −0.014 to +0.011 per split). The gamer also called the day-0-2 drop "consistent with predicting three days after entry". I add no new points.

**1. Use case versus prediction point: I concede the text, and dispute reopening option A.**
- The critic is right that the text contradicts the task. `use_case` in `dataset.py` (around line 264) still says "Shortly after referral … refines that estimate". `predicted`, `changes` and `fit_reason` say day 3. USE-3 (Must) requires one named prediction point, so the text must agree.
- What follows: keep D and rewrite `question`, `use_case` and `fit_reason` as a day-3 review of patients still alive. Say there that the clinician's and the agreed estimates date from entry and are not refreshed, and that the earliest deaths are outside the task. This is a text fix, the mildest step on the remedy ladder. I also concede dropping "eligibility for benefits": the bands cannot separate the 6-12-month Special Rules horizon.
- I dispute that the nil flag gain makes D pointless and argues for reopening A.
  - The +0.0001 is measured on the landmarked task. It says nothing about A.
  - Under A, 33 patients with bloods died within 72 h, so some of their values may postdate an entry prediction point. LEAK-10's late-pull clause keeps such values only when the traceable part shows no gain. That clause is a case-by-case call and "never a default".
  - D removes the problem in the definition, so it does not rely on that exception. LEAK-7 prefers a definition fix to a documented note.
  - Once the text says day 3, nothing is selected on the future. LEAK-22 forbids a drop only for an event after the prediction point. The SUPPORT sibling takes the same step and is cited in USE-6/USE-8 cases.
- A stays defensible, as the earlier answer said. It is a reopen for Lennart, not a fault in D.
- On "a fifth of the days class leaves": these are the easy cases, with 56 of 76 given a 0% estimate. The source's days band at entry would be a different task, and the practitioner suggests that as a separate dataset.

**2. A landmark safe only to the day, and a window sourced for only part of the cohort: conceded as stated.**
- This was my concession 1 already. The options are to reword to "to the day" or to move the landmark to day 4 (31 rows). That is a curator call. Either way the dataset ships.
- I add one fact against treating this as a Must failure. Exposure is at most 19 rows, and the gamer found nothing in the missingness or format attacks. The missing-blood flags gave the only small gain among the format features (1.0262 against the 1.0334 prior). Added to the model, the decimal and format features moved log loss by −0.0014, which is noise.
- I concede the capacity-window wording and the restated gap note on shipped rows (42.1% against 16.0%). The gap is known at day 3, and the gamer reads it as signal a deployed model also sees (USE-6).

**3. Split limitation measured on a superseded task: the text is conceded, and the UCL request is not a hold.**
- Restate `group_basis` in log loss on the shipped task. Add the forced-step IDs to `splits_comment`.
- The critic agrees the request is "a curator call, not a blocker". No precedent conditions shipping on it: both `L-PLACE.random` siblings shipped without one (Lennart 2026-11-29). In every held-out setting the model still beats the clinician levels (split auditor), so the cost shifts calibration but not the TP-4 verdict.

**4. TP-4 margin and configuration: conceded as a note.** The gamer independently confirms the configuration dependence. Untuned LightGBM scores 0.976. A regularised LightGBM scores 0.755 and LR with C=0.03 scores 0.756, against the fitted clinician-only LR at 0.827. Name the configuration, add the clinician-only baseline and state the 5.5-9% margin.

**5. Metric origin: conceded.** Change it to `Metric.fallback("log_loss", ...)` and add a note that log loss ignores the order of the bands. The ranked probability score goes to the knowledge skills as a rule question across datasets.

**6. Descriptions: conceded.** The 30-day probability is floored to tens, the AMPES column carries a fallback, and AMTS under 4 stands in for capacity. Blank or name row 1678. The gamer's check supports keeping `agreed_survival_estimate` as an entry input: 1,594 of 1,595 matched rows agree with the source's `mdt_3categories`.

**7. Stale numbers: conceded.** This includes making PiPS-A/B and PaP/FPN/PPI share one reason. I would use one reason: published scores the team has at entry. On that basis PiPS-A/B could come back. If they stay out, the reason must change from "no gain". Lennart can settle it in the text.

**ID 1754:** we agree to keep it dropped.

**What is left for Lennart**
- #1: D with the use case rewritten to day 3 (my recommendation), D at day 4, or a reopen for A.
- #4: send the UCL request alongside shipping, not as a hold.

Everything else is fixes that need no decision.

</details>

<details><summary>Second round 2026-12-01: Critic rebuttal</summary>

**Critic, rebuttal: pips2_clinician_survival_predictions (second round, 2026-12-01)**

We agree on more than we disagree. Two disagreements remain, both inside the advocate's point 1: the use-case text, and day 3 against day 4. The task gamer found no exploit; every attack stayed within the noise of about ±0.003, which supports both briefs on validity.

**Advocate 1, the landmark is not selection on the outcome: concede in part, dispute two parts.**
- **Conceded.** At the declared day-3 point, the 76 early deaths are the population at the prediction point, not a filter on a later outcome. LEAK-22 does not fire, and SUPPORT is the precedent.
- **Conceded.** Going back to A brings the LEAK-10 risk back (Must, P4): 33 patients with bloods died within 72 h, and early deaths are 20.5% among patients without bloods against 2.0% with bloods. I withdraw A as my preferred option.
- **Disputed: the text still names the wrong moment.**
  - `use_case` reads "Shortly after referral, ... whose team has just estimated how long the patient will live".
  - `question` reads "given ... the findings at referral".
  - USE-3 (Must) asks that the prediction point be named and kept to. On these fields it is not: the declared point is day 3.
  - The advocate's point 7 adds only "estimate not refreshed". That does not move the use case's moment.
  - A reader who sees only these fields gets the blind reviewer's reading, and they gave it.
  - Remedy: rewrite `question`, `use_case` and `fit_reason` as a day-3 review of patients still alive. The estimates come from entry, and the earliest deaths are outside the task. This is a text fix, not a hold.
- **Disputed: day 3 against day 4.**
  - The advocate concedes that SUPPORT drops its day-3 deaths because "they are dead at the prediction point". The facts are the same here.
  - `days_followed` counts calendar days. So up to 31 kept patients, 19 of them with bloods, may have died before the 72-hour point. They are the same kind of row SUPPORT removes.
  - Treat like cases alike (principles.md). LEAK-10 is a Must, and a dead-before-the-point row breaks it whatever its traced gain.
  - "Reword to the day" documents the breach but does not fix it. Day 4 does, at a cost of 31 rows; the days band stays near 292, with at least about 90 per test fold.
  - Remedy: a landmark at day 4. If the curator keeps day 3, it is an accepted departure, and the record should name the SUPPORT difference.

**Advocate 2, the join is correct: concede.** The text fixes as both briefs list them. I also agree on ID 1754.

**Advocate 3, value and TP-4: concede.** The note as proposed: the clinician-only LR baseline at 0.827, the LightGBM configuration named, and untuned boosting losing to the clinicians. The task gamer's untuned 0.976 against a regularised 0.755 confirms it.

**Advocate 4, the metric: concede.** Change to `Metric.fallback`. The ordinal question is cross-dataset: the five ordinal fallbacks the advocate lists are like cases. It goes to the knowledge skills, together with a one-line note that log loss ignores the band order.

**Advocate 5, the split: concede that it does not hold the dataset.** Restate `group_basis` in log loss on the shipped task. The UCL request costs nothing, so I ask that it be sent, not waited for.

**Advocate 6, the bloods and their gap under the landmark: concede.** This assumes the day-4 cut or an accepted day-3 departure, per point 1. The note gets rewritten on the shipped rows.

**Advocate 7, text: concede.** These are the same items as my points 6 and 7.

```text
Verdict: ship after changes.
Validity: USE-3 text names referral, the task predicts on day 3: rewrite question/use_case/fit_reason; LEAK-10/USE-3
  landmark at day 4 (like SUPPORT; ≤31 rows dead before 72 h), or day 3 as a recorded departure; join, split hold.
Value: TP-4 holds, margin and configuration noted; MET-11 origin to fallback.
Quality: stale counts, input descriptions, gap note, group_basis in log loss.
For the curator: day 3 or day 4; send the UCL request (no hold).
```

</details>
