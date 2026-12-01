---
unique_name: danish_ed_triage_30day_mortality
name: Danish ED triage, 30-day mortality (Nordsjælland)
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Class-dependent Recording
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- Dated Event Log
- 'Entities: Recur'
original_source: Other
year: '2017'
collection_period: Sep 2009 - Feb 2010; Sep 2013 - Dec 2013
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://doi.org/10.5061/dryad.m2bq5
- https://doi.org/10.1186/s13049-017-0458-x
- '# the paper in full text'
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5704435/
v2_path: datasets/_dev/tabarena-v0pt2/danish_ed_triage_30day_mortality/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: 30-day death of ED patients with the nurse's five-level triage category as an input, outcome from the Danish Civil Registration System for every included patient (no verification bias), and a large published gain beyond the triage category (ROC AUC 0.63 for triage, 0.91 for blood tests, age, sex and triage in the 2013 cohort).
- Source: Kristensen, Iversen et al., "Routine blood tests are associated with short term mortality and can improve emergency department triage: a cohort study of >12,000 patients", Scand J Trauma Resusc Emerg Med 25:115, 2017 (CC BY 4.0); data on Dryad doi:10.5061/dryad.m2bq5 (published 2018-11-28, licence CC0 1.0 per the Dryad API; the paper: "All data are fully available without restriction from the Dryad repository"). As published: two R files, PrimaryDataAkutDB_Upload2017.rda (261 KB, the 2009-10 "Acute Admission Database", 6,279 patients) and ValidationDataTriageDB_Upload2017.rda (154 KB, the 2013 "TRIAGE" database, 6,383 patients), each with a ReadME; columns not read (Dryad's file API asked for a login; the cohort papers Barfod et al. 2012 and Plesner et al. 2015 describe them). The paper's analysis set: 5,371 (2010) and 5,738 (2013) patients with a full panel, triage and vital status; 30-day deaths 284 (5.3%) and 234 (4.1%), 518 in all.
- Inputs per the paper: triage category (HAPT in 2010, DEPT in 2013; "The most urgent of vital signs or presenting complaint determines the final triage category"), age, sex, eight blood tests taken at triage (albumin, creatinine, CRP, haemoglobin, LDH, leukocytes, potassium, sodium); Table 1 also reports saturation, respiratory rate, heart rate and systolic pressure, so vitals may ship. Exclusions: age under 17, obstetrics; "Patients with minor complaints and injuries planned for ambulant or fast track treatment were excluded (i.e. no patients categorized at the lowest level of urgency were included)", so four triage levels remain; patients without a full panel (14.5% in 2010, 10.1% in 2013) left out of the analysis ("They were younger, had a higher rate of admission to ICU, they had shorter length of stay").
- Use case: at ED triage, once the nurse has assigned the category and the routine panel is back (about 15 minutes), a model refines the patient's 30-day risk to correct the category's prioritisation, the paper's own aim ("to compare risk prediction with a formalized triage algorithm"); fit direct. Verification: "Information about vital status was obtained from The Danish Central Office of Civil Registration that records the vital status of all Danish residents", so every included patient, discharged or admitted, has the outcome. Collection: consecutive patients over two windows (22 Sep 2009 - 28 Feb 2010; 4 Sep - 13 Dec 2013), outcome 30 days after presentation; per-row dates unread (`Time: Inferred` from the cohort files); type `Clinical Study`.
- Split (corrected 2026-11-30 after the build: leaf L-FORCED.random, type `Dated Event Log`, `Time: Dated`, as the per-row date is the cohort file and the stationary-relation test reads flat on its one window): leaf L-FORCED.periods or L-FORCED.too-small (Forced step) because the use case meets later patients of the same ED (CLI.meets), the per-row date is unread (CLI.dated: if the .rda files record an arrival date the type becomes `Dated Event Log` and the order step applies) and two cohorts give two periods, too few for three windows (ORDER.windows); open: the per-row date, readmissions (the paper's patients carry CPR numbers; whether an id ships is unread), and the source's own split, train on 2010 and test on 2013, which a v0.2 split must be tested against first.
- Siblings and duplicates: `nhamcs_ed_death_after_triage` (`TBD -> Yes`, priority 2; US survey, death seen only in the ED or for admitted patients) and `mimic_iv_ed_triage` (`TBD -> Yes`, priority 4; credentialed): same task family, other sources, no duplicate (PROV-4); `curial_covid_ed_triage`, `crash2_trauma_early_death` (other emergency tasks); `breast_cancer_prediction` (`No (Retired)`, `Trivial`): the precedent where no model beat the expert's category rates on log loss; here the paper's Brier score drops from 3.85% (triage) to 3.40% (all inputs) in the 2013 cohort. External collections: none found.
- Better data: none new found (quick look: Dryad and the citing papers' data sections; Danish registry data are not public); `mimic_iv_ed_triage` already has a record. Found as better data for `nhamcs_ed_death_after_triage`.
- Papers and pages: the paper above (PMC5704435, read 2026-11-30); Barfod et al., Scand J Trauma Resusc Emerg Med 20:29, 2012 (the 2010 cohort); Plesner et al., Scand J Trauma Resusc Emerg Med 23:106, 2015 (the 2013 cohort); Dryad record (read 2026-11-30).
- Metric: none set as one ranked criterion: the paper reports ROC AUC and Brier score with calibration plots (two criteria, MET-5), so the fallback `roc_auc`; log loss also reported, as the test of whether models beat the triage category's rates (TP-4); inputs none.
- Risks for /add-dataset: the column list (read the two ReadMEs; whether vitals, presenting complaint, disposition or admission columns ship, the last ones known only after triage, LEAK-10, USE-3); HAPT and DEPT are two versions of the triage scale, so the category's meaning shifts between cohorts; patients without a full panel and fast-track patients are not in the task population (state it in the fit, USE-8); albumin's median differs between cohorts (42.0 against 37.2 g/L, an assay or calibration shift the paper had to recalibrate for); two periods only for a temporal split (SPLIT-14, SPLIT-16).
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case + (the paper names the triage decision and compares with the formal triage), source + (a peer-reviewed paper, CC0 data, two cohort papers), shape + (about 11,100 patients with a panel, 518 deaths, numeric labs with an ordinal triage category, two periods), risk - (columns unread, two triage versions, two periods only).

Found as better data for `nhamcs_ed_death_after_triage` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's assessment as an input, an outcome checked independently of it). Not screened yet.

**Assessment (AI, 2026-11-30):** marker `Class-dependent Recording`: in 2010, potassium, sodium and creatinine are converted (six or more digits) in about four of five rows and at the laboratory's resolution in the rest, and the unconverted rows died at 8.4% against 4.5% (corrected 2026-11-30 from 9.0% against 4.4%; format alone ROC AUC 0.561); in 2013, whole-number sodium values (21%, against a tenth by chance) died at 7.3% against 3.1%. The definition rounds potassium and creatinine to the laboratory's resolution in 2010 and sodium to whole mmol/L in both cohorts; afterwards the number format alone scores 0.694, all from CRP, whose digits follow its value (CRP's value alone 0.703).

CC (2026-11-30, Andrej): the metric is log loss from context, not the ROC AUC fallback: the triage decision acts on absolute risk bands, which ROC AUC does not score (review issue 2, option B).

**Assessment (AI, 2026-11-30):** applied: `Metric.from_context("log_loss")` with the reason (Table 3's risk bands, the paper's "cannot indicate failure to model calibration", a balanced-weights LightGBM at ROC AUC 0.897 against 0.898 but log loss 0.218 against 0.132); the third case of log loss from context where the source scores calibration (after gusto_i_mi_mortality and heart_disease), kept for the curator's later rule refinement.

CC (2026-11-30, Andrej): `cohort_year` stays a feature, with the limitation and the triage-system note (review issue 1, option A); the forced random split stays, its risk accepted (issue 3, option A); the patients with an incomplete panel are added (issue 4, option B).

CC (2026-11-30, Andrej): the declared split (random 3 x 3, stratified, `ForcedIIDFromTemporal`) is checked and kept.

CC (2026-11-30, Andrej): the declared metric (log loss from context) is checked and kept.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes (mediator); disputed: USE-3 (`cohort_year`, a period death rate that random folds reward), MET-1 against MET-5 (log loss from context or the ROC AUC fallback); for the curator: issues 1-3. Applied without a decision: the rounding cites LEAK-13, with the unconverted 2010 group's null result (recognisable at ROC AUC 0.72-0.75, adds nothing to predicting death beyond the features on 9 shipped splits); three numbers corrected (red is 3.0% of the kept 2010 rows, not 5.1%; the 2013 haemoglobin heap at 10.0 mmol/L is a change of reporting resolution with 23 rows above, not a cap; unconverted rows died at 8.4% against 4.5%, not 9.0% against 4.4%); `fit_reason` names the proxy target and the untested calibration shift between periods; LEAK-42 verdict 4 (not recoverable) with its evidence; the TP-4 log-loss figures (26-28.5% below each triage level's death rate, 9 of 9 splits, on the 10,865 rows before issue 4); six impossible cells kept as published and the CRP unit typo noted; `Time: Dated` and `Dated Event Log` (SPLIT-34), time basis and split note reworded, the split unchanged; dataset check 0 errors, 0 warnings. Priority 3: gap 0, use case 0, source +, shape +, risk 0 (use case 0: the paper names the triage decision, but the fit is approximate, a proxy target and a split that cannot test a later period; risk 0: no leak, the open issues are a feature, the metric and a sign-off, all recommended to ship).

CC (2026-12-01, Lennart): the dataset is held, not built or shipped, until the stationary-relation test is re-run in log loss, the task's metric, once the rows are local (review issue 5, option B; holds Andrej's decision of 2026-11-30 on issue 3 until then, its leaf and its two answers unchanged). How the result is read, written before the run: two periods give one window, a partial reading (SPLIT-32) that can show a change but not rule one out. Not flat (for LightGBM or TabPFN v3.5, the gap above both twice its spread over five seeds and the floor, 1% of the contemporaneous model's lift over a constant): the leaf becomes L-FORCED.too-small and retiring as `Too Small` or keeping it is the curator's call, as a new issue. Flat or inconclusive: `ForcedIIDFromTemporal` and L-FORCED.random stay with the risk accepted on 2026-11-30, the reading is written as partial ("inconclusive" where it is, as distribution_transformers_at_cauca_department wrote), nobody signs it off, and the dataset ships.

CC (2026-12-01, Lennart): both cohorts stay, with 2010's latest-admission selection named in `row` and `fit_reason` (review issue 8, option C); whether 2010 stays is decided after the readmission test on the rows (in 2010, `readmitted_30d` on rows that died in hospital or stayed over 30 days, and the readmission share along the file order; per cohort, intensive care admissions with a stay of a day or less and zero-length stays). Tag `Entities: Recur` (2013 holds every admission, 703 repeats of 6,005 by Plesner et al. 2015) and marker `Selection Bias` (2010 keeps each patient's latest admission only) added.

CC (2026-12-01, Lennart): the review panel's agreed corrections are applied (review issue 9, option B), except row 2's rewrite of what `cohort_year` carries, which waits on issue 7, and row 3's `use_case`, `question` and the no-panel sentence of `fit_reason`, which wait on issue 6. Changes the reasons Andrej wrote on 2026-11-30 for issue 1: the flat stationary-relation reading and the cohort's recoverability at ROC AUC 0.963 no longer stand as support for the year; the column stays a feature as he decided. Five impossible cells (ages 112 and 113, respiratory rate 96, creatinine 5 and 7 umol/L) are set to missing with their rows kept (CLEAN-11); the time basis reads the stationary-relation test as partial and carries the dated line "Not taken as stationary".

**Assessment (AI, 2026-12-01):** nothing was measured for these changes: the rows sit behind Dryad's login and are not local, so `dataset check`, the leak and task probes and the README were not re-run, and the five cells of CLEAN-11 are counted from the rows of 2026-11-30. Sources read for the new text: Barfod et al. 2012 ("Patients admitted more than once during the study period were only represented by the latest admission"; "all patients aged > 16 years admitted from the ED"; triage data "manually transferred from the triage form"), Plesner et al. 2015 (6,005 admissions between 5 Sep and 6 Dec 2013, 94.1% of the 6,383 admitted; inclusion "refferal to a bed and blood samples drawn in the ED"), Kristensen et al. 2017 Table 2 (adding triage to blood tests and demographics raises ROC AUC from 88.1 to 88.6% in 2010 and 89.7 to 90.8% in 2013), and Dryad's file API (MD5 9cfaf77268abd74ca71d02c051f70850 for the 2010 file, dc03e6c8874b1ad9a47b94944904370d for the 2013 file).

CC (2026-12-01, Lennart): only patients with a panel taken stay, at least two of the eight tests (review issue 6, option C; changes Andrej's decision of 2026-11-30 on issue 4, B): 11,471 rows and 537 deaths by issue 4's counts, not re-measured. The 959 with none or one test leave, as a model run once the panel is back never meets them; the cut at two is ours. The task now has one prediction point, once a panel taken in the department is back, written in `row`, `use_case`, `question` and `fit_reason`.

CC (2026-12-01, Lennart): the cohort's year is replaced by a categorical `triage_system` (HAPT for the 2010 file, DEPT for 2013) (review issue 7, option C; changes Andrej's decision of 2026-11-30 on issue 1, A): by its meaning the column is one of two values set by the study file, not a point on a time axis (CLEAN-14), and the department knows its triage system, so a patient triaged today has DEPT (USE-6). The notes list what the level also carries: 2010's latest-admission selection, the hand-copied 2010 triage, the catchment change and the albumin assay.

**Assessment (AI, 2026-12-01):** measured with the rows local (CPU; LightGBM and logistic regression). Rows: 11,471, 537 deaths (2010 5,634 and 304, 2013 5,837 and 233); the 959 left out hold 37 deaths (2010 569 rows and 21, 2013 390 and 16); the five impossible cells are all in the kept rows; no two rows share every feature value. `dataset check` 0 errors, 0 warnings; leak probe: all features ROC AUC 0.873, missing indicators alone at most 0.513, number format alone 0.700 (all from CRP, 0.706), no exact copies across splits, no shared unit; task probe: linear beats the dummy on every split (log loss 0.134 against 0.189), no flags; hidden-groups probe: no hits, no near copies; time probe: frame order p 0.83. TP-4 on the nine shipped splits: logistic regression 0.1340 and LightGBM 0.1353 against 0.1824 for the triage levels' rates, 23.0-28.7% and 22.6-29.1% below, 9 of 9. Stationary-relation test in log loss (2013 test halves, 5 seeds): not flat, LightGBM gap 0.0103 +- 0.0033 (floor 0.00054, 19 floors), logistic regression 0.0174 +- 0.0037 (35 floors); the forward models predict 6.3% and 7.4% deaths against 3.9% observed, and an oracle shift to the test rate leaves 0.0035 and 0.0045, so about two thirds is the base rate; TabPFN v3.5 not run (GPU only; it cannot change the verdict). By the reading Lennart set before the run, the leaf moves to L-FORCED.too-small: review issue 10 (recommend keeping 2013 only, medium confidence). 2010 `readmitted_30d`: 13.9% of rows, 26.5% of those who died against 13.2% of survivors, present in every tenth of the file (8.4% to 17.9%) with no jump at the end, so most likely a flag looking back; intensive care 1.77% of 2010 rows against 1.67% of 2013; the latest-admission selection explains an estimated 12-45% of the gap between the periods' death rates (review issue 11). LEAK-13 in 2013: whole-number sodium 21.5% of rows, died 7.1% against 3.1%, recognisable after rounding (ROC AUC 0.649) but adds nothing beyond noise (log loss -0.0006 LightGBM, -0.0001 logistic regression; odds ratio 2.37 crude, 1.30, 95% CI 0.94-1.81, given the features): kept. 2013 repeats: a pairing test finds about 117 excess pairs (2.0% of rows, against Plesner's 11.7% repeat admissions; labs move between admissions), with no sign that partners die together; LEAK-42 verdict 4 stays.

CC (2026-12-01, Lennart): only the 2013 cohort ships (review issue 10, C, "I agree, only 2013 go ahead"; issue 11, B): the stationary-relation test, trained on 2010 and tested on 2013 in log loss, read not flat for LightGBM, logistic regression and TabPFN v3.5, and the period mix it found leaves with 2010, together with 2010's latest-admission selection, its older triage system (HAPT), its hand-copied triage forms and its albumin assay. Random 3 x 3 folds stratified by the outcome over the one three-month period, `ForcedIIDFromTemporal`, `split_leaf` L-FORCED.random; the tree's leaf over the source's two periods is L-FORCED.too-small, and keeping one period is the curator's departure from it, with the step to a later year untested. Changes Andrej's decisions of 2026-11-30 on the split (issue 3: the forced random split over both periods) and on the cohorts (issue 1, the cohort column; issue 4's pooled rows). The hold of issue 5 and the deferral of issue 8 end with it. Marker `Selection Bias` removed (the 2013 cohort keeps every admission); `Entities: Recur` stays.

**Assessment (AI, 2026-12-01):** the 2013-only definition: 5,837 rows, 233 deaths (4.0%), 15 features; `dataset check` 0 errors, 0 warnings. Leak probe: all features ROC AUC 0.881, missing indicators alone at most 0.519, number format alone 0.677 (all from CRP, 0.710), no exact copies across splits; task probe: linear beats the dummy on every split (log loss 0.117 against 0.168), no flags, smallest test class 77; hidden-groups probe: no hits, no near copies. TP-4 on the nine shipped splits: logistic regression 0.1224 and LightGBM 0.1248 against 0.1619 for the triage levels' rates, 21.4-29.1% and 17.6-29.7% below, 9 of 9. Sodium (LEAK-13) after rounding: the whole-number flag lowers logistic regression's log loss by 0.0004 on 9 of 9 splits (about 1% of its gain over the triage levels) and raises LightGBM's by 0.0009; odds ratio 1.30 (0.94-1.81) given the features; kept. Missing tests: flags and count ROC AUC 0.492.

CC (2026-12-01, Andrej): the 2010 cohort trains in every split and is never tested; the 2013 cohort stays the test data, with the same random 3 x 3 folds; `triage_system` (HAPT or DEPT) is a column so a model can tell the periods apart. Builds on Lennart's decision of the same day to test 2013 only.

**Assessment (AI, 2026-12-01):** measured on the 2013 test folds (3 x 3, log loss): LightGBM 0.1296 trained on 2013 alone, 0.1144 with the 2010 rows (better on 9 of 9 splits; ROC AUC 0.897 to 0.906); logistic regression 0.1147 and 0.1133 (better on 6 of 9). Without `triage_system` the models overestimate the 2013 death rate (4.45% predicted against 3.99%) and logistic regression gets worse (0.1161), so the column stays. The 2010 rows get the same cleaning as before (potassium and creatinine to the laboratory's resolution, GCS dropped, two impossible creatinine values missing); the stay, intensive care and readmission columns are non-features. 11,471 rows (5,837 tested, 5,634 training only), 16 features; `dataset check` 0 errors, the never-tested warning accepted with its reason; leak probe: missing flags alone at most 0.519, no copies across splits; task probe: the best model beats the dummy on every split. The 2010 latest-admission selection and the change between the periods shape what a model learns, not what it is scored on.

## Review

**Outcome:** added. Second round (2026-12-01): nothing is open; Lennart kept the 2013 cohort only (issues 10 and 11, after the stationary-relation test read not flat in log loss), at least two of the eight tests (issue 6) and no cohort feature: 5,837 rows, 233 deaths, random 3 x 3 folds; issues 5 to 9 are settled. The rest of this outcome is as of the 10,865 rows before issue 4 (12,430 rows and 574 deaths since). 10,865 presentations to the emergency department of Nordsjaelland University Hospital in two cohorts (22 Sep 2009 - 28 Feb 2010, 4 Sep - 13 Dec 2013; Kristensen et al. 2017, Dryad, CC0) with 30-day death from the civil registry (503, 4.6%), from the nurse's triage level, age, sex, four vital signs, the eight-test routine blood panel and the cohort's year; random 3 x 3 folds stratified by the outcome, tagged forced from temporal (L-FORCED.random); the AI recommends shipping it; the panel's note and record fixes are applied, the two changes issues 1 and 2 recommend are not. Verdict: ship after changes. Validity: SEL holds (CC0, a real prospective cohort); USE-1 holds (approximate fit); USE-5 holds (registry death for every resident), the proxy target now named in `fit_reason` (USE-8); LEAK-10 triggered, fixed (stay, intensive care and readmission are non-features); LEAK-13 triggered, fixed (2010 potassium and creatinine and all sodium rounded to the laboratory's resolution), and the unconverted 2010 group that stays recognisable adds nothing to predicting death (the mediator's test on the 2010 rows of the nine splits); LEAK-42 verdict 4, not recoverable (no patient id; no copies, repeat pairs do not die together); SPLIT-36 reaches L-FORCED.random with `ForcedIIDFromTemporal`; SPLIT-34 `Time: Dated` and `Dated Event Log` set on the record (two dated cohort files). Value: TP-4 holds on log loss (26-28.5% below each triage level's own death rate, 9 of 9 splits); TP-11 holds (the source split reproduces the paper: logistic regression ROC AUC 0.900 against 0.908, Brier score 3.40% against 3.40%); not too small (smallest test class 167). Quality: CLEAN-11, six impossible cells kept as published with a note; three wrong numbers in the notes and record corrected (the red share, the unconverted rows' death rates, the haemoglobin heap). Weighed: source +, use case +, size 0, two periods -. For the curator: issue 1 (`cohort_year` a feature or not), issue 2 (the metric) and issue 3 (the forced split's two questions for a person).

**Main points:** Make `cohort_year` a non-feature (issue 1, recommended), declare log loss from context instead of the ROC AUC fallback (issue 2, recommended), and confirm that nobody signs off the flat reading of the forced split and that its risk is accepted (issue 3, recommended no and no); add the 1,565 partial-panel patients (issue 4, recommended, medium confidence). Second round (2026-12-01, for Lennart): issues 5 to 9 (the stationary-relation test in log loss before shipping, the 959 rows with no panel, `cohort_year`'s encoding, 2010's latest-admission selection, the agreed corrections). Rows local (2026-12-01): issues 10 and 11, settled as 2013 only (Lennart).

**Issues for the curator:**

1. **Keep `cohort_year` as a feature, or make it a non-feature?**

   * **Problem:**
     - `cohort_year` (2010 or 2013) gains ROC AUC +0.005 to +0.007 and log loss 0.002 on 9 of 9 shipped splits, which matches the two periods' death rates (5.3% against 4.0%) that random folds reward[^use3].
     - A model deployed in a later year belongs to neither cohort, so it cannot use that period intercept; the year also names the triage system in force (HAPT in 2010, DEPT in 2013), which a deployed model would know.
     - The definition keeps it on purpose (its triage decision says so), but writes no reason that sets it apart from pheochromocytoma_paraganglioma_metastasis, where the cohort flag became a non-feature[^pheo].
   * **Effect on the task:** under the random split a model that reads the year scores a little better for knowing which period a test row comes from, a fact a later deployment does not offer; the features already identify the cohort at ROC AUC 0.96, so dropping the column removes the explicit label, not the systems' differences.
   * **Experiments:** the nine shipped splits (3,622 test rows, 168 deaths on average); ROC AUC higher is better, log loss lower is better.

     | Model | ROC AUC with `cohort_year` | without | Log loss with | without | Splits better with |
     |---|---|---|---|---|---|
     | logistic regression | 0.896 | 0.889 | 0.1309 | 0.1332 | 9 of 9 |
     | LightGBM | 0.902 | 0.897 | 0.1287 | 0.1306 | 9 of 9 |
     | task gamer's untuned LightGBM | 0.8964 | 0.8914 | | | |

     The task gamer's only exploit was this column; within a period, training rows of the test row's own period add +0.0115 ROC AUC (probe 23), the effect the year makes explicit.
   * **Consistency:** B follows pheochromocytoma_paraganglioma_metastasis, whose cohort flag became a provenance non-feature[^pheo]; A departs from it and would need the distinguishing fact written down (the year names a triage system the deployed model knows).
   * **Panel:** for B the critic and the advocate (who withdrew his keep in rebuttal) and the task gamer; for A the domain practitioner and the column auditor (the deployed model sets the current triage system); the mediator leans B unless the curator records "names the triage system" as the distinguishing fact.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `cohort_year` as a feature (implemented) | as now; still to do: a note on why this case differs from pheochromocytoma | the year names the triage system, which a deployed model knows; the triage levels mean different things in the two systems | rewards a period death rate only random folds can use; departs from the pheochromocytoma decision |
     | B | Make it a non-feature | `NonFeature("cohort_year", "provenance", ...)`; the triage decision's text changes | no period intercept a later deployment lacks; follows pheochromocytoma; the features still tell the cohorts apart (0.96) | the triage system is no longer named explicitly; scores 0.005-0.007 ROC AUC lower |

   * **Recommendation:** B: the gain is the period's death rate, which a deployed model cannot have, and the systems' differences stay in the features. Choose A if you hold that the year stands for the triage system in force, and it gets that distinguishing fact in a note. **Decision:** A or B?

   **Notes for the AI:** On B: add `NonFeature("cohort_year", "provenance", "the cohort file: 2010 (Acute Admission Database, HAPT triage) or 2013 (TRIAGE study, DEPT triage); a later patient belongs to neither")` to `non_features`; rewrite the second `Decision` (`why`: the cohort's year is no feature, the levels' shift stays in the features), the `known` field of `task_summary` (drop "and the cohort's year, which also names the triage system in use"), the `cohort_year` sentence of the triage bullet in `curation_comments`, and the TP-4 bullet (the figures without `cohort_year` become the main ones); re-run `dataset check` and the task probe. On A: add a note to `curation_comments` stating the distinguishing fact against pheochromocytoma (the year names the triage system in force, HAPT or DEPT, which a deployed model knows) and the measured gain.

   [^use3]: **USE-3** (Must): name the prediction point: when the model is used and what is known then. A value that did not exist at that point is a leak.
   [^pheo]: pheochromocytoma_paraganglioma_metastasis, Andrej, 2026-11-25: the cohort flag made a provenance non-feature, "a new patient belongs to neither".

   **Andrej (2026-11-30, discuss):** Is it reasonable to assume that the cohort_year is only influencing the target due to the new triage system? Or are there cohort effects that could be exploited by models? Test if the cohort is predictable from the other features. Since the triage system changed, could it be that part of the data is outdated? Or are both still in use? If not, is the assumption that multiple ones are in use and combining data from multiple ones with that as a feature is reasonable?

   **Answer (AI, 2026-11-30):**
   * **Asked:** whether the year acts only through the triage system, whether the cohort can be told from the other features, and whether the 2010 rows are outdated.
   * **Not only the triage system:** the year is a level shift in death at the same features, not a change in what the triage levels mean. A logistic regression gains from the year (log loss 0.1299 to 0.1280, 14 of 15 folds) but not from year x triage on top (0.1280, 8 of 15). A pooled LightGBM without the year under-predicts 2010 deaths and over-predicts 2013 deaths at every level but red: observed/expected 2010 green 1.6, yellow 1.3, orange 1.2; 2013 green 0.7, yellow 0.9, orange 1.0. So at the same blood tests, vitals and triage level, a 2010 patient died more often. Causes the data cannot separate: the population (the 2013 file's ReadME says "patients admitted to hospital from the emergency department", the 2010 one "triaged in the ED"), care between the periods, and the triage system.
   * **The cohort is predictable from the other features:** LightGBM tells 2013 from 2010 at ROC AUC 0.963 without the year. Albumin carries most of it (alone 0.759; the assay or conversion moved its median from 42.0 to 37.2 g/L). Next come CRP's digits and the 2013 rows' missing vital signs (12-18% against 1-11%). Without albumin and CRP it falls to 0.784, and without the triage level it stays at 0.962. So dropping `cohort_year` (option B) removes the explicit label, but a model can still find the cohort through albumin and use the period's death rate.
   * **The 2010 rows are not outdated for prediction:** training on both cohorts beats training on one cohort alone when scoring that cohort. 2013 test folds: log loss 0.1275 (2013 only), 0.1135 (both, no year), 0.1120 (both, with year); 9 of 9 each. 2010 test folds: 0.1599, 0.1537, 0.1509.
   * **The triage systems:** the hospital replaced HAPT with DEPT in 2011, so at this hospital only DEPT, the 2013 system, is still in use. A deployed model meets DEPT patients of a later year, who belong to neither cohort's period; I did not check which Danish EDs use HAPT today.
   * **What this means for the options:** pooling with the year (A) is reasonable for the random split. It gives the model the period's death rate, which a later period does not have, but albumin hands most of that to the model anyway. B is the principled choice (it follows pheochromocytoma) with a smaller effect than its wording suggests. Recommendation unchanged: B, now low confidence; A is defensible with this evidence written into the notes.

   **Notes for the AI:** evidence: LightGBM 300 trees, 15 leaves; cohort AUC by 5-fold CV; O/E out of fold, 5 folds x 3 seeds; logistic regression on log-transformed CRP, creatinine, leukocytes and LDH, 5 x 3 folds; pooling test on 3 x 3 folds within one cohort, the other cohort added to training.

   **Andrej (2026-11-30, discuss):** It seems like this is

   **Answer (AI, 2026-11-30):**
   * **Asked:** the note ends after "It seems like this is"; the rest did not reach the page.
   * **Open:** the issue stays open with options A and B and the evidence above; a new note with the rest of the thought, or a mark, settles it.

   **Andrej (2026-11-30, discuss):** Since the test points towards a stationary relation, I would say it is reasonable to add the year as a feature under the assumption that differences are attributable to a different triage protocol and different albumin. What do you think? What is the safest choice here, given that if we drop the year models would still exploit the information implicitly?

   **Answer (AI, 2026-11-30):**
   * **Asked:** whether keeping the year is reasonable, and which choice is safest when dropping it leaves the information in the features.
   * **Dropping the year does not hide the cohort:** the features name it at ROC AUC 0.963, albumin alone at 0.759. A model without the year still learns the period's death rate, only less directly. Measured on 2013 test folds, the explicit year adds little over the implicit route (log loss 0.1135 without, 0.1120 with).
   * **Keeping the year is the safer of the two:** it states openly what a model can use anyway. It names the triage system in force (HAPT or DEPT), which a deployed model knows. And it lets a model attribute the level shift to the period instead of bending the albumin and CRP effects to carry it, which would distort them for a later period.
   * **What sets this apart from pheochromocytoma_paraganglioma_metastasis,** where the cohort flag became a non-feature: here the cohort is recoverable from the features at 0.96, so dropping the flag would not remove it, and the year names a triage system the deployed model knows. Your reading of the flat stationary-relation test supports pooling both periods.
   * **What neither option fixes:** a later period belongs to neither cohort. Its death rate and assay are untested either way (issue 3), and the forced tag says so.
   * **Recommendation:** A, keep `cohort_year` as a feature, with the note on why this differs from pheochromocytoma. This reverses my earlier B: the measured recoverability makes B a label change without a safety gain. **Decision:** A or B?

   **Andrej (2026-11-30, discuss):** Agree. We go with A, but state this as a limitation and also keep a note that it partially represents the triage system in force (HAPT or DEPT), which a deployed model knows and that a stationary relation check is additional support.

   **Resolved (2026-11-30, Andrej):** A: `cohort_year` stays a feature. The triage bullet of `curation_comments` now says that it partly names the triage system in force (HAPT or DEPT), which a deployed model knows, that the flat stationary-relation reading supports pooling, and what sets it apart from pheochromocytoma_paraganglioma_metastasis (the cohort is recoverable from the features at 0.963). It also names the limitation: under the random split the year carries each period's death rate, which a later year does not offer.

2. **Keep the ROC AUC fallback, or declare log loss from context?**

   * **Problem:**
     - The paper reports ROC AUC and the Brier score with calibration plots side by side and ranks by neither, so the definition declares the fallback, ROC AUC[^met5].
     - But the decision is an absolute-risk band: the paper maps risk to colours (green below 1%, yellow 1-10%, orange 10-25%, red above 25%, Table 3), and says ROC AUC "cannot indicate failure to model calibration"[^met1].
     - Calibration is what failed between the paper's periods (its 2010 model "systematically overestimated" risk in 2013), and ROC AUC does not score it.
   * **Effect on the task:** with ROC AUC, a method is ranked only by how it orders patients across the department; with log loss, also by whether its probabilities are right, which is what moves a patient into another colour band.
   * **Experiments:** both metrics on the nine shipped splits (see issue 1's table for the models); every test fold holds at least 167 deaths, so both are computable.

     | Predictor | Log loss | ROC AUC |
     |---|---|---|
     | the outcome's rate | 0.1875 | 0.500 |
     | each triage level's own death rate | 0.1799 | 0.640 |
     | logistic regression | 0.1309 | 0.896 |
     | LightGBM | 0.1287 | 0.902 |

   * **Consistency:** B follows heart_disease, moved to log loss from context on 2026-11-29 because its source scored calibration[^met8]; A follows breast_cancer_prediction, which kept the fallback for a paper reporting several metrics[^met5].
   * **Panel:** for B the domain practitioner, the critic and the mediator; the advocate accepts B, though he disputes that ROC AUC fails a Must rule; the claim auditor confirms the fallback follows the metric rules as written.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | ROC AUC as the fallback (implemented) | as now | follows the metric rules for a paper with two criteria; the paper's headline comparison with triage | ignores calibration, which the risk bands act on and which failed between periods |
     | B | Log loss from context | `Metric.from_context("log_loss", reason=...)` | scores the probabilities the colour bands use; follows heart_disease; a strictly proper rule | the random folds still cannot show a calibration shift to a later period |

   * **Recommendation:** B: the decision acts on absolute risk, and the source itself says ROC AUC cannot show the calibration failure it met. **Decision:** A or B?

   **Notes for the AI:** On B: replace `metric` with `Metric.from_context("log_loss", reason=...)`, the reason naming the paper's risk bands (Table 3: green < 1%, yellow 1-10%, orange 10-25%, red > 25%), its Brier score and calibration plots (Table 2, Figs. 3-4), its quote that ROC AUC "cannot indicate failure to model calibration", the original (ROC AUC and Brier score reported side by side) and heart_disease as the precedent; re-run `dataset check`.

   [^met1]: **MET-1** (Must): the declared metric scores the real task: the decision of the use case, at the unit the actor acts on, the way a practitioner would have chosen a model for it in practice.
   [^met5]: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice; a paper that reports several metrics side by side has no unique original: declare the fallback.
   [^met8]: **MET-8** (Should): for the same goal, prefer the probabilities; when no threshold metric is fixed or the source has no unique metric, score classification by a strictly proper scoring rule or a ranking metric. heart_disease, 2026-11-29: log loss from context.

   **Andrej (2026-11-30, discuss):** Regardless of our rules, what would be the best way to benchmark what the source needs?

   **Answer (AI, 2026-11-30):**
   * **Asked:** the best way to score what the source needs, regardless of our rules.
   * **What the source needs:** an absolute 30-day risk at triage, mapped to fixed bands (green below 1%, yellow 1-10%, orange 10-25%, red above 25%, Table 3), which set who is seen first. A model is useful when a patient's predicted risk is right in absolute terms, because the bands cut at fixed probabilities. Ranking alone is not enough. The paper itself checks this with the Brier score and calibration plots, and its 2010 model failed exactly there in 2013 ("systematically overestimated").
   * **Test:** four predictions on the shipped 3 x 3 folds, among them LightGBM trained with balanced class weights. That model ranks as well as plain LightGBM but inflates every risk, the error that matters for the bands.

     | Model | ROC AUC | Log loss | Brier | Patients in green | Deaths in green | Patients in red | Death rate in red |
     |---|---|---|---|---|---|---|---|
     | triage level's death rate | 0.640 | 0.180 | 0.0432 | 0% | 0% | 1.2% | 22% |
     | logistic regression | 0.900 | 0.128 | 0.0352 | 49% | 2.6% | 4.3% | 42% |
     | LightGBM | 0.898 | 0.132 | 0.0358 | 62% | 6.1% | 4.1% | 41% |
     | LightGBM, balanced weights | 0.897 | 0.218 | 0.0695 | 39% | 1.1% | 20% | 18% |

   * **What it shows:** ROC AUC cannot tell the last two apart (0.898 against 0.897). Yet the balanced model sends 20% of patients to red instead of 4%, at a death rate of 18% instead of 41%, which defeats the band. Log loss and the Brier score both flag it (0.218 against 0.132; 0.0695 against 0.0358).
   * **Best metric for the source:** a strictly proper scoring rule on the probability. Log loss is the better of the two here, because the green band's cut sits at 1% and half or more of the patients fall below it (49-62%). Log loss charges without limit for a death predicted near 0 (a death at 0.5% costs 5.3, at 2% 3.9), while the Brier score caps each error at 1 (0.99 and 0.96). So a death the model put in green, when it belonged in yellow, counts for more under log loss. The Brier score is the paper's own calibration score and remains a sound second choice. A cost-weighted band score would be closer still, but the source gives no costs.
   * **The split:** what the source most needs to know is whether the model holds in a later period, the failure it met; two cohorts give one such window, so the random split cannot score it (issue 3).
   * **Recommendation:** B, log loss, as before; the evidence above goes into the metric's reason.

   **Andrej (2026-11-30, change):** Option B: Log loss from context.

   **Resolved (2026-11-30, Andrej):** B: log loss from context. `metric` is `Metric.from_context("log_loss", ...)`, its reason naming the risk bands, the paper's quote on calibration, the balanced-weights test and heart_disease and gusto_i_mi_mortality as precedents; `dataset check` 0 errors, 0 warnings.

3. **Leave the forced random split as it is: no sign-off of the flat reading, and its risk accepted?**

   * **Problem:**
     - Two cohorts cannot hold three test windows, so the split tree reaches the forced step, and its two questions only a person may answer are open: sign off the flat stationary-relation reading as `StationaryRelation`, and decline the forced split as too risky[^split8].
     - The flat reading rests on one window and one model (LightGBM, 2013 trained on 2010), between two different triage systems and albumin assays[^split32].
     - Training rows of a test row's own period add +0.0115 ROC AUC within a period (probe 23, 9 of 9 splits), which a model in a new period would not have.
   * **Experiments:** the stationary-relation test and the cost of the random split against the source's 2010 to 2013 split (ROC AUC).

     | Measure | Value |
     |---|---|
     | stationary gap, 2013 window (LightGBM, 5 seeds) | +0.0070 ± 0.0060, floor 0.0040 (forward 0.892, contemporaneous 0.899) |
     | death rate 2010 to 2013 | 5.3% to 4.0% (factor 1.3) |
     | LightGBM random folds / source split | 0.901 / 0.899 |
     | logistic regression random folds / source split | 0.887 / 0.900 |

   * **Consistency:** keeping the forced tag follows pheochromocytoma_paraganglioma_metastasis, differentiated_thyroid_cancer_recurrence and caracas_cervical_cancer, which stayed forced with a named change in practice[^forced]; signing off would follow regensburg_pediatric_appendicitis, signed off flat on two periods, which had no named change between them[^regensburg].
   * **Panel:** the split auditor answers no to both and every panellist agrees; nobody contests the leaf.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `ForcedIIDFromTemporal`, risk accepted (implemented) | random 3 x 3 folds, L-FORCED.random | an honest tag for one window between two triage systems; the random split costs little against the source's split | a later year, triage system or assay stays untested |
     | B | Sign off the flat reading | tag `StationaryRelation`, leaf L-FORCED.flat-random | follows regensburg | one window and one model; a named change of triage system and assay between the periods |
     | C | Decline the forced split as too risky | retire `Not Representative` | none found | the random split scores close to the source's (0.901 against 0.899); loses a real triage-correction task |

   * **Recommendation:** A: one window cannot carry a sign-off across a change of triage system and assay, and the random split's cost is small. **Decision:** A, B or C?

   **Notes for the AI:** On B: `TimeBasis("StationaryRelation", ...)` with the person's reason, `split_leaf = "L-FORCED.flat-random"`, and the distinguishing fact against pheochromocytoma and caracas_cervical_cancer in the time basis; run `tests/test_time_basis_facts.py`. On C: record `No (Retired)` with `Not Representative`, clear `v2_path`, remove the folder, CHANGELOG entry.

   [^split8]: **SPLIT-8** (Must): when a task is temporal in nature or by its use case but the release cannot give the windows SPLIT-14 asks for, it ships in the closest regime that keeps the rows, tagged as forced from temporal, with the cost measured against the valid windows where the data has any. The split tree's forced step leaves the sign-off of a flat reading (FORCED.reason) and the decision to decline the risk (FORCED.risk) to a person.
   [^split32]: **SPLIT-32** (Should): how the data was collected for the use case is information for the split; a changed coding or assay between periods counts against a stationary relation.
   [^forced]: pheochromocytoma_paraganglioma_metastasis (2026-11-29, Lennart: two cohorts, different assays, stays forced); differentiated_thyroid_cancer_recurrence and caracas_cervical_cancer (2026-11-18, Andrej: named practice changes).
   [^regensburg]: regensburg_pediatric_appendicitis, Andrej, 2026-11-19: the flat reading on two periods signed off as `StationaryRelation` (L-FORCED.flat-random).

   **Andrej (2026-11-30, as implemented):** (no note)

   **Resolved (2026-11-30, Andrej):** A: `ForcedIIDFromTemporal` stays; nobody signs off the flat reading, and the risk of the forced random split is accepted.

4. **Keep only patients with the full blood panel, or add the 1,565 with a partial one?**

   * **Problem:**
     - The definition keeps the paper's analysis set, patients with all eight blood tests[^use8]; the deposit also holds 1,565 triaged patients (832 in 2010, 733 in 2013) with at least one test missing, and 71 of them died.
     - They die at the kept rows' rate (2010: 4.9% against 5.3%; 2013: 4.1% against 4.0%), but they are another mix: red triage 7.6% against 1.8%, intensive care 2.4% against 1.6%, median age 59 against 63, as the paper says ("younger, had a higher rate of admission to ICU").
     - 959 of them miss seven or eight tests, so they had no panel at triage; the task's prediction point is the panel being back (`task_summary`), so for them only triage, vital signs, age and sex are known.
   * **Effect on the task:** B grows the task by 14% (12,430 rows, 574 deaths) and gives real missing values for a model to handle; its population becomes every triaged patient of the two periods, not the paper's. A keeps the paper's set and its exact 2010 count (5,371 patients, 284 deaths).
   * **Experiments:** LightGBM on 3 x 3 folds stratified by death and panel (4,143 test rows, 191 deaths, 24 of them in partial rows); ROC AUC higher is better, log loss lower is better.

     | Measure | Value |
     |---|---|
     | which tests are missing alone (eight flags and their count), ROC AUC | 0.515 ± 0.006 |
     | full-panel test rows: trained on full rows (A) / on all rows (B), ROC AUC | 0.899 / 0.898 (B better on 2 of 9 splits) |
     | full-panel test rows: A / B, log loss | 0.1322 / 0.1312 (B better on 8 of 9) |
     | all test rows under B: without / with explicit missing flags, ROC AUC | 0.893 / 0.893 (6 of 9) |
     | partial test rows: trained on all rows / on full rows only, ROC AUC | 0.853 / 0.737 |

     | Tests missing | Rows | Deaths | Rate |
     |---|---|---|---|
     | 1 | 222 | 14 | 6.3% |
     | 2-6 | 384 | 20 | 5.2% |
     | 7-8 (no panel) | 959 | 37 | 3.9% |

   * **Consistency:** A follows the source's analysis set, as the definition builds it first[^src]; B follows the rule to keep rows unless they separate the classes for a reason other than the target[^clean], which the missing tests do not (0.515).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Full panel only (implemented) | as now, 10,865 rows | the paper's analysis set and prediction point (the panel is back); its 2010 count is rebuilt exactly | drops 14% of the rows; a deployed tool meets patients with a partial panel |
     | B | Add every partial-panel row | 12,430 rows, 574 deaths; the tests stay missing | real missing values; every triaged patient; no leak from the missing tests (0.515); does not hurt the full-panel rows | departs from the paper's set; 959 rows have no panel, so the prediction point becomes "at triage, with whatever tests are back" |
     | C | Add rows missing up to six tests | 11,471 rows, 537 deaths | keeps the prediction point (a panel was taken) | a cut-off of our own; only 606 rows |

   * **Recommendation:** B, medium confidence: the missing tests carry no death signal of their own, the full-panel rows score the same, and a triage tool meets these patients; the prediction point's wording changes to the tests back at triage. **Decision:** A, B or C?

   **Notes for the AI:** On B: drop the `df[LABS].notna().all(axis=1)` condition in `_clean` (keep the triage filter); rewrite the Rows bullet of `curation_comments`, `task_summary` (`known`, `rows`, `fit_reason`: the panel as far as it was taken), the README's counts and the TP-4 and TP-11 figures (TP-11 stays on the full-panel subset); re-run `dataset check`, the leak and task probes. On C: the condition becomes `df[LABS].isna().sum(axis=1) <= 6`, the same notes. Experiment: one LightGBM run (300 trees, 15 leaves) per split; the counts exclude the blue and untriaged rows.

   [^use8]: **USE-8** (Must): write how closely the data mirrors the use case, its fit: the rows, the features, the label's timing and the split.
   [^src]: The source task first: the paper's analysis set, "a full routine biochemical screening ... and vital status" (Methods).
   [^clean]: Minimal preprocessing (the curator's standing practice): fix or drop only what separates the classes for reasons other than the target.

   **Andrej (2026-11-30, note):** What do you mean with no leak from the missing tests (0.515)? If we have a leak currently, this would be a strong argument.

   **Answer (AI, 2026-11-30):**
   * **Asked:** what "no leak from the missing tests (0.515)" means, and whether there is a leak now.
   * **There is no leak now.** The current task has no missing blood tests: every row has all eight, so there is no missingness to leak.
   * **The number is about option B.** Adding the partial-panel rows brings in missing tests. A leak would mean that which tests are missing tells the model who died, for instance if tests were skipped for patients already known to be dying, or added after deterioration. A model given only the eight "missing" flags and their count predicts death at ROC AUC 0.515 (0.5 is chance). So the missingness carries no death signal of its own, and adding the rows does not create a leak.
   * **So it is not an argument for B,** only the removal of a possible argument against it. The arguments for B stay the 14% more rows and the patients a triage tool meets; the one against it stays the departure from the paper's analysis set and the prediction point (959 rows have no panel).
   * **Recommendation:** unchanged, B at medium confidence. A is equally safe on leakage.

   **Andrej (2026-11-30, discuss):** First check whether there could be class dependent recording with these new samples.

   **Answer (AI, 2026-11-30):**
   * **Asked:** whether the 1,565 partial-panel rows bring class-dependent recording.
   * **The missing tests:** which tests are missing predicts death at ROC AUC 0.534 on all rows and 0.562 within the partial rows. In 2010 the partial rows that died lack potassium, sodium and haemoglobin less often (54% against 72%): with 41 deaths, a weak pattern.
   * **The number format:** the 2010 partial rows are mostly in the laboratory's own format (80% unconverted, against 20% of the full rows), the group that died more in the full rows too (partial rows: 5.5% against 2.5%). The definition already rounds potassium, creatinine and sodium to the laboratory's resolution, which removes that format. After the rounding, the format alone scores 0.536 on the partial rows (0.728 on the full rows, from CRP's digits following its value, as noted).
   * **Combined:** the missing flags and the rounded format together add ROC AUC 0.001-0.002 to a model on all features (0.891 to 0.892-0.893).
   * **Reading:** the partial rows bring the same kind of recording difference the record's `Class-dependent Recording` marker already names, and the definition's rounding covers it. They bring no new one that a model can use.
   * **Recommendation:** B as before, adding the rows: the note on the marker gets one line on the partial rows. **Decision:** A, B or C?

   **Andrej (2026-11-30, change):** Option B: Add every partial-panel row.

   **Resolved (2026-11-30, Andrej):** B: every presentation with a triage level stays, its missing tests missing: 12,430 rows, 574 deaths (1,565 rows and 71 deaths added). TP-4 after the change: logistic regression 23-30.5% and LightGBM 21.6-29% below the triage levels' rates on log loss, 9 of 9 splits. The recording check above goes into the marker's note; one pair of added rows shares every value (kept). `dataset check` 0 errors, 0 warnings; leak probe: missing flags alone at most 0.516, no copies across splits; task probe: linear beats the dummy on every split.

5. **Ship now, or wait for the stationary-relation test in log loss?**

   * **Problem:**
     - The forced random split rests on a stationary-relation reading (whether a model trained on 2010 predicts 2013 as well as one trained on both periods) taken in ROC AUC, with LightGBM only, on the 10,865 rows from before issue 4, while the task's metric has been log loss since issue 2 and the test is meant to be scored by the task's metric, with a foundation model next to LightGBM[^s32-5].
     - The shift the source documents between its two periods is one of calibration (its 2010 model "systematically overestimated" 2013 risk), which log loss sees and ROC AUC does not.
     - If the reading in log loss is not flat, two periods cannot be held out as whole periods, so the split tree ends at too small: retire as `Too Small`, or keep on your call[^s16-5].
   * **Reopens:** issue 3, settled by Andrej on 2026-11-30 as option A (forced random split, no sign-off, risk accepted); its two "no" answers and the leaf stand; only the time basis's word "flat" for the reading goes (issue 9, row 1).
   * **Background:** the test trains one model on 2010 and one on a mix of both periods and scores both on 2013; a gap within twice its spread, or below a floor of 1% of the model's lift, reads flat. On one window the reading is partial, yet the time basis calls it "flat". No rows were available this round (Dryad asks for a login), so nothing was re-measured.
   * **Effect on the task:** under random folds a model learns each period's death rate from rows of the test row's own period; if the relation is not flat, the benchmark rewards a calibration a later year does not offer, and the forced leaf is the wrong one.
   * **Experiments:** the recorded reading against this round's estimates; nothing was run on rows this round. A gap is given in multiples of the floor (1% of the model's lift over the base rate); "(overlooked)" marks the devil's advocate's section on points the first round missed.

     | Measure | Value | Source |
     |---|---|---|
     | recorded gap, ROC AUC (LightGBM, 5 seeds, 10,865 rows) | +0.0070 ± 0.0060, floor 0.0040: flat | time basis |
     | training rows of the test row's own period, ROC AUC gain | +0.012 (SE 0.001, 9 of 9 splits) | probe 23, time basis |
     | observed/expected deaths at the same features | 1.2-1.6 in 2010, 0.7-1.0 in 2013 | issue 1's answer |
     | log-loss gap, intercept shift alone (5.24% to 4.0%), simulated | 0.0014, 3.1 floors, SD 0.0009: flat or borderline | devil's advocate |
     | log-loss gap, intercept plus an albumin shift (2-2.7 times the intercept), simulated | 0.006-0.012, 13-25 floors: not flat | devil's advocate |
     | Brier score of a 2010 model on 2013: recorded / simulated at 1x / at 2-2.7x | 3.38-3.40% / 3.37% / 3.48-3.64% | record; devil's advocate (overlooked) |
     | log-loss gap of a forward model over-predicting by 1.2-1.6, estimate | 1-9 floors | split audit |

   * **Consistency:** eryhemato_squamous_disease and pricing_game_2016_french_fleet quote their test or forced cost in the task's metric; distribution_transformers_at_cauca_department wrote a one-period reading as inconclusive[^prec-5].
   * **Panel:** the claim, split and precedent audits found the wrong metric each on their own; the devil's advocate first said the split could fall to too small, then withdrew that on the recorded Brier score ("unlikely to fall"); the advocate reads that Brier score as flat, the critic answers that it becomes a log-loss reading only through a simulation while probe 23 points the other way; the mediator calls the evidence split and the re-run the one measurement that can move the leaf.
   * **Reflection:** a changed input the decision rested on: issue 2 changed the metric the test is scored by, nobody re-ran the test, and issue 3 was closed as implemented the same day with no note.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship now (implemented) | the forced random split as is; the reading reworded as partial and in ROC AUC (issue 9, row 1) | no wait; the likely outcome is flat, as the recorded Brier score fits a small shift | the leaf rests on a test never run in the task's metric |
     | B | Hold the ship; decide after the re-run | the test in log loss with LightGBM and TabPFN v3.5 on the 12,430 rows; flat or inconclusive: ship as A; not flat: your call between retiring as `Too Small` and keeping | the one measurement that can move the leaf; follows the precedents that read the test in their metric | the dataset does not ship until the re-run |

     Effort: B needs the rows (a Dryad login by hand) and one GPU run.
   * **Recommendation:** B (the mediator): it is the one measurement that can move the leaf, and both sides of the debate agree it must run before the reading is relied on. **Decision:** A or B?

   **Notes for the AI:** On A: only issue 9's row 1 (time-basis wording). On B, once the two `.rda` files are downloaded and exported as `download_description` says, run (mediator's measurements 1 and 5):
   1. The stationary-relation test in log loss: `data-foundry probe leak danish_ed_triage_30day_mortality --stationary-relation --foundation tabpfn` (TabPFN v3.5 on GPU via SkyPilot), `--stationary-seeds 5`, on the 12,430 rows, trained on 2010 and tested on 2013 (`--time-on cohort_year`). Write the gap, its SD and the floor into `time_basis`, and add the source split's log loss (2010 to 2013) next to the random folds in `splits_comment`. Flat or inconclusive: keep `L-FORCED.random` and say so in the time basis. Not flat: the leaf becomes `L-FORCED.too-small` (SPLIT-16, SPLIT-8); open the retire-or-keep question as a new issue.
   2. Whether the 2010 file order or the 2013 row names (dropped in `_stack`) are a time order: contiguous row names, the 2010 lab-format blocks, an albumin or vitals-missingness drift along the file, a sort by age, sex or outcome. If an order holds, open an issue proposing 2013 windows in place of the forced split (the split audit's table: 1 month x 3, 2 weeks x 5, 1 week x 10).

   [^s32-5]: **SPLIT-32** (Should): the stationary-relation test scores the forward and the contemporaneous model by the task's metric over five seeds, with a regularised LightGBM and one state-of-the-art tabular foundation model; a reading on fewer than three periods is partial, never the verdict.
   [^s16-5]: **SPLIT-16** (Must): a relation measured not stationary is held out only by whole periods, enough for the task's repeats; where they cannot be built, the task is `Too Small`. **SPLIT-8** (Must): a forced split ships only through the forced step.
   [^prec-5]: eryhemato_squamous_disease (forced cost in log loss, 0.318 to 0.381); pricing_game_2016_french_fleet (test in its deviance); distribution_transformers_at_cauca_department (Andrej, 2026-11-18: one period "inconclusive"); heart_failure_followup_survival, aps_failure (Andrej, 2026-11-18) and deafness_gene_carrier_hearing_loss (Lennart, 2026-11-29) write a dated "Not taken as stationary" line.

   **Lennart (2026-12-01, change):** Option B: Hold the ship; decide after the re-run.

   **Deferred (2026-12-01, Lennart):** B: the dataset is held, not built or shipped, until the stationary-relation test is re-run in log loss (LightGBM and TabPFN v3.5, 5 seeds, trained on 2010 and tested on 2013) once the rows are local. How a result is read, written before the run into `curation_comments` (a "Held" bullet), `time_basis` and `splits_comment`: with two periods the reading is partial, never the verdict, and can show a change but not rule one out; not flat (for either model, a gap above both twice its spread and the floor) moves the leaf to L-FORCED.too-small and opens a new issue (retire as `Too Small` or keep, Lennart's call); flat or inconclusive keeps `ForcedIIDFromTemporal` and L-FORCED.random with the risk accepted on 2026-11-30, written as partial ("inconclusive" where it is, as distribution_transformers_at_cauca_department wrote), with no sign-off, and the dataset ships. Issue 9's row 1 rewrote the time basis the same day.

   **Resolved (2026-12-01, Lennart):** the re-run in log loss read not flat for LightGBM, logistic regression and TabPFN v3.5 (issue 10's table), so by the reading written before the run the leaf moved to too small and the call went to issue 10, where Lennart kept the 2013 cohort only (C). The hold ends with that decision.

6. **Keep the 959 patients missing seven or eight of the eight blood tests, or only those with a panel taken?**

   * **Problem:**
     - Issue 4 added 1,565 patients with an incomplete panel, 959 of whom miss seven or eight of the eight tests (in effect no panel), so the task now holds patients for whom the use case's moment, "once the routine blood panel is back", never comes[^use3-6].
     - Nobody checked this change against what is known at the moment of prediction, and the first-round panel never saw it; the text now contradicts itself: `use_case` and `question` say the panel is back or taken, `row` says "as far as it was taken"[^use4-6].
     - The 2013 cohort paper defines inclusion as "referral to a bed and blood samples drawn in the ED", so the 2013 rows with no panel may lie outside the source's own population.
   * **Reopens:** issue 4, settled by Andrej on 2026-11-30 as option B (add every partial-panel row); the measurements for B still hold; the wording of the prediction point and the claim that B covers the source's population do not.
   * **Background:** the triage level, the input the model corrects, is on every row, and the rule that drops a row without the input the prediction acts on keeps the missing values of other inputs missing[^use7-6]. A sample drawn need not have its results back at triage, so the 2013 inclusion rule does not yet contradict B. Whether the 959 are 2010 or 2013 rows, and whether the 2013 rows missing exactly one test are the paper's full-panel patients that the deposit lost a value for, needs the rows.
   * **Effect on the task:** with the 959 rows, part of the test scores a prediction from triage, vital signs, age and sex, not a correction once the panel is back; without them the population matches the decision, at almost the same scores.
   * **Experiments:** recorded in issue 4; nothing re-run this round.

     | Measure | Value | Source |
     |---|---|---|
     | death rate, partial against full panel, 2010 / 2013 | 4.9% against 5.3% / 4.1% against 4.0% | issue 4; arithmetic checked by the claim audit |
     | full-panel test rows, log loss: trained on full rows / on all rows | 0.1322 / 0.1312 (all rows better on 8 of 9 splits) | issue 4 |
     | rows (deaths) missing 1 / 2-6 / 7-8 tests | 222 (14) / 384 (20) / 959 (37) | issue 4 |
     | 2013 full-panel rows against the paper: rows / deaths short | 244 / 15 | devil's advocate |
     | which tests are missing, alone, ROC AUC | 0.515-0.534 on all rows, 0.562 within the partial rows | issue 4; the claim audit counts five values for one quantity |

   * **Consistency:** keeping such rows follows allstate_claim_prediction_challenge and nhanes_dxa_body_fat; mic is set apart, as its blanks followed death[^prec-6].
   * **Panel:** the advocate keeps B, since the corrected input is on every row and B rests on measurements while C's cut-off is ours; the critic and the domain practitioner ask for C, since no department runs the model on a patient without a panel and the 2013 source requires blood drawn, though the critic concedes the row rule holds for B; the mediator keeps B with the argument written down and drops the 2013 no-panel rows if they prove to lie outside the source's population.
   * **Reflection:** a decision taken after the panel ran: the evidence for B (leak, recording, death rates) was collected, but the rules on the prediction point were never walked, and the apply step changed `row` without `use_case` and `question`.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Full panel only | 10,865 rows, 503 deaths, as before issue 4 | the paper's analysis set; one prediction point | drops 14% of the rows, patients a triage tool meets |
     | B | Every triaged patient (implemented) | 12,430 rows, 574 deaths; the argument for keeping them written into the notes | same death rate, full-panel scores unchanged, no missingness signal; follows allstate and nhanes | two prediction points in one task; the 2013 no-panel rows may lie outside the source's population |
     | C | Patients with at least two of the eight tests | 11,471 rows, 537 deaths | one prediction point, as a panel was taken; keeps the 606 rows missing one to six tests | a cut-off of our own |
     | D | B without the 2013 no-panel rows; decide after the count | drops only the 2013 rows missing seven or eight tests, if the count shows them outside the source's population | follows each cohort's own inclusion rule | the cohorts are treated differently |

     Effort: D needs the rows (a Dryad login by hand).

   * **Recommendation:** B now, with the argument written down (the mediator); move to D if the count shows the 2013 no-panel rows lie outside the source's population; C is a fair choice if you read the use case strictly as "the panel is back". **Decision:** A, B, C or D?

   **Notes for the AI:** On B: add to `curation_comments` the argument for the rows (the triage level, the input being corrected, is on every row, and the other inputs' missing values stay missing, USE-7; USE-4 is aimed at features from a later stage, not rows from an earlier one; the 2013 inclusion says "drawn", not "resulted"), and the `task_summary` rewrite of issue 9, row 3. On A: `_clean` keeps `df[LABS].notna().all(axis=1)` again; restore the 10,865-row counts and figures. On C: `df = df.loc[df[LABS].isna().sum(axis=1).le(6)]` (as issue 4's C). On D: `df = df.loc[~(df["cohort_year"].eq(2013) & df[LABS].isna().sum(axis=1).ge(7))]`. Each: rewrite the Rows bullet, `row`, `use_case`, `question`, `fit_reason`, the README counts, the TP-4 figures; re-run `dataset check`, the leak and task probes. Measurement to run once the files are downloaded (mediator's measurement 2): the 959 rows missing seven or eight tests by cohort; per cohort, the rows missing exactly one test and which test, against the 2013 shortfall of 244 rows and 15 deaths. If the 2013 no-panel rows are many and the one-test rows match the shortfall, propose D (or C); optionally score the 959 separately (triage and vital signs against the triage level's own death rate).

   [^use3-6]: **USE-3** (Must): name the prediction point: when the model is used and what is known then.
   [^use4-6]: **USE-4** (Must; narrows USE-3): when the features include measurements from a stage after the decision the task models, offer the task at the stage the source describes. **USE-8** (Must): write how closely the data mirrors the use case, its fit.
   [^use7-6]: **USE-7** (Must): a row that lacks the input the prediction acts on is no task row; missing values of the other inputs stay missing.
   [^prec-6]: allstate_claim_prediction_challenge (Andrej, 2026-11-09: test on all rows, not only complete ones); nhanes_dxa_body_fat (Andrej, 2026-11-25); mic (Andrej, 2026-11-26: blank history, 90% of them died, dropped).

   **Lennart (2026-12-01, discuss):** I am leaning towards A as this is the clean use case, what could explain that predict rows/patients dont have the data, how could we argue or need to adjust the use case and would one even have these rows in training data?

   **Answer (AI, 2026-12-01):**
   * **Why rows lack the panel:** the 2010 cohort (the Acute Admission Database) included every patient admitted from the emergency department with no criterion on blood ("all patients aged > 16 years admitted from the ED", Barfod 2012), so patients with no bloods drawn in the department, or with results not linked, are in it; the 2013 TRIAGE cohort required "blood samples drawn in the ED" (Plesner 2015), so its no-panel rows are more likely values lost in the deposit or results not back. Which cohort the 959 come from needs the rows.
   * **Keeping them (B)** needs the use case "at triage, with whatever results are back": two prediction points in one task. A department running the model once the panel is back never scores these patients, and a model for that moment is trained on patients with a panel, so its training data would not hold them either[^use3-6a].
   * **But A also drops the 606 patients missing one to six of the eight tests:** a panel was taken and came back for them, so they sit inside the clean use case, their missing tests left missing[^use7-6a]. C keeps them (at least two of the eight tests: 11,471 rows, 537 deaths); the cut at two follows how issue 4 grouped the counts (seven and eight missing together), so it is ours, and "a panel taken" could also mean at least one result (C1, counted once the rows are in). D keeps each cohort's own inclusion rule.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Full panel only | 10,865 rows, 503 deaths, as before issue 4 | the paper's analysis set; one prediction point | drops the 606 patients whose panel was taken but misses one to six tests |
     | B | Every triaged patient (implemented) | 12,430 rows, 574 deaths | every admitted patient with a triage level; full-panel scores unchanged | two prediction points in one task; the no-panel rows are patients a model run once the panel is back never meets |
     | C | At least two of the eight tests | 11,471 rows, 537 deaths | one prediction point, as A; keeps the patients whose panel was taken | the cut at two is ours |
     | C1 | At least one test result | the count after the download | one prediction point; the widest reading of "a panel taken" | the count is unknown until the rows are in; one result is a thin panel |
     | D | B without the 2013 no-panel rows | drops only the 2013 rows missing seven or eight tests | follows each cohort's own inclusion rule | the 2010 no-panel rows keep two prediction points; the cohorts are treated differently |

   * **Recommendation:** C: one prediction point, as A, without dropping patients whose panel was taken; the cut at two is named in the notes. **Decision:** A, B, C, C1 or D?

   [^use3-6a]: **USE-3** (Must): name the prediction point: when the model is used and what is known then.
   [^use7-6a]: **USE-7** (Must): a row that lacks the input the prediction acts on is no task row: drop it rather than keep it as missing; missing values of the other inputs stay missing.

   **Lennart (2026-12-01, C):** Reply (C): At least two of the eight tests

   **Resolved (2026-12-01, Lennart):** C: `_clean` keeps the rows with at most six of the eight tests missing: 11,471 rows, 537 deaths by issue 4's counts (not re-measured; the rows are not local). The 959 rows with none or one test leave; the cut at two is named as ours in the notes. `row`, `use_case`, `question` and `fit_reason` now state one prediction point, once a panel taken in the department is back, with the no-panel patients named as left out (issue 9, row 3's waiting part). Changes Andrej's decision of 2026-11-30 on issue 4 (B).

7. **Keep `cohort_year` as a number, make it a category (period or triage system), or make it a non-feature?**

   * **Problem:**
     - Issue 1 kept the year on three written supports and two fail: the "flat" reading it cites is the one issue 3 declined to sign off, taken in the old metric, and recoverability from the features (0.963) does not set it apart from pheochromocytoma_paraganglioma_metastasis, whose cohort was recoverable too (0.71-0.73)[^pheo-7].
     - The support left, that the year names the triage system in force, is only part of what the column carries: the cohort papers show it also carries 2010's latest-admission selection (issue 8), hand-copied 2010 triage forms, a closed local hospital that changed the catchment, and the albumin assay.
     - As an integer, a deployed year (2026) lies far outside the two training values, so a linear model extrapolates the drop from 2010 to 2013 about four times over.
   * **Reopens:** issue 1, settled by Andrej on 2026-11-30 as option A (keep `cohort_year` as a feature, with the limitation and the triage-system note).
   * **Background:** the statement in issue 1's answer that only DEPT is still in use at this hospital has no source: the paper says only that DEPT was "the most widely used triage system in Denmark" in 2017. A two-level category carries the same information for a tree as the integer, and a linear model cannot extrapolate it. Recording any of the options also corrects the note (issue 9, row 2).
   * **Effect on the task:** under random folds the column carries each period's death rate, which a later year does not offer; the stake is small and has shrunk since issue 4.
   * **Experiments:** log loss on the shipped splits with and without the year, lower is better; nothing re-run this round.

     | Measure | 10,865 rows | 12,430 rows | Source |
     |---|---|---|---|
     | logistic regression, log loss without / with the year | 0.1332 / 0.1309 | 0.1346 / 0.1328 | issue 1; `curation_comments` (worth-benchmarking bullet) |
     | LightGBM, log loss without / with the year | 0.1306 / 0.1287 | 0.1349 / 0.1342 | issue 1; `curation_comments` (worth-benchmarking bullet) |
     | the cohort told apart by the other features, ROC AUC | 0.963 | not re-measured | issue 1's answer |
     | pheochromocytoma's cohort told apart by its features, ROC AUC | 0.71-0.73 | | precedent check |

   * **Consistency:** a non-feature follows pheochromocytoma_paraganglioma_metastasis; keeping the column departs from it with one real distinguishing fact, that the department knows its triage system[^use6-7].
   * **Panel:** the devil's advocate proposed a categorical `triage_system` (HAPT or DEPT); the critic asks for it as a change, the advocate accepts it and opposes a non-feature, as the department knows its system; the mediator recommends a category named for the period rather than the triage system, because the column carries the selection, the assay and the catchment too.
   * **Reflection:** a weighing tipped by an untested argument (that the explicit year keeps the albumin and CRP effects from bending to carry the period) and by citing a reading nobody signed off; "known to a deployed model" was checked for the triage system, not for the encoding.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Numeric year (implemented) | `cohort_year` 2010 or 2013 as an integer | as decided; states the cohort openly | extrapolates for a later year; two of its written supports fail |
     | B | Categorical period label | a two-level category named for the period (2009-10 or 2013); the notes list what it carries | no extrapolation; names everything the column carries; the same information for trees | still carries each period's death rate under random folds |
     | C | Categorical `triage_system` | HAPT or DEPT as a category | names the fact Andrej wrote down; deploys as DEPT | the name hides the selection, assay and catchment it also carries |
     | D | Non-feature | the year leaves the features | follows pheochromocytoma; no period intercept to read | the department knows its triage system; the cohort stays recoverable from albumin and CRP |

   * **Recommendation:** B (the mediator): a category keeps an input the department knows without extrapolation, and a period name does not claim the column is only the triage system. **Decision:** A, B, C or D?

   **Notes for the AI:** On B: in `_stack` set `cohort` to "2009-10" (2010 file) and "2013" (2013 file) instead of `cohort_year`; the rest of `_clean` and `_decisions` select 2010 by `cohort.eq("2009-10")`; `FeatureTypes(categorical=["sex", "cohort"])`; rewrite `known`, the second `Decision`'s `why`, and the triage bullet of `curation_comments` listing the five things the column carries (triage system, 2010's latest-admission selection, hand-copied 2010 triage, catchment change, albumin assay). On C: the same with `triage_system` ("HAPT", "DEPT"). On D: `NonFeature("cohort_year", "provenance", "the cohort file: 2010 (Acute Admission Database, HAPT) or 2013 (TRIAGE study, DEPT); a later patient belongs to neither")`, keep the column for the code that needs it, and rewrite the same texts. Every option: re-run `dataset check` and the task probe, and update the TP-4 figures. Measurement to run once the files are downloaded (mediator's measurement 3): on the 12,430 rows, the cohort's recoverability from the other features (LightGBM, 5-fold, without the year) and the year's log-loss gain on the nine splits; a deployment check that scores the 2013 rows with the year or system set to the newest level (2013 or DEPT; for A also 2014), against the true value.

   [^pheo-7]: pheochromocytoma_paraganglioma_metastasis, Andrej, 2026-11-25: the cohort flag made a provenance non-feature, "a new patient belongs to neither".
   [^use6-7]: **USE-6** (Must): anything known at the prediction point is a legitimate input. **USE-3** (Must): name the prediction point and what is known then; a precedent is departed from only with a fact that sets the case apart.

   **Lennart (2026-12-01, discuss):** I thought we had a rule system for when to use ordinal, nominal, and numeric. As far as I recall this rule system would vote for a number for years, why would this not hold here?

   **Answer (AI, 2026-12-01):**
   * **The rule types a column by its meaning:** a number for a quantity on a scale, a category for a fixed set of values known from the context; the table of what ships as words and what as numbers has no row for a year[^clean14-7a]. The precedents type a year as a number where it is a point on the time axis: nhanes_dxa_body_fat's `survey_cycle` (an integer, the time column of its temporal windows) and american_companies_bankruptcy's `fyear` (a number, its time column and a feature), both under temporal splits where a new year follows the training years.
   * **Here the column holds two values set by the two study files, under a forced random split:** it says which cohort a row comes from (the triage system, the 2010 selection, the assay, the catchment), a fixed set, so by meaning the rule reads category (B or C). The extrapolation argument in the issue is a model argument, which the rule says not to decide on.
   * **A category stands only if a deployed row has a level:** "a new patient belongs to neither" is the reason pheochromocytoma_paraganglioma_metastasis gave for a non-feature (D; Andrej, 2026-11-25). The fact that keeps the column is that the department knows its triage system: a deployed patient is triaged with DEPT, the 2013 level[^use6-7a]. That points to C (`triage_system`, HAPT or DEPT), with the notes listing what else the level carries; B would need the same mapping of deployed rows to 2013.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Number (implemented) | `cohort_year` 2010 or 2013 as an integer | as decided; how the precedents type a year on a time axis | here the year labels two study files, not a point on a time axis; a later year extrapolates |
     | B | Period category | a two-level category (2009-10 or 2013); the notes list what it carries | the rule's reading by meaning; names the period, not one cause | a deployed row needs a mapping to 2013 to have a level |
     | C | `triage_system` category | HAPT or DEPT as a category; the notes list what else the level carries | the rule's reading by meaning; a deployed patient has the level DEPT | the name hides the selection, the assay and the catchment it also carries |
     | D | Non-feature | the year leaves the features | follows pheochromocytoma_paraganglioma_metastasis | drops a fact the department knows; the cohort stays recoverable from albumin and CRP |

   * **Recommendation:** C. **Decision:** A, B, C or D?

   [^clean14-7a]: **CLEAN-14** (Should): categorical for a fixed, finite set of values (inferred from the description and the context), numeric for everything else ("We want to make things categorical if we know from the context they are indeed such", Lennart, 2026-10-21). The table under **CLEAN-12** ships a measurement (a count, an amount, a duration) as a number and a code the source names in words as the words; the type follows from the source and its context, never from model runs.
   [^use6-7a]: **USE-6** (Must): anything known at the prediction point is a legitimate input.

   **Lennart (2026-12-01, C):** Reply (C): triage_system category

   **Resolved (2026-12-01, Lennart):** C: `triage_system` (HAPT for the 2010 file, DEPT for 2013) replaces `cohort_year` as a categorical feature; the 2010 steps select by it. `known`, the second decision's reason and the triage bullet are rewritten: a patient triaged today has DEPT, and the level also carries 2010's latest-admission selection, the hand-copied 2010 triage, the catchment change and the albumin assay (issue 9, row 2's waiting part). Changes Andrej's decision of 2026-11-30 on issue 1 (A). The TP-4 figures, measured with the numeric year on 12,430 rows, are marked as such until the rows are in.

8. **Keep the 2010 cohort, whose rows are each patient's latest admission only?**

   * **Problem:**
     - The 2010 cohort paper keeps only each patient's latest admission ("Patients admitted more than once during the study period were only represented by the latest admission"), so a 2010 row exists only if no later admission followed it, a selection on an event after the prediction point that a patient who died always passes[^use8-8].
     - The 2013 cohort keeps every admission (5,302 patients in 6,005 admissions, about 11.7% repeats), so the periods are selected differently and part of 2010's higher death rate may be this selection, not the period.
     - The size is unmeasured: the devil's advocate's arithmetic, with an assumed death rate among repeaters, puts it at about 30% of the gap between the periods' death rates.
   * **Background:** nobody raised this in the first round, which read the paper but not the two cohort papers the deposit comes from. The 2010 file also flags 881 of 6,249 rows as readmitted within 30 days, which latest-only forbids inside the window unless the readmission fell after 28 Feb 2010 or came by another route, so the flag's direction is unknown. The 2010 inclusion ("admitted from the ED to the observation unit or a general ward") may also leave out direct transfers to intensive care, which would push the death rate the other way.
   * **Effect on the task:** the 2010 rows overstate the death rate a deployed model meets among all admissions, repeats included; under random folds `cohort_year` carries that difference (issue 7).
   * **Experiments:** nothing measured on rows; the estimates assume a 1.5-3% death rate among the repeaters.

     | Measure | Value | Source |
     |---|---|---|
     | death rate shipped, 2010 / 2013 | 5.24% / 4.0% | `curation_comments` (325 of 6,203; 249 of 6,227) |
     | 2010 death rate over all admissions, estimate | 4.8-4.9% | devil's advocate (overlooked) |
     | share of the gap the selection could explain, estimate | about 30% | devil's advocate (overlooked) |
     | 2013 repeat admissions | 703 of 6,005 (11.7%) | Plesner 2015, Table 2 (claim audit) |
     | 2013 test folds, log loss: trained on 2013 only / both, no year / both, with year | 0.1275 / 0.1135 / 0.1120 (10,865 rows) | issue 1's answer |

   * **Consistency:** no rule names "latest record per entity kept"; it is the mirror of the split rules' case of a row that exists only because an earlier one was survived[^s32-8].
   * **Panel:** found by the devil's advocate on the claim audit's reading of the cohort papers; the advocate and the critic accept a note, and the advocate opposes shipping 2013 only, which halves the rows and gives up the pooling gain; the mediator keeps both cohorts with a note now and revisits after the measurement.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both cohorts (implemented) | 12,430 rows; the selection named in `fit_reason` (issue 9, row 3) | keeps the pooling gain on the 2013 folds; cheap and honest | the period's death rate stays partly a selection artefact |
     | B | Ship 2013 only | 6,227 rows, 249 deaths; one selection rule, one triage system, one assay | no rows selected by a later event; issue 5's question shrinks to one period | half the rows; gives up the pooling gain; still forced |
     | C | Decide after the readmission test | A until the 2010 readmission flag's direction and the file order are measured, then A or B by the selection's size | the size decides, not an estimate | the decision stays open until then |

     Effort: C needs the rows (a Dryad login by hand).

   * **Recommendation:** C (the mediator): keep both cohorts with the note now, and choose between A and B once the readmission test measures how much of the gap between the periods the selection explains. **Decision:** A, B or C?

   **Notes for the AI:** On A: issue 9's row 3 (`fit_reason`) and row 6 (record tag). On B: `_clean` keeps `df["cohort_year"].eq(2013)`, the year leaves the features (one value), the 2010-only steps (lab rounding, GCS) and their decisions go; rewrite `task_summary`, the README counts, `time_basis` (one period) and the TP-4 figures; re-run `dataset check` and the probes. Measurements to run once the files are downloaded (mediator's measurements 4 and 10): in 2010, whether `readmitted_30d` equals 1 on rows that died in hospital or stayed over 30 days (then it is a backward flag, known at triage, and the selection argument stands as written), and the readmission share by decile of the 2010 file order (a jump in the last fifth means latest-only holds and the file is in time order); per cohort, the share of `icu_admission` rows with a stay of one day or less and the share of zero-length stays (whether direct transfers to intensive care are missing from 2010).

   [^use8-8]: **USE-8** (Must): write how closely the data mirrors the use case, its fit, including a selection of the rows (`Selection Bias`).
   [^s32-8]: **SPLIT-32** (Should), its question 3: a row that exists only because an earlier one was survived; here the mirror case, a row kept only because no later one followed.

   **Lennart (2026-12-01, change):** Option C: Decide after the readmission test.

   **Deferred (2026-12-01, Lennart):** C: both cohorts stay (as A) with the note until the readmission test runs on the rows: `row` and `fit_reason` name 2010's latest-admission selection, the record gets `Entities: Recur` and the `Selection Bias` marker (issue 9, rows 3, 4 and 6), and a bullet of `curation_comments` holds the measurement of the Notes for the AI (in 2010, `readmitted_30d` on rows that died in hospital or stayed over 30 days, and the readmission share by tenth of the file order; per cohort, the intensive care admissions with a stay of a day or less and the zero-length stays); then A or B by the selection's size.

   **Resolved (2026-12-01, Lennart):** the readmission test ran (issue 11's table): the 2010 flag most likely looks back, and the latest-admission selection explains an estimated 12-45% of the gap between the periods' death rates; Lennart left the 2010 cohort out with issue 10 (issue 11, B).

9. **Apply the agreed corrections?**

   * **Problem:**
     - The panel agreed on twelve changes that need no decision: stale or conflicting numbers, text that contradicts the shipped task, wrong evidence for the repeat presentations, notes the rules ask for, and five impossible cells to set missing.
     - None changes the split or the metric, only row 11 changes values (five cells), and rows 2, 3 and 6 follow whatever issues 7, 6 and 8 decide.
     - The definition edits wait for a rebuild, which runs only on your ask and once the rows are local.
   * **Background:** the changes, with the reports that found them; the rule each rests on is in the footnotes.

     | # | Change | Where | Source |
     |---|---|---|---|
     | 1 | Write the stationary-relation reading as partial (one window, ROC AUC from before the metric changed, LightGBM only, 10,865 rows) and add the dated line "Not taken as stationary (Andrej, 2026-11-30)" with the facts against it[^c1] | `time_basis`, `splits_comment` | split audit, precedent check, critic, advocate |
     | 2 | Remove from the `cohort_year` note "the flat reading supports pooling", the 0.963 figure as the distinguishing fact, and "only DEPT is still in use"; list what the year carries[^c2] | triage bullet of `curation_comments` | claim audit, devil's advocate, precedent check |
     | 3 | Rewrite `use_case` and `question` to the prediction point that ships; add to `fit_reason` the no-panel rows, the patients not admitted, 2010's latest-admission selection, the hand-copied 2010 triage, and that the triage level is largely a rule over the vital signs[^c3] | `task_summary` | column audit, domain practitioner, devil's advocate (overlooked) |
     | 4 | Rewrite the row unit and the repeat-presentation note from the cohort papers: 2010 one row per patient, 2013 every admission (about 11.7% repeats), the overlap across cohorts unknown; drop the 881-readmissions and 6,279-patients inferences; the verdict "not recoverable" stays[^c4] | `row`, repeat bullet of `curation_comments` | claim audit, column audit |
     | 5 | A line that a later row (a 2013 repeat, or a 2010 patient seen again in 2013) tells that the earlier row survived, and that the protocol reads only the training side[^c5] | `curation_comments` | devil's advocate (overlooked) |
     | 6 | Add `Entities: Recur`, and a selection note or tag for 2010[^c6] | record | split audit, devil's advocate (overlooked) |
     | 7 | Give the readmission column's reason as of unknown direction (perhaps a backward flag known at triage), dropped as a 2010-only column either way[^c7] | `non_features` | column audit |
     | 8 | Name the 2013 sodium rounding in `changes` and in the rounding decision, and name the 2013 check that the whole-number group adds nothing as open until the rows are in[^c8] | `task_summary`, `_decisions`, `curation_comments` | claim audit, critic |
     | 9 | Write "the original is ROC AUC, overruled for calibration"; mark 0.897 / 0.898 and 0.218 / 0.132 as figures of the 10,865-row splits[^c9] | `metric` reason | claim audit, precedent check |
     | 10 | One missingness number with its scope (now 0.515, 0.516, 0.53, 0.534, 0.562); the format score's scope (0.694 against 0.728); "959 with no panel" as the bucket missing seven or eight tests; 10,865 / 503, "smallest test class 167" and the log-loss margin "26-28.5%" marked as of 10,865 rows[^c10] | `curation_comments`, record Assessment, Outcome after its first sentence | claim audit, devil's advocate |
     | 11 | Set ages 112 and 113, respiratory rate 96 and creatinine 5 and 7 µmol/L to missing and keep the rows; keep haemoglobin 15.0 and potassium 1.2, extreme but possible[^c11] | `_clean`, anomaly bullet | column audit; advocate and critic agree |
     | 12 | Optionally carry Dryad's MD5s in `download_description`; note that Plesner gives 5 Sep - 6 Dec 2013 for the 6,005 included admissions | `download_description`, `curation_comments` | claim audit |

   * **Panel:** the advocate and the critic agree on every row; the critic counts row 8 as required (the 2013 check is the measurement the rounding rule asks for), the advocate as documentation only; the mediator lists all twelve as changes to make now.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave (implemented) | the definition and record as now | none found | stale numbers, a self-contradicting prediction point and wrong repeat evidence stay |
     | B | Apply all | the twelve rows at the next rebuild | the text matches the shipped task and the sources | none found |
     | C | Apply all but named rows | the note names the rows left out | keeps a row you disagree with out | the rows left out stay wrong |

   * **Recommendation:** B: both sides agree on every row, and none needs a decision. **Decision:** A, B or C?

   **Notes for the AI:** Apply at the next rebuild (on Lennart's ask, with the rows local); never edit a closed issue.
   - Row 1: `time_basis`: "The stationary-relation test on the one window two periods allow (2013, trained on 2010; LightGBM, 5 seeds, on the 10,865 full-panel rows, scored in ROC AUC, the metric before 2026-11-30; no foundation model run) is partial: gap +0.0070 ± 0.0060 against a floor of 0.0040 ... Not taken as stationary (Andrej, 2026-11-30): the triage system changed (HAPT to DEPT, 2011), the albumin assay or calibration changed (median 42.0 to 37.2 g/L), a closed local hospital raised the daily intake (about 39 to 64 rows a day), and the paper's 2010 model overestimated 2013 risk." `splits_comment`: "reads flat" becomes "is partial". Rules SPLIT-32, SPLIT-8.
   - Row 2: triage bullet of `curation_comments`: drop "and the flat stationary-relation reading on the 2013 window supports pooling the periods" and the 0.963 sentence as distinguishing fact; state the distinguishing fact as USE-6 (the department knows its triage system); list the five things the year carries (as in issue 7's notes). Remove "only DEPT is still in use" wherever it stands (it is in issue 1's answer, a closed issue: leave it there).
   - Row 3: `use_case`: "once the nurse has set the triage level and the routine blood tests taken so far are back"; `question`: "the routine blood tests taken at triage, as far as they were taken" (until issue 6 is decided); `fit_reason` adds: patients sent home from the ED are missing too (both cohorts are admissions: Barfod 2012, Plesner 2015); the rows without any blood test (issue 6); 2010 keeps each patient's latest admission only (issue 8); 2010 triage was copied by hand from paper forms (Barfod); the triage level is largely a rule over the vital signs and complaint and adds 0.5 and 1.1 ROC AUC points over blood tests and demographics in the paper's Table 2. Rules USE-3, USE-8.
   - Row 4: `row` and the repeat bullet: 2010 holds each patient's latest admission (Barfod: "only represented by the latest admission", 6,279 unique patients), 2013 every admission (Plesner Table 2: 5,302 patients in 6,005 admissions); overlap unknown; drop "Repeats exist: 881 ..." and "the paper counts 6,279 patients". Verdict 4 stays (LEAK-42). Measurement once the files are downloaded (mediator's measurement 7): a pair test within 2013 (same sex and age, close labs); a pair test across cohorts (same sex, age +3 or +4, close creatinine and haemoglobin); `probe later-rows` with that rebuilt key; a 1-nearest-neighbour label test against shuffled labels. A gain over the model becomes an issue.
   - Row 5: add to the repeat bullet: "A later row (a 2013 repeat admission, or a 2010 patient seen again in 2013) tells that the earlier row's patient was alive then; the protocol reads only the training side (LEAK-9)."
   - Row 6: record front matter `tags`: add `Entities: Recur`, and `Selection Bias` or a CC note on the 2010 latest-admission rule (store API).
   - Row 7: `NonFeature("readmitted_30d", "outcome", "Readmitted within 30 days (2010 only); its direction is unknown under the 2010 latest-admission rule, and it would leave as a 2010-only column either way.")` (CLEAN-22, LEAK-10).
   - Row 8: `changes`: "round three 2010 blood tests and all sodium to the laboratory's reporting resolution"; the first `Decision`'s title names sodium in both cohorts; the marker bullet says the 2013 check is open (LEAK-13). Measurement once the files are downloaded (mediator's measurement 6): on the 2013 rows, whether the whole-number sodium flag, or a cross-fitted score of it, adds to predicting death beyond the features (odds ratio, log loss), as the 2010 test did; it becomes an issue only if it adds.
   - Row 9: `metric` reason: "The paper compares every model by ROC AUC, its original, overruled here for calibration (MET-11): ..." and "(ROC AUC 0.897 against 0.898 on the 10,865-row splits)". Measurement once the files are downloaded (mediator's measurement 12): re-measure the balanced-weights test, the missingness score and the observed/expected table on the 12,430 rows and replace the 10,865-row figures.
   - Row 10: one missingness number with its scope in the Rows and marker bullets; the format score's scope (0.694 in the marker note, 0.728 in issue 4's answer: name the rows each was measured on, or re-measure); the record Assessment's "26-28.5%" and the Outcome's counts after its first sentence marked "(10,865 rows)".
   - Row 11: in `_clean`, after the vital-sign step: `df.loc[df["age"].gt(110), "age"] = np.nan`, `df.loc[df["respiratory_rate"].eq(96), "respiratory_rate"] = np.nan`, `df.loc[df["creatinine"].lt(10), "creatinine"] = np.nan`; the anomaly bullet says the five cells are set missing (CLEAN-11) and haemoglobin 15.0 and potassium 1.2 stay.
   - Row 12: `download_description`: the two `.rda` MD5s from Dryad's file API (9cfaf772..., dc03e6c8..., full values from the API); `curation_comments`: the 2013 dates in Plesner (5 Sep - 6 Dec 2013, 6,005 included) against Kristensen's (4 Sep - 13 Dec, 6,383).
   - Measurements with no issue of their own, to run once the files are downloaded: the 2010 long-digit values (mediator's 8): whether the sorted unique values of one test sit on a lattice a + b·k (a rescaling) or vary continuously (imputed or jittered; imputation that used the outcome would be a leak, an issue); the triage level's log-loss gain over all other features and the triage level predicted from the vital signs (9, for row 3's sentence); the code paths (11): the 2010 `sex` strings match "female"/"male", single zero vital signs, and the ReadMEs' column lists (an id or admission time would change issues 5 and 9, row 4).
   - Then re-run `dataset check`, the leak and task probes, and a CHANGELOG entry.

   [^c1]: **SPLIT-32** (Should): a reading on fewer than three periods is partial, never the verdict. **SPLIT-8** (Must): the forced step's answers are a person's, written in the time basis.
   [^c2]: **USE-3** (Must) and **EV-2**: a precedent is departed from only with a fact that sets the case apart; a claim needs its source.
   [^c3]: **USE-3** (Must): name the prediction point and what is known then. **USE-8** (Must): write the fit, including the rows a selection leaves out.
   [^c4]: **LEAK-42** (Must): repeats of a unit the data does not record get one of four verdicts, stated in the notes with their evidence.
   [^c5]: **LEAK-9** (Should): a definition where a later row carries the label says so in its notes.
   [^c6]: **SPLIT-32** (Should): the collection tags, `Entities: Recur` with or without an id. **USE-8** (Must): a selection of the rows is named.
   [^c7]: **CLEAN-22** and **LEAK-10**: a dropped column says why.
   [^c8]: **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes.
   [^c9]: **MET-11** (Must): every metric has one origin, and the notes name the original whenever the declared metric is not it.
   [^c10]: **EV-7** (Must): never claim a check you did not run; a number says what it was measured on.
   [^c11]: **CLEAN-11** (Should): impossible values become missing, and the row stays.

   **Lennart (2026-12-01, change):** Option B: Apply all.

   **Resolved (2026-12-01, Lennart):** B, applied to `dataset.py` and the record, except two parts that wait on open issues: row 2's rewrite of what `cohort_year` carries (issue 7; its removal of the flat reading as support and of the 0.963 figure as the distinguishing fact is applied, and claim 33 stood only in issue 1's closed answer, left there), and row 3's `use_case`, `question` and the no-panel sentence of `fit_reason` (issue 6). Row 11 sets the five cells missing in `_clean` (not built: the rows are not local); the measurements the rows name wait for the rows.

10. **Retire as too small, keep the random split, or keep 2013 only, now that the relation measured not flat?**

   * **Problem:**
     - Re-run in log loss on the 11,471 shipped rows as issue 5 held for, the stationary-relation test reads not flat for both models: a model trained on 2010 scores 2013 worse than one trained on 2013's own rows by 19 floors (LightGBM) and 35 floors (logistic regression)[^s32-10].
     - By the reading written before the run (issue 5), the leaf becomes too small, since two periods cannot be held out as whole periods for a benchmark's repeats, and the dataset is retired or kept on your call[^s16-10].
     - About two thirds of the gap is the base rate (the 2010 model predicts 6.3% deaths in 2013 against 3.9% observed), the calibration that the declared metric was chosen to score and that random folds hide by training on each period's own rows.
   * **Background:** the TabPFN v3.5 arm ran on a GPU node through SkyPilot (2026-12-01, tabpfn 9.2.0) and reads not flat too, by 25 floors. The death rate moves by a factor of 1.35, under the factor of two that alone reads not flat. Part of the base-rate gap may be 2010's latest-admission selection (issue 11). Nothing in 2013 dates a row within the period, so 2013 alone offers no second period to test.
   * **Effect on the task:** with both periods under random folds, `triage_system` lets a model learn each period's death rate from rows of the test row's own period, which a department meeting a new year does not have; the models' ranking is the same forward and contemporaneous (LightGBM ahead of logistic regression).
   * **Experiments:** measured 2026-12-01 on CPU, 5 seeds; the 2013 test half per seed, the forward model trained on all 2010 rows, the contemporaneous one on as many rows (the other 2013 half filled up from 2010); log loss, lower is better; floor 1% of the contemporaneous model's lift over a constant.

     | Measure | LightGBM | Logistic regression | TabPFN v3.5 |
     |---|---|---|---|
     | forward / contemporaneous log loss | 0.1238 / 0.1135 | 0.1343 / 0.1169 | 0.1223 / 0.1074 |
     | gap ± SD, floor (floors) | 0.0103 ± 0.0033, 0.00054 (19): not flat | 0.0174 ± 0.0037, 0.00050 (35): not flat | 0.0149 ± 0.0010, 0.00060 (25): not flat |
     | ROC AUC forward / contemporaneous | 0.898 / 0.906 | 0.888 / 0.899 | 0.916 / 0.922 |
     | mean prediction forward / contemporaneous (observed 0.039) | 0.063 / 0.039 | 0.074 / 0.049 | 0.072 forward |
     | gap after shifting the forward predictions to the test half's rate (an oracle) | 0.0035 ± 0.0035 | 0.0045 ± 0.0034 | not run |
     | source split, all 2010 to all 2013: log loss / ROC AUC | 0.1259 / 0.894 | 0.1368 / 0.885 | not run |
     | nine shipped random splits of both periods: log loss / ROC AUC | 0.1353 / 0.892 | 0.1340 / 0.889 | not run |
     | 2013 only, 3 x 3 random folds: log loss / ROC AUC; below the triage levels' rates | 0.1249 / 0.895; 14.6-28.6%, 9 of 9 | 0.1219 / 0.887; 15.6-32.8%, 9 of 9 | not run |

   * **Consistency:** framingham_heart_study_fhs kept its random folds after a not-flat reading on the curator's call (Andrej, 2026-11-20), and ai4d_lab_tanzania_tourism_classification_challenge was retired as too small (Andrej, 2026-11-20)[^prec-10].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the random split (implemented) | both periods, random 3 x 3 folds, kept on your call as a departure from the too-small leaf; the notes name the not-flat reading | 11,471 rows; beats the triage levels on 9 of 9 splits; the gap is mostly an intercept | rewards each period's calibration, which the metric was chosen to score; a Must rule's default is retirement |
     | B | Retire as `Too Small` | the record gets `No (Retired)` and the folder leaves | follows the rule's default and ai4d_lab_tanzania_tourism_classification_challenge | loses a real clinical correction task with a registry outcome |
     | C | Keep 2013 only | 5,837 rows, 233 deaths, one triage system, one selection rule, one assay; random folds within the one period | no period mix to learn; drops 2010's selection (issue 11); still beats the triage levels on 9 of 9 folds | half the rows (about 78 deaths per test fold); the not-flat reading across 2010-2013 stays known, so a later year may still differ |

     Effort: C rewrites `_clean`, the notes and the time basis and re-runs the check and probes.
   * **Recommendation:** C, medium confidence: it keeps the task without the period mix the measurement found, at half the rows; A if you weigh the rows over the calibration the metric scores; B is the rule's default. **Decision:** A, B or C?

   **Notes for the AI:** On A: `split_leaf = "L-FORCED.too-small"` if `dataset check` accepts it with random folds (else keep `L-FORCED.random` and name the departure in `splits_comment`); a row in split_tree.md's table "Definitions that ship another split" (leaf L-FORCED.too-small, ships random 3 x 3, Lennart, the date, the reason); an `**Exception to SPLIT-16 (<date>, Lennart):**` line in the record and the notes, and a Cases row in splits.md. On B: retire as records.md says (suggestion `No (Retired)`, marker `Too Small`, a CC line, `claims release`, the folder out, `v2_path` cleared, `sync-notebooks --check` clean). On C: `_clean` keeps `triage_system == "DEPT"`; `triage_system` leaves the features (one value) and `FeatureTypes`; the 2010-only rounding of potassium and creatinine and its decision go, the sodium rounding stays; rewrite `task_summary` (counts, `row`, `split`, `changes`, `fit_reason`), the time basis (one period; the 2010-2013 reading as what a later year may bring), `splits_comment`, the curation notes' counts and TP-4 figures (above); re-run `dataset check`, the leak, task and hidden-groups probes. The TabPFN v3.5 arm ran (not flat, 25 floors): write it into the time basis whatever is decided.

   [^s32-10]: **SPLIT-32** (Should): the stationary-relation test scores the forward and the contemporaneous model by the task's metric over five seeds; a period is not flat for a model when the mean gap exceeds both two standard deviations and the floor, and the relation is not flat when one period is not flat for one model.
   [^s16-10]: **SPLIT-16** (Must): a relation measured not stationary is held out only by whole periods, enough for the task's repeats; where they cannot be built, the task is `Too Small`. The split tree's leaf L-FORCED.too-small: retired, or kept only on the curator's call.
   [^prec-10]: framingham_heart_study_fhs (Andrej, 2026-11-20, issue 3, A: random folds kept after a not-flat reading, "one exam, no later period to hold out"); ai4d_lab_tanzania_tourism_classification_challenge (Andrej, 2026-11-20, issue 11, B: retired as `Too Small`).

   **Lennart (2026-12-01, C):** I agree, only 2013 go ahead

   **Resolved (2026-12-01, Lennart):** C: the 2013 cohort only, 5,837 rows and 233 deaths (measured), random 3 x 3 folds stratified by the outcome. `_clean` reads the 2013 file only; `triage_system` left the features (one value) and the 2010-only steps (potassium and creatinine rounding, GCS, `icu_days`, `readmitted_30d`) and their decision went, the sodium rounding stays. The time basis keeps the 2010-2013 reading (not flat for three models) as what a later year may bring, the task's untested limit; `split_leaf` stays `L-FORCED.random` for the one period, and `splits_comment` names the tree's too-small leaf over the source's span as the departure the curator took. On the shipped splits logistic regression and LightGBM score 21.4-29.1% and 17.6-29.7% below the triage levels' rates (log loss 0.1224 and 0.1248 against 0.1619), 9 of 9. Changes Andrej's decisions of 2026-11-30 on the split (issue 3) and the cohorts (issue 1).

11. **Keep the 2010 cohort, now that the latest-admission selection is measured?**

   * **Problem:**
     - The measurements issue 8 waited for are in: the 2010 readmission flag most likely looks back (patients who died carry it twice as often, and it occurs in every tenth of the file with no jump at the end), so the latest-admission rule holds as the cohort paper writes and the earlier admissions of 2010's repeat patients are missing[^use8-11].
     - By an estimate that takes 2013's repeat share and a death rate of 0-4% for the dropped admissions, the selection explains 12-45% of the gap between the periods' death rates (5.40% against 3.99%), about a third at 1.5%.
     - Nothing points to direct transfers to intensive care missing from 2010, the selection that would push the other way.
   * **Background:** the decision follows issue 10: option C there keeps 2013 only, which is option B here; options A and B there keep or retire both periods together.
   * **Effect on the task:** the 2010 rows overstate the death rate among all admissions; under random folds `triage_system` carries that difference with the triage system, the assay and the catchment.
   * **Experiments:** measured 2026-12-01 on the triaged rows of the deposit.

     | Measure | 2010 | 2013 |
     |---|---|---|
     | `readmitted_30d`: all / died within 30 days / survived | 13.9% (864 of 6,203) / 26.5% (86 of 325) / 13.2% | not recorded |
     | `readmitted_30d`, died with a stay of 30 days or more | 0 of 1 | |
     | `readmitted_30d` by tenth of the file order | 8.4, 11.8, 11.9, 11.9, 15.3, 16.6, 12.1, 16.5, 17.9, 16.9% | |
     | intensive care admissions: share of rows / stay of a day or less / zero-length stay | 1.77% / 15.5% / 0% | 1.67% / 14.4% / 4.8% |
     | zero-length stays among all rows | 0% (stays counted from one day) | 30.2% |
     | death rate, shipped rows | 5.40% (304 of 5,634) | 3.99% (233 of 5,837) |
     | share of the gap the selection explains, dropped admissions dying at 0 / 1.5 / 3 / 3.99% | 45 / 32 / 20 / 12% | |

   * **Consistency:** no rule names a latest-record-per-entity selection; the record's `Selection Bias` marker and the fit note name it[^use8-11].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both cohorts (implemented) | 11,471 rows; the selection named in `row`, `fit_reason` and the notes | twice the rows; the selection explains at most part of the gap | 2010's death rate stays partly a selection artefact, carried by `triage_system` |
     | B | Ship 2013 only | 5,837 rows, 233 deaths (issue 10, C) | one selection rule, one triage system, one assay | half the rows; decided with issue 10 |

   * **Recommendation:** as issue 10: B with its C, A with its A. **Decision:** A or B?

   **Notes for the AI:** On B: the changes of issue 10's C. On A: none beyond the notes already written (2026-12-01). Either way the measurement stays in the Issue-8 bullet of `curation_comments`.

   [^use8-11]: **USE-8** (Must): write how closely the data mirrors the use case, its fit, including a selection of the rows (`Selection Bias`).

   **Lennart (2026-12-01, B):** decided with issue 10 (2013 only)

   **Resolved (2026-12-01, Lennart):** B: the 2010 cohort left with issue 10, and with it the latest-admission selection; the record's `Selection Bias` marker is removed, as the TRIAGE study keeps every admission, and `Entities: Recur` stays for its repeat admissions. The measurements stay in the definition's Cohorts bullet as the reason 2010 left.

**Review panel:** hold the ship until the stationary-relation test is re-run in log loss, then ship after changes (second-round mediator, 2026-12-01). Ship after changes (mediator). Claim audit: 27 claims, 22 hold, 3 refuted (numbers, corrected), 2 untested (the recognisable unconverted 2010 group, then tested by the mediator and found to add nothing; repeat presenters, untestable without an id). Blind review: include with changes; main concerns the missing 2013 rows, the cohorts' different measurement and the source's own split. Task gamer: not gameable beyond `cohort_year` (+0.005 ROC AUC). Debate: agreed on the task, the forced random split and every note fix; disputed: USE-3 (`cohort_year`, issue 1) and MET-1 against MET-5 (the metric, issue 2); for a person: SPLIT-8 (issue 3). Numbers corrected after the reports below were written: red is 3.0% of the kept 2010 rows, not 5.1% (the split audit still quotes 5.1%); the unconverted 2010 rows died at 8.4% against 4.5%, not 9.0% against 4.4%; the 2013 haemoglobin value 10.0 is a heap of a reporting-resolution change, not a cap.

<details><summary>Claim audit</summary>

**Claim auditor (Danish), 2026-11-30 — 27 claims: 22 hold, 3 refuted (numbers), 2 untested; paper text from Europe PMC**

Holds: raw 6,249x21 and 6,383x18 (+rownames); 5 checksums; 2010 rebuilds 5,371/284 (Table 1); 2013 5,600 full panels -> 5,494/219 vs paper 5,738/234; partial panels same death rate (4.98 vs 5.29; 4.21 vs 4.12; USE-8); blue 63 rows, 59 full panel, 9 deaths (14%), green 1.95%, paper excludes lowest level; HAPT -> DEPT in 2011 (quote); panel "available within 15 min" (quote; USE-1); registry outcome for every resident (USE-5); stay/ICU/readmission post-triage, none ships (LEAK-10); GCS only 2010; 91 all-zero-vitals rows in deposit (63 shipped; none remain); 2010 K/Na/creatinine converted together ~4 in 5 (79-80%, agree 98.3%; LEAK-39); albumin 99.9%, LDH 99.8%, CRP 85% long digits, Hb/leukocytes 0%; 2013 21.2% whole sodium, died 7.28% vs 3.10%; post-rounding format 0.694 all CRP (0.705 vs 0.703; logs); unconverted Na 136 vs 138, creatinine 75 vs 71; albumin 42.0 vs 37.2 (paper cites "biochemical assays used"); CRP floors 16% / 43% (deposit; shipped 15.3% / 41.5%); five 2013 aged 14-16 (youngest 2010 is 16); 10,865 rows, 16 features, prevalence 4.63%; paper split LR 0.901 / Brier 3.38%, triage 0.644 (paper 0.628; TP-11); random 3x3 stratified, prevalence 4.61-4.64%, no overlap, no copies; metric ROC AUC fallback (Table 2 both, AUC main vs triage; every fold >= 167 positives; constant 0.5; MET-1/2/5); stationary +0.0070 ± 0.0060 floor 0.0040, probe 23 +0.0115 (logs).
Refuted: 1. Red 5.1% of 2010 rows: actually 3.0% (~159 of 5,371) vs 2013 0.6% (33); 5.1% = 273 raw red / 5,371; README table shows 0.03. Conclusion (~five-fold fall) holds. Fix wording.
2. Hb "none above" 10.0 / a cap: deposit 266 at 10.0, 25 above; shipped 255 at 10.0, 74 at 9.9, 23 above: a heap, not a cap.
3. Unconverted rows died 9.0% vs 4.4%: actually 8.4% (89/1,058) vs 4.5% (195/4,313); AUC 0.561 holds; wrong in comment, record Assessment, builder claims; README table already 0.084.
Wording: 91 zero-vitals and CRP floor shares are deposit counts (shipped 63; 15.3%/41.5%).
Open: unconverted 2010 group still identifiable after rounding: GBM on shipped 2010 features AUC 0.72 without CRP/albumin/LDH, 0.728 with all; sicker patients (harmless) vs separate analyser path carrying outcome untested. Options a accept and quote 0.72 in recording note / b test whether group score adds to predicting death beyond features. Rec a unless b shows gain. Repeat presenters untestable (no id; stated).

</details>

<details><summary>Column audit</summary>

**Column auditor (Danish), 2026-11-30 — 10,865 rows, 16 features; dtype probe 0 flags**

Files: zip = two .rda + two ReadMEs; both data files read (CSV exports); none left out.
Fine: triage ordinal (2010 deaths 2.8/4.6/7.2/22.6%), blue/missing dropped (CLEAN-14); sex (2013 1 = male verified via Hb: 220 of 255 at Hb 10.0 male); potassium rounded 0.1 in 2010 (1.2-8.0); sodium whole both cohorts (seven 2010 at 100-109 plausible); leukocytes; albumin 2010 converted long digits, median 42.0 vs 37.2, conversion not outcome-based (CLEAN-21 weigh); LDH; SpO2 52-100 (missing 2.1% 2010 / 14.2% 2013); HR 21-221; SBP 50-273; post-triage columns (LOS incl. 2013 negatives to -16,015, ICU, readmission) non-features (LEAK-10); GCS dropped with reason (CLEAN-22).
Problems: 1. Haemoglobin note wrong (writing): "heaps at 10.0 ... none above, a cap" — 23 kept rows above 10.0 (11.0 x19, 12.0 x3, 15.0 x1); 2013 lab writes Hb >= 10 as whole numbers (like CRP >= 10): rewrite as reporting-resolution change; no format signal.
2. Impossible values kept (CLEAN-11 Should): age 112 and 113 (2013); RR 96 (2013); Hb 15.0 mmol/L (2013); creatinine 5 and 7 µmol/L (2010). Set six cells missing or record "kept as published" (curator's choice; no score effect).
3. CRP unit in ReadMEs nmol/L is a typo (values mg/L: median 5, max 728); definition states no unit; note to prevent conversion.
4. cohort_year keep/drop (builder issue 2): legitimate (deployed model knows date/system) but under random split exposes period death rates (probe 23 measured; time basis states it); no new leak (features identify cohort 0.96); weighing call.
Timing: all inputs triage-time; no window past outcome; no id; missing vitals die less often (3.6-3.9% vs 4.7%), missing flags AUC 0.49-0.52; 2013 missingness flat across triage levels (12-16%); no zero placeholders remain.
Side: 2013 ReadME describes TRIAGE study as "patients admitted to hospital from the emergency department" vs 2010 "triaged in the ED": possible population difference marked by cohort_year (check Plesner 2015).

</details>

<details><summary>Split audit</summary>

**Split auditor (Danish), 2026-11-30 — verdict right with notes**

Tree (SPLIT-36): Clinical Study ("No time of admission, personal ID numbers or birthdays"); CLI.meets later patients same ED; CLI.dated no; ORDER.order only two cohorts: 2010 file order weak trends (converted-digit share 0.55 first tenth vs 0.72-0.77; rho +0.068; lag-1 <= 0.06); 2013 rownames no structure (|rho| <= 0.035; albumin rho +0.06); 2013 file order last tenth 46% partial panels (export sort). No rebuilt order (SPLIT-22); even so 5 and 3 months can't hold three windows. ORDER.windows no; ORDER.exception agent no; FORCED.test flat on one window (gap +0.0070 ± 0.0060, floor 0.0040; not-flat needs > 2 SD 0.012 and floor; flat needs 2 SD within 10 floors 0.040: met; death rate x1.33 p 0.001 < factor 2); FORCED.reason (person) agent no; FORCED.risk (person) agent no; FORCED.groups no -> L-FORCED.random = split_leaf. Record's screening Split line ("L-FORCED.periods or L-FORCED.too-small") assumed not-flat: out of date (record edit).
Alternatives: source split one window (SPLIT-14/15; SPLIT-19 source split fills a leaf, not replaces): LR 0.900 vs paper 0.908, LightGBM 0.899: evidence only. Leave-one-cohort-out 2 folds (one backward) fails FORCED.periods/groups. Random ForcedIIDFromTemporal ships. Random StationaryRelation if a person signs (L-FORCED.flat-random).
Problems: 1. Two person-questions: FORCED.reason (sign flat as StationaryRelation? against: one window, LightGBM only, gap 1.75 floors; triage system changed HAPT->DEPT, red 5.1% -> 0.6%; albumin assay/conversion 42.0 -> 37.2; SPLIT-32 lists changed coding/assays; probe 23 +0.0115 9/9: rec no). FORCED.risk (decline as too risky, retire Not Representative? random 0.901 vs source split 0.899 LightGBM; LR 0.887 vs 0.900, not same direction: rec no). Rules SPLIT-8, SPLIT-32; tree "Who answers" items 3 and 5.
2. Random split pools two triage systems; cohort_year feature; cohorts ~96% identifiable anyway; deployed model has the year: not a leak; folds cannot score a system/assay change (time basis says so). Keep/drop = builder issue 2.
3. Repeat presenters untestable: 14% of 2010 presentations (881 of 6,249) readmitted within 30 days, died 9.9% vs 4.5%; paper says 6,279 patients; no id; hidden-groups 0% near copies; LEAK-42 test cannot run; caveat already in notes (LEAK-42, USE-10).
4. Wording: time basis "+0.012" vs probe 23 +0.0115 (SE 0.0012): fine.
Temporal-only checks n/a. Time probe flags only cohort_year name; frame order p = 0.61.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner (Danish), 2026-11-30 — ED physician reprioritising the waiting room; no models**

Fit approximate: inputs, unit and registry outcome match; 30-day death a proxy for "who needs to be seen now"; random split over two triage systems never shows a later period (deployment). Agree with fit_reason; add target-proxy gap (USE-5, USE-8).
1. Inputs (USE-3, USE-6): all available when panel returns; vitals part of DEPT triage; triage level kept. Panel timing optimistic: paper's "ready within 15 min" (Discussion) said of a modern lab, not measured; if ~1 h, many already seen. Missing: presenting complaint (DEPT symptom code) not in deposit (known gap). cohort_year = triage system in force; deployed model sets current system: keep.
2. Target (USE-5): acts on urgency; 30-day death counts terminal/chronic disease (paper: albumin and creatinine "may be related to a chronical disease rather than an acute condition"; albumin strongest single, AUC 0.76); treatment confounds (red treated fast). Wants a probability; paper's colour bands green <1%, yellow 1-10%, orange 10-25%, red >25% (Table 3 note) = the decision.
3. Rows/test: one row = one decision; deployment faces next period, maybe changed triage/assay; random split stands for neither; same-period training rows add +0.012 AUC unavailable at deployment. Population (full panel, no fast track/blue) = deployment population (USE-8 selection clause); deployment meets 10-15% partial panels.
4. Would use as second opinion that can raise a level (paper: blood tests "should not stand alone"). Trust needs: local calibration; catching green/yellow patients who died. Distrust: paper's 2010 model "systematically overestimated" risk in 2013, needed recalibration; 2010 lab conversion artefacts.
5. Metric partly: ROC AUC ranks department-wide; decision = absolute risk crossing a band threshold (calibration); paper: AUC "cannot indicate failure to model calibration" (reports Brier + calibration plots); calibration is the cross-period failure. Choose log_loss from context (MET-8 proper, MET-1 presentation level; precedent heart_disease confirmed 2026-11-29, MET-6/8 Cases); no single threshold/cost (MET-6, MET-7); 4.6% deaths no reason for AUPRC (MET-9).
Gaps ranked: 1 proxy target (chronic/terminal, treatment-confounded) unfixable: name in fit_reason; 2 split can't show cross-period calibration shift and AUC hides it (compound); 3 presenting complaint absent; 4 15-minute turnaround assumed; 5 partial-panel excluded (minor, same death rate).
Changes: declare log_loss (or Brier) from context; fit_reason names proxy target and untested cross-period calibration shift; optional note: within-triage-level performance (green/yellow deaths upgraded).
Sources: Kristensen 2017 PMC5704435 (Methods, Table 3 note, Discussion); the definition, README, record and builder's experiments; the use-case and metric rules.

</details>

<details><summary>Blind review</summary>

**Blind reviewer (Danish), 2026-11-30 — clean room only**

Verdict: include with changes (explain missing 2013 rows, document the two cohorts' different measurement, decide on the source's 2010->2013 split).
Task real: triage doctor estimates 30-day death from vitals + routine panel ("a full package of routine blood sample results can be ready within 15 min"); all columns known then; registry death reliable; CC0.
1. Repeat visits may sit on both sides: source counts "consecutive admissions", no patient ID; no exact duplicates (also none on features). Ask for a patient key; else accepted risk.
2. ~244 2013 rows missing: paper 5,738 / 234 (4.1%) vs table 5,494 / 219; 2010 matches (5,371 / 284). Document or undo; if outcome- or presentation-dependent, biases.
3. Cohorts measured differently, table possibly altered: 2010 CRP, albumin, LDH carry 4-6 decimals (albumin 47.88665), 2013 rounded; CRP floor 1.0 vs 2.9; albumin median 42.0 vs 37.2 (different assay); year identifiable from labs AUC 0.96; paper recalibrated for 2013; paper reports 2010 sodium median 137.5 [135.0-139.4], creatinine 71.2, age 63.8 but here sodium, creatinine, age whole numbers (some columns rounded, others not). Confirm vs raw .rda; harmonise or document; keep cohort_year or explain.
4. Split: source trains 2010 / validates 2013 (matches deployment); random 3x3 defensible (cohorts differ modestly); LightGBM 2010->2013 AUC 0.891; consider temporal or record why random; two blocks = single test fold (real cost).
5. Signal, little room to separate methods (5-fold OOF AUC): triage alone 0.640; age alone 0.762; LightGBM labs+age+sex 0.884; LightGBM all 0.895; LR all 0.896; paper 0.881; 503 deaths (4.6%); linear ties boosting.
6. Selection by complete labs (paper: full panel only, 85.5% in 2010; excluded younger, more ICU): task covers full-panel patients; describe.
7. Minor: vitals missing 7-14% (more in 2013) fine as NaN; triage 4 levels (blue excluded), ordinal reasonable; Hb mmol/L plausible; no weight.
Could not check: raw Dryad (login); repeat patients; supplementary files.

</details>

<details><summary>Task gamer</summary>

**Task gamer (Danish), 2026-11-30 — participant kit only**

Verdict: not gameable meaningfully; only gain = shipped cohort_year ~+0.005 AUC (~one noise SD).
Honest untuned LightGBM (200 trees, lr 0.05, 15 leaves): mean AUC 0.8964 over 9 splits (0.8865-0.9070); random column -0.0006 (per split -0.0068..+0.0054); paper LR splines 0.881.
Exploit 1: cohort_year (shipped; vs dropped 0.8914 -> 0.8964, +0.005, +0.002..+0.009): cohort-specific intercept/calibration under random folds (deaths 5.3% 2010 vs 4.0% 2013; HAPT vs DEPT; lab formats); deployed later model has no matching cohort label; not an outcome leak; drop or document. Flaws hurting honest model: none.
Format: 2010 albumin and LDH 4-5 decimals in 99.9% of rows, CRP same except 821 rows at exactly 1.0; 2013 normal precision, CRP 2.9 placeholder in 2,279 rows (probably "below 3"); no multiplier turns 2010 values round (x10, x60, 0.0665, 9.52, 15.05 and inverses): imputed or jittered? Indirect evidence against outcome leak: 2010 albumin alone AUC 0.838 vs 2013 0.827; 2010 LDH 0.661 vs 2013 0.740; blood-only LR 0.866 in both cohorts; LightGBM within 2010 0.877 vs 2013 0.904; paper 2010 n 5,371 matches. Format features add -0.001 (0.8955); format alone 0.716 (CRP magnitude, placeholders, missing vitals, cohort). Settles: Dryad README for 2010 file.
Nothing found: row position (-0.0004; flat label rate; next-row agreement 0.911 vs 0.912); no duplicate feature rows; nearest neighbour never near copy (min distance 0.565), label no better than chance; repeat-patient pairs (age, sex, cohort, close creatinine/Hb/albumin): co-death 6-12% vs 7.3% random: no clustering; value counts over all rows -0.0002; missing vitals death 3.6-4.7% vs 4.7%; no post-outcome columns; no weight; no global standardization.
Web: paper mentions no imputation; no leak threads; Dryad not downloaded.

</details>

<details><summary>Precedent check</summary>

**Precedent checker (Danish), 2026-11-30 — register read; no files edited**

1. Split random ForcedIIDFromTemporal, L-FORCED.random, flat reading not signed off: consistent. Tree: FORCED.test flat -> FORCED.reason no -> FORCED.risk no -> FORCED.groups no -> L-FORCED.random. For: pheochromocytoma (2026-11-29 Lennart; two cohorts, different assays, stays forced); differentiated_thyroid, caracas (2026-11-18 Andrej, named practice changes). Against: regensburg (2026-11-19 Andrej) signed off flat on two periods (StationaryRelation, L-FORCED.flat-random). Danish apart: triage scale changed HAPT->DEPT, albumin assay shift, LightGBM only (regensburg ran LightGBM + Kumo, no named change). Keeping forced follows majority; if curator signs off, cite regensburg and weigh those facts.
2. Source split (2010/2013) rejected as single window: consistent (pheochromocytoma PMT validation; regensburg Düsseldorf); two periods cannot reach ORDER.exception's three windows; none of the five SPLIT-14 exceptions applies.
3. cohort_year kept as feature: departs with stated reason. pheochromocytoma (2026-11-25 Andrej) made the cohort flag a provenance non-feature ("a new patient belongs to neither"); regensburg dropped US_Number (other reason). Here the year names triage system and assay era, known at prediction (actor test): real distinguishing fact; builder issue 2 already offers keep/drop.
4. Number formats rounded (Class-dependent Recording): consistent (pheochromocytoma, hepatitis_c_prediction). Fix: builder cites LEAK-39 (drops rows of a one-class route) but both classes appear in both formats: LEAK-13 (harmonise) fits.
5. Triage level as input: consistent; distinguishing fact vs breast_cancer_prediction (read decided the work-up that finds the label): here registry death for all whatever the level (USE-5); nhamcs keeps triage too. Gap: nhamcs and breast tested TP-4 on log loss vs the level's own death rates (nhamcs 21-31% lower); builder reports only ROC AUC (0.644 vs 0.90): add the log-loss figure.
6. Manual Dryad download + sha256: consistent (framingham_heart_study_fhs, frempl).
7. Metric ROC AUC fallback (paper reports AUC + Brier): consistent (MET-5; breast_cancer_prediction same).
8. Record Time: Inferred: departs, no reason. SPLIT-34: Dated covers "a value that encodes the period"; Inferred = order rebuilt from data (id, case number). Here the deposit splits patients into two documented cohort files (22 Sep 2009-28 Feb 2010; 4 Sep-13 Dec 2013); nothing rebuilt. Precedents: regensburg Inferred (periods from case numbers, Andrej 2026-11-17); open_university (presentation code) and tanzania tourism (survey waves) Dated; pheochromocytoma Lost. Effect: Dated -> type Dated Event Log (dates outrank clinical study), time basis "CLI.dated no" wrong; split unchanged (two periods -> forced). Options a keep Inferred (file membership not a per-row date) / b Time: Dated, type Dated Event Log, time-basis wording updated. Rec b unless curator holds a cohort file is not a per-row value (write the distinguishing fact). Rules SPLIT-34, SPLIT-36.
Drift: none affecting; SPLIT-14 amendment flag concerns ORDER.exception, not forced step.

</details>

<details><summary>Advocate</summary>

**Advocate opening brief (Danish): ship as defined with note fixes**

1. Real, matches source (USE-1, USE-5, TP-11): triage doctor uses vitals + panel ("ready within 15 min") to correct the level; all inputs at triage; registry death for every resident (no work-up bias); post-triage columns non-features (LEAK-10); 2010 rebuilds 5,371/284; source split LR 0.900 vs 0.908, Brier 3.40% both; CC0; checksummed recipe (framingham, frempl); claims 22/27 hold, 3 refuted are numbers.
2. Not trivial, not gameable (TP-4): triage 0.64, age 0.76, albumin 0.77 vs full 0.90; gamer: random column -0.0006, row position nothing, no near copies (min distance 0.565), presumed repeat pairs 6-12% vs 7.3%. Concedes linear ties boosting (not a reason against).
3. Split follows tree (SPLIT-36, SPLIT-8, SPLIT-14): two cohorts can't make three windows -> forced; stationary flat on one window (+0.0070 ± 0.0060, floor 0.0040); no patient id -> L-FORCED.random; cost small (LightGBM random 0.901 vs source 0.899); time basis states +0.0115 and untestable new year/system/assay; precedents pheochromocytoma, differentiated_thyroid, caracas stayed forced; split auditor "no" on both person questions.
4. Class-dependent recording fixed mildly (LEAK-13): format signal 0.561 removed; remaining 0.694 all CRP (0.705 vs 0.703) = signal. Concedes: cite LEAK-13 not LEAK-39; unconverted 2010 group identifiable at 0.72: option a quote it in the note; b only if doubted.
5. cohort_year passes actor test (deployed model knows triage system and assay); DP keep; features identify cohort 0.96; gain +0.005 ~ one SD; departs from pheochromocytoma (cohort flag non-feature) because here the year names a real system in force (HAPT vs DEPT); dropping cheap, doesn't affect shipping.
6. Metric consistent (MET-5): paper reports AUC + Brier (no single deliberate choice) -> ROC AUC fallback (as breast_cancer_prediction); DP's log_loss (MET-8, heart_disease precedent) a curator option. Add TP-4 log loss vs each triage level's death rate (as nhamcs).
7. Note fixes, not blockers: red 3.0% not 5.1%; Hb heap not cap; unconverted 8.4% vs 4.5% not 9.0% vs 4.4%; six impossible cells (ages 112, 113; RR 96; Hb 15.0; creatinine 5, 7): missing or "kept as published" (CLEAN-11); CRP "nmol/L" typo note; record Time: Inferred -> Dated (SPLIT-34), split same; 2013 shortfall (244) documented, partial panels same death rate (4.2 vs 4.1%), full-panel selection = deployment (USE-8); repeat presenters (LEAK-42): explicit "accepted risk, untestable"; pair test no clustering.

**Advocate rebuttal (Danish)**

Concedes five fully, one partly; disputes metric strength only; none blocks shipping.
1. Recording residue (LEAK-13) conceded: run test b (group membership beyond features); if nothing, option a (quote 0.72, cite LEAK-13); real gain -> note + curator call, not row drop. Indirect evidence: blood-only LR 0.866 both cohorts; 2010 albumin not stronger than 2013 (0.838 vs 0.827).
2. cohort_year conceded, own point 5 withdrawn: actor test passes for triage system, not for year; later model belongs to neither cohort; +0.005 = period intercept only random folds use (probe 23 +0.0115); features identify cohort 0.96; move to non-features (follows pheochromocytoma 2026-11-25).
3. LEAK-42 verdict 4 "not recoverable" conceded (no id; 14% 2010 readmitted within 30 days; pairs 6-12% vs 7.3%; no near copies).
4. Metric: disputes a Must failing (ROC AUC follows MET-5; MET-1 unit right) but accepts log_loss from context (MET-8 + DP's band evidence; heart_disease 2026-11-29) + TP-4 log-loss figure. Caveat: log_loss on random folds still can't score cross-period calibration failure: time basis.
5. Fit/record conceded: proxy target in fit_reason (USE-5, USE-8); record Split line -> L-FORCED.random; Time: Dated, type Dated Event Log (SPLIT-34); split unchanged.
6. Three false claims conceded (red 3.0%; Hb heap; 8.4% vs 4.5%) in curation_comments, record Assessment, builder claims.
7. Impossible values / CRP unit conceded (missing or "kept as published"; CRP note). 2013 shortfall partly disputed: partial panels same death rate (4.2 vs 4.1%); 234 vs 219 deaths (6.4%) ~ row share missing (4.3%); 2010 rebuilds exactly; keep note.
Position: ship after changes, cohort_year non-feature, log_loss metric.

</details>

<details><summary>Critic</summary>

**Critic opening brief (Danish): ship only after changes; not exclusion**

1. Recording residue (LEAK-13 Must): unconverted 2010 group still identifiable from shipped 2010 features (GBM 0.72 without CRP/albumin/LDH; 0.728 all); group died 8.4% vs 4.5%; unanswered: sicker vs analyser route; adds beyond features? (format features -0.001 tests a different question); no multiplier rounds the 2010 long digits; blind suspects alteration. Remedy: run claim auditor test (b) (group score vs death beyond features); cite LEAK-13 not LEAK-39; quote 0.72 in note.
2. cohort_year gives a period intercept a deployed model won't have (USE-3 Must; precedent): gain +0.005 matches probe 23 +0.0115; later model belongs to neither cohort; pheochromocytoma (2026-11-25 Andrej) made cohort flag a non-feature; no information lost (features identify cohort 0.96). Remedy: non_features; if kept, note why unlike pheochromocytoma.
3. No LEAK-42 verdict on repeat presenters (Must): 881 of 6,249 (14%) readmitted within 30 days; no id; dataset.py only "cannot be linked". Remedy: verdict 4 (not recoverable) with gamer pair test evidence (6-12% vs 7.3%; no near copies).
4. Metric doesn't score the decision (MET-1 Must, MET-8, TP-4 Must): decision = absolute-risk band (green <1% ... red >25%); paper reports Brier + calibration, says AUC "cannot indicate failure to model calibration"; calibration failed between periods (2010 model "systematically overestimated" in 2013); heart_disease log_loss from context (2026-11-29); TP-4 log loss vs triage level rates missing. Remedy: log_loss from context + TP-4 log-loss figure.
5. Fit and record understate (USE-8 Must; USE-5; SPLIT-34 Should): fit_reason omits proxy target (chronic/terminal, treatment-confounded); Time: Inferred departs SPLIT-34 (two dated cohort files, no rebuilt order -> Dated, type Dated Event Log); Split line "L-FORCED.periods or too-small" out of date. Remedy: add proxy to fit_reason; decide Dated vs Inferred with the distinguishing fact; update Split line.
6. Three false claims: red 3.0% not 5.1%; Hb heap not cap (23 above); unconverted 8.4% vs 4.5% not 9.0% vs 4.4% (curation_comments, record Assessment, builder claims). Correct all.
7. Impossible values kept silently (CLEAN-11 Should): ages 112, 113; RR 96; Hb 15.0; creatinine 5, 7; CRP "nmol/L" typo; 2013 shortfall 244 rows / 15 deaths, outcome-dependence unchecked. Remedy: six cells missing or "kept as published"; CRP unit note; keep shortfall note.

**Critic rebuttal (Danish)**

Concedes: advocate 1 (real, matches source), 2 (not trivial/gameable), 3 (forced random split, L-FORCED.random; neither person question contested), 7 note fixes (three numbers, six cells CLEAN-11, CRP unit, Time: Dated SPLIT-34, 2013 shortfall) except repeat-presenter wording. Advocate did not answer: fit_reason must name proxy target (USE-8 Must).
Disputes: 4 Recording: option b not a: doubt already raised (blind suspects alteration; no multiplier rounds long digits; group identifiable at 0.72, died 8.4% vs 4.5%); LEAK-13 Must "first measure how much the fix removes"; 0.694 measures format only, not group membership recoverable from values. Run b (group score beyond features); if no gain, ship with a's note.
5 cohort_year partly conceded: actor test passes, but +0.005 gain comes from period death rate (5.3% vs 4.0%) under random folds = what probe 23 says a deployed model lacks; system recoverable from features (0.96), dropping loses nothing; deployed model would enter "2013" for an unseen year. Keep only with written distinguishing fact vs pheochromocytoma, else non-feature; curator's call.
6 Metric: MET-5 Should (paper's metric not binding); MET-1 Must asks which metric scores the decision: absolute-risk band (Table 3); calibration failed between periods; heart_disease log_loss from context; keep log_loss as curator option; agree to add TP-4 log-loss figure.
7 Repeat presenters wording: "accepted risk, untestable" is not a LEAK-42 verdict: write verdict 4 (not recoverable) with pair test as LEAK-43 evidence and 14% 2010 readmission share.
Net: ship once note fixes in and option b run; cohort_year and metric to curator. No new facts.

</details>

<details><summary>Mediator</summary>

**Mediator (Danish), 2026-11-30**

Judgment record: Verdict ship after changes. Validity: SEL holds (CC0, real cohort); USE-1 holds (approximate); USE-5 holds (registry death for all) but proxy target missing from fit_reason (USE-8, fix now); LEAK-10 triggered, fixed (stay/ICU/readmission non-features); LEAK-13 triggered, fixed (rounding), leftover group signal tested null (exp 1); LEAK-42 no verdict yet (fix now: verdict 4); SPLIT-36 -> L-FORCED.random, ForcedIIDFromTemporal; SPLIT-34 departure (Time: Inferred) to fix. Value: TP-4 holds on log loss (26-28% below triage-level rates, 9/9); not too small (smallest test class 167). Quality: CLEAN-11 six impossible cells keep with note; three wrong numbers to correct. Weighed: source +, use case +, size 0, two periods -. For the curator: issue 1 cohort_year; issue 2 metric; issue 3 forced-split person questions.
Exp 1 (unconverted 2010 group within 2010, 9 shipped splits restricted to 2010; 1,058 unconverted, 8.4% vs 4.5%): true flag LR ΔAUC -0.0007 (2/9 positive), Δlog loss -0.0001; LGBM -0.0012 (2/9), -0.0005; cross-fitted group score (finds group AUC 0.754) LR -0.0001/-0.0002, LGBM -0.0006/-0.0006. Adjusted OR for death 1.15 (LR, 95% CI 0.85-1.56), 1.19 (LGBM, 0.89-1.60); crude 1.94. Sicker patients, not outcome-linked recording: settles option (a).
Exp 2 (TP-4, 9 splits, test 3,622 rows / 168 deaths): prior log loss 0.1875 AUC 0.500; level rate 0.1799 / 0.640 / within-level 0.500; level x cohort 0.1799 / 0.647 / 0.532; LR with year 0.1309 / 0.896 / 0.886; LR without 0.1332 / 0.889 / 0.877; LGBM with 0.1287 / 0.902 / 0.894; LGBM without 0.1306 / 0.897 / 0.887. Log loss 26.0-28.5% below level rates (9/9, SE ~0.7 points); within-level AUC 0.80-0.83 red, 0.87-0.90 others. cohort_year gain 9/9: LR +0.0070 AUC / +0.0023 log loss; LGBM +0.0050 / +0.0019.
Changes now: 1 cite LEAK-13 not LEAK-39; recording note quotes group findable (0.72-0.75) + exp 1 null. 2 correct numbers (red 3.0% of 2010 rows not 5.1%; Hb 10.0 heap with 23 above, 2013 lab reports >= 10 as whole numbers; unconverted 8.4% vs 4.5% not 9.0% vs 4.4%) in curation_comments, record Assessment, builder claims. 3 fit_reason names proxy target (chronic/terminal disease, treatment-confounded) and untested cross-period calibration shift (USE-8, USE-5). 4 LEAK-42 verdict 4 (not recoverable) with LEAK-43 evidence (no id; 881 of 6,249 2010 presentations readmitted within 30 days; pairs 6-12% vs 7.3%; no near copies, min distance 0.565). 5 add TP-4 log-loss figures (exp 2) to notes. 6 CLEAN-11: six cells "kept as published" (ages 112, 113; RR 96; Hb 15.0; creatinine 5, 7); CRP "nmol/L" typo note. 7 record: Time: Dated, type Dated Event Log (two documented cohort files; nothing rebuilt); time-basis wording; Split line -> L-FORCED.random; split unchanged (all agree). 8 keep 2013 shortfall note (219 vs 234; partial panels same death rate).
Issues for the curator: 1 cohort_year feature or non-feature (USE-3 Must, P4): +0.005-0.007 AUC 9/9 = period death rate (5.3% vs 4.0%) random folds reward, later deployment can't use. Drop: critic, advocate (withdrew); pheochromocytoma (2026-11-25 Andrej) non-feature; features name cohort 0.96. Keep: DP, column auditor (year names triage system HAPT/DEPT, deployed model knows it). Lean: non-feature unless curator records "names the triage system" as distinguishing fact. Gamer's only exploit (+0.005) = this column; known (builder issue 2, time basis +0.012); definition has no kept-on-purpose note; Decision says year stays.
2 Metric roc_auc fallback or log_loss from context (MET-1 Must, MET-8 vs MET-5): for log_loss: decision = absolute-risk band (Table 3 green <1% ... red >25%); paper reports Brier + calibration, AUC "cannot indicate failure to model calibration"; heart_disease moved. For roc_auc: two criteria ranked by neither (MET-5); breast took fallback. Lean log_loss.
3 Forced-split person questions (SPLIT-8, SPLIT-32): FORCED.reason sign off flat as StationaryRelation? rec no (one window, LightGBM only, triage system and albumin assay changed, probe 23 +0.0115; regensburg signed off but had no named change). FORCED.risk retire as too risky? rec no (random 0.901 vs source 0.899).
Agreed facts: task real, inputs at triage + panel; 2010 rebuilds (5,371/284); 2013 not (5,494/219 vs 5,738/234); source split LR 0.900, Brier 3.40% (paper 0.908, 3.40%); triage 0.64, albumin 0.77, full ~0.90; no copies, no row-order signal, no post-outcome column; post-rounding format 0.694 all CRP; repeat-patient risk untestable.
Consistency: followed forced random (pheochromocytoma, differentiated_thyroid, caracas), source split rejected, rounding formats (hepatitis_c), triage level as input (nhamcs; apart from breast because registry outcome independent of level), manual download (framingham, frempl). Departures: cohort_year vs pheochromocytoma (issue 1); Time: Inferred vs SPLIT-34, open_university, tanzania (change 7); signing off flat would follow regensburg (no named change there) (issue 3).

</details>

<details><summary>Second round 2026-12-01: Mediator</summary>

**Mediator ruling: danish_ed_triage_30day_mortality (second round, 2026-12-01, for Lennart)**

No rows were available (Dryad needs a login), so no experiment was run. Every number below comes from the report or claim it is quoted from.

**Judgment record**

```text
Verdict: ship after changes. The ship is provisional until the stationary-relation test is run in log loss (issue 1).
Validity: USE-1 holds (approximate fit). USE-5 holds (registry death for every resident). USE-6 holds (triage level as input).
  USE-7 holds for the implemented rows (every row has the triage level). USE-4 does not apply to adding rows.
  USE-3/USE-8: the text contradicts itself after issue 4; fixed by a rewrite, and the rows are a weighing call (issue 2).
  LEAK-10 holds (stay, ICU and readmission are non-features). LEAK-13 is fixed by rounding; its 2013 check waits for the rows.
  LEAK-42 verdict 4 stands, its evidence is wrong and gets rewritten. LEAK-9 needs a notes line.
  SPLIT-8: the leaf is L-FORCED.random. SPLIT-32 departure: the reading was taken in ROC AUC, not log loss, and is
  written as "flat"; re-run it once the rows are in (issue 1).
Value: TP-4 holds (log loss 23-30.5% LR and 21.6-29% LightGBM below the triage-level rates, 9 of 9). MET-11 holds once
  the reason names roc_auc as the original.
Quality: CLEAN-11 departure without a fact. Fixed: impossible cells set to missing.
Weighed: source +, use case +, size 0, two periods -, 2010 selection -.
For the curator: issue 1 (wait for the log-loss reading before shipping?), issue 2 (the 959 no-panel rows),
  issue 3 (`cohort_year` encoding), issue 4 (2010 latest-admission selection: decide after the measurement).
```

**The past decisions**

| # | Decision (Andrej, 2026-11-30) | Ruling | Why |
|---|---|---|---|
| 2 | Log loss from context | **stands** | The claim auditor checked every quote verbatim (Table 3 bands, "cannot indicate failure to model calibration", "systematically overestimated"). Five datasets were decided the same way. Brier is a reasonable alternative but not a fault. The only fix is wording: name `roc_auc` as the original (MET-11). |
| 3 | Forced random split, no sign-off, risk accepted | **stands as the leaf and as the two "no" answers; the reading falls as text** | The tree reaches L-FORCED.random in both walks (split auditor, precedent checker). But the reading was taken in ROC AUC, with LightGBM only, on the 10,865 rows, and is called "flat", while SPLIT-32 calls a one-window reading partial. If a log-loss reading comes out not flat, the leaf moves to L-FORCED.too-small. That needs the rows (issue 1). |
| 1 | `cohort_year` stays a numeric feature | **reopen** (weakened) | Two of its three written supports fail. (a) It cites the "flat" reading that issue 3 declined to sign off, and that reading is in the old metric. (b) "Recoverable at 0.963" does not set it apart from pheochromocytoma, whose cohort was recoverable too (0.71-0.73, precedent checker). (c) "Names the triage system" holds under USE-6, but the cohort papers show the year also carries 2010's latest-admission selection, hand-copied triage forms and a hospital closure. Claim 33 ("only DEPT in use today") is unsupported. |
| 4 | Add the 1,565 partial-panel rows | **reopen** (weakened; the text falls) | No panel argued it. The row statement says "panel as far as taken", but `use_case` and `question` still say the panel is back. 959 rows had no panel at all, and Plesner's 2013 inclusion names "blood samples drawn in the ED". The measured evidence for B holds: same death rate, missingness ROC AUC about 0.52-0.53, full-panel scores unchanged. |

Choices nobody argued in round one:
- **Falls:** the six impossible cells kept as published. "The ReadMEs give no correction" is no fact that sets the case apart under CLEAN-11.
- **Stands:**
  - the 63 blue rows dropped (stronger now: Plesner says blue patients "were not included … as they were never admitted");
  - the untriaged rows dropped;
  - albumin left unconverted (there is no source rule to undo it);
  - GCS dropped (2010 only);
  - the 2010 LEAK-13 null result.

**The disputed facts, and the rules that settle them**

- **Will a log-loss reading be flat?** The sides disagree, and settling it needs the rows.
  - Advocate: the record's forward LR scores Brier 3.38-3.40% on 2013. In the devil's advocate's simulation that fits about a 1x intercept shift, which reads flat or borderline (about 3 floors).
  - Critic: the Brier figure becomes a log-loss reading only through a simulation, on the paper's inputs. Probe 23 (+0.012 ROC AUC from same-period rows, 9 of 9) and the O/E table (1.2-1.6 in 2010 against 0.7-1.0 in 2013) point the other way. The split auditor estimates 1-9 floors.
  - Ruling: SPLIT-32 (Should) asks for the task's metric and a foundation model, and through SPLIT-8/SPLIT-16 (Must) the leaf depends on it. Both sides agree on the remedy: reword now, re-run with the rows. Until then the reading is "partial, in ROC AUC", not "flat".
- **Is "the label channel through repeats is small" established?** No. The 0.565 nearest-neighbour distance and the 6-12% co-death were measured within a cohort, on 10,865 rows. No cross-cohort test was run. "Small" stays a question under EV. The remedy does not change: a notes line now, the tests with the rows.
- **Is 2013 sodium a Must still open?** LEAK-13's fix, rounding to the lab's resolution, is applied in the code for both cohorts. Only the measurement of what the fix leaves is open. It is not an issue unless that measurement fails. Document it now.
- **These are independent failures, not conflicts between rules:** CLEAN-11 (cells), MET-11 (naming the original) and LEAK-9 (notes line) each hold or fail on their own, and none is overridden by the task's value.

**1. Changes to make now (no decision needed)**

The definition edits wait for a rebuild, which runs only on Lennart's ask and once the rows are local.

1. **Time basis.** State that the reading is partial (one window), in ROC AUC from before the metric changed, LightGBM only, on 10,865 rows. Add the dated line "Not taken as stationary (Andrej, 2026-11-30)" with the facts against: HAPT to DEPT, the albumin assay (42.0 to 37.2 g/L), the closure of a local hospital (about 39 to 64 rows a day), and the paper's 2010 model overestimating 2013. Rules: SPLIT-32, SPLIT-8; precedents distribution_transformers_at_cauca_department, heart_failure_followup_survival, aps_failure, deafness_gene_carrier_hearing_loss.
2. **`cohort_year` note.** Remove "the flat reading supports pooling", the 0.963 figure given as the distinguishing fact, and claim 33. List what the year carries: the triage system, 2010's latest-admission selection, the hand-copied 2010 triage, the catchment change and the assay. Rules: USE-3, EV-2, the precedent rule.
3. **Task summary.**
   - Rewrite `use_case` and `question` to the prediction point that ships ("panel as far as taken", as implemented, until issue 2 is decided).
   - Add to `fit_reason`:
     - the no-panel rows;
     - that non-admitted ED patients are missing (both cohorts are admissions: Barfod, Plesner);
     - the 2010 latest-admission selection;
     - the hand-copied 2010 triage;
     - that the triage level is largely a rule over the vitals and adds +0.5/+1.1 AUC in the paper's Table 2.
   - Rules: USE-3, USE-8.
4. **Row unit and the LEAK-42 note.** Rewrite them from the cohort papers. 2010 holds the latest admission per patient (Barfod: "only represented by the latest admission", 6,279 unique patients). 2013 holds every admission (Plesner Table 2: 5,302 patients in 6,005 admissions, about 11.7% repeats). The overlap across the two cohorts is unknown. Drop the 881-readmissions and 6,279 inferences. Verdict 4 stays (no id). Rule: LEAK-42.
5. **LEAK-9 line.** A later row (a 2013 repeat, or a 2010 patient seen again in 2013) tells that the earlier row survived; the protocol reads only the train side. Rule: LEAK-9 (Should, "says so in its notes").
6. **Record tags.** Add `Entities: Recur` (SPLIT-32) and a selection-bias note or tag for 2010 (USE-8).
7. **`readmitted_30d` reason.** Under latest-only its direction is unknown (it may be a backward flag known at triage). It is dropped as a 2010-only column either way. Rules: CLEAN-22, LEAK-10.
8. **Sodium.** Name the 2013 sodium rounding in `TS.changes` and DEC-1, and name the 2013 LEAK-13 check as open until the rows are in. Rule: LEAK-13.
9. **Metric reason.** Write "the original is ROC AUC, overruled for calibration". Mark 0.897/0.898 and 0.218/0.132 as figures from the 10,865-row era. Rule: MET-11 (Must).
10. **Stale and conflicting numbers.** Rules: EV-7, writing.md.
    - Give the missingness signal as one number with its scope; it appears now as 0.515, 0.516, 0.53, 0.534 and 0.562 (within partial rows).
    - Give the scope of the format score (0.694 against 0.728).
    - Say that "959 with no panel" is the 7-8-tests-missing bucket.
    - Mark the review's 10,865/503, "smallest test class 167" and TP-4 "26-28.5%" as of 10,865 rows. Leave the Outcome's first sentence as it is.
11. **CLEAN-11.** Set age 112 and 113, respiratory rate 96, and creatinine 5 and 7 µmol/L to missing, and keep the rows. Keep haemoglobin 15.0 and potassium 1.2 (extreme but possible). Advocate and critic both concede this.
12. **Minor.** Optionally carry Dryad's MD5s in `download_description`. Note that Plesner gives 5 Sep - 6 Dec 2013 for the 6,005 included admissions (PROV).

**2. Issues for Lennart, ranked**

**Issue 1 (P4, validity; SPLIT-32 Should, feeding SPLIT-8/SPLIT-16 Must): ship before the stationary test is run in log loss?** It reopens #3's reading, not its answers. It waits for the data.
- **Problem:** the forced split rests on a reading taken in ROC AUC. Since issue 2 the task's metric is log loss, and the shift the source documents is a calibration shift.
- **Effect:** if the log-loss reading is not flat, the leaf becomes L-FORCED.too-small: retire as `Too Small`, or keep on your call. Two periods cannot give whole-period folds.
- **Best evidence for flat:** forward LR Brier 3.38-3.40% on 2013, which fits about a 1x intercept shift (devil's advocate's simulation, about 3 floors).
- **Best evidence against:** O/E 1.2-1.6 against 0.7-1.0; probe 23 +0.012 ROC AUC from same-period rows (SE 0.001, 9 of 9); the paper's "systematically overestimated".
- **Options:**
  - (a) Implemented: ship now, with the reading reworded as partial.
  - (b) Hold the ship until the log-loss re-run (LightGBM plus TabPFN v3.5, 5 seeds, 12,430 rows). If flat or inconclusive, ship. If not flat, your too-small call.
- **Recommendation:** (b). It is the one measurement that can move the leaf.
- **Reflection:** the metric changed and the test was not re-run. Issue 3 was closed "as implemented" the same day.

**Issue 2 (P3; USE-3, USE-8 Must; USE-7 holds for every option): the 959 rows with no panel at all.** It reopens #4. The principle can be decided now; the 2013 part waits for the data.
- **Problem:** B moved the prediction point from "panel back" to "panel as far as taken" without a panel walking the Must rules on the prediction point. The 959 no-panel rows never reach the use case's moment.
- **Advocate's best evidence (B):**
  - USE-7 holds, because the corrected input, the triage level, is on every row, and "missing values of the other inputs stay missing";
  - the partial rows die at the same rate (4.9% vs 5.3%, 4.1% vs 4.0%);
  - full-panel log loss goes from 0.1322 to 0.1312, better on 8 of 9 splits;
  - precedents allstate and nhanes.
- **Critic's and domain practitioner's best evidence (C):** the use case is panel refinement, and in the department no model runs on a patient without a panel. Plesner's 2013 inclusion requires "blood samples drawn in the ED". Note that drawn is not the same as resulted, so this is not yet a contradiction.
- **Options:**
  - (A) full panel only (10,865 rows);
  - (B) every triaged row (12,430), implemented;
  - (C) rows with at least one test (11,471 rows, 537 deaths);
  - (C′) B minus the 2013 no-panel rows, if they fall outside Plesner's population.
- **What settles it:** how the 959 split by cohort. Also whether the 2013 rows missing exactly one test match the paper's 244-row, 15-death shortfall; that would support C or B.
- **Recommendation:** keep B with the USE-7 argument written down. Move to C′ if the 2013 no-panel rows prove to be outside the source's population. C is a fair choice if you read the use case strictly.

**Issue 3 (P3; USE-3, USE-6 Must; precedent pheochromocytoma_paraganglioma_metastasis): `cohort_year`'s encoding and support.** It reopens #1. It can be decided now.
- **Problem:** the decision now rests on one support, "the year names the triage system", and the year carries more than that. As an `int64`, a deployed year (2026) lies outside training.
- **Stake:** log loss with and without the year: LR 0.1328 vs 0.1346, LightGBM 0.1342 vs 0.1349 (CC-15).
- **Options:**
  - (A) numeric year, implemented;
  - (A′) a categorical two-level cohort label. The advocate and critic accept it; the critic asks for it as `triage_system`;
  - (B) non-feature, as in pheo.
- **Against B:** the cohort stays recoverable at 0.963 and USE-6 keeps what the department knows.
- **For B:** a period intercept that random folds reward and a later year lacks. O1 adds that part of it is a selection artefact.
- **Recommendation:** A′, a categorical, named for the period rather than `triage_system`, because the column carries the selection, the assay and the catchment too. The notes list all five, as in change 2.

**Issue 4 (P3/P4; USE-8 selection): 2010 keeps only each patient's latest admission.** This is a new finding. Write the note now (change 3); the rest waits for the data.
- **Problem:** a row stays only if no later admission followed it, so the 2010 rows are selected by a future event and enriched for death.
- **Size:** about 30% of the 5.24% vs 4.0% gap, by the devil's advocate's arithmetic with an assumed death rate among repeaters. It is not measured.
- **Options:**
  - (a) keep both cohorts with the note;
  - (b) ship 2013 only (6,227 rows, 249 deaths). That gives up the pooling gain measured on old rows (2013 test folds 0.1275 to 0.1120).
- **Recommendation:** (a). Revisit (b) only if the measurement shows the selection explains much of the period gap.

**3. Points that span datasets (for the knowledge skills, not issues)**

- **MET-5 amendment.** Five cases (heart_disease, gusto_i_mi_mortality, this one, nhamcs_ed_death_after_triage, pips2_clinician_survival_predictions) apply one reason: a source that scores calibration, and a decision that acts on absolute risk, give log loss from context, with the c statistic named as the original. The principles call for an amendment.
- **SPLIT-32 / process.** A change of the declared metric re-opens every reading taken in the old metric (the stationary-relation test, TP-4). The precedent checker's option d.
- **LEAK-9 sweep scope.** The #164/#181 sweep covered temporal datasets with local data. Forced, unkeyed datasets with repeats across cohorts fell outside it.
- **A selection rule.** No rule names "latest record per entity kept" (selection on a later event). Draft one under USE-8 or the SPLIT-32 Q3 mirror case.
- **Verification checklist.** When a deposit pools earlier cohorts, read the cohort-design papers. Round one missed Barfod 2012 and Plesner 2015.
- **SPLIT-34.** Is a period known only from the file a row sits in a "date the raw row records"? The split auditor reads `Clinical Study`; the record has `Dated Event Log`. The leaf is the same either way.
- **The PR family (O4).** Whether a triage level that is mostly a rule over shipped vitals counts as a "clinician's assessment to correct" is a question for PR #169's family as a whole.

**Agreed facts** (both sides, or unchallenged)

- The data has 12,430 rows and 574 deaths: 2010 6,203 / 325, 2013 6,227 / 249. Test folds hold about 4,143 rows and 191 deaths.
- The 2010 full-panel rows rebuild the paper's 5,371 / 284 exactly. 2013 gives 5,494 / 219 against the paper's 5,738 / 234.
- TP-4 holds by a wide margin. The base-rate entropy is 0.18711, as quoted.
- No leak among the 16 shipped features. Stay, ICU and readmission are non-features.
- Outcome from the Civil Registration System for every resident, so no verification bias.
- Both cohorts are admitted patients. 2010 holds one row per patient (latest admission); 2013 holds every admission (about 11.7% repeats). No id ships.
- Blue patients were never admitted in either source, so dropping the 63 blue rows follows the source.
- The stationary reading is ROC AUC, LightGBM only, on 10,865 rows. Nothing has been measured not flat, so SPLIT-16 is not triggered.
- The code rounds sodium in both cohorts, which the text does not say.
- Log loss stands. The figures from the 10,865-row era are stale. The CLEAN-11 cells should be set to missing.
- Neither side argues for exclusion.

**Measurements once you download the files** (with the issue each settles)

1. The stationary-relation test in log loss: LightGBM plus TabPFN v3.5 (GPU via SkyPilot), 5 seeds, 12,430 rows, 2010 to 2013. Add the source split's log loss to `splits_comment`. Settles issue 1.
2. The 959 no-panel rows by cohort. The rows missing exactly one test, per cohort and which test, against the 244 / 15 shortfall. Settles issue 2.
3. Cohort recoverability and the year's gain on 12,430 rows. A deployment check that scores 2013 rows with the year or system set to the newest level. Informs issue 3.
4. 2010 `readmitted_30d`: does it equal 1 on rows that died in hospital or stayed over 30 days (which would make it a backward flag)? The readmission share by file-order decile. Settles issue 4's size and whether 2010 has a time order.
5. The file order and the 2013 row names as a time order (the split auditor's problem 2). If an order holds, 2013 windows could replace the forced split.
6. LEAK-13 on 2013 sodium: whether the whole-number flag, or a cross-fitted score of it, adds to predicting death beyond the features (odds ratio, log loss). It becomes an issue only if it adds.
7. LEAK-42 and LEAK-9:
   - a pair test within 2013;
   - a pair test across cohorts (same sex, age +3/+4, close labs);
   - `probe later-rows` with that rebuilt key;
   - a 1-nearest-neighbour label test against shuffled labels.
8. The 2010 long-digit values: do they sit on a lattice (a rescaling) or vary continuously (imputed or jittered)? Imputation that used the outcome would be a LEAK-10 problem.
9. O4: the log-loss gain of the triage level over all other features, and the triage level predicted from the vitals.
10. O5: the share of ICU admissions with a stay of 1 day or less, and the share of zero-length stays, per cohort.
11. Code paths: the 2010 `sex` strings, single-zero vitals, and the ReadME column lists.
12. Re-measure every figure from the 10,865-row era on 12,430 rows: the balanced-weights test, missingness, and the O/E table.

**Consistency with precedent**

- **Metric:** consistent with heart_disease (which you confirmed), gusto_i_mi_mortality, nhamcs_ed_death_after_triage and pips2_clinician_survival_predictions. regensburg_pediatric_appendicitis and bcsc_risk_estimation are set apart by their facts.
- **`cohort_year`:** departs from pheochromocytoma_paraganglioma_metastasis. The distinguishing fact (USE-6: the department knows the triage system) is real but now partial (issue 3). Recoverability does not set the cases apart.
- **Partial-panel rows:** consistent with allstate_claim_prediction_challenge and nhanes_dxa_body_fat. mic is set apart (its blanks followed death).
- **Forced split:** the leaf follows the tree, but the reading's wording departs from distribution_transformers_at_cauca_department (one period read as inconclusive). The missing dated "Not taken as stationary" line departs from heart_failure_followup_survival, aps_failure and deafness_gene_carrier_hearing_loss. Change 1 fixes both. Running the test in the wrong metric departs from eryhemato_squamous_disease and pricing_game_2016_french_fleet; issue 1 covers it.
- No drift in Andrej's calls. The only third-exception case is MET-5, handed to the knowledge skills.

</details>

<details><summary>Second round 2026-12-01: Devil's advocate</summary>

**Devil's advocate: danish_ed_triage_30day_mortality (second round, 2026-12-01)**

**What I could and could not test.** The Dryad files need a login, so nothing here is reproduced on the rows. I attacked each decision with the recorded numbers, the paper (PMC5704435, read today), the TRIAGE cohort paper (Plesner et al. 2015, abstract via KU research profiles), the rule files as they read today and the definition's code. I ran one simulation on simulated scores only: how large a log-loss gap a 2010→2013 calibration shift would produce in the stationary-relation test. Wherever a point needs the rows, it is a question and not a finding (EV-6, EV-7).

**Summary.** No decision falls on validity. Two fall as text: the prediction point contradicts itself after issue 4, and much of the review's numbers are stale. Three decisions are weakened:

- **Issue 3, the forced random split.** Its "flat" reading was measured in ROC AUC, with LightGBM only, on the old 10,865 rows. SPLIT-32 asks for the task's metric, which issue 2 changed to log loss. The paper itself reports the calibration failure that log loss scores. If a log-loss reading comes out not flat, SPLIT-8 leaves only whole-period folds, and two periods cannot give them, which means `Too Small`.
- **Issue 1, `cohort_year`.** Two of its three stated supports do not hold. The flat reading it cites is the one issue 3 declined to sign off. The "recoverable at 0.963" fact was never measured on the pheochromocytoma precedent. A numeric year also extrapolates badly at deployment, and an option nobody listed (a categorical `triage_system`) states the same fact cleanly.
- **Issue 4, the partial-panel rows.** The 959 rows with no panel at all mix a second prediction point into the task. USE-4 and USE-7 (both Must) were never argued, and no panel member saw the change.

Issue 2 (log loss) stands.

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| #3 stay `ForcedIIDFromTemporal`, no sign-off, risk accepted | Andrej, 2026-11-30, "as implemented", no note | The leaf rests on FORCED.test reading "flat". That reading used ROC AUC, LightGBM only and no foundation model, on 10,865 rows. Since issue 2 the task's metric is log loss, and the paper says the 2010 model "systematically overestimated" 2013 risk. | Simulated the log-loss gap of the forward model at 2013 prevalence (n = 3,100 test half, AUC ~0.87–0.90) for shifts in log-odds | Recorded: AUC gap +0.0070 ± 0.0060, floor 0.0040, flat. Mine: intercept shift alone (5.24% → 4.0%) gives a log-loss gap of 0.0014, 3.1 floors, SD 0.0009, about flat. Adding a plausible albumin-assay shift (×2–2.7 of the intercept shift) gives a gap of 0.006–0.012, 13–25 floors, more than 2 SD apart, so not flat. | weakened (falls if a log-loss reading is not flat) | SPLIT-32 ("scored … by the task's metric", "one state-of-the-art tabular foundation model"), SPLIT-8 ("not flat → periods the only remedy; without them `Too Small`") |
| #1 keep `cohort_year` (numeric) as a feature | Andrej, 2026-11-30; AI flipped B → A on "what is the safest choice" | The stated supports: (a) "the flat reading supports pooling", but that reading was declined in #3 and is in the wrong metric. (b) "Recoverable at 0.963 sets it apart from pheochromocytoma", but pheo's recoverability was never measured, and pheo also has an assay change across cohorts (methoxytyramine floor 0 vs 1, converted decimals). (c) "Names the triage system a deployed model knows", but only DEPT has been used since 2011, so at deployment the column is a constant, and as a number a later year (2026) makes a linear model extrapolate the 2010→2013 drop about 4×. | Read the definition's types (year is not declared categorical or ordinal), the pheo record and the notes; compared the stake before and after issue 4 | Old rows: log loss gain LR 0.0023, LGBM 0.0019. Current (CC-15): LR 0.1346 → 0.1328 (0.0018), LGBM 0.1349 → 0.1342 (0.0007). The stake is small and shrinking. | weakened | USE-3 (Must), precedent rule ("a fact that sets it apart"), SPLIT-32 |
| #4 add 1,565 partial-panel rows | Andrej, 2026-11-30; no panel member saw it | 959 rows had no panel, so the task holds two prediction points: triage plus vitals, and triage plus panel. The source's stage is "panel back" (USE-4 Must: "offer the task at the stage the source describes"). `use_case` still says "once … the routine blood panel is back (about 15 minutes)" and `question` says "the routine blood panel taken at triage". The missingness signal is quoted five ways (0.515, 0.516, 0.53, 0.534, 0.562 within partial rows). | Internal consistency; the paper's description of the excluded group | The paper: excluded patients were "younger, … ICU, … shorter length of stay", more often weekends and nights, with higher saturation and lower respiratory rate. It gives no death rate for them; the deposit's partial rows die at the same rate (4.9% vs 5.3%, 4.1% vs 4.0%). | weakened (rows) / falls (text) | USE-4, USE-7, USE-3 (Must), USE-8 |
| #2 log loss from context | Andrej, 2026-11-30 | Strongest case against: MET-5 then the MET-8 fallback `roc_auc`, as breast_cancer_prediction did. The better alternative: Brier, the source's own calibration score. The balanced-weights demo argues against ROC AUC, not for log loss over Brier. | Checked the paper's quotes (Table 3 bands, "cannot indicate failure to model calibration", "systematically overestimated": all verbatim) and MET-8's Detrano clause ("a source that scores calibration … asked for probabilities") | Every quote and number holds. The fold claim ">= 167 deaths" is stale; now about 191 per test fold, so it still holds. | stands (Brier is a reasonable alternative, not a fault) | MET-1, MET-8 |
| Prediction point text after #4 | AI apply, 2026-11-30 | `row` says "panel as far as it was taken"; `use_case` and `question` still say the panel is back or taken; `fit_reason` does not name the no-panel rows. | Read `dataset.py` | The text contradicts itself | falls (text) | USE-3, USE-8 (Must) |
| Review text stale after #4 | AI | Outcome paragraph: 10,865 / 503; "smallest test class 167"; issue 1 and the mediator tables use 3,622 test rows / 168 deaths; the Assessment says TP-4 "26–28.5%"; Main points still recommends B for #1. All on splits that no longer exist. | Read the record | 12,430 / 574; 4,143 test rows / 191 deaths; TP-4 23–30.5% (LR), 21.6–29% (LGBM) | falls (writing) | writing.md, EV-7 |
| 63 blue rows dropped | AI build, unargued | They die at 14% (9 of 63, vs green 2.0%). Dropping a death-enriched code may remove real, misfiled urgent patients. | Paper: "no patients categorized at the lowest level of urgency were included"; Table 3 counts only green to red (1,876 / 2,272 / 1,557 / 33 = 5,738) | Consistent with the source | stands (question: what the deposit's blue is) | USE-7, source first |
| Rows without a triage level dropped (46 in 2010, 93 in 2013) | AI build | none strong: the triage level is the input the model corrects | — | — | stands | USE-7 |
| 2013 shortfall (5,494 / 219 vs paper 5,738 / 234) "documented, not explained" | AI | Possible explanation never tested: the deposit lost one test value for some of the paper's full-panel patients. Rows missing exactly one test number 222 with 14 deaths (both cohorts); the shortfall is 244 with 15 deaths. | Compared the counts | The match is close but unproven (the 222 also includes 2010) | question; if true, it supports #4 (B or C) | PROV-13 |
| 2013 population ("admitted to hospital from the ED" vs 2010 "triaged in the ED") | never resolved | A different inclusion rule would mean the year names the population, not the triage system | Plesner 2015 abstract: "consecutive patients ≥ 17 years admitted to hospital after triage staging in the ED", 6,005 = 94.1% of all admissions (about 6,381, matching the deposit's 6,383); Kristensen calls the 2010 file the "Acute Admission Database" and the 2013 file "consecutive patients presenting to the ED" | Both are "acute admissions" in the sources' wording. 2013 dies less (4.0% vs 5.3%), the opposite of an admitted-only, sicker 2013. | stands, weakly (question) | SPLIT-32, USE-8 |
| Rounding potassium, creatinine and sodium (LEAK-13); marker | AI, panel | The unconverted 2010 group stays recognisable (0.72–0.75) | Mediator exp 1 (null, OR 1.15–1.19, CI over 1); partial rows checked separately (format 0.536) | Holds on the recorded numbers (the null was on old splits) | stands | LEAK-13 |
| Albumin 2010 conversion left as published | AI | Albumin drives cohort identification (0.759) and likely the calibration shift | — | No source rule to undo it; repairing it would mean inventing a conversion | stands (feeds into #3) | PROV-13, CLEAN |
| LOS, ICU and readmission as non-features; GCS dropped | AI, panel | none | — | — | stands | LEAK-10, CLEAN-22 |
| LEAK-42 verdict 4 | panel | The pair test ran on 10,865 rows, before the 1,565 were added | — | Not rerun on 12,430 | stands (rerun with the data) | LEAK-42 |
| Target `mort30`, metric with no weights, `Time: Dated` / `Dated Event Log` | AI, panel | none found | — | — | stands | USE-5, SPLIT-34 |

**#3 Forced random split (weakened; could fall)**

- **The case.** The split tree's FORCED.test reads the stationary-relation test, and SPLIT-32 says it is "scored … by the task's metric over five seeds, with a regularised LightGBM and one state-of-the-art tabular foundation model". The recorded reading used ROC AUC (the metric before issue 2), LightGBM only, on the 10,865 rows before issue 4. ROC AUC is blind to an intercept or scale shift. Yet three sources say the shift between the periods is a calibration shift:
  - the paper: the 2010 model "systematically overestimated" 2013 risk and was recalibrated;
  - the pooled O/E table: 1.2–1.6 in 2010 against 0.7–1.0 in 2013;
  - the albumin assay change: median 42.0 → 37.2 g/L, and albumin is the strongest single test (0.76). A 2010 model reads 2013's lower albumin as sicker patients, which adds to the overestimation.
- **The evidence (simulation, not data).**
  - The intercept shift alone gives a log-loss gap of about 3 floors with 2 SD above the gap: flat or borderline.
  - A total shift of 2–2.7× that intercept gives 13–25 floors, more than 2 SD apart: not flat.
  - The contemporaneous model trains on half 2010 rows, so the real gap would be smaller than the simulated one, perhaps half.
  - The direction is uncertain; the size is in range.
- **Options.**
  - **A (taken):** forced random, no sign-off. Pro: honest. Con: the leaf rests on a stale reading.
  - **A′:** rerun the test in log loss with LightGBM plus TabPFN v3.5 on 12,430 rows before settling. If flat, A stands. If inconclusive, A stands as forced. If not flat, SPLIT-8 leaves whole-period folds only. Two periods cannot give enough repeats, so the dataset becomes `Too Small`, unless a person writes a reason that the shift does not matter for the use case (no rule offers that).
  - **C:** retire as `Not Representative` (FORCED.risk).
- **Recommendation.** A′ before shipping. Not signing off (A) is right either way.
- **Reflection.** A rule changed under the decision: issue 2 changed the metric that SPLIT-32's test uses, and nobody re-ran the test. Issue 3 was settled the same day "as implemented" with no note. Proposed process line: a change of the declared metric re-opens every reading taken in the old metric (the stationary-relation test, TP-4).

**#1 `cohort_year` (weakened)**

- **The case.** The resolution names three supports:
  - **The flat reading supports pooling.** Andrej declined to sign off that same reading in #3. Citing it as support in #1 is inconsistent, and it is in the wrong metric (above).
  - **Recoverable at 0.963 sets it apart from pheochromocytoma.** The pheo record never measured cohort recoverability, and it has a named assay change across cohorts too. As a distinguishing fact it is unverified against the precedent.
  - **The year names the triage system a deployed model knows.** The AI's own answer says only DEPT has been in use since 2011. At deployment the column is a constant, and as a numeric `int` a later year (2026) lies far outside training. A linear model extrapolates the 2010→2013 log-odds drop (about 0.28) by roughly (2026 − 2013)/3 ≈ 4.3×.
  - **The reversal's new argument.** Keeping the year "lets a model attribute the level shift to the period instead of bending albumin and CRP". This was never tested.
- **The evidence.**
  - The gain under random folds is the period intercept, the same effect probe 23 measures (+0.0115).
  - After issue 4 the log-loss gain is LR 0.0018 and LightGBM 0.0007 (CC-15), against a TP-4 margin of 21–30%. The stake is small.
- **Options.**
  - **A (taken):** keep the numeric year. Pro: states the cohort openly. Con: it extrapolates, it rewards an intercept only random folds have, and its distinguishing fact is unverified.
  - **B:** non-feature, following pheo. Pro: consistent with the precedent. Con: cohort still recoverable for trees; LR loses 0.0018.
  - **C (not listed):** replace it with a categorical `triage_system` ∈ {HAPT, DEPT}. Pro: names exactly the fact Andrej wrote down, deploys as DEPT, no extrapolation, the same information for trees. Con: still carries the period intercept under random folds, the same limitation as A, which the forced tag already states.
- **Recommendation.** C, or B. Whichever is chosen, measure pheo's cohort recoverability before citing 0.963 as what sets this case apart.
- **Reflection.** A weighing call tipped by a leading question ("what is the safest choice"). The AI reversed on an untested argument and re-used an unsigned reading as support. The evidence was present but misread: "known to a deployed model" was tested for the system, not for the encoding.

**#4 Partial-panel rows (weakened; the text falls)**

- **The case.**
  - USE-4 (Must) offers the task "at the stage the source describes", and the source's stage is a full panel back (Methods; "ready within 15 min").
  - USE-7 (Must) drops "a row that lacks the input the prediction acts on". The use case is refining triage with blood tests, and for the 959 rows with no panel no blood test ever arrives: a different moment and a different model.
  - The domain practitioner's statement that "the population = the deployment population" was about the full-panel set.
  - No panel member saw the change.
  - The missingness signal is quoted as 0.515, 0.516, 0.53, 0.534 and 0.562 (within partial rows). All are small, but the notes should give one number with its scope.
- **What holds.** The rows die at the same rate, adding them does not hurt the full-panel rows (log loss 0.1322 → 0.1312, 8 of 9), and the recording check is done.
- **Options.**
  - **A:** full panel only (10,865). Pro: one prediction point, the source's set. Con: 14% fewer rows.
  - **B (taken):** every triaged row. Pro: real missing values, every patient a triage tool meets. Con: two prediction points in one task, USE-4 and USE-7 not argued.
  - **C:** rows with at least one test (11,471 rows, 537 deaths). Pro: a panel was taken, so one prediction point. It would also recover the 222 rows missing one test, if those are the paper's full-panel patients behind the 244-row 2013 shortfall. Con: a cut-off of our own.
- **Recommendation.** C, or B with a USE-4/USE-7 argument written down. Either way, rewrite `use_case`, `question` and `fit_reason` to the prediction point actually shipped.
- **Reflection.** The evidence for B was collected (leak, recording, rates), but the Must rules on the prediction point were never walked: issue 4 came after the panel. Writing the change into `row` but not `use_case` shows the apply step does not check the whole task summary.

**Review text (falls, writing).** The Outcome paragraph, Main points (still "make `cohort_year` a non-feature (recommended)"), issue 1's and issue 2's experiment headers, the mediator's TP-4 figures and the record Assessment's "26–28.5%" all describe the 10,865-row task and splits that no longer exist. Mark them as of 10,865 rows or restate them. The issue 1 numbers (+0.005–0.007 AUC, O/E, cohort AUC 0.963) were never re-measured on 12,430 rows.

**Which verdicts would change with the data**

- **#3.** Rerun the stationary-relation test on 12,430 rows in log loss, with LightGBM and TabPFN v3.5, 5 seeds. If not flat, the decision falls (SPLIT-8 → `Too Small`). If flat, it stands, and #1's support (a) becomes valid once a person signs off.
- **#1.** Cohort recoverability and the year's gain on 12,430 rows; the pheo cohort's recoverability, which decides whether the stated distinguishing fact is real; a deployment check that scores a model fed `cohort_year = 2013` or 2014 on 2013 rows. The verdict moves to stands if pheo's cohort is not recoverable and C is adopted.
- **#4.**
  - Per cohort, rows missing exactly one test and which test it is. If 2013 holds about 244 such rows with about 15 deaths, they are the paper's full-panel patients that the deposit damaged, which favours C (or B).
  - The 959 no-panel rows scored separately: triage plus vitals model against the triage-level rate.
  - One missingness number on the shipped splits.
- **2013 population.** The share of LOS ≤ 0 (ED-only stays) per cohort settles whether the two files share an inclusion rule.
- **Blue and untriaged rows.** Their vitals and labs against red and green, to see whether blue is a misfiled urgent level.
- **LEAK-42.** Rerun the repeat-pair and near-copy test on the 12,430 rows.

**Sources.** [Kristensen et al. 2017, PMC5704435](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704435/); [Plesner et al. 2015, KU research profile abstract](https://researchprofiles.ku.dk/da/publications/the-formation-and-design-of-the-triage-study-baseline-data-on-600/). Rules: `splits.md` SPLIT-8 and SPLIT-32 (stationary test, lines 218–250), `use_case.md` USE-3/4/7/8, `metrics.md` MET-5/8. Precedent: `datasets/_dev/tabarena-v0pt2/pheochromocytoma_paraganglioma_metastasis/dataset.py` line 138.

</details>

<details><summary>Second round 2026-12-01: Devil's advocate, what everybody overlooked</summary>

**Devil's advocate, part 1: what everybody overlooked (danish_ed_triage_30day_mortality, 2026-12-01)**

**Scope.** These are only the new findings. They build on the claim auditor's: 2010 keeps each patient's latest admission, 2013 keeps every admission (about 11.7% repeats), and the paper ranks by AUC. The rows are behind a Dryad login, so I tested from sources and with simulations only. Sources read today: Barfod 2012 (PMC3403899) and Kristensen 2017 (PMC5704435, Table 2 and the Discussion's limitations). Two simulations back it: the earlier log-loss one and a new one in the Brier score.

**A correction to my first report first.** I said issue 3 "could fall to `Too Small`" if the stationary-relation test re-run in log loss read not flat. The record's own reproduction of the paper's split argues against the large shift I simulated:

- A logistic regression trained on 2010 scores Brier 3.38–3.40% on 2013, the paper's recalibrated 3.40%.
- In simulation, a shift of 1× the intercept (5.24% → 4.0%) moves Brier only from 3.33% to 3.37%. Shifts of 2× and 2.7×, which give log-loss gaps of 13–25 floors, move it to 3.48% and 3.64%.
- The recorded Brier fits a shift of about 1× or less. That would read flat or borderline in log loss (about 3 floors, 2 SD of about 0.0018).

The rule still requires the re-run in the task's metric with a foundation model (SPLIT-32), but the likely outcome is flat. My verdict on #3 goes back to **weakened (the reading is stale), unlikely to fall**.

**Overlooked problems, most fundamental first**

| # | Problem | Evidence / test | Effect on the task | Status | Rule |
|---|---|---|---|---|---|
| O1 | **2010 rows are selected by the future.** "Only represented by the latest admission" (Barfod) means an admission stays only if no later admission followed. A patient who dies cannot come back, so the kept 2010 admissions are enriched for death. This is a row selection that depends on events after the prediction point; 2013 has no such selection. | Arithmetic with the claim auditor's repeat share. If 2010 lost d ≈ 11.7% of admissions as earlier stays of repeaters, and those died at 1.5–3%, the all-admission rate was 4.8–4.9%, not the 5.24% shipped. That is about 30% of the 2010–2013 gap (5.24 vs 4.0 pp). | The period intercept that `cohort_year` carries (O/E 1.2–1.6 vs 0.7–1.0) is partly this selection artefact, not the triage system. That undercuts issue 1's distinguishing fact ("names the triage system"). The 2010 rows also misstate what a deployed model meets: all admissions, repeats included. | confirmed mechanism; size is an estimate | USE-8 selection clause (`Selection Bias`); SPLIT-32 Q3 ("a row that exists only because an earlier one was survived", here the mirror case); no rule names "latest record kept" |
| O2 | **`readmitted_30d` contradicts latest-only.** 881 of 6,249 2010 rows (14%) were readmitted within 30 days. Under latest-only, a readmission via the ED inside the window is impossible, so these must be readmissions after 28 Feb 2010 or not via the ED (Barfod includes only ED admissions). | Logic only. Decisive test with the rows: the readmission share by 2010 file-order decile. If the file is in time order and latest-only holds, the share jumps in the last fifth (the last ~30 days of the window). | Bears on O1. It is also the only test that can show whether the 2010 file order is time. A dated order would give the split tree more than two periods (ORDER step), which nobody could check (the split auditor found only weak order trends). | question, cheap with the rows | SPLIT-22, SPLIT-34 |
| O3 | **Later rows tell the label (LEAK-9, #181), never probed.** 2013 holds a patient's later admissions, and the existence of a later admission says the patient was alive then. Every patient in both cohorts tells their 2010 row survived 30 days (they were alive in 2013). The random split puts these rows on the train side of the test row. | The task gamer's repeat-pair test matched only within a cohort (same cohort, sex, age); cross-cohort pairs (age +3/+4, same sex, close creatinine and haemoglobin) were never tested. `probe later-rows` was never run: no id, and a rebuilt key from sex and age is weak. The notes carry no protocol line. | Probably small: the 2010 albumin assay differs, the nearest neighbour is never a near copy (0.565), and 95% of patients survive anyway. But in-context and kNN methods read the train side, which the protocol allows. | gap in the notes confirmed; size untested | LEAK-9 (Should: "a definition where a later row carries the label says so in its notes"), LEAK-44 |
| O4 | **The expert input is an algorithm on shipped vitals, and adds little.** HAPT/DEPT: "The most urgent of vital signs or presenting complaint determines the final triage category". Four of its six vitals ship. The paper's Table 2: adding triage to blood tests plus demographics moves AUC 88.1 → 88.6 (2010) and 89.7 → 90.8 (2013), Brier 4.18 → 4.11 and 3.56 → 3.40. | Paper, Table 2. Our data has no "without triage" run; the blind reviewer's labs+age+sex 0.884 vs all 0.895 lumps triage with the vitals and the year. | The PR's family is "a clinician's assessment as an input, a model corrects it". Here the assessment is mostly a rule over the vitals and the weakest input. TP-4 passes easily, but the dataset adds a "predict death from labs" task more than a "correct the expert" one. | question for the curator and the purpose; test with the rows: triage predicted from vitals, and the log-loss gain of triage over everything else | USE-1, USE-6; the family's stated purpose (PR #169) |
| O5 | **Inclusion may differ at the sickest end.** Barfod includes patients "admitted from the ED to the observation unit or a general ward"; Plesner, "admitted to hospital after triage". Direct ED → ICU or theatre admissions and deaths in the ED may be outside 2010 only. | Wording only. Barfod lists ICU admission as an outcome but does not say direct ED → ICU patients were included. | If true, 2010 lacks the sickest red patients. That would push 2010's death rate the other way from O1, so the net is unknown. It also shifts what red means in 2010. | question; test with the rows: the share of `icu_admission` with LOS ≤ 1 per cohort | USE-8, SPLIT-32 |
| O6 | **2010's triage and vitals were hand-copied.** "Medical students manually transferred triage data from paper forms … a major operational limitation", with no inter-rater check (Barfod). Nothing similar is reported for 2013. | Barfod, limitations | The expert's input is recorded with more noise in one cohort; one more reason the year is more than "the triage system". Quality, not validity. | confirmed fact; note-worthy | CLEAN (document), USE-8 |

**Options and recommendations**

- **O1: 2010 latest-admission selection.**
  - Options:
    - (a) Keep both cohorts, name the selection in `fit_reason` and in issue 1's note, and tag `Selection Bias`. Pro: cheap and honest. Con: the period intercept stays partly artefact.
    - (b) Make `cohort_year` a non-feature, which O1 strengthens. Pro: the model cannot read the selected cohort's rate directly. Con: albumin still names the cohort.
    - (c) Ship 2013 only (6,227 rows, 249 deaths). Pro: one selection rule, one triage system, one assay; the forced-split question shrinks to one period. Con: half the rows; one period is still forced; it gives up the pooling gain measured on old rows (0.1275 → 0.1120 log loss on 2013 folds).
  - Recommendation: (a) now. Weigh (c) once O2's test shows how large the selection is.
  - Reflection: nobody asked. The cohort papers were never read until this round, and the review argued the year from the paper's account alone.
- **O2: the readmission contradiction.** Run the decile test before anyone relies on O1's size or on "no order in the 2010 file". Reflection: evidence missing (a question nobody asked).
- **O3: later rows.**
  - Options: (a) add the LEAK-9 protocol line to the notes, naming 2013 repeats and cross-cohort patients. (b) Also run a cross-cohort pair test. (c) Group or hold out by period, which removes the cross-cohort channel but is not open under the forced split's repeats.
  - Recommendation: (a) and (b).
  - Reflection: a rule changed since. LEAK-9's later-rows sweep (#164, #181) came after the review and covered "temporal datasets with local data"; this forced, unkeyed dataset fell outside the sweep.
- **O4: the expert input.**
  - Options: (a) keep, and write in `fit_reason` that the triage level is an algorithm over vitals and complaint and adds little beyond the panel (paper +0.5/+1.1 AUC). (b) Treat the dataset as a "death from routine labs at triage" task in the family's accounting, not a decision-correction one.
  - Recommendation: (a) now, plus the triage-gain run with the rows.
  - Reflection: a question nobody asked. TP-4 asks whether models beat the expert, not whether the expert input matters to the model.
- **O5 and O6:** a note now (O6); O5 needs the rows. Reflection: the cohort papers were not read.

**Looked at and found sound**

- **Outcome ascertainment:** sound. The Civil Registration System covers every resident whatever the triage level or disposition (Kristensen Methods), so there is no verification bias.
- **Blood tests influencing the triage level:** sound. Triage comes from vitals and complaint, and the paper's background says blood results are "rarely used in the initial risk assessment", so the ordering of known inputs holds.
- **The paper's own limitations:** already in the notes. "30-day mortality may not always reflect the severity", treatment confounding and chronic-disease labs are all in `fit_reason`.
- **The 2013 file is all admissions:** sound. Plesner's 6,005 = 94.1% of admissions gives about 6,381, matching the deposit's 6,383.
- **The sibling `nhamcs_ed_death_after_triage`, shipped in the same PR:** sound. It is another source (US survey, 112,603 rows, death seen only in the ED or in hospital), and Danish has the better outcome; no duplicate (PROV-4).
- **The replacement for breast_cancer_prediction:** sound on TP-4. The models are 21–30% below the triage-level rates on log loss, the opposite of the retired case.
- **SPLIT-28 (#179) and `Temporal(label_known_by)` (#174):** do not apply (a binary task under a forced split).

**Decision table (only what changed since my first report)**

| Decision | Who, when | Case against (new) | Test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| #3 forced random split, no sign-off | Andrej, 2026-11-30 | The reading is still stale (ROC AUC, LightGBM only, old rows), but the record's own forward Brier argues the shift is small | Brier simulation | Forward LR on 2013: Brier 3.38–3.40% recorded; simulated 3.37% at 1× shift, 3.48–3.64% at 2–2.7× | weakened (stale reading), unlikely to fall; my earlier "could fall" is withdrawn | SPLIT-32 |
| #1 keep `cohort_year` | Andrej, 2026-11-30 | O1: part of the year's intercept is 2010's latest-admission selection, a future-dependent artefact, not the triage system. O6: the year also marks hand-copied triage. | Arithmetic from the repeat share | About 30% of the 5.24 vs 4.0 pp gap could be selection | weakened, more than before | USE-3, USE-8 |
| LEAK-42 verdict 4, "repeats cannot be linked" | panel | Repeats are structured, not unknown: 2010 has none within the cohort by construction (latest-only, so no repeat to link inside 2010); 2013 has all of them. Cross-cohort pairs never tested. | Source reading (builds on the claim auditor) | Notes: "a patient presenting twice within a cohort, or in both cohorts" | weakened (the wording and the test are incomplete) | LEAK-42, LEAK-43, LEAK-9 |

**With the rows, these would decide:**

- O2: the readmission share by 2010 file-order decile. It settles O1's size and whether 2010 has a time order.
- O3: a cross-cohort pair test plus `probe later-rows` with the key (sex, age +3/+4).
- O4: the log-loss gain of the triage level over all other features, and triage predicted from vitals.
- O5: ICU-with-short-LOS share per cohort.
- #3: the stationary-relation test in log loss with LightGBM and TabPFN v3.5 on 12,430 rows.

**Why these were missed, in one line.** The review read the paper but not the two cohort papers its data comes from, and every check after issue 4 or newer than the review (LEAK-9's later-rows probe, the test in the new metric) was never re-run on this dataset.

</details>

<details><summary>Second round 2026-12-01: Claim audit</summary>

**Claim audit: danish_ed_triage_30day_mortality (fresh panel, 2026-12-01)**

No rows were available: Dryad still returns 401 for the ReadMEs and the .rda files. I tested every claim that can be checked without them. The sources were Kristensen et al. 2017 (PMC5704435), the two cohort papers the Dryad file notes point to (Barfod et al. 2012 for the 2010 file, PMC3403899; Plesner et al. 2015 for the 2013 file, PMC4667414), the Dryad metadata and file list from the public API, the definition's code (it imports, and its metric spec loads), and arithmetic across the claims. I did not read the record's `## Review` or `decisions.md`.

The two cohort papers are new evidence: the first round never read them. They change the row unit and the repeat-presentation picture.

**Results by claim** (numbers as in the round's claim list)

| claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|
| 3 a row is one presentation, every presentation with a triage level | TS.row, CC-2 | cohort papers | **refuted for 2010** | Barfod 2012 Methods: "Patients admitted more than once during the study period were only represented by the latest admission"; Fig. 1: "6.279 patients, representing the latest admission for every patient". 2013 is admissions, with repeats (Plesner: "Secondary admissions ranged from 2–12 readmissions") | USE (row), PROV |
| 51 repeats exist, shown by 881 of 6,249 2010 rows readmitted within 30 days | CC-14 | Barfod design | **refuted as evidence; the conclusion holds for 2013** | Under Barfod's design 2010 holds one row per patient, so the 881 readmissions cannot be repeat rows inside the file (they are readmissions outside the ED route or after the window, or the deposit departs from Barfod). The repeats are in 2013: Plesner Table 2 gives 5,302 unique patients in 6,005 admissions, so 703 (11.7%) are repeat admissions | LEAK-42 |
| 13 / CC-14 "the paper counts 6,279 patients", given as a sign of repeats | CC-14, CC-11 | Kristensen, Barfod | **fact holds, inference refuted** | 6,279 is Barfod's count of unique patients. Kristensen's Methods says n = 6249, its abstract 6279. 6,279 patients against 6,249 rows is the opposite of repeats | EV-2 |
| 34 the 2013 ReadME says "admitted to hospital", the 2010 one "triaged in the ED" | REV-1 | Dryad usageNotes, cohort papers | **holds as quotes; no population difference** | Both phrases are the cohort papers' titles. Both cohorts are admissions: Barfod "admitted from the ED, either to the ED observationary unit or to a general ward"; Plesner "referral to a bed and blood samples drawn in the ED" | USE-8 |
| 8 missing patients: only fast track | TS.fit | cohort papers | **incomplete** | Both cohorts hold admitted patients only. Patients sent home from the ED without admission are missing too, not just the blue level | USE-8 |
| 24, 25 blue rows dropped; the deposit's blue is undocumented | CC-3 | Plesner | **holds, stronger** | Plesner: "Patients triaged blue were not included in the study as they were never admitted". Barfod says the same for 2010. So 63 blue rows in the 2013 deposit contradict both sources. 9/63 = 14.3% died (checked) | PROV |
| 67, 69 the stationary-relation test reads flat | TB, REV-3 | rule in checks_and_probes.md against the declared metric | **reading holds on ROC AUC; untested on the declared metric, likely not flat** | By the rule the reading is flat (gap 0.0070 < 2 SD 0.012; floor 0.01 × (0.899 − 0.5) = 0.00399, checked; 2 SD ≤ 10 floors). But the rule says the models "are scored by the task's metric", which is now log loss, and the test was scored in ROC AUC. The required foundation model was not run. Three things point to a calibration shift between the periods: the definition's own observed/expected death ratio (1.2–1.6 in 2010 against 0.7–1.0 in 2013), its own +0.012 ROC AUC from same-period rows, and the paper's 2010 model that "systematically overestimated" 2013 risk | SPLIT-32 |
| 56 the paper ranks by neither metric, so no unique original | MET | paper text | **contested, leans refuted** | Every model comparison and p-value in the paper is on AUC (Results, abstract, conclusion). The internal cross-validation reports AUC only ("We report the mean AUC ..."). The Brier score is tabled but never used to compare models. That is more than a headline (MET-5). Against: the paper itself says AUC "cannot indicate failure to model calibration" | MET-5, MET-11 |
| 55, 57, 58, 61, 62 log loss from context; Table 3 bands; the quotes; 5.3 against 0.99; precedents | MET, REV-2 | paper; spec loaded; arithmetic | **holds** | Spec: `log_loss`, origin `context`, original None. Bands and both quotes are verbatim (Methods; Table 3 footnote; Results). −ln 0.005 = 5.298, (0.995)² = 0.990. heart_disease and gusto_i_mi_mortality are listed in the metrics.md case table | MET-8, MET-11 |
| MET-2 computability | — | arithmetic, README | **holds** | Per-row metric, no scoring columns needed. Stratified test folds of 4,143–4,144 rows hold about 191 deaths each (574/3). Class balance 4.62% (574/12,430) against the paper's 4.66% (518/11,109). I could not score a dummy per fold without rows | MET-2 |
| 59, 60 "ROC AUC 0.897 against 0.898 on the shipped splits"; log loss 0.218 against 0.132 | MET, REV-2 | consistency with CC-15 | **refuted as "shipped splits" (stale)** | CC-15 gives plain LightGBM on the shipped splits as ROC AUC 0.891 and log loss 0.1342. REV-2's logistic regression (0.900 / 0.128) against CC-15 (0.887 / 0.1328). These are figures from the 10,865-row era | EV, writing |
| 20 missingness predicts death at ROC AUC 0.534 | CC-2 | consistency | **inconsistent** | Four values for one quantity: 0.534, 0.515 ± 0.006, "at most 0.516", 0.53 | EV |
| 41 format alone 0.694 after rounding | CC-8 | consistency | **inconsistent** | REV-4 gives 0.728 on the full rows. These may be different subsets; that is not stated | EV |
| 85, 63 10,865 rows / 503 deaths; at least 167 deaths per fold | REV-O, REV-2 | arithmetic | **stale** (63 still holds as a floor) | Current: 12,430 / 574, about 191 deaths per fold | writing |
| 7, 74 changes: "three converted 2010 tests are rounded" | TS.changes, DEC-1 | code | **incomplete** | `df["sodium"].round(0)` runs on both cohorts. 2013 sodium is rounded too, and neither TS.changes nor DEC-1's title or evidence table says so | CLEAN, writing |
| 40 / LEAK-13 for 2013 | CC-8 | is there a test? | **untested** | 2013 whole-number sodium dies at 7.3% against 3.1% (ratio 2.4, stronger than 2010's 1.9). The adds-nothing-beyond-the-features check was run on 2010 only. Rounding also drops a decimal from about 79% of 2013 sodium values | LEAK-13 |
| 54 TP-4 figures | CC-15 | arithmetic | **consistent** | The entropy of 574/12,430 is 0.18711, the quoted base rate exactly. 1 − 0.1328/0.1803 = 26.3% and 1 − 0.1342/0.1803 = 25.6%, both inside the stated ranges. 12,430/3 = 4,143 | TP-4 |
| 15–18, 23 row and death counts | CC-2, REV-4 | arithmetic | **consistent** | 6,203 + 6,227 = 12,430; 325 + 249 = 574. Partial rows: 2010 832 / 41 (4.93% against full 5.29%), 2013 733 / 30 (4.09% against 3.99%). 222 + 384 + 959 = 1,565 rows; 14 + 20 + 37 = 71 deaths. 2010 full panel 5,371 / 284 = paper Table 1 | — |
| 19 "959 had no panel at all" | CC-2 | consistency with 23 | **wording unclear** | 959 is the "7–8 tests missing" bucket. Either no row misses exactly 7, or the wording is loose | writing |
| 27, 19 red 3.0% / 0.6%; 7.6% against 1.8% | CC-4 | Barfod, paper | **consistent** | 2013: 33/5,738 = 0.58% (paper Table 3); Plesner 25/6,005 = 0.4%. Pooled full panel: (161 + 33)/10,865 = 1.79%. Barfod's 278 red in 2010 minus 161 in the full panel leaves 117, which matches about 119 partial red rows | — |
| 1, 2, 4, 5, 14, 26, 46, 47, 50, 73, 77, 78 | TS, CC, SC, REC-S | paper | **hold** | Panel "within 15 min" (Intro, Discussion). Vital status from the Civil Registration System (Methods). HAPT 2010, DEPT customised 2011. Albumin 42.0 / 37.2 and "biochemical assays used". The CRP floors match the IQR lower bounds (2010 Q1 1.7 with 15% at 1.0; 2013 Q1 2.9 with 42% at 2.9), and the paper's table also writes "nmol/L". Age > 16 / ≥ 17. AUC 90.8 and Brier 3.40 / 3.85 for 2013. 85.5% (= 5,371/6,279) and 89.9% | — |
| 3 (dates) | TS.row | Plesner | **minor conflict** | Kristensen: 4 Sep – 13 Dec 2013 for 6,383 admissions. Plesner: 5 Sep – 6 Dec for the 6,005 included. The definition follows Kristensen | PROV |
| 9, 10, 11 licence, login, file list | sources, download, CC-0 | Dryad API | **hold** (ReadME contents untested) | CC0-1.0, published 2018-11-28, paper CC BY. Exactly four files: two .rda, two ReadMEs. ReadME downloads return 401 today. Dryad publishes MD5s (rda: 9cfaf772…, dc03e6c8…) that the download description does not carry | PROV |
| 33 "only DEPT is still in use at this hospital" | REV-1 | paper | **unsupported** | The paper says only that DEPT is "the most widely used triage system in Denmark" in 2017. Nothing says what this hospital uses in 2026 | EV-2 |
| 36 GCS recorded in 2010 only | CC-6 | cohort papers | **consistent** | Barfod lists GCS. Plesner's triage variables are HR, BP, RR, SpO2 and temperature, no GCS | — |
| 79–84 | record | file read | **hold** | Sibling records exist (both `TBD -> Yes`). Front-matter marker and CC lines present | — |
| 12 (column counts), 21, 22, 28–32, 37–39, 42–45, 48, 49, 52, 53, 70, 86–88 | various | need the rows | **untested** | No data | — |

**Refuted and contested claims, ranked (validity first, Must first)**

1. **The row unit and repeat presentations (P4/P5; LEAK-42, USE row; claims 3, 51, 13).** The cohort papers contradict the definition:
   - 2010 holds each patient's latest admission in the window, one row per patient.
   - 2013 holds every admission, with about 11.7% repeat admissions (703 of 6,005, Plesner Table 2).
   - Effect: the repeat risk under the random split sits in 2013 and now has a size; the 2010 readmission figure is the wrong evidence for it.
   - 2010's "latest admission" rule selects rows on a later event, a return visit. It drops earlier visits of patients who survived to come back. That may explain part of 2010's higher observed/expected death ratio, which `cohort_year` then carries.
   - Mildest remedy: rewrite TS.row and CC-14 with the two cohort papers' designs and Plesner's 11.7%, and drop the 6,279 inference. Once the rows are in, check whether 2010's `readmitted_30d` fits Barfod's design. No split change is possible without an id.
2. **The flat stationary-relation reading (P4; SPLIT-32; claims 67, 69).** It was scored on ROC AUC, not the declared log loss, without a foundation model. The definition's own observed/expected ratios, its +0.012 from same-period rows, and the paper's documented overestimation all point to a calibration shift that log loss would see.
   - Effect: CC-4 cites the flat reading as support for pooling and for keeping `cohort_year`; that support is untested on the declared metric.
   - Mildest remedy: until a re-run, the time basis should say the reading was on ROC AUC. Once the data are in, re-run with log loss and TabPFN v3.5. The forced tag stands either way.
3. **"No unique original" (P6; MET-5, MET-11; claim 56).** The paper ranks every comparison, and its cross-validation, by AUC.
   - Mildest remedy: name `roc_auc` as the original, overruled for the calibration reason (MET-11 `context` covers an overruled source metric). The log-loss choice itself likely survives.
   - This is a weighing call for the curator.
4. **Stale and conflicting numbers (EV and writing; claims 59, 60, 20, 41, 85, 63).** The metric reason quotes figures from the 10,865-row splits as "the shipped splits". The missingness signal has four values, the format-alone score two.
   - Mildest remedy: re-measure on 12,430 rows, or label each figure with its era.
5. **The 2013 sodium handling (P4/P7; LEAK-13, CLEAN; claims 7, 40, 74).** The 2013 rounding is undocumented in TS.changes and DEC-1. The 2013 format effect is the stronger of the two cohorts and has no beyond-the-features check. The rounding drops resolution from about 79% of 2013 values.
   - Mildest remedy: document it now. Run the 2010 adds-nothing-beyond-the-features check on the 2013 rows.
6. **Missing population in the fit (P3; USE-8; claims 8, 34).** Both cohorts are admissions, so TS.fit should name the non-admitted ED patients as missing too. The "triaged" against "admitted" wording is no difference between the cohorts. Remedy: one line in TS.fit.
7. **Minor wording.** Claim 33 is unsupported. The 2013 dates differ between Kristensen and Plesner. The download description could carry Dryad's MD5s. Claim 19's "no panel at all" needs a word.

**Untested claims that matter most**

1. **The share of 2013 repeat admissions split across train and test, and whether they share outcomes (LEAK-42).** Run `probe hidden-groups` and a pairing test on 2013 rows: same age and sex, labs close. Plesner's 11.7% is the expected share.
2. **The stationary-relation test on log loss**, with a foundation model.
3. **LEAK-13 for 2013 sodium**: whether the whole-number group is still recognisable after rounding and adds to death prediction beyond the features.
4. **Whether 2010's `readmitted_30d` (881 rows) fits Barfod's latest-admission rule**, and whether the 30 rows between 6,279 and 6,249 were removed systematically.
5. **Code paths that hold only if the raw files are as assumed:**
   - 2010 `sex` must use the same "female"/"male" strings as the mapped 2013 codes, or the levels would name the cohort.
   - Vital-sign zeros in single columns are left at 0; the code only clears rows where all four are 0.
   - The ReadMEs' column lists, including whether an admission time or an ID ships.
6. **All model figures** (claims 21, 22, 28–32, 43–45, 70, 86–88): not reproducible without the rows.

</details>

<details><summary>Second round 2026-12-01: Column audit</summary>

**Column audit: danish_ed_triage_30day_mortality (fresh panel, phase A, 2026-12-01)**

**What I could not test.** The raw files are not local and Dryad's file API needs a login, for the two `.rda` files and also for the two ReadMEs (`/api/v2/files/27092/download` and `27094` both return 401 "must have current bearer token"; the web page shows only the file names). So:
- The dtype probe did not run (`data-foundry probe dtypes` raised FileNotFoundError on `PrimaryDataAkutDB_Upload2017.csv`).
- I could not measure missing shares by cohort and could not run `dataset check`.
- I could not read the ReadMEs.

Everything below comes from `dataset.py`, the generated `README.md` (its feature summary and stats), the record's front matter and `## Comments`, the paper (PMC5704435) and the two cohort-design papers: Barfod 2012 (PMC3403899) for 2010 and Plesner 2015 (PMC4667414) for 2013. I read these through a web fetch, so the quotes below are what the fetch returned.

**Files of the release.** Dryad version 4922 (`/api/v2/versions/4922/files`) holds four files: `PrimaryDataAkutDB_Upload2017.rda`, `ValidationDataTriageDB_Upload2017.rda` and one ReadME for each. `_load_raw` reads both data files, as CSV exports. No data file is left out.

**Prediction point.** From `task_summary.use_case`: the nurse has set the triage level and the routine panel is back. The sources agree on timing:
- 2010 triage is "the primary triage round". Blood was drawn "as soon as possible after patient admission and primary triage" (Barfod).
- 2013 triage data were taken "at the time of admission". Blood was drawn "within 0–60 min following admission", and results were "later retrieved from the hospital database" (Plesner).

**Column table**

| column | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| death_within_30_days (target) | death within 30 days, from the CPR registry | outcome | category No/Yes, from `mort30` 0/1 | fine | CLEAN-25 |
| triage | nurse's primary triage level: HAPT (2010), DEPT (2013) | yes, primary round (Barfod, Plesner) | ordered green < yellow < orange < red; red most urgent, so the order is right; blue (63 rows, 2013) and missing dropped | fine | CLEAN-14 |
| age | age in whole years, rounded down | yes | float64, 14-113 | cleaning problem: 112 and 113 kept although the notes call them impossible; five 2013 rows aged 14-16 against the study's ≥17 | CLEAN-11 |
| sex | sex | yes | category female/male; 2013's 0/1 mapped 0 = female. README shows only female and male, so the 2010 labels line up | fine (the ReadME's coding was not checked by me) | CLEAN-12 |
| crp | C-reactive protein, mg/L (both ReadMEs write "nmol/L", and the paper's Table 1 does too) | yes | float64; two reporting floors, 1.0 (2010) and 2.9 (2013, likely "<3"), so a low value means different things by cohort | fine with the existing note; harmonising the floor is optional | CLEAN-21 (Should), LEAK-13 |
| potassium | mmol/L | yes | 2010 rounded to 0.1; range 1.2-8.0 (1.2 is extreme but possible) | fine; see problem 4 on the source of the long digits | LEAK-13 |
| sodium | mmol/L | yes | rounded to whole numbers in both cohorts | fine | LEAK-13 |
| haemoglobin | mmol/L | yes | 2013 reports ≥10 as whole numbers; max 15.0 (24 g/dL) | 15.0 kept, though the notes call it impossible | CLEAN-11 |
| creatinine | µmol/L | yes | 2010 rounded to whole numbers; 5 and 7 µmol/L kept | cleaning problem: 5 and 7 are not physiological, so they should be missing | CLEAN-11 |
| leukocytes | 10^9/L | yes | max 169.6 (plausible in leukaemia) | fine | — |
| albumin | g/L | yes | every 2010 value has long digits; median 42.0 (2010) against 37.2 (2013), an assay or scale shift | kept with a note; fine as published, scale not harmonised | CLEAN-21 (Should, kept with note) |
| ldh | U/L | yes | long digits in 2010 | fine; see problem 4 | LEAK-13 |
| oxygen_saturation | SpO2 % at triage | yes | 8.7% missing overall; all four vitals at 0 set to missing (2013) | fine; missingness steps by cohort, see problem 6 | CLEAN-10 |
| respiratory_rate | breaths/min at triage | yes | 15.2% missing; max 96 | cleaning problem: 96 is impossible, so it should be missing | CLEAN-11 |
| heart_rate | beats/min at triage | yes | 21-221 | fine | — |
| systolic_bp | mmHg at triage | yes | 50-273 | fine | — |
| cohort_year | 2010 or 2013; the triage system (HAPT or DEPT) and the source study | yes (a deployed model knows the date and the system) | int64, two values | fine on timing. Under random folds it carries each period's death rate; already decided and documented, so this is a split matter, not a column one | USE-3 (decided) |
| length_of_stay, icu_admission, icu_days | stay and intensive care | no, after triage | non-features (outcome); icu_days uses 999999 as "not admitted" | fine | LEAK-10 |
| readmitted_30d (`genindl.1`, 2010) | the definition says "readmitted within 30 days" | **unclear, possibly yes**: see problem 2 | non-feature (outcome) | question for the curator: its direction decides the reason it is dropped and the LEAK-42 evidence | CLEAN-22, LEAK-42 |
| gcs (2010) | Glasgow coma score at primary triage | yes | dropped because it is missing for every 2013 row | fine | CLEAN-22 |
| rownames (2013) | R row names, kept on purpose by the CSV export | n/a | dropped in `_stack` without a note | question: whether it holds the study's admission order, see problem 3 | CLEAN-22, LEAK-42 (3) |

No training weight, so LEAK-41 and probe 22 do not apply.

**Problems, ranked (principles.md)**

1. **P4, LEAK-42: the repeat-patient evidence in the notes points at the wrong cohort (question; remedy: correct the note).**
   - The notes say repeats exist because "881 of the 6,249 2010 presentations (14%) were readmitted within 30 days".
   - Barfod 2012 (the 2010 database) says: "Patients admitted more than once during the study period were only represented by the latest admission", "6279 unique patients", "The primary key was the unique CPR number". So 2010 should hold no within-cohort repeats.
   - The 2013 TRIAGE study counts admissions, not patients. Plesner's Figure 1 footnote: "Secondary admissions ranged from 2–12 readmissions". The fetch also reported that its Table 2, labelled "(unique patients)", sums to 5,302 against 6,005 included admissions. That would mean roughly 12% repeat admissions within 2013. Read from the summary only; worth a direct look at the table.
   - Verdict 4 (not recoverable) probably still stands, since there is no id. The note should give the source's numbers: none within 2010 if the deposit follows Barfod (it has 6,249 rows against Barfod's 6,279), an estimated ~10% within 2013, and an unknown number across the two cohorts.
   - Untested: whether the file order or the 2013 row names make verdict 3 possible (problem 3).

2. **P7 / CLEAN-22, `readmitted_30d` may be a pre-triage fact, not an outcome (question; low impact).**
   - Under Barfod's latest-admission-only rule, a forward readmission within 30 days can only fall after 28 Feb 2010. That only works for patients last seen in about the final month, so 14% of all rows is implausible.
   - The flag more likely means "this admission is a readmission within 30 days of an earlier discharge", which is known at triage.
   - The `.1` suffix suggests R renamed a duplicate `genindl` column, which hints that the deposit once had two such columns.
   - Practical effect is small: like GCS, the column exists only in 2010, so it would still go, for the GCS reason rather than LEAK-10.
   - Test once the files are local: patients who died in hospital, or whose stay was longer than 30 days, cannot have a forward readmission. If such rows carry `readmitted_30d = 1`, the flag looks backward.
   - Remedy: fix the non-feature's reason and the LEAK-42 sentence.

3. **P4, LEAK-42 (3): row order and the 2013 row names were never checked as a time order (question).**
   - The download recipe keeps the 2013 row names on purpose ("the 2013 file keeps its row names"), and `_stack` drops them with no note.
   - If they or the file order follow admission order, they give a date within the period. That matters for the split ("no date within it") and for recognising repeats.
   - Test: whether the row names are contiguous; whether a lab or albumin drift, CRP's floor, or vitals missingness trend along the file order. Mildest remedy: a note that the order was checked and holds nothing.

4. **P4, "values fitted over the whole release" (SPLIT-32 pattern): the source of the 2010 long-digit values is unknown (question).**
   - In 2010, about 80% of potassium, sodium and creatinine values, all albumin and LDH values, and most CRP values have six or more digits.
   - None of these needs a unit conversion, since mmol/L, µmol/L and g/L are the units Danish labs report.
   - So the long digits come from a linear recalibration between analysers, which is harmless, or from imputation or added noise. If the imputation model used `mort30`, that would be LEAK-10.
   - Against imputation: the paper analysed complete cases only and the 2010 full-panel rows rebuild 5,371 exactly. Barfod says results were "retrieved from the hospital database, LABKA".
   - Decisive test, not run: do the sorted unique long-digit values of one test sit on a lattice a + b·k (a linear rescaling of the lab grid, which can be inverted) or are they continuous (imputed or jittered)? The existing within-features null result (group flag adds ≤0.0012 ROC AUC) limits the harm but does not rule out imputation.

5. **P3 / USE-8: both cohorts are admitted patients only (fit wording; remedy: a sentence in `fit_reason`).**
   - Barfod: "all patients aged > 16 years admitted from the ED ... either to the ED observationary unit or to a general ward"; "minor complaints and injuries that did not result in admission were excluded".
   - Plesner: "Admission, and thereby inclusion in the study, was defined as referral to a bed and blood samples drawn in the ED".
   - Admission is decided after triage. `fit_reason` names only fast-track patients as missing. It should say that patients sent home from the ED are missing too.
   - Plesner's inclusion also requires blood drawn, so the 2013 rows with no panel may lie outside the study's own population. Untested.

6. **P7 / CLEAN-11: impossible values kept without a fact that sets the case apart (cleaning problem; remedy: set to missing).**
   - The notes list ages 112 and 113, respiratory rate 96, haemoglobin 15.0 mmol/L, and creatinine 5 and 7 µmol/L, and keep them because "the ReadMEs give no correction". CLEAN-11 (Should) says impossible values become missing and the row stays, and that reason does not set the case apart.
   - Cheap fix: blank the four clearly impossible kinds (age >110, RR 96, creatinine <10). Haemoglobin 15.0 and potassium 1.2 are only extreme and can stay.

7. **Temporal step 4: vital-sign missingness steps between cohorts (note only).**
   - Plesner: in 2013 BP, HR and SpO2 were "available in 84% of admissions" and respiratory rate was "18.4% missing".
   - README overall: SpO2 8.7% missing, RR 15.2% missing. So 2010 is far lower, a partial step (about 5% to 16%) that the `splits_feature_missing_in_test` check would miss.
   - With random folds and `cohort_year` as a feature this harms nothing, but the notes should give the share by cohort.
   - CRP's floors (1.0 against 2.9) and albumin's level shift are the same kind of cohort marker and are already noted.

**No leak found among the shipped features.** All 16 are recorded at or just after primary triage in both cohorts, and every post-triage column is a non-feature. All open items are questions or quality fixes; none needs a column removed.

Sources:
- Dryad dataset API: https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.m2bq5 and its version 4922 file list
- Kristensen et al. 2017: https://pmc.ncbi.nlm.nih.gov/articles/PMC5704435/
- Barfod et al. 2012: https://pmc.ncbi.nlm.nih.gov/articles/PMC3403899/
- Plesner et al. 2015: https://pmc.ncbi.nlm.nih.gov/articles/PMC4667414/

</details>

<details><summary>Second round 2026-12-01: Split audit</summary>

**Split audit (fresh panel, phase A): danish_ed_triage_30day_mortality**

**Verdict: right with notes, and provisional.** On the evidence the definition records, the shipped split (random 3 x 3, stratified, `ForcedIIDFromTemporal`, `split_leaf = "L-FORCED.random"`) is the leaf the tree reaches. Two inputs to that walk were never properly measured, and either one could change the leaf. First, the stationary-relation test was scored with ROC AUC, but the task's metric is log loss, and the source documents a calibration shift. Second, nobody checked whether a within-cohort order can be rebuilt. I could not settle either: the Dryad files need a login and are not local. I ran no probes or models, and the run folder has no probe outputs. Each number below comes from the definition, the record, `claims.md` or the paper (PMC5704435, read today). The few I worked out by hand are marked as estimates.

**The tree, walked from the collection type**

I walked it twice, because the type is open to question (see problem 4). Both routes reach the same place.
- `Dated Event Log` (the record): [LOG.meets] gives cases after the data, then the order and windows step on the cohort-file key.
- `Clinical Study` (my reading of SPLIT-34): [CLI.meets] gives later patients at the same clinic. [CLI.dated] is no, since no raw row carries a date. That also leads to the order and windows step, with "deposit batches" or an order rebuilt from the file as the time key.

The rest of the walk:
- [ORDER.order]: yes for the two cohort periods. A finer order was never examined (problem 2).
- [ORDER.windows]: no. Two periods give one window: 2013, trained on 2010.
- [ORDER.exception]: an agent answers no, so the walk goes to the forced step.
- [FORCED.test]: "flat" on one window in ROC AUC. Under SPLIT-32 a reading on fewer than three periods is partial and never the verdict, so the honest answer is "nothing conclusive". That lands on the same branch.
- [FORCED.reason]: no. Nobody signed it off, and the agent answers no.
- [FORCED.risk]: the agent answers no, but this should be flagged to the curator (problem 3).
- [FORCED.groups]: no. There is no patient id, and two periods are fewer than the four that 3 repeats need under SPLIT-8.
- Result: **L-FORCED.random**. This matches `split_leaf`, the `splits_comment`, the time basis tag and the shipped random split.

If the log-loss test reads not flat, [FORCED.periods] is no (two periods), and the leaf becomes **L-FORCED.too-small**: retire as `Too Small`, or keep on the curator's call. No v0.2 leaf is forced here, and no question lacks an answer that fits.

**Collection facts against the source**
- The paper confirms consecutive patients in both cohorts: "consecutive patients referred or presented to the ED from September 22, 2009 to February 28, 2010"; "consecutive patients presenting to the ED from September 4 to December 13, 2013". Patients were identified by CPR number, but no id ships.
- The paper names three changes between the periods:
  - HAPT was customised into DEPT in 2011 (a new grading).
  - "the hospital managed a larger number of annual contacts due to the closing of a smaller local hospital". That is a change in case selection. Density agrees: about 39 rows a day in 2010 (6,249 over 159 days) against about 64 a day in 2013 (6,383 over 100 days).
  - Biochemical assays: albumin median 42.0 in 2010 against 37.2 g/L in 2013.

  SPLIT-32 question 3 counts a new grading, a new instrument and a new selection of cases as time affecting the target.
- `Target: Fixed Delay` holds: 30 days, from the registry, and every label is closed at release.
- **`Entities: Recur` is missing** from the record's tags, although the definition itself says repeats exist: 881 of the 6,249 2010 presentations were readmitted within 30 days, and patients are identified by CPR (SPLIT-32 asks for the tag "with or without an id").
- The use case is a stream of later patients at the same ED, a mix of returning and new patients. Under USE-10 that is temporal. Forced IID is declared, which is the right fallback when no windows exist.
- Not testable here: the time probe (`data-foundry probe time`), the row order, the 2013 row names, and labels in flight. Labels in flight should be moot, because every 30-day outcome closed before release.

**Problems, ranked (all P4, validity)**

1. **The stationary-relation test was run on ROC AUC, not log loss, and with no foundation model (SPLIT-32, Should; it decides the leaf).**
   - The time basis reports a gap of +0.0070 ± 0.0060 ROC AUC against a floor of 0.0040, LightGBM only, 5 seeds. SPLIT-32 asks for "the task's metric" plus TabPFN v3.5 or Kumo.
   - The metric is log loss precisely because calibration is what fails across periods:
     - The paper: the 2010 model "systematically overestimated the risk of 30-day mortality when applied to the validation cohort", and was recalibrated.
     - The record: observed/expected death ratio at the same features is 1.2-1.6 in 2010 against 0.7-1.0 in 2013.
   - My estimate, not a measurement: a forward model that over-predicts 2013 by a factor r adds about p(r - 1 - ln r) log loss, with p = 0.04. That is 0.0007 at r = 1.2, 0.0026 at r = 1.4 and 0.0052 at r = 1.6. The log-loss floor is about 1% × (0.168 constant − ~0.112 contemporaneous) ≈ 0.00056. So a gap of 1 to 9 floors is plausible, and "not flat" is a real possibility.
   - Probe 23 in the time basis also reports that training rows of a test row's own period add +0.012 ROC AUC (SE 0.001, 9 of 9 splits). If that comparison holds training size equal, it already says the periods differ, which contradicts "flat". Its design should be checked.
   - Mildest remedy: once the raw files are available, re-run the test on log loss with LightGBM and TabPFN v3.5. Add log loss for the source's own split (2010 to 2013) next to random folds in the `splits_comment`, which today gives only ROC AUC and a Brier score. If it reads not flat, the leaf is L-FORCED.too-small, and the curator decides to retire or keep with a CC line.

2. **[ORDER.order] was answered on the two cohort files only; the within-cohort order was never checked (SPLIT-36, SPLIT-22, SPLIT-7; could change the leaf).**
   - Both cohorts are consecutive patients. The 2013 file keeps its row names, which `_stack` drops, and the 2010 file keeps its row order. Either could be arrival order. The Clinical Study route names exactly this time key ("case numbers ... deposit batches").
   - What could check it (a judgement call, since nothing dated sits inside the file):
     - whether the 2010 converted/unconverted lab format runs in blocks along the file (an extraction batch or a lab change);
     - whether the row names have gaps that match the exclusions;
     - whether the file is sorted by age, sex or the outcome, which would rule out time.
   - Untested sketch, assuming uniform density (61.7 kept rows a day in 2013), a 30-day gap for the label delay (the 30 days is stated in the source; the monthly refit is our assumption), and windows in 2013 only. Training share counts closed labels over all 12,430 rows. "Implemented" is the shipped random split.

     | option | windows | rows per test window (deaths at 4%) | training shares | note |
     |---|---|---|---|---|
     | implemented: random 3 x 3 | 9 folds | 4,143 (191) | 67% | forced, step forward untested |
     | 1 month (~33 d) | 3 | ~2,040 (~81) | 49.9%, 51.9%, 68.3% | first window trains on 2010 only, 0.1 pt under the floor: needs the curator's exception |
     | 2 weeks, from day 31 | 5 (6 with a day-0 window at 49.9%) | ~860 (~35) | 50.4% to 78.2% | all in autumn 2013 (DEPT, after the closure) |
     | 1 week, from day 31 | 10 | ~430 (~17) | 50.4% to 82% | reaches the SPLIT-15 target of 9, but noisy, and shorter than the use case justifies |
     | source split: 2010 to 2013 | 1 | 6,227 (249) | 49.9% | one window; under SPLIT-14 |

   - What stops more windows: only 100 days of 2013, and 2010 windows would train on under half the rows.
   - Mildest remedy: run the time probe and the order check when the files are fetched. If an order holds, a temporal split on 2013 windows tests the HAPT-to-DEPT, assay and catchment shift the use case meets, and the windows, the gap and any exception go to the curator.

3. **[FORCED.risk] should be raised with the curator (a question only a person answers).**
   - For declining the temporal-leakage risk:
     - Three documented changes between the periods (triage system, assay, hospital closure).
     - The paper's own calibration failure.
     - A log-loss metric that scores exactly that failure.
     - `cohort_year` carries each period's death rate on both sides of a random split. Logistic regression's log loss improves from 0.1299 to 0.1280 with it (REV-1, 14 of 15 folds), a gain a later year cannot give.
   - Against declining:
     - It is the same ED.
     - The relation between physiology and mortality is fairly stable.
     - ROC AUC is about equal forward and random: logistic regression 0.900 forward against 0.887 random; LightGBM 0.899 against 0.901.
   - The agent answers no. The `fit_reason` already states the untested calibration shift.

4. **Collection type and tags (SPLIT-34, SPLIT-32; record only).**
   - `Dated Event Log` rests on rule 2's "a value that encodes the period". But the cohort year is ours, taken from the file name; no raw row records a date. The type text says "whose raw row records its date", which points to `Clinical Study` with `Time: Inferred` or `Time: Dated` (period only). The walk ends at the same leaf either way.
   - Add `Entities: Recur`.

5. **Unrecorded repeat presentations (LEAK-42 verdict 4, SPLIT-25 Must; untested here).**
   - A patient who presents twice within 30 days and dies carries death on both rows, so the label travels.
   - SPLIT-25 retires a dataset when "what stays still rewards recognising an unrecorded group". The first-round evidence is a nearest-neighbour distance (smallest 0.565 on scaled features) and presumed pairs "die together at 6-12% against 7.3%". That is a weak link test, since presumed pairs are mostly look-alikes.
   - It is unclear whether 2010's 6,279 "patients" against 6,249 rows means one row per patient.
   - LEAK-44 is not triggered: `readmitted_30d` is dropped as an outcome.
   - Mildest remedy: when the data is available, test whether a 1-nearest-neighbour training label within the same cohort, sex and exact age adds log loss over the model, against a shuffled-label chance. Keep the split if it adds nothing.

**What holds**
- SPLIT-33 count: a training side of 8,287 rows gives 3 repeats.
- Per test fold: about 191 deaths.
- Outcome columns known only later (stay, intensive care, readmission) are dropped (LEAK-10).
- No training weights or time on risk.
- The time basis names what the split cannot test.
- Two periods cannot form grouped periods under SPLIT-8.

**Not tested (no raw files):** the time probe; the row order and row names; the log-loss stationary test with a foundation model; the repeat-label test; a quick model under a rebuilt-order temporal split; the design of probe 23.

Sources:
- [Kristensen et al. 2017, PMC5704435](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704435/)

</details>

<details><summary>Second round 2026-12-01: Domain practitioner</summary>

**Use-case auditor, fresh panel (phase A): `danish_ed_triage_30day_mortality`**

I worked from the definition, the generated README and the record's front matter and `## Comments`. I did not read `## Review` or `decisions.md`. The raw files were not downloaded, so I ran no probe of my own: any number below comes from the definition's notes or from the paper.

I take the role of an ED physician-in-charge at Nordsjaelland Hospital. A nurse has triaged a patient under DEPT, the routine panel was drawn at triage, and I decide whether this patient moves up or down the queue.

**Fit: approximate** (USE-8). The inputs, the unit and an outcome recorded for every patient match my decision. Three gaps keep it from direct: 30-day death only stands in for urgency, the random split mixes two triage systems and hides the period-to-period miscalibration the paper itself hit, and about 8% of rows had no blood panel, so they never reach the moment the use case names. The definition's own "approximate" is right. Its `fit_reason` names the first two gaps but not the third.

**1. Inputs at the prediction point** (USE-3, USE-6, USE-7)

| input | do I have it when the panel comes back? | note |
|---|---|---|
| triage level | yes | It is the assessment being corrected, so it rightly stays an input (USE-6). The HAPT levels of 2010 and the DEPT levels of 2013 are not the same scale (red is 3.0% of rows in 2010, 0.6% in 2013). |
| age, sex | yes | |
| SpO2, respiratory rate, heart rate, systolic BP | yes | These are measured at triage and partly set the level. 63 rows with all four vitals at 0 were set to missing, which is correct. |
| eight-test routine panel | yes, about 15 min later by the paper's own claim | In practice the panel often takes longer than 15 minutes. By then red patients (seen immediately) and orange patients (within 15 min) have already been seen, so the correction mostly matters for yellow (60 min) and green (120 min). |
| `cohort_year` | partly | A deployed model knows which triage system is in force. It does not know the death rate of a new period, and under random folds the year also carries each period's death rate (observed/expected 1.2-1.6 in 2010 against 0.7-1.0 in 2013, per the notes). In deployment I would never have that part. |
| dropped: length of stay, ICU admission and days, 30-day readmission | no | Dropping them is correct (LEAK-10). |
| missing, though I would always have them | | Presenting complaint (the DEPT complaint algorithm, which sets the level as much as vitals do), consciousness (GCS/AVPU, dropped because 2010 only), temperature, arrival by ambulance, prior admissions and comorbidity from the EHR. A blood gas with lactate is also commonly drawn at triage in Danish EDs. The deposit holds none of these, so it is a known gap, not a curation fault. The model I would deploy would be stronger and would lean less on albumin and creatinine as proxies for chronic illness. |

The definition does not discuss rows without a panel. 959 rows had no blood panel at all. For these patients the use case's moment ("once the panel is back") never comes, and in the department no model would run on them: they look like USE-7 rows that lack the input the use case acts on. They also skew red (partial-panel rows: red 7.6% against 1.8%), because red patients go straight to resuscitation and are worked up there. Keeping the 606 partial-panel rows is defensible, since I would still act on an incomplete panel. The 959 empty-panel rows are the ones I would drop or justify. The notes say missingness adds almost nothing to the model (ROC AUC 0.534), so dropping them would barely change scores, but it would make the population match the decision.

**2. Target** (USE-5)

30-day all-cause death from the civil registry is a proxy for what I act on, which is urgency: how soon this patient needs a physician, or whether they will deteriorate before being seen. The paper names both problems ("30-day mortality may not always reflect the severity of the patient's condition at admission"; "adequate treatment will affect outcome and result in a lower mortality") and says no gold-standard triage endpoint exists. The outcome counts terminal and palliative patients, whose death no reprioritisation changes, and the low albumin and high creatinine of chronic disease. This is the biggest gap for the decision.

I want a probability, because the paper maps risk to bands (<1%, 1-10%, 10-25%, >25%, Methods/Table 3; the Table 3 footnote is slightly inconsistent about orange). The binary target with a probabilistic metric gives me that.

What a domain expert would add: the deposit carries `icu_admission` in both files. A short-horizon composite (death within 48 h or 2-7 days, or ICU admission) is closer to "should be seen sooner" than 30-day death, and the paper discusses 48-h mortality as an alternative. Whether ICU admission is clean as a target (it depends on bed availability and on treatment-limitation decisions) I cannot check without the files. I raise it as an option, not as a finding.

**3. Unit and test data** (USE-10, SPLIT context)

- One row is one presentation at triage, which is one decision of mine. The patient is new at the decision. Repeat visits (about 14% readmitted within 30 days in 2010) cannot be linked, as LEAK-42 verdict 4 records.
- The test data is not what I would face. I would face next year's patients, possibly under a revised triage system and a new laboratory assay. The paper's 2010 model "systematically overestimated" 2013 risk and had to be recalibrated, and albumin moved by about 5 g/L between periods. Random folds over both periods with `cohort_year` as a feature let a model learn each period's calibration from the test period's own rows. The notes measure +0.012 ROC AUC from same-period training rows. This gap matters most for a calibration-sensitive metric (see 5).
- Fast-track (blue) patients and those under 17 are excluded, as in the paper. My department sees them too, but they are not the patients I would reprioritise, so I accept the exclusion. It does not change the task.

**4. Would I use it?**

As a decision aid that re-bands yellow and green patients once the panel is back: yes, if it is validated on my own recent patients and recalibrated per period. I would distrust:

- a model whose good calibration comes from random folds that share my test period;
- large weight on `cohort_year`;
- a model that has not shown it beats the triage level alone in the yellow and green strata, where my decision actually changes.

The TP-4 figures help. Log loss is 23-30.5% below each triage level's own death rate, on 9 of 9 splits.

**5. Metric: yes.** Declared: `log_loss`, origin from context.

- The paper reports ROC AUC and Brier side by side with calibration plots, so it has no unique metric (MET-5).
- My decision acts on absolute-risk bands. A source that gives several thresholds fixes no single cost or threshold, so MET-6 and MET-7 do not apply and a threshold-free score is right. MET-8 then prefers a strictly proper rule, and log loss is one.
- ROC AUC would miss the band failure the definition demonstrates: balanced class weights give ROC AUC 0.897 against 0.898, but send 20% of patients to red instead of 4% (log loss 0.218 against 0.132). That is the error that would wreck my queue (MET-1).
- Log loss also punishes hardest the confident "green, under 1%" patient who dies, which is undertriage, the costliest error in ED triage.
- PR AUC is not called for (MET-9): I act on bands across the whole ranking, not on a top k.
- The unit is right: one presentation, one decision.

The one alternative I would weigh is the Brier score. It is the paper's own probabilistic score and the clinical prediction community's habit, and it is less driven by a handful of confident misses among 191 deaths per test fold. I would still pick log loss for the undertriage reason. The real weakness is not the metric but its interaction with the split: log loss rewards per-period calibration that the random split hands to the model and deployment would not.

**Gaps, ranked by how much they change the task**

1. **Target proxy** (USE-5): 30-day all-cause death against urgency. Chronic and terminal deaths and treatment effects blur it. A short-horizon death or ICU composite would be closer.
2. **Split and `cohort_year`**: random folds over two periods, with two triage systems and an assay shift. A model learns each period's base rate from the test period's own rows, which a later year would not offer. This hides the miscalibration the paper met. It is named in `fit_reason` and in the forced-IID note.
3. **Missing standard triage inputs**: presenting complaint, consciousness, temperature, lactate, comorbidity. The deposit limits this. It shifts signal toward chronic-disease labs.
4. **959 rows with no panel at all** (USE-7 / USE-3): they never reach the use case's moment and skew red. Not named in `fit_reason`.
5. **Where the decision matters**: correction matters for yellow and green, while red rows are already at the top. This is minor: log loss over all rows still ranks the right models.

**What an expert would change**

- Drop the rows with no panel (or state why they stay), and add them to the fit gaps.
- Consider ICU admission or short-horizon death as a target or composite, if the files support it cleanly.
- Report the paper's 2010-to-2013 calibration-in-the-large next to the benchmark, so users see the deployment gap that random folds hide.
- Keep log loss.

**Rules cited:** USE-1, USE-3, USE-5, USE-6, USE-7, USE-8, USE-10, LEAK-10, LEAK-42; MET-1, MET-5, MET-6, MET-7, MET-8, MET-9.

**Sources**

- [Kristensen et al. 2017, PMC5704435](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704435/): bands, the 15-min panel, exclusions, 2013 overestimation and recalibration, the 30-day proxy limitations, no gold-standard endpoint.
- DEPT time targets (red immediately, orange 15 min, yellow 60 min, green 120 min, blue 240 min): [PMC4667414](https://pmc.ncbi.nlm.nih.gov/articles/PMC4667414), [PMC4195896](https://pmc.ncbi.nlm.nih.gov/articles/PMC4195896), [PMC9036764](https://pmc.ncbi.nlm.nih.gov/articles/PMC9036764).
- Lactate and EHR comorbidity being routine at Danish ED triage is my domain judgement, not checked against a source.

</details>

<details><summary>Second round 2026-12-01: Precedents</summary>

**Precedent check: danish_ed_triage_30day_mortality (fresh panel, 2026-12-01)**

I worked from the definition as it stands, its README, the record's front matter and `## Comments` (not its `## Review` and not `decisions.md`), the round's decision register, `split_tree.md`, `splits.md`, `metrics.md` and the sibling definitions and records. The raw files are not in the worktree (Dryad needs a login), so I could not re-measure anything. Every number below is quoted from where it is written. The register's flags on this dataset (opposite_outcomes on SPLIT-8, SPLIT-14, SPLIT-32, USE-3 and USE-8) are pooled across 60-500 pairs and are not real pairs. The real pairs are below.

**Verdicts**

| Decision | Verdict | Closest precedents |
|---|---|---|
| Metric: `log_loss` from context | Consistent with precedent. It departs from MET-5's wording ("declare the fallback"), and this is the fifth case of the same reason, so an amendment is due | heart_disease (Andrej 2026-11-25, confirmed Lennart 2026-11-29); gusto_i_mi_mortality (Andrej 2026-11-25); in the same PR, nhamcs_ed_death_after_triage and pips2_clinician_survival_predictions (2026-11-30) |
| `cohort_year` kept as a feature | Departs from the closest precedent, with a stated reason; reasonable under the ranking | pheochromocytoma_paraganglioma_metastasis: its cohort flag became a non-feature (Andrej 2026-11-25) |
| 1,565 partial-panel rows added beyond the paper's analysis set | Consistent | allstate_claim_prediction_challenge (keep testing on all rows, not only complete ones; Andrej 2026-11-09); nhanes_dxa_body_fat (Andrej 2026-11-25); mic set apart (blank history, 90% of them died, so dropped; Andrej 2026-11-26) |
| Forced random split (`L-FORCED.random`, `ForcedIIDFromTemporal`) | The leaf follows the tree. The measurement under it departs without a reason: the stationary-relation test is scored in ROC AUC, not in the declared log loss | eryhemato_squamous_disease (forced cost quoted in its metric, log loss); pricing_game_2016_french_fleet (test in its deviance); distribution_transformers_at_cauca_department (one tested period read as inconclusive); heart_failure_followup_survival, aps_failure, deafness_gene_carrier_hearing_loss (a dated "Not taken as stationary (person, date)" line) |

**1. Metric (log loss from context)**

- **Same facts as the precedents.** All five datasets share three facts:
  - the source reports several criteria side by side, and one of them is calibration (here ROC AUC and Brier with calibration plots, Table 2 and Figs. 3-4);
  - the decision acts on absolute risk (here the fixed bands of Table 3);
  - log loss is declared from context, with the source's ROC AUC named.
- **The sibling that differs is set apart by its facts.**
  - regensburg_pediatric_appendicitis took the fallback because its paper reports only AUROC and AUPR, with no calibration.
  - bcsc_risk_estimation keeps `roc_auc` as the source's one c statistic.
- **Drift.** None: Andrej decided all five the same way, and Lennart confirmed heart_disease.
- **Amendment due.** MET-5 still says that a paper reporting several metrics gets the fallback, while the tensions row orders source > context > fallback. heart_disease, gusto, danish, nhamcs and pips2 make five decisions on the same reason, and the Assessment of 2026-11-30 already calls it "kept for the curator's later rule refinement". Under "Exceptions and amendments" (three exceptions with the same reason), the amendment is due now.
- **Minor point (MET-11).** MET-11 asks the notes to name the original. The reason says "no unique original … the headline comparison with the triage level is ROC AUC", whereas gusto and nhamcs write "the original is …" outright. I am not raising this as a departure.

**2. `cohort_year` as a feature**

- **The closest precedent decided the other way.** On pheochromocytoma (Andrej, 2026-11-25), the cohort flag became a provenance non-feature because "it says which study enrolled the patient … and a new patient belongs to neither".
- **What the danish definition writes to set itself apart:**
  - (a) the year names the triage system in force (HAPT or DEPT), which the deployed department knows. Under USE-6 (Must), anything known at the prediction point is a legitimate input. pheo's study label is not something the clinician knows about the patient.
  - (b) the cohort can be recovered from the other features at ROC AUC 0.963.
- **(a) is a real distinguishing fact.** Fact (b) does not set the cases apart: pheo's cohort was recoverable too (0.71-0.73) and still left the features. The definition itself concedes the half of pheo's reasoning that still applies here: "a later year, belonging to neither cohort, does not offer" the period's death rate.
- **The gain from the year:** LR log loss 0.1328 with it and 0.1346 without; LightGBM 0.1342 and 0.1349 (TP-4 bullet). That gain is the period death rate the random split rewards.
- **The time-column precedents** (apistox and labour_inspection_compliance changed to `feature=False`; qsar_biodeg and superconductivity resolved as moot; Andrej, 2026-11-12) do not apply. Those dropped a column the actor does not hold. The ED does hold the year.
- **Verdict:** departs with a stated reason, reasonable. No prompt.

**3. Partial-panel rows added**

- **Why the definition adds them.** The use case is every ED presentation with a triage level, so the population a deployed model meets includes these patients (USE-8).
- **The written test that they carry no outcome-linked recording.** This is the fact that sets mic apart:
  - the partial rows die at the same rate (2010: 4.9% against 5.3%; 2013: 4.1% against 4.0%);
  - the missingness pattern scores ROC AUC 0.534, and a LightGBM trained on all rows scores 0.898 against 0.899 on the full-panel rows;
  - after rounding, the number format scores 0.536 on the added rows.
- **Precedents.**
  - allstate: keep testing on all rows rather than the competition's complete-case test file.
  - nhanes: bring back the measures taken in some cycles only.
  - mic is set apart because there the blanks followed death.
- **One nit.** `task_summary.use_case` says "once … the routine blood panel is back", but 959 of the added rows had no panel at all. `row` says "as far as it was taken", and `question` should say the same.
- **Verdict:** consistent.

**4. Forced random split**

- **The tree walk is right.**
  - FORCED.test: the reading is flat or unmeasurable.
  - FORCED.reason: no person signed it off (Andrej's CC of 2026-11-30, issue 3 option A).
  - FORCED.risk: no person declined it. No v0.2 definition has ever reached `L-FORCED.too-risky`, so accepting the risk follows every precedent, including heart_failure_followup_survival, whose stated facts against stationarity are treatment changes.
  - FORCED.groups: two periods cannot carry SPLIT-33's repeats, and there is no patient id.
  - Result: `L-FORCED.random`.
- **Two departures under it, with no reason written:**
  - **The test is scored in the wrong metric.** `checks_and_probes.md` ("The stationary-relation test") and SPLIT-32 say both models "are scored by the task's metric". The time basis quotes "gap +0.0070 ± 0.0060 ROC AUC against a floor of 0.0040". The floor is 1% of 0.899 − 0.5, so the test ran under the screening's ROC AUC fallback, before the metric became log loss.
    - In log loss the floor would be about 1% of 0.187 − 0.133 ≈ 0.0005 (my arithmetic from the TP-4 figures, not measured).
    - The definition records exactly the kind of shift log loss sees and ROC AUC does not. The paper's 2010 model "systematically overestimated" 2013 risk. At the same features, observed/expected is 1.2-1.6 in 2010 against 0.7-1.0 in 2013.
    - A not-flat reading would send the walk to FORCED.periods, and with two periods to `L-FORCED.too-small`: retire, or keep on the curator's call. The leaf therefore depends on a test that has not been run in the task's metric.
    - The precedents quote their forced cost or test in the task's metric: eryhemato_squamous_disease in log loss (0.318 to 0.381), pricing_game_2016_french_fleet in deviance.
    - The rule also asks for a foundation model; the time basis says "no foundation model run".
  - **The time basis does not match how the same reading was written elsewhere.**
    - It says the test "reads flat" on one window. `splits.md` says a reading on fewer periods "is partial, never the verdict", and distribution_transformers (Andrej, 2026-11-18) wrote the same one-period situation as "inconclusive … as one period cannot be pooled".
    - Andrej's "no" is in a CC line but not in the time basis. heart_failure_followup_survival, aps_failure (Andrej, 2026-11-18) and deafness (Lennart, 2026-11-29) write "Not taken as stationary (<person>, <date>): <facts against>". Here the facts against are written but undated: the triage system changed (HAPT to DEPT), the albumin assay or calibration changed, and calibration shifted.
- **Verdict:** departs without a reason. The prompt follows.

**Drift and third exceptions**

- **Andrej's study or cohort flags.** pheo (2026-11-25, non-feature) and danish (2026-11-30, feature) went opposite ways, with a written distinguishing fact (USE-6). That is not drift.
- **Andrej's FORCED.reason calls.** aps, heart_failure, danish: the same outcome (forced tag kept) every time.
- **Third exception.** The only reason that has reached three or more cases is log loss from context over MET-5's fallback (five cases; prompt B).


**Prompt 1: the forced split's stationary-relation reading**

**Problem:**
- The stationary-relation test behind the forced split is scored in ROC AUC (gap +0.0070 ± 0.0060, floor 0.0040), but the task's metric has been log loss since 2026-11-30 (rule a). The rule scores both models by the task's metric, and eryhemato_squamous_disease and pricing_game_2016_french_fleet quote theirs that way.
- The calibration shift the definition records (the paper's 2010 model overestimated 2013 risk; observed/expected 1.2-1.6 against 0.7-1.0 at the same features) is what log loss sees and ROC AUC does not. A not-flat reading leads to `L-FORCED.too-small` (two periods cannot be held out with repeats) (rule b).
- The time basis calls the one-period reading "flat". distribution_transformers_at_cauca_department called the same situation "inconclusive", and the rule calls it "partial, never the verdict". The decision not to sign it off is in a CC line, not in the time basis. heart_failure_followup_survival, aps_failure and deafness_gene_carrier_hearing_loss write a dated "Not taken as stationary (<person>, <date>)" line (rule c).
- No foundation model was run, though the test asks for one.

**Options:**

| | Option | Pro | Con |
|---|---|---|---|
| a | Distinguishing fact (AI's best guess): the test ran under the screening's ROC AUC fallback before the metric changed, so this is a sequence gap, not a choice. Re-run `probe leak --stationary-relation` in log loss, with TabPFN v3.5 on GPU, then reword the time basis (inconclusive or not flat, and a "Not taken as stationary (Andrej, 2026-11-30)" line with the facts against) | the leaf rests on the task's metric, as the precedents' do; the reading is named as the one-period case was named before | a GPU run; may move the leaf |
| b | Treat it like distribution_transformers: write the one-period reading as inconclusive (partial), keep the forced tag and say that the log-loss test was not run | no rerun; consistent wording | the leaf stays untested under the metric that would most likely move it |
| c | Reopen the precedents: allow a stationarity reading in the source's or screening's metric when the declared metric changes later | no rerun here | weakens SPLIT-32 for every dataset whose metric changed after the test |
| d | Amend SPLIT-32 or the probe so that a metric change invalidates and re-runs the stationary test | the gap cannot recur | a rule change for a sequencing issue |

**Recommendation:** (a). If the log-loss reading is not flat, the issue that follows is SPLIT-16 / `L-FORCED.too-small`: keep on the curator's call or retire.

Rule (a): **SPLIT-32** (Should): the stationary-relation test scores the forward and the contemporaneous model by the task's metric, with LightGBM and one foundation model; a reading on fewer than three periods is partial. **MET-11** (Must): one origin per metric.

Rule (b): **SPLIT-8** (Must): a forced split ships only through the forced step. **SPLIT-16** (Must): a relation measured not flat is held out only by whole periods, else `Too Small`.

Rule (c): **SPLIT-8** (Must); the split tree's FORCED.reason: a person's answer, written in the time basis.


**Prompt 2: MET-5 against five decisions of log loss from context**

**Problem:**
- MET-5 says a paper that reports several metrics side by side has no unique original, and the definition should "declare the fallback" (rule d).
- Five decisions instead declare log loss from context, on the same reason: the source reports calibration next to the c statistic, and the decision acts on absolute risk. They are heart_disease and gusto_i_mi_mortality (Andrej 2026-11-25; Lennart confirmed heart_disease 2026-11-29), and danish_ed_triage_30day_mortality, nhamcs_ed_death_after_triage and pips2_clinician_survival_predictions (Andrej 2026-11-30) (rule e).
- That is the third exception of the same reason, and more, so an amendment is due.

**Options:**

| | Option | Pro | Con |
|---|---|---|---|
| a | Distinguishing fact (AI's best guess): the source scores calibration (Brier, calibration in the large, reliability) and the decision acts on absolute risk. Amend MET-5: such a source gets log loss from context (MET-11), with the source's c statistic named as the original | writes down what five decisions already do; the next clinical-risk dataset is decided the same way | a rule change to sign |
| b | Keep MET-5 as written and record each of the five as an exception | no rule change | five exceptions with one reason, which the principles say should become an amendment |
| c | Return the five to the `roc_auc` fallback | MET-5 as written | reverses a curator-confirmed decision (heart_disease) and loses the calibration the sources score |

**Recommendation:** (a). The one-line amendment cites the five cases, and their reasons name "the original is …" uniformly.


Rule (d): **MET-5** (Should): a paper's metric is the source's only when it is one deliberate choice; several side by side means the fallback.

Rule (e): **MET-11** (Must): `context` applies when the task makes one metric obvious, and the reason names the original. **MET-8**: strictly proper rules for probabilities.

</details>

<details><summary>Second round 2026-12-01: Advocate</summary>

**Advocate, opening brief: danish_ed_triage_30day_mortality (second round, 2026-12-01)**

My position is to ship after changes. On the evidence we have, no Must fails. Every real problem the panel found has a fix lower on the remedy ladder than retiring the dataset. Three limits apply to everything below:
- No rows were available (Dryad login), so I reproduced nothing myself. Every number comes from the reports, `claims.md` or the record.
- I concede the stale numbers, the wording that contradicts itself, and the repeat-presentation evidence. I also concede that the stationary-relation reading was taken in the wrong metric.
- I defend the four decisions themselves.

**1. The task is valid and worth benchmarking, and it does the job it replaces (P3, P4, P6).**
- **Claim:** this is a real decision-correction task that passes the checks that retired breast_cancer_prediction.
- **Evidence:**
  - The column auditor found "no leak among the shipped features": all 16 are recorded at or just after primary triage, and every post-triage column is a non-feature (LEAK-10).
  - The outcome comes from the Civil Registration System for every resident. The devil's advocate rated this sound, with no verification bias.
  - TP-4 (CC-15): log loss is 23-30.5% (LR) and 21.6-29% (LightGBM) below the triage-level rates, on 9 of 9 splits. The advocate's report calls this "the opposite of the retired case".
  - PROV-4: the record names no duplicate among the siblings.
- **Objection it answers:** O4 says the expert input is an algorithm over vitals and adds little (paper Table 2: +0.5 / +1.1 AUC).
- **Why it outranks the objection:**
  - USE-6 (Must) keeps an expert's assessment as an input, and TP-4 is the test for whether models beat it.
  - O4 asks how the PR's dataset family should be counted. It fails no rule.
  - The mildest fix is the one the devil's advocate proposes: add one sentence to `fit_reason`.
- **Against shipping 2013 only (O1 option c):** that halves the rows. It also gives up a pooling gain the record measured on every 2013 fold (log loss 0.1275 to 0.1120, 9 of 9). That figure is from the 10,865-row era and should be re-measured.

**2. Issue 2, log loss from context, stands. The devil's advocate and the precedent checker agree.**
- **Evidence:**
  - The claim auditor checked every quote verbatim: the Table 3 absolute bands, the paper's statement that AUC "cannot indicate failure to model calibration", and "systematically overestimated".
  - Five datasets were decided the same way: heart_disease (confirmed by Lennart on 2026-11-29), gusto_i_mi_mortality, nhamcs_ed_death_after_triage, pips2_clinician_survival_predictions and this one.
- **Rules:** MET-11 (Must) and MET-8. The tension row puts the source's metric first only when it "suits the decision". The paper itself says its AUC cannot see the band failure the decision acts on.
- **What I concede:** the claim auditor is right that every comparison in the paper is ranked on AUC, so the claim of "no unique original" is shaky.
- **The fix:** keep log loss and have the metric note name `roc_auc` as the original, overruled for calibration. MET-11's `context` origin covers an overruled source metric. This changes wording only.
- **Across datasets:** the MET-5 amendment, now due after five cases, goes to the knowledge skills. It is not an issue for this dataset.

**3. Issue 3, the forced random split, stands as a leaf. The test behind it needs re-wording now and a re-run once the rows are in.**
- **Evidence for the leaf:**
  - The split auditor and the precedent checker both walk the tree to `L-FORCED.random`.
  - The split auditor found that a "flat" reading and an "inconclusive" one reach the same branch.
- **What I concede:**
  - The reading was taken in ROC AUC, with LightGBM only, on 10,865 rows.
  - SPLIT-32 (Should) asks for the task's metric and a foundation model.
  - On one window, SPLIT-32 calls the reading "partial, never the verdict".
- **Why it should not fall now:** the devil's advocate withdrew his "could fall to `Too Small`".
  - The record's forward model (LR trained on 2010) scores Brier 3.38-3.40% on 2013.
  - His simulation gives 3.37% for a 1x intercept shift, and 3.48-3.64% for the 2-2.7x shifts that would read not flat.
  - The recorded Brier therefore fits about 3 floors with 2 SD of about 0.0018, which is flat or borderline.
  - The split auditor's 1-9 floors comes from O/E ratios at r = 1.2-1.6 and is an estimate. The Brier figure is measured.
- **The fix, mildest first:**
  - Now: reword the time basis as a partial or inconclusive reading. This follows distribution_transformers_at_cauca_department.
  - Now: add the dated line "Not taken as stationary (Andrej, 2026-11-30)" with the facts against. This follows heart_failure_followup_survival, aps_failure and deafness_gene_carrier_hearing_loss.
  - Once the rows are in: re-run in log loss with LightGBM and TabPFN v3.5.
- **SPLIT-16 (Must):** it applies only to a relation "measured not stationary". No such measurement exists, and the one measured proxy points the other way.

**4. Issue 1, `cohort_year` as a feature: the substance holds, and its encoding and support can be fixed.**
- **Evidence:**
  - The precedent checker found it "departs from pheochromocytoma with a stated reason; reasonable".
  - The distinguishing fact is (a): the department knows which triage system is in force. That is a legitimate input under USE-6 (Must).
  - The precedent checker also showed that pheo's cohort was recoverable too (0.71-0.73).
- **What I concede:**
  - The 0.963 recoverability does not set this case apart, and the note should stop citing it as if it did.
  - "Only DEPT is still in use at this hospital" (claim 33) is unsupported and should go.
  - O1 is plausible: Barfod's latest-admission rule enriches 2010 for death, so the year carries part of that selection too. The size, about 30% of the gap, is the devil's advocate's arithmetic with an assumed death rate for repeaters. It is not measured.
- **The fix, mildest first:**
  - (i) Name the selection in `fit_reason` and tag `Selection Bias`. This is O1's option (a), which the devil's advocate recommends.
  - (ii) Optionally use the devil's advocate's option C: a categorical `triage_system` (HAPT or DEPT). It carries the same information, deploys as DEPT, and stops a linear model extrapolating a numeric year. This is an encoding change at P7, not a reversal.
- **Why a non-feature is not required:**
  - The stake is small and the same either way: log loss 0.1328 vs 0.1346 (LR) and 0.1342 vs 0.1349 (LightGBM) (CC-15).
  - The cohort stays recoverable from albumin and CRP, so dropping the column removes only the label, not the information.

**5. Issue 4, the partial-panel rows: the decision holds on the rule's text, and the task summary must be rewritten to match it.**
- **Evidence:**
  - Partial rows die at the same rate: 4.9% vs 5.3% (2010) and 4.1% vs 4.0% (2013). The claim auditor checked this arithmetic.
  - The missingness pattern alone is weak (about 0.52-0.53).
  - Full-panel scores are unchanged (0.899 / 0.898), and log loss improves from 0.1322 to 0.1312 on 8 of 9 splits.
  - The precedent checker rates it "consistent": allstate and nhanes keep such rows, and mic is set apart because its blanks followed death.
- **Rule (against the USE-7 objection):** USE-7 (Must) drops "a row that lacks the input the prediction acts on", and its own case is "nobody corrects a forecast that does not exist". The input the prediction acts on is the triage level, and every kept row has one. USE-7's next sentence says "Missing values of the other inputs stay missing", and the blood tests are other inputs.
- **What I concede:**
  - USE-4 (Must) was never argued, and the panel never saw the change.
  - `use_case` and `question` still say the panel is back while `row` says "as far as taken". That text falls, and the fix is the rewrite.
  - The domain practitioner would drop the 959 rows with no panel at all, or justify keeping them.
- **The fix:** keep B and write down the USE-4 / USE-7 argument above. If Lennart reads USE-4 strictly, the fallback is the devil's advocate's option C: rows with at least one test (11,471 rows, 537 deaths). Under C the deposit-damaged 2013 rows that each miss one test stay in.

**6. Repeat presentations: the evidence was wrong, the verdict stands, and LEAK-9 needs one line.**
- **What I concede:**
  - Under Barfod's design, 2010 holds one row per patient, the latest admission. The 881 readmissions are therefore not evidence of repeats inside the file.
  - 2013 holds the repeats: about 11.7% of admissions, from Plesner Table 2 (claim auditor).
  - LEAK-9's later-rows check never covered this dataset.
  - `Entities: Recur` is missing from the record's tags.
- **Why the verdict stands:** LEAK-42 verdict 4 (not recoverable) still holds, because no id ships. The claim auditor and the column auditor both say so.
- **Evidence the channel is small:**
  - The nearest neighbour is never a near copy: the smallest scaled distance is 0.565.
  - Presumed repeat pairs die together at 6-12%, against 7.3% for random pairs.
  - About 95% of patients survive, so "alive later" adds little beyond the base rate.
- **The fix:**
  - Rewrite CC-14 and TS.row from the two cohort papers.
  - Add the protocol line LEAK-9 (Should) asks for.
  - Add the `Entities: Recur` tag.
  - Run the cross-cohort pair test and `probe later-rows` once the rows are in.
- **Open questions, not findings:** O2 (what `readmitted_30d` means), O5 (direct ED-to-ICU admissions) and the order of the 2010 file all need the rows. Under EV they stay questions until then.

**7. The remaining items are changes that need no decision.**
- All are P7 or writing problems, and none changes whether the dataset ships. Apply them now:
  - Restate the figures from the 10,865-row era and label each with its era: metric reason 0.897 / 0.898, the Outcome paragraph's 10,865 / 503, the Assessment's 26-28.5%.
  - Give the missingness signal as one number with its scope.
  - Document the 2013 sodium rounding in TS.changes and DEC-1.
  - In `fit_reason`, name the patients who were not admitted and the 2010 triage data that were copied by hand.
  - Under CLEAN-11 (Should), set the clearly impossible cells to missing: ages 112 and 113, respiratory rate 96, creatinine 5 and 7. I concede that "the ReadMEs give no correction" does not set this case apart.
- **Run once the rows are in:** the LEAK-13 beyond-the-features check for 2013 sodium (2013's whole-number effect is the stronger of the two cohorts).

**Judgment record**
- **Verdict:** ship after changes.
- **Validity:**
  - USE-6 and USE-7 hold. USE-4 holds under issue 4's reading, which still has to be written down.
  - USE-8: the text falls and is fixed by a rewrite.
  - LEAK-42: verdict 4 stands with corrected evidence. LEAK-9 needs a note.
  - SPLIT-8: the leaf `L-FORCED.random` holds. The SPLIT-32 reading is stale; reword it now and re-run it once the rows are in.
- **Value:** TP-4 holds by a wide margin. MET-11 holds, with the original to be named.
- **Quality:** CLEAN-11 is fixed by setting the impossible cells to missing. The sodium rounding is documented.
- **For the curator:**
  - Issue 1's encoding: keep the numeric year or switch to a categorical `triage_system`.
  - Issue 4: B with the written argument, or C.

</details>

<details><summary>Second round 2026-12-01: Critic</summary>

**Critic, opening brief: danish_ed_triage_30day_mortality (second round, 2026-12-01)**

**Position.** Do not ship it as defined. Ship after the changes below. Exclusion is not on the table: no Must fails in a way that cannot be fixed, and the devil's advocate withdrew his own "could fall to `Too Small`" (devils-advocate-overlooked.md: the recorded forward Brier of 3.38-3.40% fits a shift of about 1x the intercept, which would read flat or borderline in log loss). Nothing was re-measured this round because Dryad returns 401. Every number below is quoted from the report named next to it.

**1. The forced split rests on a reading taken in the wrong metric (P4; SPLIT-32 Should, which feeds SPLIT-8 Must).**
- Problem: the time basis says the stationary-relation test "reads flat": gap +0.0070 ± 0.0060 ROC AUC against a floor of 0.0040, LightGBM only, no foundation model, on the 10,865 rows from before issue 4. Since issue 2 the task's metric is log loss. SPLIT-32 scores the test "by the task's metric" with LightGBM and one foundation model. The claim auditor, split auditor, precedent checker and devil's advocate all report this independently.
- Effect: the definition records the shift that log loss sees and ROC AUC does not. The paper's 2010 model "systematically overestimated" 2013 risk, and observed/expected is 1.2-1.6 in 2010 against 0.7-1.0 in 2013. The leaf L-FORCED.random depends on a test that was never run in the declared metric. The time basis also calls a one-window reading "flat", while the rule calls it "partial, never the verdict" and distribution_transformers wrote the same case as "inconclusive". Andrej's "no" sits in a CC line, not in a dated "Not taken as stationary (Andrej, 2026-11-30)" line like heart_failure, aps_failure and deafness (precedent checker).
- Remedy (mildest):
  - Now: reword the time basis to say the reading was partial, taken in ROC AUC before the metric changed, and add the dated not-stationary line with its facts against (HAPT to DEPT, the albumin assay, the hospital closure).
  - When the rows are available: re-run the test in log loss with LightGBM and TabPFN v3.5 on the 12,430 rows. If it reads not flat, the curator takes the L-FORCED.too-small call.

**2. The row unit and the repeat evidence are wrong (P4/P3; LEAK-42 Must, USE-8 Must, LEAK-9 Should).**
- Problem: the cohort papers, read for the first time this round, contradict the notes.
  - 2010 keeps each patient's latest admission only. Barfod 2012: "Patients admitted more than once during the study period were only represented by the latest admission"; "6279 unique patients".
  - 2013 keeps every admission. Plesner 2015, Table 2: 5,302 unique patients in 6,005 admissions, so about 11.7% are repeats.
  - The LEAK-42 note's evidence (881 of 6,249 2010 rows readmitted within 30 days, and "the paper counts 6,279 patients") therefore points at the wrong cohort, and the 6,279 inference runs backwards. The claim auditor and column auditor reach this separately.
- Effect:
  - The repeats that the random split puts on both sides sit in 2013 and across the two cohorts, and now have a size.
  - 2010's "latest admission" rule selects rows on a later event: a patient who dies cannot come back. This plausibly inflates 2010's death rate. The devil's advocate estimates about 30% of the 5.24% vs 4.0% gap, an estimate and not a measurement.
  - A later row (in 2013, or a patient seen in both cohorts) tells that an earlier row survived. That channel was never probed, and the notes carry no LEAK-9 line.
  - `fit_reason` names only fast-track patients as missing, but both cohorts hold admitted patients only.
- Remedy (mildest):
  - Rewrite TS.row and the LEAK-42 note from the two cohort designs, citing Plesner's 11.7%. Verdict 4 can stay: there is no id.
  - Add the LEAK-9 later-rows line to the notes.
  - Add `Entities: Recur` to the record.
  - In `fit_reason`, name the 2010 latest-admission selection and the missing non-admitted patients.
  - With the rows: a 2013 pair test, a cross-cohort pair test, and the 2010 `readmitted_30d` direction test (column auditor, problem 2).

**3. Issue 4 moved the prediction point without walking the Must rules, and the text now contradicts itself (P3; USE-3 Must, USE-4 Must, USE-8 Must).**
- Problem: 959 added rows have no panel at all.
  - `row` says "the panel as far as it was taken".
  - `use_case` still says "once … the routine blood panel is back (about 15 minutes)", and `question` says "the routine blood panel taken at triage".
  - `fit_reason` does not mention the 959 rows.
  - Plesner defines 2013 inclusion as "referral to a bed and blood samples drawn in the ED" (column auditor), so the 2013 no-panel rows may fall outside the source's own population.
  - No panel member argued issue 4. The domain practitioner, seeing it fresh, would "drop the rows with no panel (or state why they stay)".
- Effect: the task mixes two moments: triage plus vitals, and triage plus panel. The use case only acts at the second.
- Remedy (mildest): fix the three texts now; that needs no decision. Then the curator weighs B (keep all, with a written USE-3/USE-4 argument) against C (rows with at least one test: 11,471 rows, 537 deaths, per the devil's advocate). I recommend C. I concede that USE-7 is arguable here, since the input being corrected, the triage level, exists on every row.

**4. `cohort_year` rests on weaker ground than its resolution says (P3; USE-3 Must, precedent rule).**
- Problem: of the three supports written into issue 1:
  - (a) It cites the flat reading that issue 3 declined to sign off, and that reading is in the wrong metric (point 1).
  - (b) "Recoverable at 0.963" does not set it apart from pheochromocytoma, whose cohort was recoverable too at 0.71-0.73 (precedent checker).
  - (c) "Names the triage system" is the one real distinguishing fact, but point 2 shows the year also carries 2010's selection, and Barfod reports hand-copied 2010 triage forms. Claim 33, "only DEPT is still in use at this hospital", is unsupported (claim auditor).
- Effect: as an `int64`, a deployment year (2026) lies far outside training, and a linear model extrapolates the 2010 to 2013 drop. Under random folds the gain is a period intercept that a later year lacks: LR log loss 0.1346 to 0.1328, LightGBM 0.1349 to 0.1342 (CC-15). The stake is small.
- Remedy (mildest): replace the year with a categorical `triage_system` ∈ {HAPT, DEPT}. It states exactly the fact Andrej wrote down and has no extrapolation. Alternatively make it a non-feature, as in pheochromocytoma. Either way, drop claim 33 and support (b) from the notes.

**5. The 2013 sodium rounding is undocumented and its residual group untested (P4; LEAK-13 Must).**
- Problem: the code runs `df["sodium"] = df["sodium"].round(0)` on both cohorts, but TS.changes and DEC-1 say "three converted 2010 tests". In 2013, whole-number sodium patients died at 7.3% against 3.1%, a ratio of 2.4, stronger than 2010's 1.9. The check that the group adds nothing beyond the features was run on 2010 rows only (claim auditor).
- Remedy (mildest): document the 2013 rounding in TS.changes and DEC-1 now. With the rows, run the mediator's 2010 test (flag or cross-fitted score, odds ratio) on the 2013 rows.

**6. Stale and conflicting numbers, and the original metric unnamed (EV, writing; MET-11 Must for naming the original).**
- Problem:
  - The metric reason quotes 0.897 / 0.898 ROC AUC and 0.218 / 0.132 log loss as if on the shipped splits. These are 10,865-row figures; CC-15 has LightGBM at 0.891 / 0.1342.
  - The missingness signal appears as 0.515, 0.516, 0.53, 0.534 and 0.562.
  - The format-alone score appears as 0.694 and 0.728.
  - The record's Outcome says 10,865 / 503, the Assessment's TP-4 says 26-28.5%, and Main points still recommends B for issue 1.
  - The paper compares every model by AUC, including its cross-validation, so "no unique original" is contested (claim auditor). MET-11 asks the notes to name the original outright, as gusto and nhamcs do.
- Remedy (mildest): label each figure with its era or re-measure it, give one missingness number with its scope, and write "the original is ROC AUC, overruled for calibration". Log loss itself stands; I do not contest issue 2.

**7. Impossible values kept "as published" (quality; CLEAN-11 Should). Not a reason to hold the dataset.**
- Problem: ages 112 and 113, respiratory rate 96, and creatinine 5 and 7 µmol/L are called impossible in the notes but kept, because "the ReadMEs give no correction". That reason does not set the case apart under CLEAN-11 (column auditor, problem 6).
- Remedy: set those cells to missing and keep the rows. Haemoglobin 15.0 and potassium 1.2 are only extreme and can stay.

**What I do not argue.** Log loss (issue 2) stands. Dropping the blue rows stands, and the sources are stronger than the notes say (Plesner: blue "were never admitted"). LEAK-10 non-features, outcome ascertainment, TP-4 (21.6-30.5% below the triage-level rates) and the 2013 "admitted" wording all stand. The devil's advocate's O4 (the triage input adds little, paper Table 2: +0.5 / +1.1 AUC) is a question for the family's purpose, not a defect, so I leave it out.

</details>

<details><summary>Second round 2026-12-01: Advocate rebuttal</summary>

**Advocate, rebuttal: danish_ed_triage_30day_mortality (second round, 2026-12-01)**

The critic and I disagree on less than our two briefs suggest. We both say ship after changes, with no exclusion. We both keep log loss, the blue-row drop, the LEAK-10 non-features and TP-4. Point by point:

**1. Forced split read in the wrong metric: I concede, and the leaf stays as long as the re-run is pending.**
- The critic's remedy matches my point 3:
  - Now, reword the time basis to say the reading was partial and taken in ROC AUC.
  - Now, add the dated line "Not taken as stationary (Andrej, 2026-11-30)" with the facts against it.
  - Once the rows are in, re-run in log loss with LightGBM and TabPFN v3.5.
- The critic adds the hospital closure to the facts against. The split auditor quotes the paper on the closure, and I accept it.
- What follows: this is a change to make now, not an issue. It becomes an issue only if the re-run reads not flat. Both of us cite the devil's advocate's withdrawal: the recorded forward Brier of 3.38-3.40% fits a shift of about 1x the intercept.

**2. Row unit and repeat evidence: I concede the whole remedy and correct one point.**
- I accept every part of the critic's remedy:
  - rewrite TS.row and the LEAK-42 note from Barfod's and Plesner's designs, with Plesner's 11.7%;
  - keep verdict 4;
  - add the LEAK-9 line and `Entities: Recur`;
  - name the 2010 latest-admission selection and the non-admitted patients in `fit_reason`;
  - run the three tests once the rows are in.
- The correction: the critic says the repeats "now have a size". That is true within 2013 only (703 of 6,005 admissions, Plesner Table 2). The cross-cohort share is unknown.
- The roughly 30% selection share is the devil's advocate's arithmetic, built on an assumed 1.5-3% death rate among repeaters. Under EV it stays a question until the 2010 `readmitted_30d` decile test is run.
- The evidence on hand puts the label channel at small: no near copy (0.565), and pairs die together at 6-12% against 7.3% for random pairs.

**3. Issue 4, partial-panel rows: I concede the text and dispute the recommendation for C.**
- I concede the text:
  - `use_case`, `question` and `fit_reason` must be rewritten to the shipped prediction point;
  - the USE-3/USE-4 argument must be written down.
- I also concede a new fact in C's favour: Plesner's inclusion rule ("blood samples drawn in the ED") suggests the 2013 rows with no panel may lie outside that study's population.
- The decision itself I dispute:
  - The critic concedes USE-7 (Must) holds for B: the triage level is present on every row, and "Missing values of the other inputs stay missing".
  - B rests on measurements:
    - the partial rows die at the same rate;
    - full-panel scores are unchanged (0.899 against 0.898);
    - log loss improves from 0.1322 to 0.1312 on 8 of 9 splits.
  - C rests on no measurement, and its cut-off is one we chose ourselves.
  - Precedent: allstate and nhanes keep such rows, and mic is set apart only because its blanks followed death. The precedent checker rates B "consistent".
- This is a weighing call that goes to the curator. My suggestion is B, plus a check once the rows are in: how many of the 959 empty-panel rows are 2013 rows. If those rows sit outside Plesner's population, drop the 2013 empty-panel rows only. That is the mildest form of C.

**4. `cohort_year`: I concede the supports and the encoding, and dispute the non-feature alternative.**
- I concede:
  - support (a) cites a reading that nobody signed off;
  - support (b) does not set this case apart from pheo (0.71-0.73);
  - claim 33 is unsupported;
  - the year also carries the 2010 selection and the hand-copied triage.
- I accept the critic's first remedy, a categorical `triage_system` ∈ {HAPT, DEPT}. It states the one real distinguishing fact and removes the extrapolation.
- I dispute the alternative, a non-feature as in pheo:
  - USE-6 (Must) keeps an input known at the prediction point, and the department knows which triage system is in force.
  - Dropping the column hides only the label. The cohort stays recoverable at 0.963.
  - The stake is 0.0018 (LR) and 0.0007 (LightGBM) in log loss (CC-15).

**5. 2013 sodium: I concede the documentation gap and dispute that a Must is open.**
- LEAK-13's fix is "write every row at the precision of the measured values". `df["sodium"].round(0)` on both cohorts does exactly that: after rounding, no 2013 row is recognisable by sodium's format.
- What remains is LEAK-13's "first measure how much the fix removes". That means running the mediator's 2010 test on the 2013 rows once they are in. The 2010 test was null: adjusted OR 1.15-1.19, CI 0.85-1.60.
- Both of us call for documenting the change in TS.changes and DEC-1 now. That is a change to make, not a validity failure.

**6. Stale numbers and naming the original metric: I concede.** This is the same remedy as my points 2 and 7. Label each figure with its era, give one missingness number with its scope, and write "the original is ROC AUC, overruled for calibration".

**7. Impossible values: I concede.** Set ages 112 and 113, respiratory rate 96, and creatinine 5 and 7 µmol/L to missing, and keep the rows. My opening brief conceded the same.

**Where this leaves the mediator.**
- **Changes to make now, no decision needed:**
  - 1: the time basis wording and the dated line;
  - 2: the notes, tags and `fit_reason`;
  - 3: the task-summary texts;
  - 4: drop claim 33 and support (b);
  - 5: the sodium documentation;
  - 6: the stale figures and the named original;
  - 7: the impossible cells.
- **Weighing calls for Lennart:**
  - Issue 4: B (implemented) or C. The cheap fact that would settle it is how many of the empty-panel rows are 2013 rows.
  - Issue 1's encoding: a categorical `triage_system`, which the critic and I both accept, or a non-feature, which I oppose under USE-6.
- **Needs the rows:** the log-loss stationary test, the pair tests, the `readmitted_30d` direction, and LEAK-13 on the 2013 rows.

No new points: the only new fact used here, LEAK-13's wording, I read from `leak_checks.md` to answer critic point 5.

</details>

<details><summary>Second round 2026-12-01: Critic rebuttal</summary>

**Critic, rebuttal: danish_ed_triage_30day_mortality (second round, 2026-12-01)**

The advocate concedes most of my brief. On remedies we disagree on two things only: whether the year's re-encoding is optional (issue 1), and whether the no-panel rows need more than a written argument (issue 4). On evidence, I dispute two of his supporting claims (points 3 and 6). No new points.

**1. Valid task, TP-4, O4, no 2013-only cut: concede.** I did not argue O4 or a 2013-only dataset. TP-4 at 21.6-30.5% below the triage-level rates (CC-15) holds.

**2. Log loss stands, with `roc_auc` named as the original: concede.** This matches my point 6. The MET-5 amendment belongs in the knowledge skills.

**3. Forced split: concede the remedy, dispute one claim.**
- We agree on the fixes. Now: reword the time basis as a partial reading and add the dated "Not taken as stationary (Andrej, 2026-11-30)" line. Once the rows are in: re-run in log loss with TabPFN v3.5. SPLIT-16 is not triggered, since nothing has been measured not flat.
- The claim I dispute is that "the one measured proxy points the other way". The forward Brier of 3.38-3.40% is a measurement, but it only becomes a flat log-loss reading through the devil's advocate's simulation, with no contemporaneous comparator. It was also measured on the paper's inputs with LR, not on the shipped features.
- Another measurement points the opposite way. Training rows from a test row's own period add +0.012 ROC AUC (SE 0.001, 9 of 9 splits; probe 23, in the time basis). The split auditor flags this as possibly contradicting "flat" already.
- The evidence is therefore split, not one-sided. That is the reason the reading must be written as inconclusive and not flat, and it is why the re-run is required before anyone signs off. SPLIT-32 (Should), read through SPLIT-8 (Must), settles this.

**4. `cohort_year`: partly concede, dispute "optional".**
- I concede that a non-feature is not required. Dropping the column removes only the label, because albumin and CRP recover the cohort.
- I dispute calling the categorical `triage_system` optional:
  - The advocate's own surviving support for keeping the column is "names the triage system" (USE-6). The `int64` column does not say that. It says a year, and a deployed model sees 2026, outside the training range.
  - With the 0.963 recoverability figure and claim 33 withdrawn, and the 2010 selection conceded, the categorical is the one encoding consistent with the reason that was written down.
  - It is a definition fix at the bottom of the remedy ladder, not a reversal of the decision.
- I ask for it as a change, together with his fix (i): name the selection in `fit_reason` and tag `Selection Bias`.

**5. Partial-panel rows: concede USE-7, keep one fact that is not yet answered.**
- I conceded USE-7 in my opening brief, and his reading of USE-4 is defensible: USE-4 is aimed at features from a later stage, not at rows from an earlier one.
- His argument does not answer one fact. Plesner defines 2013 inclusion as "referral to a bed and blood samples drawn in the ED" (column auditor, problem 5). That makes the 2013 no-panel rows a contradiction with the source's own population, which is a P5 question, not only a question of where the prediction point sits.
- Option B needs that contradiction explained in the written argument, or option C applies.
- His claim that C "keeps the deposit-damaged rows" is a hypothesis. The 222 rows missing exactly one test include 2010 rows (devils-advocate.md, row 23).
- The text rewrite of `use_case`, `question` and `fit_reason` is agreed. USE-3 and USE-8 (both Must) require it.

**6. Repeat presentations: concede the fix, dispute "the channel is small".**
- The evidence he cites does not support "small":
  - The 0.565 nearest-neighbour distance and the 6-12% pair co-death were measured within a cohort only, on 10,865 rows.
  - No cross-cohort pair, and no `probe later-rows` run, was ever tested (devils-advocate-overlooked.md, O3).
  - "About 95% survive" is a base rate, not a test. A later row tells a model that the earlier row certainly survived, which is more than the base rate does.
- "Small" is untested (EV: a question, not a finding). That does not change the remedy: the LEAK-9 line, the `Entities: Recur` tag, the rewrite of CC-14 and TS.row, and the pair tests once the rows are in.

**7. No-decision changes: concede, one correction.**
- The 2013 sodium item is not P7. It falls under LEAK-13 (Must). Documenting it now is a writing fix, but the check that the whole-number group adds nothing beyond the features on 2013 rows is the measurement that rule asks for. It must run when the rows are in, and the definition should name it as open until then.
- I concede the CLEAN-11 cells and the stale figures as he lists them.

**Net.** We agree on ship after changes, with no exclusion. What is left for the curator:
- Issue 1: keep the numeric year, or switch to the categorical `triage_system`. I ask for the categorical.
- Issue 4: B with a written argument that also explains Plesner's blood-drawn inclusion, or C.
- The stationary-relation reading must be written as inconclusive until the log-loss re-run.

</details>
