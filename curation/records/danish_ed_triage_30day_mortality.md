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

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes (mediator); disputed: USE-3 (`cohort_year`, a period death rate that random folds reward), MET-1 against MET-5 (log loss from context or the ROC AUC fallback); for the curator: issues 1-3. Applied without a decision: the rounding cites LEAK-13, with the unconverted 2010 group's null result (recognisable at ROC AUC 0.72-0.75, adds nothing to predicting death beyond the features on 9 shipped splits); three numbers corrected (red is 3.0% of the kept 2010 rows, not 5.1%; the 2013 haemoglobin heap at 10.0 mmol/L is a change of reporting resolution with 23 rows above, not a cap; unconverted rows died at 8.4% against 4.5%, not 9.0% against 4.4%); `fit_reason` names the proxy target and the untested calibration shift between periods; LEAK-42 verdict 4 (not recoverable) with its evidence; the TP-4 log-loss figures (26-28.5% below each triage level's death rate, 9 of 9 splits); six impossible cells kept as published and the CRP unit typo noted; `Time: Dated` and `Dated Event Log` (SPLIT-34), time basis and split note reworded, the split unchanged; dataset check 0 errors, 0 warnings. Priority 3: gap 0, use case 0, source +, shape +, risk 0 (use case 0: the paper names the triage decision, but the fit is approximate, a proxy target and a split that cannot test a later period; risk 0: no leak, the open issues are a feature, the metric and a sign-off, all recommended to ship).

## Review

**Outcome:** added. 10,865 presentations to the emergency department of Nordsjaelland University Hospital in two cohorts (22 Sep 2009 - 28 Feb 2010, 4 Sep - 13 Dec 2013; Kristensen et al. 2017, Dryad, CC0) with 30-day death from the civil registry (503, 4.6%), from the nurse's triage level, age, sex, four vital signs, the eight-test routine blood panel and the cohort's year; random 3 x 3 folds stratified by the outcome, tagged forced from temporal (L-FORCED.random); the AI recommends shipping it; the panel's note and record fixes are applied, the two changes issues 1 and 2 recommend are not. Verdict: ship after changes. Validity: SEL holds (CC0, a real prospective cohort); USE-1 holds (approximate fit); USE-5 holds (registry death for every resident), the proxy target now named in `fit_reason` (USE-8); LEAK-10 triggered, fixed (stay, intensive care and readmission are non-features); LEAK-13 triggered, fixed (2010 potassium and creatinine and all sodium rounded to the laboratory's resolution), and the unconverted 2010 group that stays recognisable adds nothing to predicting death (the mediator's test on the 2010 rows of the nine splits); LEAK-42 verdict 4, not recoverable (no patient id; no copies, repeat pairs do not die together); SPLIT-36 reaches L-FORCED.random with `ForcedIIDFromTemporal`; SPLIT-34 `Time: Dated` and `Dated Event Log` set on the record (two dated cohort files). Value: TP-4 holds on log loss (26-28.5% below each triage level's own death rate, 9 of 9 splits); TP-11 holds (the source split reproduces the paper: logistic regression ROC AUC 0.900 against 0.908, Brier score 3.40% against 3.40%); not too small (smallest test class 167). Quality: CLEAN-11, six impossible cells kept as published with a note; three wrong numbers in the notes and record corrected (the red share, the unconverted rows' death rates, the haemoglobin heap). Weighed: source +, use case +, size 0, two periods -. For the curator: issue 1 (`cohort_year` a feature or not), issue 2 (the metric) and issue 3 (the forced split's two questions for a person).

**Main points:** Make `cohort_year` a non-feature (issue 1, recommended), declare log loss from context instead of the ROC AUC fallback (issue 2, recommended), and confirm that nobody signs off the flat reading of the forced split and that its risk is accepted (issue 3, recommended no and no); add the 1,565 partial-panel patients (issue 4, recommended, medium confidence).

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

**Review panel:** ship after changes (mediator). Claim audit: 27 claims, 22 hold, 3 refuted (numbers, corrected), 2 untested (the recognisable unconverted 2010 group, then tested by the mediator and found to add nothing; repeat presenters, untestable without an id). Blind review: include with changes; main concerns the missing 2013 rows, the cohorts' different measurement and the source's own split. Task gamer: not gameable beyond `cohort_year` (+0.005 ROC AUC). Debate: agreed on the task, the forced random split and every note fix; disputed: USE-3 (`cohort_year`, issue 1) and MET-1 against MET-5 (the metric, issue 2); for a person: SPLIT-8 (issue 3). Numbers corrected after the reports below were written: red is 3.0% of the kept 2010 rows, not 5.1% (the split audit still quotes 5.1%); the unconverted 2010 rows died at 8.4% against 4.5%, not 9.0% against 4.4%; the 2013 haemoglobin value 10.0 is a heap of a reporting-resolution change, not a cap.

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
