---
unique_name: ed_uti_urine_culture_prediction
name: Predicting urinary tract infections in the emergency department with machine learning (Taylor et al. 2018), minimal dataset S1 File
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Clinical Study
original_source: Other
year: '2018'
collection_period: Mar 2013 - May 2016
domain: medical & healthcare
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1371/journal.pone.0194085
- https://api.figshare.com/v2/articles/5959417
- https://ndownloader.figshare.com/files/10679215
v2_path: datasets/_dev/tabarena-v0pt2/ed_uti_urine_culture_prediction/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: re-screened as a clinical decision correction task, a positive urine culture with the ED provider's UTI diagnosis as an input; models beat the diagnosis's own rates by a third on log loss and rank visits well inside each diagnosis group, but the gain rests mostly on the urinalysis the provider also had, and vitals and labs may postdate the diagnosis.
- Source: Taylor, Moore, Cheung and Brandt, PLOS ONE 13(3):e0194085, 2018 (PMC5841824), S1 File on figshare (article 5959417, CC BY 4.0): one row per visit, 220 columns, no visit date and no ED or site column (header read 2026-11-30); `ID`, `PATID`, target `UCX_abnormal`, `UTI_diag`, `abx`, `abxUTI`, `alt_diag`, `dispo`, `disposition`, `split`. Cohort (Methods): "all visits for adult patients (≥18 years) who had a urine culture obtained during their ED visit" "who had symptoms potentially attributable to a UTI", four EDs, March 2013 to May 2016: 80,387 visits of 55,365 patients (of 560,515 ED visits), 18,284 positive cultures. Target: ">10^4 colony forming units (CFU)/high powered field (HPF)" (Methods) but "Our choice of 10^4 cfu/mL is a middle ground" (Limitations).
- Assessment as input: `UTI_diag`, the provider's UTI diagnosis from the ED diagnosis codes (the codes in the paper's S2 Table): No 63,221 visits (16.9% positive), Yes 17,166 (44.1%). The paper uses it as the comparator: "provider documentation of UTI diagnosis" had sensitivity 41.3% and specificity 84.7%; at matched sensitivity XGBoost raised specificity by 33 points. It excluded ED medications and diagnosis from its predictors "to avoid the influence of provider knowledge".
- Use case: at ED disposition, with the culture pending (it returns after 24-48 hours), a model refines the provider's UTI diagnosis from the same visit's data, to flag missed infections and unneeded antibiotics (USE-6: the diagnosis is the provider's call, made before the culture result); fit approximate: the cohort exists because the provider ordered a culture, so the task holds for cultured symptomatic visits only; vitals come as First/Last/Max/Mean and labs "until the time of admission or discharge", so some may postdate the diagnosis. Collection: visits over 2013-2016, dates removed (`Time: Lost`); the culture result arrives after a varying delay; patients recur (1.45 visits each); type `Clinical Study`.
- Split: leaf L-PLACE.units (Grouped, `UnseenGroup` on the patient, the other ED untested) because the use case meets another health system's patients (CLI.meets), the file names no ED (PLACE.several: no) and patients have several visits (PLACE.units); open: the same EDs' later visits instead (CLI.dated: no date; ORDER.order: whether `ID` follows arrival, unchecked), and the paper's random 80/20 `split` column, which ignores the patient.
- Siblings and duplicates: as in the block of 2026-10-31 (`acute_inflammations`, `southern_denmark_hospital_uti`, `amr_uti_antibiotic_resistance`: other tasks or cohorts, PROV-7); this run's correction tasks `nhamcs_ed_death_after_triage`, `cbis_ddsm`; `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30), the precedent where no model beat the read's category rates on log loss. External collections: none found.
- Better data: none found with both a clinician's decision and a culture result for every case (data scout of 2026-11-30): the ARMD culture datasets on Dryad (Stanford, UTSW, ECU; about 240k-280k patients each) carry culture results but no column for the clinician's diagnosis or treatment; MIMIC-IV-ED with MIMIC-IV microbiology (credentialed) could be linked by patient and time, a task to build; PhysioNet AMR-UTI is `amr_uti_antibiotic_resistance`, another task.
- Papers and pages: the PLOS ONE paper (Methods, Tables 5-6; XGBoost AUC 0.904 full, 0.877 reduced).
- Metric: ROC AUC, the paper's ranked criterion (MET-5); log loss also reported, as the test of whether models beat the diagnosis's rates (TP-4); inputs: `PATID` as the group, which ships.
- Evidence (one-off test, 2026-11-30): a baseline that predicts each diagnosis group's training-fold positive rate against logistic regression, LightGBM and a random forest, 3 folds x 5 repeats grouped by patient, paired per fold. Log loss 31-37% below the diagnosis rates, on all 15 folds; ROC AUC 0.89-0.90 against 0.63; within the group 0.86-0.87 (no diagnosis) and 0.89-0.90 (diagnosis). With the diagnosis crossed with the ED antibiotic (four levels) as the baseline: 30-36%. Dropped as copies of the decision or after it: `abx`, `abxUTI` ("UTI diagnosis or antibiotics"), `alt_diag`, `dispo`, `disposition`, and the outpatient classes ANTIBIOTICS, ANTIINFECTIVES and ANTIINFECTIVES_MISCELLANEOUS (ANTIBIOTICS is Yes in 44-49% of visits with ED antibiotics against 0.7-2.8% without, likely this visit's prescription); dropping all 48 medication columns leaves the gain at 37.4%.
- Risks for /add-dataset: vitals (Last, Max, Mean) and labs up to disposition may follow the diagnosis: keep First values only or check the gain without the rest (LEAK-10, USE-3); the decision to culture selects the cohort (`Selection Bias` to weigh; the label exists only for cultured visits); most of the gain is the urinalysis, known to the provider, so say how much it carries; the threshold unit (CFU/HPF against cfu/mL) to settle from the paper or the authors (USE-5); the diagnosis columns and outpatient anti-infectives above go; `PATID`, `ID` and `split` are no features (LEAK-33).
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case + (the paper names the provider's diagnosis as the comparator and the treatment decision), source + (peer-reviewed paper, data in its supplement, CC BY 4.0), shape + (80,387 visits, 200+ mixed columns, patient groups), risk - (post-diagnosis vitals and labs, culture-selected cohort).

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: 80,387 adult ED visits with a urine culture from four EDs of one US health system, a measured target, features known in the ED and the full minimal dataset in the paper's supplement; the ED diagnosis and treatment columns that ship with it have to go.
- Source: Taylor, Moore, Cheung and Brandt, "Predicting urinary tract infections in the emergency department with machine learning", PLOS ONE 13(3):e0194085, 2018 (doi:10.1371/journal.pone.0194085); S1 File, the minimal de-identified dataset (CSV, 85.7 MB on figshare, https://ndownloader.figshare.com/files/10679215). Data availability: "All relevant data are within the paper and its Supporting Information files." As published: 80,387 visits of 55,365 patients, March 2013 to May 2016, adults with a urine culture and symptoms that may be due to UTI; 220 columns (header read from a preview): `ID`, `PATID`, target `UCX_abnormal`, urinalysis (`ua_*`), symptom and exam flags, `chief_complaint`, demographics, `arrival` (mode), vitals (`Temp_First` to `GCS_Last`), labs, past history groups, outpatient medication classes, and `disposition`, `abx`, `dispo`, `UTI_diag`, `split`, `abxUTI`, `alt_diag`. Target: "The primary outcome for all analyses was the presence of a positive urine culture" (above 10^4 CFU; "Mixed flora results were only considered positive if there was the presence of Escherichia coli").
- Use case: the ED clinician, before admission or discharge and while the culture is pending, decides whether to diagnose and treat a UTI (the paper compares the models with the clinicians' diagnosis); fit direct: "Only data available during the ED visit until the time of admission or discharge were used as prediction variables"; regime grouped by patient (`PATID` ships, 1.45 visits per patient, no visit date); the paper split visits at random, 80/20.
- Siblings and duplicates: `acute_inflammations` (`TBD -> 2nd Tier`, 120 rows, likely generated, the record this was found for); `southern_denmark_hospital_uti` (infection during a hospital admission, Danish region) and `amr_uti_antibiotic_resistance` (resistance of a positive culture, MGH and BWH): other tasks and cohorts (PROV-7); `nigeria_febrile_disease_diagnosis` names UTI among other diagnoses. External collections: none found.
- Better data: found as better data for `acute_inflammations` (the data-scouting run of 2026-10-30/31); no further search.
- Papers and pages: the PLOS ONE paper (Methods; Results: XGBoost AUC 0.904 with all variables, 0.877 with the reduced set of 10).
- Metric: ROC AUC, by which the paper compares and ranks its models (Abstract, Results), with sensitivity, specificity and likelihood ratios at a chosen cut-off beside it; a deliberate choice (MET-5); inputs none.
- Risks for /add-dataset: drop the post-decision columns `UTI_diag`, `alt_diag`, `abxUTI`, `abx`, `disposition` and `dispo` (the paper excluded ED medications and the ED diagnosis from its predictors; LEAK-10), the paper's `split`, and `PATID` as a feature (LEAK-33); the vitals look coded (small integers in `Temp_First` in the preview): read the S1 codebook before use (LEAK-2); repeat visits per patient (SPLIT-26); the cohort is visits with a culture sent, which is how the label exists (no `Selection Bias` marker).
- Priority: gap 0 (medical and binary are not thin), use case + (the ED diagnosis named by the paper, direct fit), source + (peer-reviewed paper with the data in its supplement), shape + (80k visits, 200+ mixed features, patient groups), risk - (diagnosis and treatment columns in the release).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `acute_inflammations`.
- as published: Adult ED visits: 80,387 visits of 55,365 patients (from 560,515 ED visits), four EDs of one US health system, March 2013 to May 2016; S1 File.csv is 85.7 MB (figshare file listing); column count not ...; target: Positive urine culture (the gold standard for UTI), binary; the paper also compares the models with the ED provider's UTI diagnosis; access: open.
- Why: The task acute_inflammations stands for (presumptive diagnosis of a urinary tract inflammation from symptoms and simple findings) with a measured label instead of the rule-like, likely generated one; features of the same kind (symptoms, temperature and vitals, urinalysis and dipstick, history) known in the ED before ...
- Adds: Real, traceable patient data instead of a suspected generated table (the record's AHDS and Trivial markers); 80,387 visits against 120 rows; a culture label; data paper states all data are in the supplement

**Assessment (AI, 2026-11-30):** collection facts corrected while adding the dataset: `Time: Lost` to `Time: Inferred`, `Non-IID (Grouped)` to `Non-IID (Temporal)`, `required_split` Grouped to Temporal (NON-IID).
- The file is in time order inside each `split` block (rows 1-64,310 training, 64,311-80,387 validation): lab reporting changes fall at the same relative position in both blocks (urobilinogen 76% to 1% not reported at 4-6%, the absolute lymphocyte count from always to 22% not reported at 4-6%, the bacteria level "none" appears at 20%), the share with a past UTI diagnosis grows from 2.5% to 7.5% as the health record fills, and the two blocks' profiles over 40 bins correlate at 0.96. No date in the release checks it (SPLIT-22).
- `PATID` does not identify patients: it rises with the row number, and visits sharing one differ in gender (agreement in 46% of multi-visit PATIDs), race (29%) and age (median span 30 years). `Entities: Recur` stays (the paper's 55,365 patients), but no key exists, so the grouped split by patient is impossible; the definition uses windows on the rebuilt order (L-ORDER.windows).

CC (2026-11-30, Andrej): the rebuilt visit order is accepted as time (review issue 3, option A); the metric stays ROC AUC from the source (issue 5, option A); `Selection Bias` added for the cultured cohort (issue 6, option B).

CC (2026-11-30, Andrej): the declared horizon (nine windows of 3,200 visits on the rebuilt visit order) is checked and kept.

CC (2026-12-01, Andrej): the provider's UTI diagnosis is no input; the task predicts the culture at the urinalysis result, the paper's task (review issue 2, option B).

CC (2026-12-01, Andrej): the 45 outpatient medication classes stay with the note (review issue 4, option A); issues that weigh realism against leak risk name the trade-off (G, in the writing guide).

CC (2026-12-01, Andrej): the dataset goes forward with the 26% cut and the `Data Quality Issue` marker: the early extraction defect is confined to the cut period, cannot be exploited and costs at most 3% of the signal (review issue 1, option D).

CC (2026-12-01, Andrej): the declared split (nine windows of 3,200 visits on the rebuilt visit order) is checked and kept.

CC (2026-12-01, Andrej): the declared metric (ROC AUC from the source) is checked and kept.

CC (2026-12-01, Andrej): verdict ship; every review issue resolved.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: USE-7 (cut the early rows at 26% of each block, where the culture labels are incomplete, or only at 15.7%, where the coded diagnosis copies the antibiotic column), USE-6 (keep the provider's UTI diagnosis as an input though the paper and the 2_month precedent set it aside as a comparator; it adds nothing to the score and its coding shifts inside the test period), SPLIT-22 (the rebuilt order; the ICD-9 to ICD-10 dated check agrees, change points at 0.731 and 0.736 of the two blocks); for the curator: issues 1-6, H. Applied without a decision: `splits_comment` (seven-week windows, the reason for walking back from the newest, the 200-visit gap measured at -0.0003 ROC AUC, what would overturn the order, the dated check); notes lead the row cut with the model-free nitrite step and record the residual undercount (observed/expected 0.94-0.95 at 26-32%), the coding step of `UTI_diag`, the unfitted urinalysis rules of TP-4 (best 0.747, ranked 0.815, LightGBM 0.887, ahead in all nine windows), the paper's 0.904 as not like for like (TP-11), "Potential leak, kept on purpose" notes for the authors' all-visit k-means codes (LEAK-30) and the 45 outpatient medication classes (LEAK-10), the duplicate rule cited as LEAK-18/LEAK-16 with 113 sets and Table 3's 6,719; `ua_nitrite` "other" set to missing (CLEAN-14) and the 724 failed-join visits noted (CLEAN-10); `fit_reason` names the culture as a stand-in for a treatable UTI, the ambiguous threshold unit and the missing collection method, pregnancy and earlier cultures (USE-5); record: the culture delay stated as 24-48 hours. Priority 2: gap 0, use case 0, source +, shape +, risk - (use case 0: the correction framing is ours, the paper uses the diagnosis only as its comparator, fit approximate; risk -: the 15.7-26% label cut has no precedent, the order is rebuilt without a date, and the coded diagnosis shifts inside the test windows).

CC (2026-12-01, Lennart): `Selection Bias` removed: the culture selection is how the label exists, selection.md "No marker when" (review issue 7, B); changes Andrej's decision of 2026-11-30 on issue 6.

CC (2026-12-01, Lennart): `Data Quality Issue` removed: the early rows are located by position and cut (LEAK-25, recovered), so the shipped rows carry no damage; the 26% cut stays, and that the defect sits in the authors' analysis data goes into the comparison with the paper (review issue 8, B); changes Andrej's decision of 2026-12-01 on issue 1 (the marker only).

CC (2026-12-01, Lennart): `ams` ships as a present-only flag, "1" against "not documented" (review issue 9, C). Merging the documented "0" with not reported loses nothing the source records reliably (CLEAN-14): the "0" stops being recorded at 0.84-0.86 of both blocks while "1" stays at 5-6% of visits and "not reported" rises from 0.87 to 0.95, so after the step an absent finding is recorded as not reported; before it the "0" marks only 5-6% of visits, at a culture-positive rate (22.8%) close to not reported (27.4%); and the recoded flag scores no worse on the nine windows (ROC AUC 0.8874 against 0.8868, log loss 0.3630 against 0.3634).

CC (2026-12-01, Lennart): the agreed corrections of review issue 10 applied (B), each row checked against issues 7-9: rows 1-3 and 5-11 in the definition (row 2 without the marker), row 4 in this record and the PR body; row 12 (an ARMD candidate record) is left to the main session.

**Assessment (AI, 2026-12-01):** second-round marks applied (issues 7-10). Since issue 2 the dataset is the paper's urinalysis-to-culture task (the prediction point is the urinalysis result, `UTI_diag` no input), so it does not count toward the clinical decision correction gap (issue 10, row 4); the dated screening lines above keep their framing as history. Measured on the definition after the changes (shipped rows unchanged at 57,861): `ams` "1" 3,563, "not documented" 54,298 (the documented "0" merged); missing race 725 to 1,576, ethnicity to 1,000, marital status to 802, employment to 806 ("Unknown" and "Patient Refused" to missing). `dataset check`: 0 errors, 0 warnings, 1 info (`splits_feature_rare_rate_shift`, as before). Leak probe: all features 0.888 (0.887 before), no exact copies across the split, no censoring at the release end, nothing new. Task probe (5 of 9 windows): LightGBM ROC AUC 0.889 (skill +0.778), linear 0.878, single feature 0.795, beats the dummy on every split; flags none. Not built: the `ams` and registration changes need a rebuild on the curator's ask.

## Review

**Outcome:** added. Second round (2026-12-01): Lennart removed the `Selection Bias` and `Data Quality Issue` markers, made `ams` a present-only flag and applied the agreed corrections; nothing is open. 57,861 adult ED visits with a urine culture at four EDs of one US health system (Taylor et al. 2018, PLOS ONE, CC BY 4.0), predicting a positive culture (27.5%) at the urinalysis result from the urinalysis, symptoms, exam, vitals and labs as the authors' five-level codes, past diagnoses and outpatient medication classes; nine windows of 3,200 visits on a visit order rebuilt from the file, ROC AUC, the paper's metric. The AI recommends shipping it. The definition has the 26% row cut (issue 1), the three dropped medication classes, `ua_nitrite` "other" as missing and the panel's note fixes; `UTI_diag` was dropped (issue 2, B) and `Selection Bias` added (issue 6, B) on the curator's decisions. Second round (2026-12-01): issues 7 to 10 are open. Verdict: ship after changes. Validity: the selection rules hold; USE-1 holds with an approximate fit (the order is rebuilt, the vitals' reading is unknown, a positive culture stands in for a UTI needing treatment and the threshold's unit is ambiguous); USE-6 holds either way and the framing is the curator's (issue 2); USE-7 triggered and fixed (in the first 15.7% of each block the diagnosis copies the antibiotic column, and up to 26% the culture labels are incomplete; the cut is the curator's, issue 1); LEAK-10 triggered and fixed (three outpatient anti-infective classes dropped as this visit's prescription; the other 45 kept with a note, issue 4); LEAK-30 kept with a note (the authors' k-means codes over all visits); LEAK-33 holds (`ID`, `PATID`, `split` dropped; `PATID` keys no patient); SPLIT-22 holds (`Time: Inferred`; the dated check agrees and cannot prove, issue 3); SPLIT-10 holds (no gap). Value: TP-4 not trivial (the best yes/no urinalysis rule 0.747, an unfitted ranked score 0.815, LightGBM 0.887, ahead in all nine windows); MET-5 ROC AUC (issue 5). Quality: CLEAN-14 (`ua_nitrite` "other" to missing, 106 shipped visits) and CLEAN-10 (724 visits with every registration field missing, noted) fixed. Weighed: real health-record data, CC BY 4.0 and 57,861 rows a plus; the rebuilt order and the unkeyable patients a minus. For the curator: the row cut (issue 1), the diagnosis as input (issue 2), the rebuilt order (issue 3), the medication classes (issue 4), the metric (issue 5), the `Selection Bias` marker (issue 6) and the horizon (H); none of them changes the score by more than about 0.002 ROC AUC except the row cut, which changes the rows.

**Main points:** Drop the first 26% or only the first 15.7% of each block (issue 1); keep the provider's diagnosis as an input or ship the paper's task without it (issue 2); accept the rebuilt order (issue 3); keep the 45 outpatient medication classes with a note or drop them (issue 4); keep ROC AUC (issue 5); add `Selection Bias` (issue 6); sign off seven-week windows (H). Second round (2026-12-01, for Lennart): issues 7 to 10 (`Selection Bias` marker, `Data Quality Issue` marker, `ams` recording change, agreed corrections).

**Horizon:**

* **Verdict:** keep 3,200-visit windows, nine of them, no gap (medium confidence): no source states a refit cadence or a horizon, so the length is ours[^h12]; the culture returns in 24-48 hours, far inside a window.
* **Length:** 3,200 visits, about seven weeks at about 2,000 kept visits a month (the order counts visits, not days); the length stands for an assumed refit cadence of the health system, which the paper does not give (it says only that other institutions would "build their own models").
* **Gap:** none: the culture is final in 24-48 hours (paper, Introduction), about 130 visits, under 5% of a window, and the outcome horizon is fixed; a 200-visit gap (about three days) changes the ROC AUC by -0.0003 on average (at most 0.0013 in a window).
* **Time frame:** the source's March 2013 to May 2016; the 50% training floor confines the nine windows to the newest 28,800 visits, about 14 months (about March 2015 to May 2016), every season once; training sides 50.2% to 94.5% of the rows, 872 to 974 positive cultures per window. The coded diagnosis changes inside these windows (issue 2), which the health system's own data would also do.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | 1,600 visits, about 3.5 weeks | windows of 1,600 | 18 windows of 1,600 (about 450 positives each), or 9 covering about 7 months | closer to a monthly refit | half the positives per window; nine of them cover only half the seasons |
  | B | 3,200 visits, about 7 weeks (implemented) | windows of 3,200 | 9 windows of 3,200 (872-974 positives each), about 14 months | every season once; nine windows as a random split of this size gets | no source states the cadence |
  | C | 6,400 visits, about 3 months | windows of 6,400 | 4 windows of 6,400 (about 1,800 positives each) | a quarterly refit | fewer windows than the protocol's nine |
  | D | 9,600 visits, about 5 months | windows of 9,600 | 3 windows of 9,600 (about 2,700 positives each) | a slow refit; large windows | three windows only |
  | E | Random 3 x 3 folds | forced IID | 9 folds of about 19,300 | ROC AUC 0.889 against 0.888 | not allowed while an order exists; hides the step forward (training on later visits gains about 0.005) |

* **Recommendation:** B: no source names a cadence; seven weeks keep nine windows of about 900 positives each over every season, and the label delay is far shorter than a window. **Decision:** A, B, C, D or E?

**Notes for the AI:** on A, C or D set `TemporalSplits(window=...)` (1,600, 6,400 or 9,600) and `n_windows` (18 or 9, 4, 3), update "seven weeks" and the window counts in `splits_comment` and `task_summary.split`; on E, the split becomes random 3 x 3 with a forced tag and `required_split` changes. Re-run `dataset check` and the task probe.

[^h12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor predicts, the refit cadence); choose the test windows to match it and write the reasoning down. **SPLIT-10** (Should): when a label is known only some time after its row, a model refit at a window's start knows only the rows whose label had arrived, which sets the gap. **SPLIT-14** (Must): at least 3 windows, each training on at least 50% of the data. **SPLIT-15** (Must for the newest window): the newest window is the deployment period; the others are argued from the use case.

**Issues for the curator:**

1. **Drop the first 26% of each block, or only the first 15.7%?**

   * **Problem:**
     - In the first 15.7% of each `split` block the coded UTI diagnosis equals the antibiotic column in every training row and the paper's Table 3 count is reached only without these rows, so the diagnosis the task corrects was not recorded there; the panel agrees these rows go.
     - From 15.7% to 26% the diagnosis is recorded but the culture labels look incomplete: far fewer nitrite-positive visits are culture positive than later.
     - Where the second cut falls is read off a model's observed-to-expected ratio and a model-free nitrite step; no earlier dataset cut rows for incomplete labels.
   * **Effect on the task:** keeping rows with missing positives teaches every model a lower positive rate for that period and adds label noise; cutting more loses training rows (each window trains on the rows before it) but not test rows, which all lie in the newest 14 months.
   * **Experiments:** relative position in each block; positives per 2% bin; observed/expected from LightGBM trained on the second half of both blocks.

     | Period of each block | Visits | Culture positive per 2% bin | Nitrite-positive visits culture positive | Observed/expected (LightGBM) |
     |---|---|---|---|---|
     | 0-26% (dropped) | 20,902 | 5-17% | 19-73% | 0.25-0.73 |
     | 26-32% (kept) | | 23-29% | 76-87% | 0.94-0.95 |
     | 32-100% (kept) | | 23-29% | 76-87% | about 1.00 (0.93-1.09 from 26% on) |

     Within 0-15.7% (12,622 visits) the diagnosis equals the antibiotic column in every training row (0.998 overall); later the two agree in 58-61% of visits.

     The blind reviewer, without our notes, found the same low-positive blocks (7-14% positive against about 27% elsewhere).
   * **Consistency:** dropping rows where the corrected input is missing follows bias_correction, heloc and web_page_phishing[^use7]; dropping rows for incomplete labels has no precedent, and a case in no earlier leaf goes to the curator[^leaf].
   * **Panel:** the advocate cites three independent facts (Table 3, the nitrite step, the blind reviewer's finding) and holds that keeping known-incomplete labels breaks target validity, so the conservative option is a smaller cut, not none; the critic accepts the 15.7% and holds the 26% cut rests on a model ratio and leaves an undercount behind (0.94-0.95); the mediator leaves the cut point to the curator.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop the first 26% (implemented) | 57,861 rows; `LABEL_PERIOD_START = 0.26` | removes the period whose labels are visibly incomplete; the model-free nitrite step and the model ratio agree on it | 20,902 rows gone; the cut point is read off the data, not a documented event; a small undercount remains at 26-32% |
     | B | Drop only the first 15.7% | about 66,000 rows; cut at 0.157 | the cut has a documented reason (the diagnosis copies the antibiotics; Table 3); follows the precedents exactly | keeps about 8,280 visits whose positives are undercounted in every training side |
     | C | Cut further, at about 0.32-0.40 | fewer rows; cut where observed/expected reaches 1.0 | removes the residual undercount too | loses 3,500-8,000 more training rows for a 5% undercount; the end point is as soft as 0.26 |

   * **Recommendation:** A: the nitrite step is model-free and matches the ratio, and the test windows are untouched either way; B is the defensible fallback if a cut needs a documented event. **Decision:** A, B or C?

   **Notes for the AI:** on B or C, set `LABEL_PERIOD_START` (0.157, or the chosen value) and its docstring; rewrite the rows bullet, `row` and `changes` in `task_summary` (with the new row count and positive share), the training-share range in `splits_comment`; re-run `dataset check` and the leak and task probes; add a `CC` line.

   [^use7]: **USE-7** (Must): a row that lacks the input the prediction acts on is no task row: drop it rather than keep it as missing. Cases bias_correction (Lennart, 2026-10-15), heloc, web_page_phishing.
   [^leaf]: The rule for a case no earlier dataset reached: the AI suggests and the human reviewer decides; **USE-5** (Must): check how the source built its label before accepting it.

   **Andrej (2026-12-01, discuss):** This seems like a major issue with the dataset, independent of just unsuitable rows, this seems to reveal underlying issues with the dataset. Are you sure we can go forward with it?

   **Answer (AI, 2026-12-01):**
   * **Asked:** whether the defect in the early rows points to problems in the whole dataset, and whether it can go forward.
   * **What the defect is:** in the first part of each block, two fields were not filled the way they are later. The diagnosis copies the antibiotic column (the first 15.7%), and positive cultures are missing (up to about 26%: nitrite-positive visits culture positive in 19-73%, against 76-87% later). Both point to the extraction: the early months' records were not linked to the diagnosis and microbiology tables as the later ones were. The paper does not mention it; its random 80/20 split mixed these rows into both sides.
   * **Why it is confined to that period:** three checks that do not depend on each other agree from 26% on.
     - The paper's own count: its Table 3's 6,717 positive visits with a UTI diagnosis are reached (6,719) only without the early rows.
     - The model-free nitrite step: the culture-positive share of nitrite-positive visits is stable at 76-87% from 26% on.
     - A model's observed/expected ratio: about 1.00 (0.93-1.09) from 26% on.
     - The blind reviewer, without our notes, found the same low-positive stretch and nothing later.
     - The positive rate per 2% bin stays at 23-29% over the kept rows, and every test window lies in the newest 14 months, far from the cut.
   * **What remains uncertain:** the cause is inferred, not documented; a small undercount remains at 26-32% (observed/expected 0.94-0.95), in training rows only; and the visit order is rebuilt (issue 3, accepted). With the diagnosis now dropped (issue 2), the cut rests on the incomplete labels alone.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Go forward with the 26% cut (implemented) | as now | the defect is located and removed; three independent checks agree on the rest; the test windows are far from it | the cause stays undocumented |
     | D | A, and add the `Data Quality Issue` marker | as A; the marker and a note on the record | flags the extraction defect for every later reader | none found |
     | E | Retire | `No`, `Data Quality Issue` | no dataset with an undocumented extraction defect | loses a large real ED task whose kept rows pass every check |
     | F | Park and ask the authors (Taylor et al.) what happened in the early months | the dataset waits, parked, until an answer | a documented cause | an answer may not come; blocks a dataset that checks clean |

   * **Recommendation:** D: the defect does not reach the kept rows by any check we have, and the marker keeps it visible. **Decision:** A, B, C, D, E or F?

   **Andrej (2026-12-01, discuss):** Whether we retire this dataset or accept the data quality issue depends on how much models can exploit the issue and how much it dominates the true signal we want to predict for the task. Assess that.

   **Answer (AI, 2026-12-01):**
   * **Asked:** how much a model can exploit the defect, and how large it is next to the signal the task predicts.
   * **Test:** LightGBM on the shipped nine test windows (all in the newest 35% of the order, unchanged), trained on every earlier visit from four cut points; log loss lower is better.

     | Training rows kept | ROC AUC | Log loss | Against the 26% cut |
     |---|---|---|---|
     | every row (no cut) | 0.8852 | 0.3699 | worse in 9 of 9 windows (log loss +0.0077) |
     | from 15.7% | 0.8870 | 0.3645 | worse in 8 of 9 (+0.0023) |
     | from 26% (shipped) | 0.8877 | 0.3622 | |
     | from 32% | 0.8872 | 0.3630 | worse in 7 of 9 (+0.0008) |
     | the class share alone | | 0.6011 | |

   * **Exploiting it:** a model cannot gain from the defect: kept, the defective rows only lower the score, as label noise that teaches too few positives. They are recognisable from the inputs (early against later at ROC AUC 0.87, mostly urobilinogen, bacteria, the chief complaint and GCS, which were recorded differently then), so a model would learn "early-looking visits are rarely positive". No test visit is early, so that learning costs, never pays. With the cut, no defective row remains.
   * **Its size against the signal:** the inputs cut log loss by 0.239 from the class share (39.7%). Keeping every defective row would cost 0.0077 of that, 3%. The residual after the cut is smaller still. The 4,541 visits at 26-32% are positive in 23.5% against 27.7% later, about 190 missing positives in 58,441 labels (0.3%). Cutting them too (32%) does not improve the score.
   * **Reading:** the defect is real but confined. Removed, it leaves no trace a model can use or that measurably moves the score, and the signal is the urinalysis's, as in the paper.
   * **Recommendation:** D, go forward with the 26% cut and add the `Data Quality Issue` marker with this measurement. **Decision:** A, D, E or F?

   **Andrej (2026-12-01, reply):** Agree.

   **Resolved (2026-12-01, Andrej):** D: the first 26% of each block stay dropped and the record gets the `Data Quality Issue` marker; the definition's rows bullet carries the inferred cause and the measurement (kept, the defective rows cost 3% of the inputs' gain and cannot help on any test window; nothing measurable remains after the cut). `dataset check` 0 errors, 0 warnings.

2. **Keep the provider's UTI diagnosis as an input?**

   * **Problem:**
     - The definition keeps `UTI_diag` so the task corrects the provider's diagnosis, while the paper left it out "to eliminate the influence of provider knowledge" and used it only as a comparator, as SUPPORT2 did with the physician's estimate, which 2_month_survival_rate_prediction dropped.
     - The use case says the model helps "add or withhold antibiotics", yet the antibiotic column, recorded at the same moment, is dropped as the decision.
     - The coded diagnosis changes meaning inside the test period (the share of positive cultures coded falls from 0.42 to 0.34 at about the ICD-10 switch), so the input a model learns shifts between training and test.
   * **Effect on the task:** none on the score: the diagnosis adds nothing once the urinalysis is in; the question is which task the benchmark names, a correction of the provider or the paper's prediction at the urinalysis result.
   * **Experiments:** LightGBM, nine windows, ROC AUC.

     | Inputs | ROC AUC mean | Per window vs all |
     |---|---|---|
     | All features (implemented) | 0.8871 | |
     | Without `UTI_diag` | 0.887 | -0.0016 to +0.0015 |
     | `UTI_diag` alone (training rates) | 0.645 | |

     | Coded diagnosis, at 0.73 of each block | Training before / after | Validation before / after |
     |---|---|---|
     | Rate | 0.179 / 0.150 | 0.168 / 0.146 |
     | Share of positive cultures coded | 0.42 / 0.34 | 0.40 / 0.34 |
     | Positive predictive value | 0.64 / 0.67 | 0.65 / 0.69 |

     Culture and antibiotic rates do not change at that point: a coding change, not the patients.
   * **Consistency:** against: 2_month_survival_rate_prediction (Lennart, 2026-10-26)[^use6]; for: bias_correction and nhamcs_ed_death_after_triage keep the comparator, and breast_cancer_prediction kept the read (Lennart, 2026-11-29) before it was retired as `Trivial` (2026-11-30); the definition names no fact that sets this apart from SUPPORT2.
   * **Panel:** the domain practitioner, the blind reviewer and the critic recommend dropping it and reframing at the urinalysis result; the advocate and the precedent checker recommend keeping it with a distinguishing fact (a routine coded diagnosis held at disposition, against SUPPORT2's research interview), and concede B is equally defensible; the critic answers that SUPPORT2's reason was the source's task, which holds here too.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, adding a distinguishing fact (implemented) | `UTI_diag` stays an input; the notes would add why this differs from SUPPORT2, which they do not say yet | a correction task as the screening framed it; matches bias_correction and nhamcs | departs from the source and from 2_month; the coded diagnosis shifts inside the test period; antibiotics dropped though the use case acts on them |
     | B | Drop it and reframe at the urinalysis result | 177 features; prediction point when the urinalysis returns, without the provider's decision | the paper's task; follows 2_month; no input whose coding shifts | no correction framing; the first 15.7% cut then rests on the incomplete labels alone (the 26% cut still covers it) |
     | C | Keep and amend the diagnosis-as-input rule | as A; the rule's text says a comparator may stay | settles the conflict for later datasets | a rule change for a case with no score at stake |

   * **Recommendation:** B: the score is the same, the source's task and the nearest precedent agree, and the coding shift removes the strongest argument for treating the diagnosis as a stable input; A is defensible if the curator wants the correction framing and states the fact. **Decision:** A, B or C?

   **Notes for the AI:** on B, add `UTI_diag` to `AFTER_DECISION` (as the comparator), rewrite `use_case` (the health system's model at the urinalysis result, before the provider's decision), `known`, `changes` and the prediction-point bullet (keep the coding-shift sentence as evidence); on A, add the distinguishing fact to the prediction-point bullet; re-run `dataset check` and the leak and task probes; add a `CC` line. Reflection for the curator: what sets this apart from SUPPORT2 now that the coded diagnosis shifts over time?

   [^use6]: **USE-6** (Must): anything known at the prediction point is a legitimate input; a forecast the task corrects is the task's input. 2_month_survival_rate_prediction (Lennart, 2026-10-26): "the source's task is an objective estimate set beside the physician's", so the physician's estimate is no input.

   **Andrej (2026-12-01, change):** Option B: Drop it and reframe at the urinalysis result.

   **Resolved (2026-12-01, Andrej):** B: `UTI_diag` joins the columns after the prediction point; the prediction point is the urinalysis result, before the provider's diagnosis, the paper's task; `use_case`, `known`, `changes` and the prediction-point bullet rewritten, the coding-shift evidence kept. 57,861 rows, 177 features. The task no longer corrects a clinician's assessment: it predicts the culture at the urinalysis, as Taylor et al. did. `dataset check` 0 errors, 0 warnings; leak probe: no copies, the urinalysis leads (white cells alone 0.794); task probe: LightGBM beats the dummy on every window.

3. **Accept the rebuilt visit order as time (`Time: Inferred`)?**

   * **Problem:**
     - The release has no date; the windows run on `visit_order`, the relative position inside each of the paper's two `split` blocks, interleaved.
     - The evidence is internal (reporting changes at the same relative position in both blocks, a growing past-UTI share), and the blind reviewer read the order as a sorting artefact.
     - The order was checked against one dated fact, the ICD-9 to ICD-10 switch of 1 October 2015, which agrees and cannot prove it.
   * **Effect on the task:** if the order were not time, the windows would be arbitrary blocks; a random 3 x 3 split would score about 0.001 higher.
   * **Experiments:** change points in each block, relative position.

     | Check | Training block | Validation block |
     |---|---|---|
     | Urobilinogen "not reported" 0.88 / 0.85 to 0.01 / 0.04 | 4-6% | 4-6% |
     | Bacteria "none" first appears | 26% | 24-26% |
     | `UTI_diag` rate step (the one current-visit ICD column) | 0.731 (likelihood ratio 46) | 0.736 (6.6) |
     | GCS "not reported" 0.58 to 0.69 | 0.802 (261) | 0.803 (69) |
     | Expected place of the ICD switch at an even volume | about 0.795 | about 0.795 |
     | Profiles over 40 bins, correlation between blocks | 0.96 | |

     | Split | ROC AUC (LightGBM) |
     |---|---|
     | Nine windows (implemented) | 0.8876 (0.8767-0.8936) |
     | Random 3 x 3 | 0.8888 (0.8853-0.8915) |
     | Random tests from the newest half, trained on all other rows | 0.8923 |

   * **Consistency:** a rebuilt order with `time_of="label"` as wine_quality (Andrej, 2026-11-13), fremtpl2 and labour_inspection; checked against a dated fact as diabetes_130_us[^split22].
   * **Panel:** the blind reviewer's "sorting artefact" (first vs second half separable at 0.84, rank correlation with `ID` 0.68) is refuted by the split audit and the dated check: the 0.84 is drift, the 0.68 comes from the interleaving, and the change points fall at the same places in both blocks; the critic required the dated check and accepts it as agreeing; the advocate and mediator recommend accepting.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept with the caveat (implemented) | windows on `visit_order`; `Time: Inferred`; `splits_comment` names what would overturn the order and the dated check | the evidence is consistent and one dated fact agrees; shows the step forward random folds hide (about 0.005) | no date proves it; the ICD step falls about 2.5 months early at an even volume |
     | B | Random 3 x 3, forced | random folds; `Time: Lost` | no reliance on the rebuilt order | ignores evidence only time explains; hides the step forward |

   * **Recommendation:** A: every check agrees, the dated one included, and what would overturn the order is written down. **Decision:** A or B?

   **Notes for the AI:** on B, replace `temporal` with a random 3 x 3 split and a forced tag, drop `visit_order` from the frame, set `Time: Lost` and `required_split` on the record, rewrite `splits_comment` and `task_summary.split`; re-run `dataset check` and the task probe.

   [^split22]: **SPLIT-22** (Should): the raw file order can be the time order without a timestamp; check against something dated independent of the order where the data or its surroundings hold any, else against evidence only a time order explains, which makes the order a judgement call written into `splits_comment` with what would overturn it. Cases diabetes_130_us, fremtpl2, wine_quality.

   **Andrej (2026-11-30, as implemented):** (no note)

   **Resolved (2026-11-30, Andrej):** A: the rebuilt visit order stays as time (`Time: Inferred`), with the caveat and the dated check in `splits_comment`.

4. **Keep the 45 outpatient medication classes with a note, or drop them?**

   * **Problem:**
     - Three outpatient anti-infective classes are dropped because they track this visit's antibiotics 20-29 times; the other 45 classes stay.
     - Some of them also rise with ED antibiotics beyond the rise in the class count (ANTIFUNGALS 2.8-3.1 times, ANESTHETICS 2.85, COLONY_STIMULATING_FACTORS 4.3), so the list may hold some of this visit's discharge prescriptions.
     - The list's timing is not documented, and no test can locate a late entry row by row.
   * **Effect on the task:** none measurable: dropping all 45 leaves the score unchanged, so the question is whether a possibly late column stays.
   * **Experiments:** LightGBM, nine windows.

     | Inputs | ROC AUC mean | Per window vs shipped |
     |---|---|---|
     | Shipped | 0.8871 | |
     | Without all 45 classes | 0.8871 | -0.0016 to +0.0011 |
     | Without the 6 most suspect | 0.8873 | -0.0018 to +0.0014 |
     | With the 3 dropped classes back | 0.8870 | -0.0013 to +0.0012 |

     Among discharged visits with ED antibiotics, ANTIBIOTICS is Yes in 29.3% of those with a UTI diagnosis, so the list is no full discharge record either.
   * **Consistency:** a column whose timing no test settles stays with a "Potential leak, kept on purpose" note on other datasets[^leak10]; a later lookup with no traceable gain is dropped on others.
   * **Panel:** the column auditor and the claim auditor raised it; the advocate and the critic both accept the note and leave the drop to the curator.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented) | 45 classes stay; the notes say they may hold discharge prescriptions | the outpatient history a provider sees; the note states the risk and its size | a column that may postdate the decision stays |
     | B | Drop all 45 | 133 features | no column of unknown timing; same score | loses the chronic medication history, which a provider holds before the visit |

   * **Recommendation:** A, narrowly: the score shows nothing to remove, and most of the list is the chronic history a provider holds; B costs nothing measurable if the curator prefers no column of unknown timing. **Decision:** A or B?

   **Notes for the AI:** on B, add the 45 class columns (the outpatient medication block of S1 Table, minus the three already dropped) to `AFTER_DECISION` with the reason, remove the kept-on-purpose sentence, update `known`; re-run `dataset check` and the leak probe; add a `CC` line.

   [^leak10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target away; a column recorded after the outcome goes. **LEAK-6** (Must): measure before acting.

   **Andrej (2026-12-01, discuss):** This will be a pure judgement call based an whether we rather take the risk of a leak (A) or reduce the realism of the task (B). It seems like cases like this will reappear. Is that covered in our rules already? I believe it would be valuable if in the stated issue, like this one it would be clear that there is a realism vs. leak risk trade-off. Similarly other leak risk trade-offs might occur with no. of rows or columns in general. What do you think?

   **Answer (AI, 2026-12-01):**
   * **Asked:** whether the rules cover a column of unknown timing, and whether issues should name a realism-against-leak-risk trade-off.
   * **Covered in part:** the leak rule's clause on values read at a later pull keeps such values with a note only when the part that can be traced shows no gain, else they go, each a case-by-case call of the curator[^l10]. Here nothing can be traced and dropping all 45 changes no score, so the clause allows A and leaves the call to you. The list of tensions between principles names "a real task against a leak" and "a weak transductive leak against the data as published", but not this one: realism (the information the decision maker holds) against the risk that a column postdates the prediction point.
   * **I agree it is worth stating:** the same trade-off came up today in PiPS2's late blood values (issue 1), the Danish partial panels (issue 4) and here, each time with rows or columns at stake. Two ways to write it down:

     | | Change | Where | Pro | Con |
     |---|---|---|---|---|
     | G | Issues name the trade-off | the writing guide for review issues: an issue whose options weigh realism against leak risk (rows or columns kept against a possible leak) says so in a `Trade-off:` line under the problem, with what each side costs as measured | the curator sees the kind of call at once; no rule changes | none found |
     | H | G, plus a row in the tensions table | principles, "Tensions": realism against leak risk; the side that wins: keep with a note when the traceable part shows no gain, drop when it shows one (the later-pull clause); cases PiPS2 bloods, Danish partial panels, this issue | one place for the precedent; future cases cite it | a rule text change, which goes through its own review |

   * **Recommendation for this issue:** A (keep with the note), as before, narrowly. **For the rules:** G now, H in a separate guidance change, if you agree. **Decision:** A or B for the columns; G, H or neither for the rules?

   [^l10]: **LEAK-10** (Must), the clause on values read at a later pull: where late cells cannot be located row by row, the values go when they may carry a gain and stay with a note only when the part that can be traced shows none; a case-by-case call of the curator.

   **Andrej (2026-12-01, discuss):** I agree with adding G and with keeping the 45 because AUC is not really affected.

   **Resolved (2026-12-01, Andrej):** A: the 45 outpatient medication classes stay with the note. Checked on log loss too: dropping them changes it by +0.0002 (per window -0.0015 to +0.0021; ROC AUC -0.0002), so the reason holds on both metrics. G applied: the writing guide's issue bullets and the review file format add an optional `**Trade-off:**` line for options that weigh realism against leak risk.

5. **Keep ROC AUC, the paper's metric, or score log loss?**

   * **Problem:**
     - The paper names ROC AUC as "the primary measure of model prediction", one deliberate choice, so the definition ships it from the source.
     - The decision (treat while the culture is pending) weighs a probability against antibiotic harm, which ROC AUC does not score.
     - The paper's sensitivity and specificity are at the threshold that is optimal for the AUC, not at a cost-based one.
   * **Effect on the task:** under ROC AUC a model that ranks well with poor probabilities scores well; under log loss it would not.
   * **Experiments:** nine windows; LightGBM log loss 29-36% below the diagnosis's rates and 16-33% below every unfitted urinalysis rule, so the task is far from trivial under either metric.
   * **Consistency:** the source's metric when it is one deliberate choice[^met]; the recent switches to log loss (gusto_i_mi_mortality, heart_disease) had sources without a single named criterion.
   * **Panel:** the domain practitioner would choose log loss; the advocate, the critic and the mediator keep ROC AUC as the source's.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | ROC AUC from the source (implemented) | `Metric.source("roc_auc")` | the paper's one named criterion | ignores calibration, which a treatment threshold needs |
     | B | Log loss from the context | `log_loss`, ROC AUC named as the original | scores the probability the decision acts on | departs from a source that chose its metric |

   * **Recommendation:** A: the paper names ROC AUC as its criterion, unlike the sources of the log-loss precedents. **Decision:** A or B?

   **Notes for the AI:** on B, follow `gusto_i_mi_mortality`'s metric spec (`log_loss`, origin context, the reason and ROC AUC as the original), update the metric bullet; re-run `dataset check` and the task probe.

   [^met]: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice. **MET-8** (Should): for the same goal, prefer the probabilities when no unique metric exists.

   **Andrej (2026-11-30, as implemented):** (no note)

   **Resolved (2026-11-30, Andrej):** A: ROC AUC from the source, the paper's one named criterion.

6. **Add the `Selection Bias` marker for the cultured cohort?**

   * **Problem:**
     - Every row exists because the provider sent a culture, so visits where no culture was sent are absent.
     - The use case acts only on cultured visits, so the deployed model meets the same selection and the fit is not lowered by it.
     - Earlier datasets kept the marker even where the setting shares the selection, and only one option text left it off, so the definition (no marker) departs from the recommendation (add it).
   * **Effect on the task:** none on the rows or the score; the marker tells users the cohort is selected by a clinical decision.
   * **Consistency:** the marker stays even where the setting shares the selection (infrared_thermography_temperature, superconductivity; Lennart, 2026-10-27)[^use8]; the regensburg appendicitis option text left it off, a weak precedent.
   * **Panel:** the precedent checker raised it as a weighing call; no panelist opposed either way.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker (implemented) | tags unchanged; `row` and `fit_reason` name the selection | the use case meets the same selection | departs from the rule that the marker stays |
     | B | Add `Selection Bias` | the marker on the record | follows the 2026-10-27 call; flags the clinical selection | none found |

   * **Recommendation:** B: the earlier call keeps the marker whenever the data is selected, also when the setting shares it. **Decision:** A or B?

   **Notes for the AI:** on B, add `Selection Bias` to the record's tags through the store API; `fit_reason` already names the selection.

   [^use8]: **USE-8** (Must): write how closely the data mirrors the use case; a selection bias is judged against the real-world setting, and either way `fit_reason` names the selection and the marker stays (Lennart, 2026-10-27).

   **Andrej (2026-11-30, change):** Option B: Add Selection Bias.

   **Resolved (2026-11-30, Andrej):** B: `Selection Bias` added to the record's markers; `row` and `fit_reason` already name the selection (only visits with a urine culture).

7. **Remove the `Selection Bias` marker from the cultured cohort?**

   * **Problem:**
     - Issue 6 added `Selection Bias` "for the cultured cohort", but the written rule gives no marker when the selection is how the label comes to exist, and a culture result exists only for a visit where a culture was sent[^nomarker].
     - heart_disease (only referred patients have an angiography result) and amr_uti_antibiotic_resistance (another culture-selected cohort) carry no marker, and the definition's own `fit_reason` says "The cohort exists because a culture was sent, as in the use case".
     - No fact was written that sets this cohort apart, so the marker departs from the rule and from the call on granted loans (Andrej, 2026-10-15).
   * **Reopens:** Issue 6, settled by Andrej on 2026-11-30 as option B (`Selection Bias` added to the record's markers).
   * **Background:** The general rule keeps the marker also where the use case shares the selection, and issue 6 rested on it[^use8a]; a narrower clause of the same section gives no marker when the selection is what makes the label exist (granted loans, angiography), and the narrower clause wins within its scope[^nomarker]. The first screening (2026-10-31) had left the marker off for this reason.
   * **Effect on the task:** none on the rows, the split or the score; the marker tells anyone who filters the benchmark by markers that this cohort is selected apart from its setting, which the use case (visits with a culture sent) does not support.
   * **Unknown:** whether the authors' symptom filter (80,387 of the 560,515 ED visits) is narrower than the cultured visits a health system would score; the paper's count of cultured visits before that filter would settle it (critic, advocate, precedent checker).
   * **Consistency:** the precedents, from the precedent checker.

     | Dataset | Selection | Marker |
     |---|---|---|
     | heart_disease | only patients referred for angiography have its result | none |
     | amr_uti_antibiotic_resistance | a culture-selected cohort | none |
     | Granted loans (Andrej, 2026-10-15) | only granted loans have a repayment outcome | none |
     | lending_club, home_credit_default_risk, credit_g, give_me_some_credit (Lennart, 2026-11-05) | only granted loans, the data the use case wants[^ltv] | none |
     | lt_vehicle_loan_default_prediction (Lennart, 2026-11-05) | the approval decision faces every applicant, the release holds only approved loans[^ltv] | kept |
     | infrared_thermography_temperature, superconductivity (Lennart, 2026-10-27) | a selection that does not make the label exist | kept |
     | This dataset (issue 6) | only visits with a culture sent have a culture result | added |

   * **Panel:** the precedent checker raised it as a departure without a stated reason; the critic asked to remove it; the advocate conceded in its brief and its rebuttal; the devil's advocate let it stand without a test; the mediator rules that the decision falls, since the narrower clause wins within its scope.
   * **Reflection:** a rule misled and the evidence was misread: the first round's AI recommended B on the general "the marker stays either way" line without weighing the narrower "No marker when" clause in the same section, so the AI and the curator erred together.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the marker (implemented) | `Selection Bias` stays; to hold, it needs a written fact: the authors' symptom filter is narrower than the cultured visits a health system scores | flags the clinical selection | departs from the written clause and from heart_disease without a fact; the fact is untested and the filter may well match the use case |
     | B | Remove the marker | front matter only; `row` and `fit_reason` already name the selection | follows the clause, heart_disease and the 2026-10-15 call; matches `fit_reason` | loses the flag if the symptom filter does differ from practice |
     | C | Reopen heart_disease and the loan datasets to add the marker | issues on those records | one stance across all | goes against a standing clause for one case |
     | D | Amend the "No marker when" clause so label-existence selections get the marker | a rule change, then a sweep of the register | deliberate and uniform | many shipped datasets to revisit |

   * **Recommendation:** B (the mediator's): the selection is how the culture label exists, and the use case meets the same selection; A holds only if the unknown above is checked and the filter turns out narrower. **Decision:** A, B, C or D?

   **Notes for the AI:** on B, remove `Selection Bias` from `decision_markers` in the record's front matter through the store API (fresh `load_record`, then `save_record`); `row` and `fit_reason` stay; add a `CC` line ("`Selection Bias` removed: the culture selection is how the label exists, selection.md "No marker when", review issue 7, B"). On A, add to `fit_reason` the fact that sets the cohort apart once checked (the paper's symptom filter against the cultured visits of the health system: compare the paper's inclusion symptoms with the share of all cultured ED visits they cover, 80,387 of how many cultured visits) and add the case to the USE-8 Cases table. On C, open an issue in the reviews of heart_disease and of the loan datasets the 2026-10-15 call covers. On D, draft the amendment in `selection.md` ("No marker when") for the curator and list the shipped datasets it reaches. Regenerate the README if a marker shows there.

   [^ltv]: lt_vehicle_loan_default_prediction (Lennart, 2026-11-05, review issue 6, C): "here we know we would want to use more but dont have it, in the others we have the data we want to use"; lt carries `Selection Bias`, the four siblings no marker.
   [^nomarker]: **selection.md, "Selection bias", No marker when** (under USE-8): no marker when "the selection is how the label comes to exist, so every dataset of the task has it (only granted loans have a repayment outcome, Andrej 2026-10-15; only patients referred for angiography have its result, `heart_disease`)".
   [^use8a]: **USE-8** (Must): write how closely the data mirrors the use case; a selection bias is judged against the real-world setting, and the marker stays either way (Lennart, 2026-10-27; infrared_thermography_temperature, superconductivity). A narrower clause of the same section wins within its scope (principles.md, "How to decide").

   **Lennart (2026-12-01, B):** Option B: Remove the marker.

   **Resolved (2026-12-01, Lennart):** B: `Selection Bias` removed from the record's `decision_markers` (changes Andrej's decision of 2026-11-30 on issue 6); the culture selection is how the label exists (selection.md, "No marker when"), and `row` and `fit_reason` keep naming it.

8. **Remove the `Data Quality Issue` marker now that the defective rows are cut?**

   * **Problem:**
     - The marker means damage that cannot be undone or repaired, but the missing positive cultures sit in the first 26% of each block, are located by position and dropped, which the rule on unrecorded events counts as recovered[^dqi][^leak25].
     - The recovered cases of that rule (caracas_cervical_cancer, account_debt_south_africa, fraud_detection_in_electricity_and_gas_consumption, Andrej's noaa_storm_events_damage) carry no marker; only american_companies_bankruptcy kept it after a repair.
     - The decision's stated reason (the defect is confined, cannot be exploited and costs at most 3% of the signal) argues that no damage remains, which is a reason to ship, not a reason for the marker.
   * **Reopens:** Issue 1, settled by Andrej on 2026-12-01 as option D (the 26% cut and the `Data Quality Issue` marker). The cut stands; only the marker is reopened.
   * **Background:** The claim auditor found that the paper's own counts (positives, the validation set's diagnosed and treated visits, past UTI) reproduce only with the defective rows, and only Table 3's diagnosis row matches the cut file (issue 10, row 2, has the numbers). So the defect sits in the authors' analysis data and in their published numbers, which the advocate reads as damage that stays. The cause stays an inference: the paper does not mention it.
   * **Effect on the task:** none on the rows, the split or the score. The marker tells users the shipped rows are damaged; by every test of this round, the kept rows are not.
   * **Experiments:** what remains after the cut, recorded in issue 1 against this round.

     | Measure on the kept rows | Recorded (issue 1, 2026-11-30 / 12-01) | This round | Source |
     |---|---|---|---|
     | Observed/expected positives, LightGBM | 0.94-0.95 at 26-32% of the training blocks | 0.95-0.98 in the first 15% of the kept order, then 0.98-1.06 | devil's advocate |
     | Trend of observed/expected over the kept order | not measured | +0.024 (SE 0.042), not significant | devil's advocate |
     | Culture-positive share of nitrite-positive visits | 76-87% from 26% on | 0.78-0.83, flat (slope z +0.27) | devil's advocate |
     | Positives missing at 26-32% | about 190 of 58,441 labels (0.3%), training side only | as recorded | issue 1 answer, critic |
     | 26% cut against 0%, 15.7% and 32% | best log loss on the nine windows | best on ROC AUC and log loss | claim auditor |

   * **Consistency:** the four recovered cases above carry no marker, and fraud_detection also dropped a partly depressed band (4.7% against 7.8%), as here; american_companies_bankruptcy kept the marker after its decimal points were repaired, the one precedent for keeping it.
   * **Panel:** the precedent checker raised it as a departure whose reason is not a reason for the marker; the critic asked to remove it (the residual is a model ratio on about 190 training positives, and fraud_detection is not set apart by a fact); the advocate defended keeping it with a written fact (an inferred cause, the defect in the source's published numbers, the residual just after the cut), and conceded it is a weighing call; this was the one point the debate left open. The mediator holds that the marker table's text favours removal and that the source-data fact belongs in the comparison with the paper (issue 10, row 2).
   * **Reflection:** evidence misread: the decision took the measurement that showed the defect gone (confined, unexploitable, 3%) as the reason for a marker that says the damage remains, and the marker table and the recovered cases were not consulted when D was offered.
   * **Unknown:** whether Lennart reads the marker as covering damage in the source's analysis data that our rows no longer carry; that reading would make it a rule amendment (option C), not an exception.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the marker (implemented), with the fact written as an exception | the notes and the marker's Cases table name the inferred cause and the defect in the authors' published numbers | honest that the source's own analysis is damaged; follows american_companies_bankruptcy | the fact describes the source's paper, not the shipped rows; departs from four recovered cases; as an exception it applies the broader reading of option C to one dataset |
     | B | Remove the marker | front matter only; the cut and the notes stay; the source-data fact goes into the comparison with the paper | follows the marker table and the recovered cases; matches the measurement that no damage remains | hides from a marker filter that the source's analysis data was defective |
     | C | Amend the marker's meaning to cover damage removed by a cut or repair | a rule change, with american_companies_bankruptcy as the case; the recovered cases revisited | settles the split between the precedents | broadens a retirement marker into a note; relabels shipped datasets |

   * **Recommendation:** B (the mediator's): the marker table's text and the recovered cases point the same way, and the fact the advocate cites belongs in the note that compares the dataset with the paper. **Decision:** A, B or C?

   **Notes for the AI:** on B, remove `Data Quality Issue` from `decision_markers` in the record's front matter through the store API; in `dataset.py` rewrite the rows bullet's sentence "Record marker `Data Quality Issue` (curator's decision, 2026-12-01): the early months of the extraction were not linked ..." to "The early months of the extraction were not linked ... (an inference; the paper does not mention it)", without the marker; add a `CC` line naming review issue 8, B; regenerate the README and re-run `dataset check`. On A, add to the rows bullet "Record marker `Data Quality Issue` kept as an exception: the cause is inferred, and the defect is in the authors' analysis data and published figures (the 18,284 positives and the validation counts reproduce only with the cut rows)", and add the case to the marker's Cases table in `selection.md` as a draft for the curator. On C, draft the amendment of the `Data Quality Issue` row in `selection.md`'s marker table for the curator, with american_companies_bankruptcy and this dataset as cases, and list the recovered LEAK-25 cases to revisit.

   [^dqi]: **selection.md, marker table, `Data Quality Issue`**: damage that cannot be undone or repaired: a supervised transform fit on the whole labelled set, a manipulated real table (LEAK-27, PROV-3).
   [^leak25]: **LEAK-25** (Must, amended 2026-10-21, Lennart): "no event" mixed with "not recorded" is recovered when the unrecorded rows are located by a rule that does not read the label and dropped. Recovered cases: caracas_cervical_cancer, account_debt_south_africa, fraud_detection_in_electricity_and_gas_consumption; noaa_storm_events_damage (Andrej, 2026-11-02).

   **Lennart (2026-12-01, B):** Option B: Remove the marker.

   **Resolved (2026-12-01, Lennart):** B: `Data Quality Issue` removed from the record's `decision_markers` (changes Andrej's decision of 2026-12-01 on issue 1, the marker only; the 26% cut stays); the rows bullet of `curation_comments` no longer names the marker and now says the defect sits in the authors' analysis data (issue 10, row 2).

9. **Recode `ams` as a present-only flag, now that its "0" stops being recorded inside the test period?**

   * **Problem:**
     - The altered-mental-status flag `ams` holds 0, 1 or not reported, but its "0" falls from 5-6% of visits to 0-1% at 0.84-0.86 of both blocks, inside the newest three or four test windows.
     - Training learns three states and the newest test windows see a flag that is only ever present or missing, a recording change no check flags because the value vanishes, not the column.
     - The definition already ships four exam flags recorded only as present (`abd_soft`, `gen_neg`, `alert`, `oriented`) as "1" against "not documented"[^clean10].
   * **Background:** "Present-only" here means the flag is 1 when the finding was documented and "not documented" otherwise, merging a documented "0" with not reported. Missing goes from 0.87 to 0.95 of visits at the step. The same step at the same relative position in both blocks is one more aligned change point behind the rebuilt order.
   * **Effect on the task:** small: a model that weighs a documented "0" learned in training meets visits where "0" no longer occurs, so in the newest windows its reading of a missing `ams` shifts; a deployed model would meet the same change.
   * **Experiments:** LightGBM on the nine windows, from the column auditor; ROC AUC higher is better, log loss lower is better.

     | `ams` coding | ROC AUC | Log loss | Per window log loss vs shipped |
     |---|---|---|---|
     | 0 / 1 / missing (implemented) | 0.8868 | 0.3634 | |
     | Present-only throughout | 0.8874 | 0.3630 | -0.0023 to +0.0027 |

   * **Consistency:** recoding follows this definition's own four present-only flags; leaving it with a note follows the RDW and Basophils reporting steps, which this round notes and leaves in place (issue 10, row 10).
   * **Panel:** raised only by the column auditor, as a recording change in the test period; nobody argued against it; the mediator recommends the recoding as consistent with the definition and notes the case for a note only (a deployed model meets the change, as with RDW).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave as is (implemented) | `ams` 0 / 1 / missing, no note | the values as recorded | training and the newest test windows read the flag differently, unstated |
     | B | Note only | as A, with a line in the notes on the step | states the recording change a deployed model meets, as RDW | the three-state coding stays where the test windows have two |
     | C | Present-only flag | `ams` joins the four present-only flags: "1" against "not documented" | one coding over the whole history; matches the four other flags; scores no worse | merges the sparse documented "0" with not reported |
     | D | Drop `ams` | one column fewer | no shifting column | loses a documented exam finding |

   * **Recommendation:** C (the mediator's): it matches the definition's own treatment of flags recorded only as present, and a sparse documented "0" carries little; B if the curator prefers the values as recorded. **Decision:** A, B, C or D?

   **Notes for the AI:** on C, add `"ams"` to `PRESENT_ONLY_FLAGS` in `dataset.py` and, in `_clean`, map its "0" to "not documented" as well as its "not_reported" (the four existing flags have no "0"); update the notes bullet "Four exam flags (...)" to five, with one sentence on the step ("0" 0.05-0.06 to 0.00-0.01 at 0.84-0.86 of both blocks); regenerate the README, re-run `dataset check` and the task probe. On B, add that sentence to the notes only. On D, add `ams` to the dropped columns with the reason. A rebuild is needed for C and D and waits for the curator's ask.

   [^clean10]: **CLEAN-10** (Should): convert proxy missing values to real missing values when the encoding can be inferred from the context; keep a code and say why when it means something (here the four present-only flags keep "not documented"). The bundle check's guidance raises a recording change inside the test period for a person to judge.

   **Lennart (2026-12-01, C):** Option C: Present-only flag.

   **Resolved (2026-12-01, Lennart):** C: `ams` joins `PRESENT_ONLY_FLAGS`; `_clean` maps its "0" and "not_reported" to "not documented" (shipped: "1" 3,563, "not documented" 54,298); the notes bullet names five flags and the step, and a `CC` line says why the merge loses nothing the source records reliably. Needs a rebuild, on the curator's ask.

10. **Apply the agreed corrections?**

   * **Problem:**
     - The second round found a rule cited wrongly, stale numbers, wording the data does not support and missing notes in the definition, the record and the pull request's text, which both sides of the debate agree to fix.
     - None changes the split or the metric; one row (11) changes registration values and waits for the curator's rebuild ask.
   * **Background:** A claim must hold as worded[^ev1]; the comparison with the paper must be like for like[^tp11]; the fit names its gaps[^use8b]; the split's comment states its calendar and the label delay as measured[^split]; a code meaning refused or unknown becomes missing[^clean10b].
   * **Changes:**

     | Row | Change | Source |
     |---|---|---|
     | 1 | Rows bullet: cite the rule on unrecorded events recovered by a located drop for the 26% cut[^leak25b]; keep the missing-input rule only as history for the 15.7% part | critic, precedent checker, devil's advocate, advocate |
     | 2 | Comparison with the paper and the cause of the defect: the paper's own figures reproduce only with the defective rows (18,284 positives; validation 1,616 / 1,712 diagnosed, 99.6% / 98.9% given antibiotics; History of UTI 2,764 / 2,025); only Table 3's diagnosis row matches the cut file, so the defect sits in the authors' analysis data and the paper's 0.904 is further from like for like | claim auditor, critic, advocate |
     | 3 | Wording at the `UTI_diag` step: "culture and antibiotic rates stay" becomes "change by under 4 points, against the diagnosis's fall" (positives 0.267 to 0.290 and 0.255 to 0.293, `abx` 0.583 to 0.616 and 0.505 to 0.529); the change point is 0.739 / 0.736; per-window bounds "within about 0.002" (`UTI_diag`, measured 0.0024) and "-0.0021 to +0.0003" (the 45 classes) | claim auditor, critic |
     | 4 | Pull request text and record: the diagnosis copies `abx` in the first 15.7%, not "the first 26%" (equal in 0.84 / 0.87 of rows over 0-26%, 1.000 / 0.989 up to 15.7%); the dataset no longer counts toward the clinical decision correction gap after issue 2 | devil's advocate, critic, advocate |
     | 5 | Medication note: replace "ANTIFUNGALS 2.8-3.1, ANESTHETICS 2.85 times" with the odds ratios stratified by list length (ANESTHETICS 1.48 / 1.32, ANTIFUNGALS 1.47 / 1.62, discharged / admitted); add that the discharge-prescription signature was tested and is absent in the kept classes (0.9-1.5, against 3.5-13.4 for the dropped three), that ANTIBIOTICS also rises among admitted visits (odds ratio 27.9), so this visit's prescription is one of two readings for the dropped classes, and that the list grows by 1.4-2.6 classes with ED antibiotics with no gain | column auditor, devil's advocate |
     | 6 | `fit_reason`: vitals and labs ship only as the authors' all-visit k-means codes; there is no patient history (no key, no earlier cultures) | domain practitioner, critic, advocate |
     | 7 | `splits_comment` calendar: "5-7 weeks per window, nine windows about 12-14 months (ICD anchor / even volume)" for "about seven weeks" and "about 14 months"; name the refit cadence (every 1-2 months) as assumed, the source being silent. The horizon (H) stands; the split auditor's other lengths are in its report | split auditor, mediator |
     | 8 | `splits_comment` and the `time_of` comment: `visit_order` is the visit's order (the prediction point), declared `label` only to keep it out of the inputs, as fremtpl2; the 130-180 cultures still pending at each window start are accepted on the measured -0.0003 (200-visit gap) and -0.0004 (last 150 training rows dropped); the generated README's "every training label was known at its window's start" stays false until the schema can declare an order that is no input (a GitHub issue, not a decision here) | split auditor, task gamer |
     | 9 | `splits_comment` order evidence: add the seasonal phases (shortness of breath and falls peak in winter, positive cultures in summer, fever period 11.5 months), the two one-bin urobilinogen outages at the same positions in both blocks, the site and patient sorts ruled out, and the aligned RDW, Basophils and `ams` steps; say that the 0.96 profile correlation is mostly trend (first differences -0.16 to +0.19) | split auditor, devil's advocate, column auditor |
     | 10 | Notes: RDW "not reported" 0.11 to 0.29-0.30 at 0.46-0.48 of both blocks, and Basophils cluster 1 0.47 to 0.33 and cluster 3 0.21 to 0.34 at 0.60, both in training only, reporting changes a deployed model meets | column auditor, devil's advocate |
     | 11 | Registration codes: "Unknown" (race 250, ethnicity 176, maritalStatus 78, employStatus 82) and "Patient Refused" (race 601, ethnicity 100) become missing, as anes_voting_2026; changes the data, so it waits for the curator's rebuild ask | column auditor |
     | 12 | A new candidate record for the ARMD urine cultures (Dryad; Stanford, UT Southwestern, East Carolina, MGB), screened on its own: the screening's reason for passing it over ("no clinician column") went with issue 2; this dataset ships either way | devil's advocate, critic, advocate |
     | 13 | Regenerate the README, re-run `dataset check`, append the CHANGELOG entry | mediator |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave as is (implemented) | no change | none found | the definition keeps a wrong rule citation, stale numbers and wording the data does not support |
     | B | Apply all | rows 1-13 in `dataset.py`, its README, the record and the pull request's text | the definition states only what holds; both sides of the debate agree | none found |
     | C | Apply all but named rows | as B without the rows the note names | lets the curator hold back a row (row 11 until a rebuild, or row 12) | a row held back keeps a stale or wrong statement |

     Effort: row 11 changes the data and needs a rebuild, which waits for the curator's ask.

   * **Recommendation:** B (the mediator's): every row is a fact or a number both sides confirmed, and none changes the task. **Decision:** A, B or C (which rows to leave)?

   **Notes for the AI:** All edits in `datasets/_dev/tabarena-v0pt2/ed_uti_urine_culture_prediction/dataset.py` unless named; then regenerate its README, re-run `dataset check`, append a dated `CHANGELOG.md` entry and add a `CC` line naming review issue 10. Row 1: in the rows bullet, "the diagnosis was not recorded (USE-7)" becomes "the diagnosis was not recorded (USE-7, while `UTI_diag` was an input)", and after "their culture results are incomplete" add "(LEAK-25: 'no event' mixed with 'not recorded', recovered by dropping the rows located by position)". Row 2: in the rows bullet after "(an inference; the paper does not mention it)" add "The paper's own figures reproduce only with these rows (18,284 positives; validation 1,616 / 1,712 diagnosed, 99.6% / 98.9% given antibiotics; History of UTI 2,764 / 2,025); only Table 3's diagnosis row matches the cut file, so the defect sits in the authors' analysis data", and in the signal bullet after "not like for like (TP-11)" add "; it was also measured on the defective rows". Row 3: in the prediction-point bullet "while the culture and antibiotic rates stay" becomes "while the culture and antibiotic rates change by under 4 points, against the diagnosis's fall (positives 0.267 to 0.290 and 0.255 to 0.293; `abx` 0.583 to 0.616 and 0.505 to 0.529)" and "within 0.0016 in every window" becomes "within about 0.002 in every window" (twice, also in the signal bullet); in the order bullet and `splits_comment` "0.731 (training)" / "at 0.731" become 0.739, and "with culture and antibiotic rates unchanged" becomes "with culture and antibiotic rates changing by under 4 points"; in the medication bullet "(-0.0016 to +0.0011 per window)" becomes "(-0.0021 to +0.0003 per window)". Row 4: the main session corrects the PR #169 body (15.7%, and no longer a correction task); in the record, a dated Assessment line through the store API that the dataset is the paper's urinalysis-to-culture task and does not count toward the correction gap; leave the dated screening lines as they are. Row 5: in the medication bullet replace "(ANTIFUNGALS 2.8-3.1 times, ANESTHETICS 2.85 times)" with "(stratified by list length, ANESTHETICS odds ratio 1.48 / 1.32 and ANTIFUNGALS 1.47 / 1.62, discharged / admitted)" and add the three facts of the row. Row 6: append to `fit_reason` "Vitals and labs ship only as the authors' k-means codes over all visits; there is no patient history (no key, no earlier cultures)." and fold the existing "earlier cultures are not released" into it. Row 7: in `splits_comment` "a window is about seven weeks" becomes "a window is about 5-7 weeks (ICD anchor / even volume)", "about 14 months (about March 2015 to May 2016)" becomes "about 12-14 months (about late May 2015 or March 2015 to May 2016)", and add "The refit cadence (every 1-2 months) is assumed; the source gives none."; the same in `task_summary.split` if it names a length, and in the README. Row 8: the `time_of` line comment becomes "the visit's order (the prediction point), declared `label` only to keep it out of the inputs, as fremtpl2"; in `splits_comment` after the gap sentence add "the 130-180 cultures still pending at each window start are accepted: dropping the last 150 training rows changes the ROC AUC by -0.0004". Row 9: in the order bullet and `splits_comment` add the evidence listed in the row, after the dated check, and "the 0.96 correlation is mostly trend (first differences -0.16 to +0.19); the aligned steps tie the blocks". Row 10: in the history-filling bullet or the order bullet add the RDW and Basophils steps as written in the row. Row 11: in `_clean`, set race, ethnicity, maritalStatus and employStatus "Unknown" and race and ethnicity "Patient Refused" to missing (check the exact spellings in the file), and say so in the "not_reported" bullet (CLEAN-10); this changes the data and waits for the curator's rebuild ask. Row 12: create a new record for the ARMD urine cultures with `/screen-candidates` (source: Dryad doi:10.5061/dryad.jq2bvq8kp; siblings ARMD-MGB on PhysioNet), the open question whether ARMD has the urinalysis and symptoms at a comparable prediction point.

   [^ev1]: **EV-1** (Must): a claim holds as worded, checked against the data or the source.
   [^tp11]: **TP-11** (Should): a comparison with the source's scores is like for like, or says how it differs.
   [^use8b]: **USE-8** (Must): write how closely the data mirrors the use case, with its gaps.
   [^split]: **SPLIT-12** (Should): the horizon is a human judgment from the source, with the reasoning written down; **SPLIT-10** (Should): a label known only after its row sets the gap, decided by measurement; **SPLIT-22** (Should): a rebuilt order is a judgement call written into `splits_comment` with what would overturn it.
   [^clean10b]: **CLEAN-10** (Should): proxy missing values become real missing values; its Cases table sets survey codes for don't know, refused and not asked to missing (anes_voting_2026).
   [^leak25b]: **LEAK-25** (Must, amended 2026-10-21, Lennart): "no event" mixed with "not recorded" is recovered when the unrecorded rows are located by a rule that does not read the label and dropped. **USE-7** (Must): a row that lacks the input the prediction acts on is no task row; it fitted only the 15.7% part, while `UTI_diag` was an input.

   **Lennart (2026-12-01, B):** Option B: Apply all; check each row against issues 7-9 (a row about the markers follows their removal).

   **Resolved (2026-12-01, Lennart):** B: rows 1-3 and 5-11 applied in `dataset.py` (row 2 written without the marker, after issue 8; row 9 names the `ams` step of issue 9; row 6 shortened to keep `fit_reason` under 70 words; row 11 sets "Unknown" and "Patient Refused" to missing, race missing 725 to 1,576) and its README regenerated; row 4's record part is a dated Assessment line, the PR body is the main session's; row 12 (the ARMD candidate record) and the CHANGELOG entry are left to the main session. Rows 9 (`ams`) and 11 change the data and need a rebuild, on the curator's ask.

**Review panel:** ship after changes (second-round mediator, 2026-12-01). Second round: every past decision stands (the 26% cut, dropping `UTI_diag`, the rebuilt order, the 45 medication classes, ROC AUC, the horizon) except the two markers, `Selection Bias` and `Data Quality Issue`, which fall (issues 7 and 8); new: the `ams` recording change inside the test period (issue 9); the text corrections both sides agreed are issue 10; the blind reviewer's reading of the file order as patients grouped is refuted (`PATID` groups strangers); the mediator's seven points that span datasets go to the curator as drafts for the knowledge skills or GitHub issues, not to this review. ship after changes (mediator). Claim audit: 21 claims, 18 hold, 3 off in wording (Table 3 count 6,719 not 6,718; 113 sets of identical inputs with both labels, not 108; the diagnosis's gain within 0.0016 per window, not 0.0012; all fixed), the paper's 0.904 not like for like (note added). Column audit: no decision-changing leak; `ua_nitrite` "other" set to missing and the 724 failed-join visits noted; the medication classes raised (issue 4). Split audit: the windows are right; text fixes applied (seven weeks, the walk-back reason, the gap measured). Blind review: include with changes; its main concern, that the order is a sorting artefact, is refuted by the split audit and the dated check, and its "no stated reason" for the dropped rows came from lacking our notes. Task gamer: no exploit above random-column noise (±0.0013). Debate: agreed on the leak checks, the note fixes and the unfitted-rule test of TP-4 (run: passes); disputed: USE-7, where to cut the early rows (issue 1), USE-6, the provider's diagnosis as input (issue 2), and SPLIT-22, the dated check as a gate (run: agrees; issue 3). Full tier: eleven agents and two rebuttal turns; the blind reviewer and the task gamer saw only their own materials. Counts recounted on the shipped rows supersede the reports: the failed-join visits are 724 at 21.0% positive (column audit, advocate and mediator: 741 at 20.9%), the `ua_nitrite` "other" results 106 shipped and 150 in the file (reports: 109), and Table 3's count 6,719 (advocate: 6,717).

<details><summary>Claim audit</summary>

**Claim auditor, 2026-11-30:** 21 claims: 18 hold, 3 slightly off (wording), 1 untested in part.

Holds: raw 80,387 x 220 -> 57,861 x 180, 0.2747 positive; PATID not a patient key (falls once; 55,365 unique; 13,891 multi-visit PATIDs: gender agrees 0.456, race 0.288, median age span 30; PATID 31172 = 66 consecutive rows aged 18-94; NEW: every multi-visit PATID sits on consecutive rows (100%): a counter sorted apart from patients; R code line 249 counts it as patient count) (LEAK-33, USE-10); time order within each block (no date to confirm): block profiles 0.957; past UTI over 20 bins 2.7% -> 7.5%, Spearman 0.956, no sawtooth; race, insurance, language, ethnicity flat over position (not sorted by site); urobilinogen "not reported" 0.73-0.85 -> 0 at bins 3+ (SPLIT-22); first 26% incomplete labels (rel < 0.26: 20,902; training bins 0-10 positive 5-17%, among nitrite-positive 22-60%; from bin 13 23-29% and 79-84%; validation same step) (USE-7, PROV); first 15.7% UTI_diag copies abx (agreement 0.998, alt_diag 0.000, n 12,622; later 0.58-0.61) (USE-7); vitals and O2/GCS pairs identical in every row; abxUTI = UTI_diag OR abx every row; ANTIBIOTICS 0.468/0.014, ANTIINFECTIVES 0.019/0.001, ANTIINFECTIVES_MISC 0.030/0.001 (LEAK-10); temperature clusters not value-ordered (fever: cluster 3 0.81, 2 0.53, 1 0.15, 4 0.07, 5 0.06); 199 / 999 / 15 counts; UTI_diag 16.4%, positive 65.1% vs 20.1%; 1,624 duplicates, 0.697 of 2,245 sets adjacent; windows test 27.3-30.4%, training 26.2-27.4%, training share 50.2-94.5%; 872-974 positives per window (MET-2); source metric ROC (S2 File.R metric="ROC", pROC::roc, ci.auc) (MET-3); R line 36 drops abx, dispo, UTI_diag, abxUTI.
Slightly off: Table 3 count 6,719 not 6,718; identical-input both-label sets 113 not 108; UTI_diag gain within 0.0016 per window not 0.0012 (all 0.8871; without -0.0016..+0.0015; urinalysis alone 0.868-0.887); TP-11: paper's 0.904 full model kept alt_diag, disposition, ANTIBIOTICS/ANTIINFECTIVES (we drop as post-decision): not like for like: add to notes.
Untested in part: other 45 med classes known before visit: ANTIFUNGALS 3.1x (13.8% vs 4.5%), ANESTHETICS 2.8x, COLONY_STIMULATING_FACTORS 4.3x with antibiotics; ratios to label 1.3-1.8x; 4.5% without antibiotics doesn't look like this-visit list, but discharge fluconazole common. Fix: one run per window without these classes; drop if AUC/log loss moves beyond noise, else note. (Should)
Observation: bins 26-40% still ~4-6% under expected positive rate (0.94-0.98 vs ~1.00 later): cut reasonable, label maybe slightly incomplete there; moving cut = curator weighing (USE-7).

</details>

<details><summary>Column audit</summary>

**Column auditor, 2026-11-30:** no edits to the definition.

No decision-changing leak. 178 features known by prediction point (ED diagnosis made, culture pending) except vitals/labs with unknown timing (already a kept potential leak). Med-class question real, worth nothing in score. One small cleaning inconsistency.
Files: four figshare files; S1 File.csv read; three docs left out with reasons.
Columns: ua_* (16) known before diagnosis; 10 grades ordered matching release scale; ua_ph, ua_spec_grav numeric (impossible SG missing); clarity, urobilinogen, color, nitrite nominal (CLEAN-14). ua_nitrite keeps "other" (109 rows, 36% positive) while grades map "other" to missing: inconsistency (minor). 27 symptom/exam flags from provider note: documentation independent of diagnosis (CVA 19.4% vs 18.7%, dysuria 58.3% vs 57.8%); 4 present-only flags -> "not documented" (CLEAN-10). chief_complaint, arrival, demographics nominal. UTI_diag = the decision corrected (USE-6), worth -0.0031..+0.0017 per window. Vitals *_First, O2_Dependency_First, GCS_First: k-means codes, unknown reading, unordered, kept on purpose (LEAK-10 weigh, LEAK-30). 28 blood labs k-means, up to disposition, missing 21% discharged vs 1% admitted (WBC): lab drawn = pre-decision fact (LEAK-30 kept). 40 past-diagnosis groups: Urinary_tract_infections Yes 12% of UTI-diagnosed visits (current visit not counted). 45 outpatient med classes: timing uncertain (problem 1).
Problems: 1. Med list timing unresolved; reason for dropping ANTIBIOTICS not established: among discharged with ED antibiotics, ANTIBIOTICS Yes 29.3% with UTI dx vs 56.1% without (a discharge script would be near-universal for discharged UTIs); ANTIBIOTICS almost subset of abx (0.8% Yes when abx No) — fits abx built partly from this list; other reading: "already on antibiotics before arrival" (culture positive 35.5% vs 53.2% within discharged-with-abx). Kept classes rise with ED antibiotics beyond class-count rise (5.10 vs 3.28, ratio 1.55): ANTIFUNGALS 2.8x, ANESTHETICS 2.85x, COUGH_COLD 2.4x, SKIN_PREPS 2.2x: some discharge prescriptions likely. Measured (LightGBM 9 windows): shipped 0.8871; drop all 45 kept classes 0.8871 (-0.0016..+0.0011); drop 6 most suspect 0.8873 (-0.0018..+0.0014); add back 3 dropped 0.8870 (-0.0013..+0.0012). Mildest: keep, reword note (timing unknown, maybe end-of-visit list; 29% figure; "Potential leak, kept on purpose: outpatient classes may include this visit's discharge prescriptions; worth under 0.002 AUC"); stricter: drop all 45 at no cost: curator.
2. ua_nitrite "other" (109) -> missing for consistency (CLEAN-14) or note why.
3. 741 rows (1.3%) every registration field missing at once (gender, race, ethnicity, language, marital, employment, insurance, disposition): failed join, spread across history; positivity 20.9% vs 27.5%; missingness not outcome-dependent: note (CLEAN-10).
4. Cluster codes correctly unordered (Hb cluster 1 maps to Hct 1 and 3; BUN 3 to creatinine 1); dtype probe's 37 flags fine; ua_ketones open_end resolved.
Nothing found: history counting current visit; flag documentation depending on dx; missing labs/vitals encoding outcome (work-up intensity); duplicate disposition columns (dropped).

</details>

<details><summary>Split audit</summary>

**Split auditor, 2026-11-30:** verdict right with notes.

Tree: Clinical Study, Samples: Over Time, Time: Inferred, Mar 2013-May 2016; use case later visits -> ORDER.order yes (rebuilt, evidence only time explains; judgement call SPLIT-22) -> ORDER.windows yes (9) -> ORDER.small no -> L-ORDER.windows (= split_leaf).
Rebuilt order evidence (raw): change points in the same 2% bin both blocks: urobilinogen "not reported" 0.88 / 0.85 at 4-6% then 0.01 / 0.04; clarity "not reported" starts 12-14% both; bacteria "none" at 26% / 24-26%. Paper split at random: each block a sorted random sample of the same period -> aligning by relative position right; misalignment ~0.4% of span (~5 days) at n=16,077. PATID monotone per block, numbering continues (1-43,940 training, 43,940-55,365 validation): renumbering in file order, no independent check. Seasonality amplitude 0.007 vs mean 0.27: no confirmation. Newest period complete (last 1%: 27.0% and 31.1% positive vs 27% middle; no unseen categories). Residual undercount at rel 0.26-0.32 (obs/exp 0.94-0.95) only on training sides: period-drop issue.
Horizon: source gives no refit cadence/horizon; label returns 24-48 h (Introduction) vs record "one to three days": align. Length: 3,200 visits = assumed refit cadence; ~2,000 kept rows/month over ~28.9 months -> ~7 weeks, not "about six weeks": fix. Gap: label final at release (fixed outcome horizon); 200-visit gap (~3 days) changes AUC -0.0003 mean, max 0.0013 (0.8876 -> 0.8873); dropping 200 oldest 0.8877: no gap. Time frame: 50% floor confines tests to newest ~37% (~Mar 2015-May 2016, ~14 months), already every season once; splits comment should give this reason for contiguous walk-back.
Options (IID target 9): 1,600 visits (~3.5 wk): 18 windows (or 9 covering 7 mo), 1,600 (~450 positives); 3,200 (implemented, ~7 wk): 9, 3,200 (~910), ~14 mo, training 50.2-94.5%; 6,400 (~3 mo): 4, 6,400 (~1,800), ~13 mo, splits_dimensions_off_protocol; 9,600 (~5 mo): 3, 9,600 (~2,700), ~14 mo; forced IID 3x3: 9 folds ~19,300, not allowed (order exists; SPLIT-8 n/a). Rec: keep 3,200, 9 windows, no gap.
Alternatives (LightGBM 300 trees): shipped 0.8876 (0.8767-0.8936); 200-visit gap 0.8873; forced IID 3x3 0.8888 (0.8853-0.8915); random 3,200-row tests from newest half trained on all other rows (future included) 0.8923: training on future gains ~0.005: small real step forward hidden by random folds: no reason to go IID.
Problems: 1. Rebuilt order a judgement call (SPLIT-22): no date; PATID no check; evidence consistent (change points within 2%, past-UTI growth, 40-bin profiles 0.96, last bins complete): keep Time: Inferred and caveat. 2. Splits comment corrections (SPLIT-12, SPLIT-15 Should): "six" -> "seven" weeks; reason for contiguous walk-back (floor -> newest ~14 months, all seasons); gap measurement (-0.0003); 24-48 h vs one-to-three days agree. 3. Drift in test windows (info): window 3 ua_urobili PSI 0.33 (reporting change); test 27-30% vs train 26-27% positives: deployment faces it: keep. 4. Patients unkeyable (USE-10): hidden-group probe none, near copies 0.6%: noted.
No split leak (label censoring at block ends, gap, block alignment tested).

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner, 2026-11-30:** an ED physician and a stewardship pharmacist; no models, one count check.

Fit approximate: one row = one real decision (treat/prescribe while culture pending); target culture proxies UTI; correction framing nominal (diagnosis input carries nothing).
1. Correction framing nominal and inconsistent (USE-6, USE-1): keeps UTI_diag, drops abx though both recorded at the same moment and use case says the model helps "add or withhold antibiotics"; paper uses both only as comparators ("optimal from the provider standpoint") = 2_month_survival_rate_prediction precedent (comparator is not an input); diagnosis adds 0.000 AUC (within 0.0012); trusted decision support fires once the urinalysis is back (paper's framing). Rec: reframe "at the urinalysis result, without the provider's decision" and drop UTI_diag (score unchanged; precedent; removes a field that copies abx in earliest 15.7%). Alternative: keep framing and justify why abx stays out.
2. Target proxy (USE-5): positive culture != treatable UTI; sick cohort (45% admitted, 58% ED antibiotics, AMS, sepsis work-ups): asymptomatic bacteriuria and contamination common; paper handles only via symptom rule and E. coli rule; threshold ambiguous (Methods ">10^4 CFU/HPF"; Limitations "10^2 to 10^5 cfu/mL"). Name in fit_reason.
3. Missing inputs always held: collection method (clean catch / catheter / indwelling), pregnancy, prior cultures and resistance, antibiotics last 30 days: name in fit_reason.
4. Vitals/labs as authors' k-means codes, not raw; timing fine under the declared prediction point (end of work-up); builder's potential-leak note only matters for an earlier point.
5. Medication classes: dropping ANTIBIOTICS/ANTIINFECTIVES/ANTIINFECTIVES_MISC right (20-29x with ED antibiotics); kept classes ANTIFUNGALS (15.6% vs 5.1%), ANESTHETICS, IMMUNOSUPPRESANT 3-5x higher with antibiotics (fluconazole co-prescribed, or sicker admitted patients): question (EV-6); check by disposition.
6. Cohort conditioned on a culture sent (provider decision): fine for use case; keep in `row`.
Test data: next six weeks at same system = deployment; repeat patients ungroupable = deployment (USE-10). Trust needs calibration plot and within-diagnosis performance (0.849 / 0.863 reassuring); distrust on catheterised/admitted (colonisation).
Metric partly: ROC AUC paper's primary (Metric.source, MET-5); decision = treatment threshold weighed vs antibiotic harm needs calibration; paper's sens/spec at "the optimal threshold for AUC" not cost-based (MET-7 n/a); would choose log_loss (MET-8; already 29-36% better than diagnosis rates); no PR AUC at 27% positives (MET-9).
Changes: reframe without provider's decision; name culture-vs-UTI proxy and missing collection method in fit_reason; optional antifungal-by-disposition check; consider log_loss if curator weighs MET-8 over MET-5.

</details>

<details><summary>Blind review</summary>

**Blind reviewer, 2026-11-30:** clean room and the public web only; it downloaded the public source itself to re-link rows. Later refuted: point 1's "sorting artefact" (the split audit and the mediator's dated check put the change points at the same relative positions in both blocks; the 0.84 is drift and the 0.68 comes from the interleaving); point 2's "no stated reason" reflects its lack of our notes, not a missing reason.

Verdict: include with changes; real task; but the temporal split rests on a row order that is not a time order; ~28% of source rows dropped without stated reason.
1. Temporal split on visit_order has no time behind it: public file has no dates; mapped 96.7% of prepared rows to source IDs (exact match on 127 stable columns); visit_order interleaves source training (IDs 1-64,310) and validation (64,311-80,387) by rank (first rows IDs 16722, 16723, 16724, 16725, 68492); rank corr with ID only 0.68. Source ID not chronological either: same-PATID rows adjacent (gap median 1, max 5); PATID not a person (ages within PATID span 31 years on average, sexes differ). LightGBM separates first vs second half of visit_order at AUC 0.84: a sorting artefact, not time. Paper used random 80/20. Change: random split; don't group by PATID; drop temporal claim.
2. ~28% rows dropped, no reason found: 57,861 of 80,387; dropped almost all IDs 1-~22,000 plus about half of IDs 64k-72k; those blocks 7-14% positive vs ~27% elsewhere; positive rate 22.7% -> 27.5%; dropped rows differ in GCS recording and UTI_diag rate. Maybe deliberate removal of an earlier recording regime but reason not stated in its brief. Change: keep all or document filter + reason.
3. UTI_diag is the comparator, not a predictor: ED diagnosis (ICD) made at ED departure; paper used it only as comparator ("ED medications and ED diagnosis were excluded"); not a pre-decision input; adds nothing (0.8848 vs 0.8849); circular in principle. Change: drop (other comparators already dropped).
4. Signal dominated by urinalysis: LightGBM all 0.885 (visit_order split) / 0.891 (random); urinalysis only 0.879 / 0.882; UTI_diag only 0.633 / 0.658; paper 0.904; ua_wbc alone 36% of gain; differences between methods may be small.
5. Preparation: labs/vitals k-means codes 1-5 unordered (categories right); source "not_reported" -> NaN mostly but "not documented" in abd_soft, alert, oriented, gen_neg (inconsistent, harmless); "other" folded into NaN loses a little; 63 rows identical features; source exact copies (IDs 16738/16739): dedupe.
6. No weight.
Real use: ED physician at departure deciding to treat before culture (2-3 days); real Yale EHR, CC BY 4.0; target culture >10^4 CFU (units inconsistent /HPF vs /mL).
Could not check: true dates / whether ID reflects time; patient identity; whether med classes are home meds; supplement tables.

</details>

<details><summary>Task gamer</summary>

**Task gamer, 2026-11-30:** the participant kit only; on the web, the PLOS ONE paper.

Verdict: could not game; nothing above noise.
Honest untuned LightGBM (300 trees, lr 0.05) on 9 windows: 0.8835 0.8925 0.8888 0.8867 0.8936 0.8889 0.8869 0.8908 0.8767, mean 0.8876 (paper 0.904 random). Noise: random column ±0.0013 per window, mean 0.8874-0.8879.
Exploits: none above noise. Flaws hurting honest model: none (train last 20,000 only 0.8843, -0.003: old rows help).
Nothing found: formats alone 0.503; missingness/"not documented" flags alone 0.731 = signal (microscopy missing when dipstick negative: missing ua_bacteria 0.111 vs 0.367 present; missing ua_wbc 0.064 vs 0.349; among microscopy-missing rows ua_leuk negative 17,121 of 21,000: lab reflex rule known before prediction; paper keeps "not recorded" category on purpose); visit_order as feature 0.8862; next-row agreement 0.604 vs 0.602 chance; label rate by gap flat (0.275/0.279/0.31, n=42); 0 test rows with exact feature copy in training (all 9 windows); rebuilt patient keys + earlier training labels: demographics+history 0.8877 (+0.0001), demographics 0.8868; patient-key counts over train+test 0.8874.
Drift: classifier last 6,400 training vs each test window AUC 0.58 (r0), 0.59 (r4), 0.62 (r8), top ua_spec_grav, age, ua_bacteria (mild); positive rate ~0.25 earliest tenth -> ~0.29 latest: real change over time, not an artefact.
After-prediction columns: UTI_diag alone 0.645; dropping 0.8873 (not needed; legitimate per prediction point); ED antibiotics, disposition, alternative diagnosis absent; past-history Urinary_tract_infections not a copy (Yes 1,139 of 9,478 UTI_diag Yes; 2,739 of 48,383 No).
All-row transforms: k-means (k=5) bins probably fit on whole cohort: leaks bin edges only; unmeasurable without raw values; minor. No single rule near full model. Lookup in public file possible (not a task flaw).
Could not check: real patient IDs; whether past history covers only earlier visits; k-means effect; no leak threads.

</details>

<details><summary>Precedent check</summary>

**Precedent checker, 2026-11-30:** read-only. Point 2's open check (a published unfitted rule) was run by the mediator: LightGBM beats every rule in all nine windows.

1. Keep UTI_diag as input (correction framing): departs, reason partly stated. Against: 2_month_survival_rate_prediction (USE-6, 2026-10-26 Lennart). For: breast_cancer_prediction (read given back 11-29 Lennart), bias_correction (USE-6), nhamcs_ed_death_after_triage. Drift: 11-27 Andrej dropped breast read; 11-29 Lennart gave it back; 11-30 both retired Trivial. Keeping UTI_diag follows Lennart 11-29.
2. Not Trivial: consistent (log loss 29-36% lower 9/9, like nhamcs 27-31%; unlike breast). Gap: TP-4 step 1 asks for a published unfitted rule (e.g. nitrite or leukocyte esterase positive): not scored (only fitted urinalysis 0.879).
3. Drop the 15.7% where UTI_diag copies abx: consistent (USE-7: bias_correction 10-15, heloc 11-04, web_page_phishing).
4. Drop further 15.7-26% for incomplete culture labels: no precedent; new mechanism (model fit on later rows expects 1.4-4x recorded positives; cut 0.26 read off the ratio): curator's call (empty-leaf rule).
5. Rebuilt order (visit_order, time_of="label", windows): consistent (SPLIT-22: wine_quality 11-13 Andrej, fremtpl2 11-20, labour_inspection; leaf like diabetes_130_us). Departs: (a) splits_comment doesn't say what would overturn the order (wine_quality does); (b) diabetes_130_us checked order against a dated outside fact: candidate here ICD-9 -> ICD-10 switch 2015-10-01, expected near 80% of the order. Interleaving the two blocks by relative position unprecedented but follows from paper's random 80/20 split.
6. Authors' k-means clusters over all rows (LEAK-30): consistent (keep settled 2026-10-19: bioresponse, taiwanese_bankruptcy, cooking_time) but those use "Potential leak, kept on purpose:"; here only the vitals timing has it: clusters need it too.
7. Exact duplicates dropped keep first: consistent with LEAK-16/18, wrong rule cited (PROV-6 is about duplicate datasets); 220 columns, 69% of duplicate sets adjacent: collection artefact (LEAK-18).
8. Metric.source roc_auc: consistent (paper's "primary measure", MET-5); TP-11 0.887 vs 0.904 random.
9. No Selection Bias tag on cultured cohort: weighing call (against: regensburg option text, weak; for: USE-8 "the marker stays" when setting shares selection; infrared_thermography 11-27).
Prompt (issue shape): keep provider's UTI diagnosis as input though the paper set it aside as comparator (as SUPPORT2)? Problem: 2_month (USE-6): "the source's task is an objective estimate set beside the physician's"; Taylor leave ED diagnosis out "to eliminate the influence of provider knowledge"; definition names no distinguishing fact; no score change (0.887 both, within 0.0012). Options: a keep + distinguishing fact (UTI_diag is the routine coded diagnosis held at disposition; SUPPORT2 estimates from a research interview) (matches breast 11-29, bias_correction) / b drop, ship paper's task (follows SUPPORT2 and source; loses correction use case; USE-7 15.7% drop then rests only on incomplete labels) / c keep + amend USE-6. Rec a; b equally defensible on scores.
Act on: #1, #4 (curator), #7 rule ID, #6 note, #5 overturn sentence; #2 check: score a published urinalysis rule on nine windows.

</details>

<details><summary>Advocate, opening brief</summary>

**Advocate, opening brief:** ship as defined, text-only fixes.

1. Real, not trivial (TP-4): LightGBM 0.887 over 9 windows vs diagnosis rates 0.645; log loss 29-36% lower 9/9 (like nhamcs, not breast); best single ua_wbc 0.794; urinalysis alone 0.879; gamer no exploit (±0.0013), no exact copies. Concedes: TP-4 step 1 (published unfitted rule, e.g. nitrite or leukocyte esterase) unscored: a check.
2. Rebuilt order backed (SPLIT-22): change points same 2% bin both blocks (urobilinogen 0.88/0.85 -> 0.01/0.04; clarity 12-14%; bacteria "none" 24-26%); past UTI 2.7% -> 7.5% (Spearman 0.956); 40-bin profiles 0.96; last bins complete. Blind's points consistent with time order: 0.84 first-vs-second half = drift; 0.68 rank corr with ID from interleaving; adjacent same-PATID = renumbering in file order. Future training gains ~0.005 (0.8923 vs 0.8876): random folds hide a step forward. Text fixes (SPLIT-12, SPLIT-15): seven weeks; reason for contiguous walk-back; gap test -0.0003; what would overturn the order; optional ICD-9 -> ICD-10 check (~80% of order).
3. First 26% drop follows USE-7 (Must): first 15.7% UTI_diag = abx (0.998); Table 3 6,717 only without them (precedents bias_correction, heloc, web_page_phishing); 15.7-26% incomplete labels (obs/exp 0.25-0.73 vs 0.93-1.09; nitrite-positive culture-positive 19-73% vs 76-87%); blind found the period independently (7-14% vs ~27%): confirms cut; its "no stated reason" from lacking notes. Concedes: 15.7-26% part unprecedented; cut point a curator weighing call.
4. UTI_diag legitimate input (USE-6): known at prediction point; <= 0.0016 per window; precedents breast (11-29), bias_correction, nhamcs; against 2_month. Mildest: keep + distinguishing fact (routine coded diagnosis at disposition vs SUPPORT2 research interview). Dropping equally defensible; neither blocks.
5. Leak questions settled by measurement (LEAK-10, LEAK-30): three anti-infective classes dropped (20-29x); dropping all 45 remaining 0.8871 = shipped (-0.0016..+0.0011); vitals/labs timing ~0.001; DP: legitimate at end-of-work-up prediction point. Fix: med note as "Potential leak, kept on purpose" with 29% figure; same note for authors' all-row k-means clusters (bioresponse, taiwanese_bankruptcy, cooking_time).
6. Repeat patients = deployment (USE-10): PATID unkeyable; hidden groups none, near copies 0.6%; rebuilt keys +0.0001.
7. Metric source's (MET-5): paper's "primary measure of model prediction"; log_loss (MET-8) a curator weighing call.
Minor cleanups: ua_nitrite "other" (109) -> missing (CLEAN-14); note 741 failed-join rows; cite LEAK-18 not PROV-6 for duplicates; culture-vs-UTI proxy and missing collection method in fit_reason (USE-5); record "one to three days" -> 24-48 h. None changes rows or score.

</details>

<details><summary>Critic, opening brief</summary>

**Critic, opening brief:** ship only after changes. Points 3 and 5 (the dated check, the unfitted rule) were run by the mediator: both agree with the definition.

1. Correction framing inconsistent and adds nothing: drop UTI_diag (USE-6 Must, USE-5 Must; 2_month precedent): use case "add or withhold antibiotics" yet abx dropped though recorded at same moment; diagnosis adds 0.000 (0.887 both, within 0.0016); paper used both only as comparators ("to eliminate the influence of provider knowledge"); DP, blind, precedent (option b) accept dropping; "the comparator is not an input". Remedy: drop UTI_diag, prediction point "at the urinalysis result, without the provider's decision"; scores same; row cut still covers first 15.7%. Fallback: keep with distinguishing fact vs SUPPORT2.
2. 26% period drop unprecedented, mechanism unverified (USE-7 Must; empty-leaf rule): 20,902 rows; cut read off model obs/exp; blind found no stated reason (dropped 7-14% positive vs ~27%); rows at 26-32% still 0.94-0.95. Remedy: curator decides cut; notes lead with model-free evidence (nitrite-positive culture-positive 19-73% before vs 76-87% after); record residual undercount.
3. Rebuilt order never checked against a dated fact (SPLIT-22 Should; diabetes_130_us): rank corr with ID 0.68; first vs second half 0.84 (drift or sorting artefact). Remedy: ICD-9 -> ICD-10 switch (2015-10-01) should fall near 80% of order (coded diagnosis / history columns); sentence on what would overturn; if it fails, random 3x3 (~+0.001: 0.8888 vs 0.8876).
4. Outpatient med classes may include this visit's prescriptions (LEAK-10 Must): ANTIFUNGALS 2.8-3.1x, ANESTHETICS 2.85x, COLONY_STIMULATING_FACTORS 4.3x with ED antibiotics; dropping all 45 costs 0.000; low cost ≠ harmless (timing unknown). Remedy: "Potential leak, kept on purpose" note with 29% figure, or drop all 45: curator.
5. No published unfitted rule scored (TP-4 Must): score nitrite-or-LE-positive on nine windows before Not Trivial stands.
6. Target proxy, ambiguous threshold (USE-5 Must, note): Methods ">10^4 CFU/HPF" vs Limitations "10^2 to 10^5 cfu/mL"; sick cohort (45% admitted): asymptomatic bacteriuria/contamination; collection method, pregnancy, prior cultures unavailable: name in fit_reason.
7. Note corrections (Should): k-means clusters "Potential leak, kept on purpose" (LEAK-30); duplicates cite LEAK-18/16 not PROV-6; splits comment "seven" weeks, 24-48 h vs one-to-three days, reason for contiguous walk-back (floor -> newest ~14 months, every season); counts 113 not 108, 6,719 not 6,718; ua_nitrite "other" -> missing (CLEAN-14); note 741 failed-join rows; paper's 0.904 kept alt_diag, disposition, anti-infectives: not like-for-like (TP-11).
Not argued: no exploitable leak, no split leak.

</details>

<details><summary>Advocate, rebuttal</summary>

**Advocate, rebuttal.**

Concedes 4-7 in part or full; disputes remedy in 1 and gate in 3; nothing changes rows/score except maybe cut position (2).
1. Drop UTI_diag: disputed as requirement, conceded as option: USE-6 makes anything known at prediction a legitimate input; "comparator is not an input" from one precedent (2_month); breast 11-29, bias_correction, nhamcs keep the comparator; abx is the decision corrected (feeding it would be circular, LEAK-10), diagnosis a separate recorded fact; score same (0.887), 15.7% cut stands either way: curator weighing call. Accepts definition must state distinguishing fact vs SUPPORT2, else critic's option b wins on consistency.
2. 26% drop partly conceded: cut point curator's call (empty-leaf); notes lead with model-free evidence (nitrite-positive 19-73% vs 76-87%) and record residual undercount (0.94-0.95 at 26-32%). Disputes "mechanism unverified": three independent facts (Table 3 6,717 only without early rows; nitrite step; blind found same low blocks independently); keeping rows ships known-incomplete labels (against USE-7 Must and target validity); conservative option = smaller cut, not keeping rows.
3. Dated-fact check conceded as check, disputed as gate: ICD-9 -> ICD-10 (2015-10-01, ~80% of order) cheap; add overturn sentence; order already evidenced (change points within 2%; past-UTI Spearman 0.956; last bins complete); 0.68 rank corr from interleaving, 0.84 first-vs-second half = drift; SPLIT-22 Should; if fails, random 3x3 differs ~0.001: verdict unchanged.
4. Med classes conceded: "Potential leak, kept on purpose" note with 29% figure; dropping all 45 equally cheap (0.8871): curator.
5. TP-4 unfitted rule conceded as check (expects far below 0.887; fitted urinalysis 0.879; log-loss gain 29-36% 9/9 nhamcs territory).
6. Target proxy conceded as fit_reason note (USE-5); culture is the outcome the provider waits for.
7. Note corrections all conceded (SPLIT-12, SPLIT-15, LEAK-18, LEAK-30, CLEAN-14, TP-11).
Both agree: no exploitable leak, no split leak.

</details>

<details><summary>Critic, rebuttal</summary>

**Critic, rebuttal.**

1. TP-4 rule unscored: concede (must score nitrite-or-LE rule on nine windows before not-Trivial; check, not blocker).
2. Rebuilt order: partly concede (0.68 from interleaving; 0.84 from drift), dispute "optional": all evidence internal; SPLIT-22 Should but nearest case diabetes_130_us checked a dated fact; ICD-9 -> ICD-10 (2015-10-01, ~80% of order) the only independent cheap test: require it; definition says what overturns; fallback random 3x3 (0.8888 vs 0.8876).
3. First 26%: concede first 15.7% (USE-7) and blind's independent finding; 15.7-26% cut curator's; record residual undercount (0.94-0.95 at 26-32%). Caveat: if UTI_diag dropped, 0-15.7% drop rests only on incomplete labels (cut still covers it).
4. UTI_diag: dispute: proposed distinguishing fact (routine coded diagnosis vs research interview) misses 2_month's reason ("the source's task is an objective estimate set beside the physician's", USE-6); Taylor did same ("to eliminate the influence of provider knowledge"); advocate doesn't answer inconsistency (antibiotic use case, abx dropped); first 15.7% coded diagnosis = abx (0.998): code partly built from treatment; worth 0.000. Remedy option b (drop, reframe "at the urinalysis result"); neither blocks; curator decides.
5. Leak questions concede (med-class note with 29%; drop-all-45 alternative; k-means note LEAK-30).
6. Repeat patients = deployment (USE-10) concede.
7. ROC AUC source metric (MET-5) concede; log loss curator call.
8. Minor: agree; missing from advocate's list: counts 113 not 108, 6,719 not 6,718; TP-11 note (paper's 0.904 kept alt_diag, disposition, anti-infectives).
Open: ICD-10 check required (critic yes); UTI_diag stays (critic drop; curator); 15.7-26% cut (curator).

</details>

<details><summary>Mediator</summary>

**Mediator, 2026-11-30:** the dated check (ICD-9 to ICD-10) and the published urinalysis rules run on the nine windows.

Judgment record: Verdict ship after changes. Validity: SEL holds; USE-1 approximate; USE-5 noted (culture stands in for UTI; threshold unit unclear); USE-6 holds both ways (framing to curator); USE-7 triggered, fixed (first 15.7%: diagnosis copies abx; 15.7-26%: labels incomplete; cut to curator); LEAK-10 triggered, fixed (3 anti-infective classes dropped; 45 classes need note or drop); LEAK-30 kept, note missing; LEAK-33 holds (ID, PATID, split dropped); SPLIT-22 holds (Time: Inferred; dated check agrees, doesn't prove); SPLIT-10 holds (no gap); USE-10 noted. Value: TP-4 not trivial (best unfitted rule 0.747 vs LightGBM 0.887); MET-5 roc_auc. Quality: CLEAN-14 (ua_nitrite "other"), CLEAN-10 (741 failed-join rows) small fixes/notes. Weighed: real EHR +, CC BY 4.0 +, 57,861 rows +, rebuilt order -, unkeyable patients -. For the curator: issues 1-2 framing and row-cut; neither changes score.
Exp 1 dated check (ICD-9 -> ICD-10, 2015-10-01; even volume Mar 2013-May 2016 -> ~0.795 of each block): UTI_diag (only current-visit ICD-built column; S2 Table lists both code sets) one significant change point at the same place both blocks: rel 0.731 training (LR 46), 0.736 validation (LR 6.6); after it coded diagnosis rate falls (0.179 -> 0.150; 0.168 -> 0.146), among positive cultures 0.42 -> 0.34 (0.40 -> 0.34), PPV 0.64 -> 0.67 (0.65 -> 0.69); culture and antibiotic rates unchanged: coding change, not patients. Non-ICD column also steps at 0.802 / 0.803 both blocks: GCS "not reported" 0.58 -> 0.69 (LR 261, 69), right at the even-volume estimate. No step in alt_diag (keyword), CCS past-history groups (fill gradually), chief complaint. Reading: ICD step ~6% of span early (~2.5 months at even volume; growing volume would explain, unconfirmable); both steps in the same 0.5% of both blocks: backs relative-position alignment; nothing contradicts; agrees, doesn't prove; fallback not triggered. ICD step inside test windows (~window 6 from newest): UTI_diag changes meaning between training and test.
Exp 2 TP-4 step 1 (9 windows; AUC mean (min-max); log loss with training-side cell rates; LightGBM log-loss gain): nitrite+ 0.642 (0.628-0.650), 0.525, 27-32%; LE+ 0.736 (0.721-0.748), 0.502, 25-30%; nitrite+ OR LE+ (sens 0.86, spec 0.63) 0.747 (0.734-0.757), 0.490, 23-28%; nitrite+ AND LE+ 0.630, 0.531, 28-33%; LE grade + 3 x nitrite (ranked, unfitted) 0.815 (0.807-0.825), 0.445, 16-20%; prior 0.601; LightGBM all 0.887 (0.875-0.894), 0.363. LightGBM beats every rule in all 9 windows: not trivial, settled.
Changes now: 1 splits_comment (SPLIT-12, 15, 22): "six" -> "seven" weeks; reason for walk-back (50% floor -> newest ~14 months, every season); gap measured (200 visits -0.0003); what overturns the order (a change point in one block only or at different relative positions); dated-check result. 2 Notes: period drop led by model-free evidence (nitrite-positive culture-positive 19-73% vs 76-87%), residual undercount 0.94-0.95 at 26-32% (USE-7); UTI_diag coding step at 0.73; TP-4 table; TP-11 (paper's 0.904 kept alt_diag, disposition, anti-infectives). 3 "Potential leak, kept on purpose:" note for authors' all-visit k-means clusters (LEAK-30; bioresponse, taiwanese_bankruptcy, cooking_time). 4 Cite LEAK-18/LEAK-16 not PROV-6 for duplicates; counts 113 (not 108), 6,719 (not 6,718). 5 ua_nitrite "other" (109) -> missing (CLEAN-14); note 741 failed-join rows (CLEAN-10). 6 fit_reason (USE-5): positive culture != treatable UTI; threshold unit ambiguous (CFU/HPF vs cfu/mL); collection method, pregnancy, prior cultures unavailable. 7 Record: "one to three days" -> 24-48 h.
Issues (ranked): 1 Rows 15.7-26% (USE-7 Must; cut a weighing call; no precedent; empty leaf): first 15.7% agreed; advocate: three independent facts (Table 3 only without early rows; nitrite step; blind found same low blocks); critic: cut read off model obs/exp. Options 0.26 (current) / 0.157 only / in between.
2 Keep UTI_diag (USE-6; <= 0.0016 per window): advocate: breast (11-29), bias_correction, nhamcs keep comparator; routine coded diagnosis vs SUPPORT2 research interview. Critic: 2_month reason; paper excluded it "to eliminate the influence of provider knowledge"; abx dropped though antibiotic use case; copies abx early. New fact for drop: coding shifts inside test period (sensitivity 0.42 -> 0.34). Options a keep + distinguishing fact / b drop + reframe "at the urinalysis result" / c amend USE-6.
3 Accept rebuilt order (SPLIT-22 Should): critic's required check done, agrees, can't prove; rec accept Time: Inferred with caveat.
4 45 outpatient med classes (LEAK-10): ANTIFUNGALS 2.8-3.1x with ED antibiotics; dropping all 45 same score (0.8871); options kept-on-purpose note with 29% / drop all 45.
5 Metric (MET-5 vs MET-8): ROC AUC paper's one deliberate choice; DP prefers log loss; rec keep roc_auc.
6 Selection Bias tag on cultured cohort (USE-8 weighing).
Agreed facts: 80,387 x 220 -> 57,861 x 180, 27.5% positive; PATID not a patient key (USE-10); no exploitable leak, no split leak; leaving out vitals/labs, UTI_diag or 45 classes changes AUC <= ~0.002.
Gamer exploits mapped (none above ±0.0013): missingness flags (lab reflex) CLEAN-10 legitimate 0.731; visit_order as feature LEAK-33/time_of="label" known 0.8862; rebuilt patient keys USE-10 known +0.0001; UTI_diag USE-6 known -0.0003; k-means over all rows LEAK-30 known, note missing, unmeasurable; past-history UTI LEAK-10 not a copy. No measured size differs from the definition.
Horizon: window 3,200 visits ~7 weeks (~2,000 kept visits/month); no gap (culture 24-48 h ~130 visits, < 5% of window); tests cover newest ~28,800 rows ~14 months (~Mar 2015-May 2016); training 50.2-94.5%; 872-974 positives per window. Options: 1,600 (~3.5 wk) 18 windows; 3,200 9 (implemented, rec.); 6,400 (~3 mo) 4 (off protocol); 9,600 (~5 mo) 3; forced IID 3x3 not allowed (order exists).
Consistency: followed rebuilt order (wine_quality, fremtpl2, labour_inspection; leaf like diabetes_130_us, now dated-checked); first 15.7% drop (bias_correction, heloc, web_page_phishing); not trivial like nhamcs (log loss 23-36% better); k-means kept (2026-10-19); source metric. Departures: keeping UTI_diag vs 2_month (issue 2); 15.7-26% cut unprecedented (issue 1). Reflection for issue 2: what sets this apart from SUPPORT2 now that the coded diagnosis shifts over time?

</details>

<details><summary>Second round 2026-12-01: Mediator</summary>

**Mediator: `ed_uti_urine_culture_prediction` (second round, PR #169, 2026-12-01)**

One experiment, on the blind reviewer's patient-grouping claim, run on the raw `S1 File.csv`.

**Recommendation (judgment record)**

```text
Verdict: ship after changes.
Validity: SEL holds; USE-1 holds (approximate fit; no longer a "clinical decision correction" task after issue 2);
USE-6/LEAK-10 hold (`UTI_diag` dropped, D2 stands); LEAK-25 triggered, recovered by the 26% cut (D1 stands; re-cite
from USE-7); LEAK-10 second clause: the 45 medication classes kept with a note (D4 stands; the traceable part is now
tested and shows no discharge signature); LEAK-30 kept with a note; SPLIT-22 holds (D3 stands, stronger than
recorded); SPLIT-10 no gap holds by measurement (-0.0003 / -0.0004), but the `time_of="label"` wording is wrong;
SPLIT-12/15 horizon stands (H), calendar text wrong.
Value: TP-4 not trivial (0.887 against 0.815 for the best unfitted rule); MET-5 ROC AUC (D5 stands).
Quality: CLEAN-10 departure ("Unknown"/"Patient Refused" left as levels), to fix; `ams` recording step in the test
period (issue 3).
Markers: `Selection Bias` falls (issue 1); `Data Quality Issue` falls on its stated reason (issue 2).
Weighed: real EHR data, CC BY 4.0, 57,861 rows +; rebuilt order, unkeyable patients -.
For the curator: issues 1-3, all marker or recording calls; none moves the score by more than 0.001.
```

**The past decisions**

| Decision | Ruling | What was tried |
|---|---|---|
| D1: cut the first 26% (issue 1 D) | **stands** | Model-free nitrite-positive rate 0.14-0.60, then about 0.80 flat from 0.26. Kept-order slope z +0.27; obs/exp residual trend +0.024 (SE 0.042). 26% beats 0%/15.7%/32% on both metrics (claim auditor). Rule citation is wrong (USE-7 lapsed with issue 2): LEAK-25. |
| D2: drop `UTI_diag` (issue 2 B) | **stands** | 0.8872 without, 0.8863 with. Paper and R code drop it. Consistent with 2_month_survival; pips2 set apart by a stated fact. Missed consequence: the correction framing and the better-data check (below). |
| D3: rebuilt order as time (issue 3 A) | **stands**, stronger | Seasonal peaks in the phase time predicts (shortness of breath F 7.9, January; falls in winter; culture positivity in summer; fever period 11.5 months, p = 0.004). Two one-bin urobilinogen outages at the same positions in both blocks. Site sort ruled out (no saw-tooth). Patient sort ruled out (below). Further aligned steps: RDW, Basophils, `ams`. Forward vs random training on the same windows: +0.0006 AUC, so the stakes are low. |
| D4: keep the 45 medication classes with a note (issue 4 A) | **stands** | Discharge signature (discharged/admitted OR ratio): 3.5-13.4 for the dropped three; 0.9-1.5 for the kept classes with ≥1% prevalence. Mantel-Haenszel ORs stratified by list length about 1.5. Drop-all gain: AUC +0.0002, log loss -0.0002 (column auditor); +0.0001 (task gamer). The note's figures are unstratified and need correcting. |
| D5: ROC AUC from the source (issue 5 A) | **stands** | "primary measure of model prediction"; the R code tunes on `metric="ROC"`. LightGBM beats logistic regression 9/9 on AUC, log loss and Brier. |
| D6: `Selection Bias` (issue 6 B) | **falls** (issue 1) | The specific "No marker when" clause in selection.md covers a selection that is how the label comes to exist (heart_disease; Andrej's own 2026-10-15 granted-loans line). The definition's `fit_reason` says the use case shares the selection. The 2026-10-31 screening said no marker. No distinguishing fact was given. |
| H: nine windows of 3,200 visits, no gap | **stands** | Floor 0.502-0.945. Count target 9 met. A 200-visit gap gives -0.0003, and dropping the last 150 training rows gives -0.0004. The split auditor shows 9 × 3,200 equals the 50% floor almost exactly, so the length reads as derived from the count. The source gives no cadence, every length is assumed, and the auditor recommends keeping 3,200. The calendar text is wrong (changes 7-8). Lennart may reopen it under SPLIT-12; the auditor's options table (2,000 / 3,200 / 6,400 / 9,600) is ready. |

**Disputed fact settled: does the file order group a patient's visits (blind reviewer)?** No. The blind reviewer's "99.998% of patients on a contiguous run of IDs" follows from how `PATID` is built: it falls once in 80,386 steps. My test asked whether rows that share `PATID` are the same person.

| Adjacent rows sharing `PATID` (25,021 pairs) | Agree | Random pairs agree |
|---|---|---|
| gender | 0.567 | 0.558 |
| race | 0.384 | 0.369 |
| ethnicity | 0.647 | 0.636 |
| age within 3 years | 0.111 (median gap 22 years) | 0.089 |

`PATID` groups strangers. This agrees with the claim auditor (adjacent rows agree on 7 fields at chance after deduplication: 0.0026 vs 0.0014, and 0.0024 vs 0.0022) and the split auditor (0.21% adjacent near-twins against about 30% expected under a patient sort). The blind reviewer's remedy, `PATID` as a group key, would group unrelated visits and is rejected. The only residual is a returning patient across the cutoff without a key, which is the use case (USE-10) and is already in `splits_comment`.

**Changes to make now (no decision needed)**

1. Rows bullet: cite **LEAK-25** (recovered by a located drop), with USE-7 kept as history for the 15.7% part.
2. CC-5 and CC-12 (TP-11, EV-1): the paper's own figures reproduce only *with* the defective rows (18,284 positives; validation 1,616 / 1,712 diagnosed, 99.6% / 98.9% given antibiotics; History of UTI 2,764 / 2,025). Only Table 3's diagnosis row (4,152 / 6,717) matches the cut file. So the defect sits in the authors' analysis data, and the 0.904 is further from like for like.
3. Wording (EV-1):
   - "culture and antibiotic rates stay/unchanged" (lines 138, 167) becomes "change by under 4 points, against the diagnosis's fall" (0.267→0.290 and 0.255→0.293; `abx` 0.583→0.616 and 0.505→0.529);
   - the change point is 0.739 / 0.736;
   - per-window bounds: "within about 0.002" (`UTI_diag`, measured 0.0024) and "-0.0021 to +0.0003" (the 45 classes).
4. PR body and record:
   - "first 26%" becomes "first 15.7%" for the diagnosis copying `abx` (0.84-0.87 equal over 0-26%; 1.000 / 0.989 up to 15.7%);
   - state that the dataset no longer counts toward the correction gap (USE-6 framing after issue 2).
5. Medication note (LEAK-10): replace "ANTIFUNGALS 2.8-3.1, ANESTHETICS 2.85 times beyond the class count" with the stratified ORs (ANESTHETICS 1.48 / 1.32, ANTIFUNGALS 1.47 / 1.62, discharged / admitted). Add three facts:
   - the discharge signature was tested and is absent;
   - ANTIBIOTICS rises among admitted visits too (OR 27.9), so "this visit's prescription" is one of two readings for the dropped classes;
   - the list length rises by 1.4-2.6 classes with ED antibiotics, with nil gain.
6. `fit_reason` (USE-8):
   - vitals and labs ship only as the authors' all-visit k-means codes;
   - there is no patient history (no key, no earlier cultures).
7. `splits_comment`, calendar (SPLIT-12):
   - "5-7 weeks per window, nine windows about 12-14 months (ICD anchor / even volume)";
   - name the refit cadence (every 1-2 months) as assumed, the source being silent.
8. `splits_comment`, `time_of` (SPLIT-10):
   - state that `visit_order` is the visit's order (the prediction point), declared `label` only to keep it out of the inputs, as fremtpl2;
   - the 130-180 cultures still pending at each window start are accepted on the measured -0.0003 / -0.0004.
9. `splits_comment`, order evidence (SPLIT-22): add the seasonal phases, the two urobilinogen outages, the site and patient sorts ruled out, and the aligned RDW, Basophils and `ams` steps. Say that the 0.96 profile correlation is mostly trend (first differences -0.16 to +0.19).
10. Notes: RDW "not reported" 0.11 → 0.29-0.30 at 0.46-0.48 of both blocks, training only. Basophils cluster 1 0.47 → 0.33 and cluster 3 0.21 → 0.34 at 0.60 of both blocks, just before the first test window. Both are reporting changes a deployed model meets.
11. CLEAN-10 (Should, explicit table row "don't know, refused, not asked → missing"; precedent anes_voting_2026): set "Unknown" (race 250, ethnicity 176, maritalStatus 78, employStatus 82) and "Patient Refused" (race 601, ethnicity 100) to missing. Nobody argued an exception. This changes the data, so it waits for the curator's rebuild ask.
12. Follow-up record: screen the ARMD urine cultures as their own candidate (selection.md "better data"). The screening's reason for passing them over ("no clinician column") went with issue 2. This one ships either way; both sides agree.
13. Regenerate the README, re-run `dataset check`, and append the CHANGELOG entry.

**Issues for Lennart, ranked**

1. **Remove `Selection Bias`? (USE-8 with selection.md "No marker when"; Andrej's B implemented; falls)**
   - *Problem:* the marker was added "for the cultured cohort". The clause says no marker when the selection is how the label exists, and a culture result exists only when a culture is sent.
   - *Effect:* none on scores; it mislabels the record for anyone filtering by marker.
   - *Advocate (conceded):* heart_disease and amr_uti_antibiotic_resistance carry no marker; `fit_reason` says the use case shares the selection.
   - *Critic:* the same, plus a same-curator inconsistency with 2026-10-15.
   - *For keeping:* Andrej cited "the marker stays either way" (Lennart, 2026-10-27). The narrower clause later in the same section wins within its scope.
   - *Options:* (a) keep (implemented), with a stated fact: the authors' symptom filter (80,387 of 560,515 ED visits) is narrower than what a health system would score once a culture is sent; untested; (b) remove; (c) reopen heart_disease and the loan datasets; (d) amend the clause.
   - *Recommendation:* b, unless (a)'s fact is checked and holds.
   - *Reflection:* the first panel's AI recommended B without weighing the clause, so the AI and the curator erred together.
2. **Remove `Data Quality Issue`? (selection.md marker table, "damage that cannot be undone or repaired"; LEAK-25 recovered cases; Andrej's D implemented; falls on its stated reason)**
   - *Problem:* the CC line's reason ("confined, cannot be exploited, 3%") argues that no damage remains.
   - *Advocate's best evidence:* the cause is inferred; the defect is in the authors' analysis data; american_companies_bankruptcy kept the marker after a repair.
   - *Critic's best evidence:* the cut removed the defective rows. Model-free tests show the kept rows flat (z +0.27; trend +0.024, SE 0.042). The 0.94-0.95 ratio is a model ratio of about 190 positives, all on the training side. caracas, account_debt, fraud_detection (which also dropped a partly depressed band) and Andrej's noaa_storm carry no marker.
   - *By rule:* the marker table's text favours the critic. The source-data fact belongs in CC-5 / CC-12 (change 2).
   - *Options:* (a) keep with that fact written as an exception; (b) remove; (d) amend the marker's meaning to cover cut damage, with american_companies_bankruptcy as the case.
   - *Recommendation:* b.
   - *What would settle it:* whether Lennart reads the marker as covering damage in the source's analysis data that our rows no longer carry.
3. **`ams` stops recording "0" inside the test period (recording change, the bundle check's guidance to raise; CLEAN-10; new)**
   - *Problem:* the share of "0" falls from 0.05-0.06 to 0.00-0.01 at 0.84-0.86 of both blocks. The newest 3-4 test windows see a present-only flag, while training learned 0 / 1 / missing.
   - *Effect:* small. Present-only recoding gives AUC 0.8874 and log loss 0.3630 against 0.8868 and 0.3634 (per window -0.0023 to +0.0027).
   - *Options:* (a) note only; (b) add `ams` to `PRESENT_ONLY_FLAGS`, as the four other flags already are; (c) drop `ams`.
   - *Recommendation:* b. It is consistent with the definition's own treatment, and a sparse documented "0" carries little.
   - *For (a):* a deployed model meets the recording change, as with RDW.

**Agreed facts**

- 80,387 visits / 55,365 PATIDs / 18,284 positives in the file. 57,861 kept, 27.5% positive.
- The 26% cut removes a located label defect.
- `PATID` keys no patient.
- The order is time (D3 evidence).
- LightGBM 0.887 (0.877-0.894); best unfitted rule 0.815; calibration within 0.02 in every window.
- No exploit above random-column noise (±0.001 mean).
- Nine windows at 0.502-0.945 train share, 872-974 positives each.
- Vitals and labs add about 0.001; `UTI_diag` adds nothing; the 45 classes add nothing.
- Both briefs and both rebuttals agree on everything except the `Data Quality Issue` marker.

**Task gamer's exploits, mapped**

- Exploit 1, the medication lists carrying the ED decision: LEAK-10. **Known**, covered by the definition's "Potential leak, kept on purpose" note on the 45 classes. Measured gain +0.0001 (-0.0028 to +0.0016), matching the note's "no gain". Not an issue; change 5 tightens the note.
- Everything else found nothing:
  - pending-label tail (-0.0004, SPLIT-10, consistent with H);
  - rebuilt patient key (±0.0002, LEAK-42/43);
  - all-row counts (LEAK-30 sense, -0.0001);
  - k-means bins (the known LEAK-30 note);
  - format artefacts and near-copies.

**Consistency with precedent**

- Consistent:
  - D2 with 2_month_survival_rate_prediction (pips2 set apart by a stated fact);
  - D1 with the LEAK-25 recovered cases, closest fraud_detection (re-cite);
  - D3 with wine_quality, fremtpl2, diabetes_130_us;
  - D4 with onlinenewspopularity, now with the traceable part tested;
  - D5 with MET-5's labour_inspection_compliance; the log-loss siblings had no single source metric.
- Departures without a distinguishing fact:
  - `Selection Bias` against heart_disease and the 2026-10-15 clause (issue 1);
  - `Data Quality Issue` against the LEAK-25 recovered cases and noaa_storm (issue 2).
- The CLEAN-10 "refused" fix follows anes_voting_2026.

**Points that span datasets (to the knowledge skills or a GitHub issue, not an issue here)**

1. Schema: there is no way to declare a rebuilt order that is the prediction time but no input. `time_of="label"` is used for it (here, fremtpl2), and the generated README then states that "every training label was known at its window's start", which is false for a delayed label.
2. LEAK-25's "located by a rule that does not read the label": say whether a boundary placed from label rates (here; fraud_detection) qualifies, and add a pattern for measurably incomplete labels cut where a model-free test levels out (devil's advocate, O2).
3. selection.md: state that "No marker when" narrows "the marker stays either way" (Lennart, 2026-10-27).
4. `Data Quality Issue` after a repair or cut: american_companies_bankruptcy vs the LEAK-25 cases. Amend if Lennart keeps the marker here.
5. A reframing decision (here issue 2) should re-run the screening's better-data and gap checks.
6. Checks: a value that vanishes from a mostly-missing flag (`ams`) and partial missingness steps (RDW) escape `dataset check`. Candidate for an info check.
7. `decision_register.py` files the USE-6 outcome as "keep" though it was a drop; the parser reads the question, not the option (precedent checker).

</details>

<details><summary>Second round 2026-12-01: Devil's advocate</summary>

**Devil's advocate: `ed_uti_urine_culture_prediction` (second round, PR #169), 2026-12-01**


**Overall:** none of Andrej's decisions falls. Two problems were missed. Both come from issue 2's change of framing, which later steps never caught up with.

**Part 1: overlooked problems I confirmed**

**O1. The "better data" verdict rests on a reason issue 2 removed (P6 value / better-data check; Should).**
- **Problem:** the screening of 2026-11-30 turned down the ARMD culture datasets because they "carry culture results but no column for the clinician's diagnosis or treatment". After issue 2 B the task has no clinician input either, so that reason is gone. Nobody re-ran the comparison.
- **Evidence:** the ARMD Dryad record (Stanford, 283,715 adult patients, 1999-2024) holds urine, respiratory and blood cultures with a `was_positive` flag. It has negative cultures and real dates. Sibling releases exist for UT Southwestern, East Carolina and MGB.
  - Not tested: whether ARMD has the urinalysis and symptoms at a comparable prediction point. That is what the comparison would turn on.
- **Effect on the task:** the purpose has changed. The PR adds this dataset as a "clinical decision correction" replacement for `breast_cancer_prediction`. After issue 2 it is the paper's urinalysis-to-culture task. The PR table says so ("no clinician input any more").
  - It still adds a task the benchmark lacks. The only UTI sibling, `southern_denmark_hospital_uti`, is hospital-acquired UTI at admission, a different task. `acute_inflammations` is likely generated.
  - It is not trivial (LightGBM 0.887 against 0.747 for the best published rule).
  - So it does not fill the gap it was added for, but it is worth shipping on its own merits.
- **Options:**

  | Option | What it does | Pro | Con |
  |---|---|---|---|
  | A | Ship as is | the task is real, not trivial and open | a larger, dated alternative may exist |
  | B | Ship, and screen ARMD urine cultures as a new candidate for the same task | keeps the dataset; tests the alternative | one more screening |
  | C | Park until ARMD is screened | avoids a possible replacement | blocks a clean dataset |

- **Recommendation:** B. Also say in the PR and in the record that this dataset no longer counts toward the correction gap; four datasets remain for it.
- **Reflection:** a question nobody asked. A reframing decision should re-run the parts of the screening that depended on the old framing: the better-data search and the gap.

**O2. The row cut still cites USE-7, which no longer applies, and no rule covers the case.**
- **Problem:** USE-7 is about a row "that lacks the input the prediction acts on". With `UTI_diag` dropped, the cut rests only on incomplete labels. The rows bullet in `dataset.py` still cites USE-7.
- **Evidence:** a grep of today's knowledge files finds no rule on incomplete labels. The critic pointed this out in round one, but the definition's citation and the PR body were not updated.
  - The PR body says the diagnosis copies `abx` in "the first 26%". My count: `UTI_diag == abx` in 0.97-0.999 of rows at 0-16%, and 0.61 at 16-20%. The definition's 15.7% is correct; the PR body is not.
- **Effect:** text only. The cut itself holds (D1 below).
- **Options:** fix the citation (USE-5, how the source built its label, with the case-by-case clause) and the PR body sentence. Optionally draft a rule: drop a stretch whose labels are measurably incomplete, by a model-free test, cut where that test levels out.
- **Recommendation:** fix both. Draft the rule as a separate guidance change.
- **Reflection:** a rule is missing, and a citation was not updated after a change of framing.

**Gaps I looked at and found sound**
- **Defect in other columns of the kept rows:** sound. "Not reported" shares over the kept 74% step in two places, both at the same position in both blocks:
  - RDW goes from 0.11 to 0.24-0.31 at about 46% of each block (correlation between blocks 0.98).
  - GCS steps at 0.80.

  These are reporting changes the deployed model would also face, not linkage gaps. The RDW step is not in the notes; a one-line note would help.
- **Prediction point moved earlier, so the vitals and labs are more suspect:** sound on the score. On the shipped windows, without vitals and labs: ROC AUC 0.8863 against 0.8871, log loss -0.0009 to +0.0031 per window.
- **Positives drift from about 25% to 29%:** sound. The drift is case mix:
  - the cross-fitted log-odds residual trend over the kept order is +0.024 (SE 0.042);
  - the culture-positive rate among strong urinalyses is flat (z -0.28);
  - the newest periods' z +3.0 is real population change, not label censoring.
- **Outcome ascertainment:** sound. A culture is sent in every row by the cohort definition, and the culture-positive rate among nitrite-positive visits is stable at 0.78-0.83 after the cut.

**Part 2: the decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| D1: issue 1, drop the first 26% of each block, `Data Quality Issue` marker (D) | Andrej, 12-01 | the defect shows the extraction is bad and may reach the kept 74% | culture-positive rate per 4% bin among nitrite-positive and strong-urinalysis visits; trend over the kept rows; cross-fitted observed/expected per 5% of the kept order | recorded: confined from 26% on, residual 0.94-0.95 at 26-32%. Mine: nitrite-positive 0.78-0.83, flat (slope z +0.27); strong urinalysis 0.82-0.92, flat (z -0.28); obs/exp 0.95-0.98 in the first 15% of the kept order, then 0.98-1.06, residual trend +0.024 (SE 0.042) | stands | USE-5 (USE-7 cited wrongly, O2) |
| D2: issue 2, drop `UTI_diag`, prediction point at the urinalysis (B) | Andrej, 12-01 | the dataset loses the correction purpose it was added for; A was defensible | read the use case and the PR; the score is the same either way (0.887) | as recorded | stands as a task decision; the purpose and better-data follow-up was missed (O1) | USE-6; 2_month precedent |
| D3: issue 3, rebuilt order as time (A, no note) | Andrej, 11-30 | order sorted by something else | new test, independent of the ICD check: annual cycle of fever and respiratory complaints over the rebuilt order | fever: strongest period 11.5 months, shuffled-bin p = 0.004, peak at about Feb-Mar in both blocks; fever or shortness of breath: period 12.0, p < 0.002; shortness of breath peaks at month 11.4 / 12.0 (Dec) in the two blocks | stands (stronger than recorded) | SPLIT-22 |
| D4: issue 4, keep the 45 medication classes with a note (A) | Andrej, 12-01 | they hold this visit's discharge prescriptions, now after the earlier prediction point | rise with ED antibiotics among discharged against admitted visits (a discharge prescription exists only for the discharged); rise with the diagnosis at a negative culture | the 3 dropped classes show the discharge signature (discharged/admitted 3.6-13.4). Kept classes: ANTIFUNGALS 2.79 vs 2.65 (1.05), ANESTHETICS 1.26, nearly all 0.9-1.5; with the diagnosis at a negative culture about 1.0. Dropping the 45: ROC AUC -0.0005, log loss +0.0003 | stands; the note can say the discharge signature was tested and is absent | LEAK-10 |
| D5: issue 5, ROC AUC from the source (A, no note) | Andrej, 11-30 | the decision acts on probabilities; the base rate drifts (tests 27-30% positive against 26-27% in training); task probe ranks random forest above linear on ROC AUC but below it on log loss | read MET-5; claim audit: the authors' R code tunes with `metric="ROC"` | tuned by it, so a deliberate choice | stands | MET-5 over MET-8 |
| D6: issue 6, `Selection Bias` marker (B) | Andrej, 11-30 | none | none | | stands | USE-8 |
| H: nine windows of 3,200, no gap | Andrej, 11-30 / 12-01 | | 200-visit gap -0.0003 (split audit); not re-run | | stands | SPLIT-10, SPLIT-12 |
| Built in, not argued: exact duplicates dropped; 724 failed-join visits kept; cluster codes unordered; vitals as `*_First` | definition | | the vitals/labs gain above; nothing else run | | stands | LEAK-18, CLEAN-10, CLEAN-14 |

**What I'd ask the curator to decide**
1. Screen ARMD urine cultures as a candidate for the same task, and state in the PR and the record that this dataset no longer fills the correction gap (O1). It still ships.
2. Fix the text:
   - the USE-7 citation for the row cut (O2);
   - the PR body's "first 26%" for the diagnosis copy (it is 15.7%);
   - optionally, a note on the RDW reporting step;
   - optionally, a line in the medication note that the discharge-prescription signature was tested and is absent.

Sources: [ARMD on Dryad](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp), [ARMD preprint](https://arxiv.org/pdf/2503.07664), [ARMD-MGB](https://physionet.org/content/armd-mgb/)

</details>

<details><summary>Second round 2026-12-01: Claim audit</summary>

**Claim auditor, fresh panel (phase A): ed_uti_urine_culture_prediction**

I tested the decisive claims in the claims list on the raw `S1 File.csv` and on the definition's own `_clean`, which I imported from `dataset.py` and ran with module constants overridden for the variants. The output matches the participant kit: 57,861 x 179, same columns. The model checks are untuned LightGBM (n_jobs=2, seed 0) on the nine windows of 3,200 rows, each trained on every earlier row. I did not read the record's `## Review` or `decisions.md`.

**Bottom line.** Nothing that bears on validity is refuted:
- **Row cut:** a sharp label defect sits before 0.26 and the cut removes it.
- **Visit order:** it is time order, and both blocks align by relative position.
- **ICD-10 check:** it holds as worded ("agrees, does not prove").
- **Model numbers:** they reproduce to within about 0.001.
- **Paper quotes:** all are verbatim.

The refutations are wording and one finding that changes the story behind the defect (point 2 below).

**Results**

| # | Claim (where) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 18, 79 | 80,387 visits, 220 cols, 55,365 PATIDs, 18,284 positives (CC intro, R-S) | Count in raw | holds | 80,387 x 220; 55,365 PATIDs; target yes 18,284; the paper says the same: "80,387 ED visits (55,365 patients)" | — |
| 30, 31, 33, 77 | The file is in time order inside each `split` block, and the blocks align by relative position (CC-4) | Not-reported rate per 0.5% bin in each block | holds | Urobilinogen not reported 0.83-0.92, then 0.00 from bin 11 (5.5%) in **both** blocks. Lymphocyte count not reported 1.0, then about 0.22 from bin 11 in both. One sharp step at the same position in both blocks; a site-sorted or batch-sorted file would show several. | SPLIT-22 |
| (implied) | The order is visits in time, not patients sorted with their visits together | Agreement of 7 registration fields and age ±1 in adjacent rows, against random pairs and lags 2-1000, after removing exact duplicates | holds | Training: adjacent 0.0026 vs random 0.0014, and lag 2+ already at chance. Validation: 0.0024 vs 0.0022. Before deduplication adjacent rows match at 0.026; exact duplicate rows explain all of that excess. | SPLIT-22, LEAK-16 |
| 34 | `UTI_diag` has a single change point at 0.731 / 0.736; GCS changes at 0.802 / 0.803 (CC-4) | One-change-point likelihood scan on kept rows per block | holds (small offset) | `UTI_diag`: 0.739 (rate 0.175 to 0.149) and 0.736 (0.167 to 0.145). GCS not reported: 0.802 (0.591 to 0.679) and 0.803 (0.585 to 0.664). The 50-bin profile shows no second step. | SPLIT-22 |
| 34, 35 | The ICD switch is expected at 0.795 at an even volume; a growing volume explains the early step | Arithmetic, plus a search of the paper for volume growth | 0.795 holds (31 of 39 months); the explanation is untested | The paper gives only the total of 560,515 ED visits and no volume trend. The GCS step (0.80) fits the even-volume date better than `UTI_diag` (0.74), so the ICD-10 label on that step is not unique. The definition already says "agrees with the order and does not prove it", which is the right strength. | SPLIT-22, EV-1 |
| 21 | At the `UTI_diag` step "the culture and antibiotic rates stay" (CC-1) | Rates before and after 0.733 per block | **refuted (wording)** | Positive culture 0.267 to 0.290 (training) and 0.255 to 0.293 (validation). `abx` 0.583 to 0.616 and 0.505 to 0.529. Both move 2-4 points, in the opposite direction to `UTI_diag`, so the coding-change reading still holds. | EV-1 |
| 36 | Culture labels are incomplete before 0.26: nitrite-positive visits 19-73% culture positive vs 76-87% later; 5-17% positive per 2% bin vs 23-29% (CC-5) | Per-2%-bin positive rate, overall and among nitrite-positive visits | holds (ranges a little narrow) | Positive per bin in bins 1-10: 0.04-0.10 in both blocks. Ramp: bin 11 0.188/0.158, bin 12 0.177/0.180. From bin 13 (0.26): 0.19-0.34. Nitrite-positive: 0.14-0.60 early, then about 0.80 flat from bin 13. Edge values fall slightly outside the quoted ranges (training bin 11 is 0.188 > 17%; validation later bins reach 0.339 > 29%). | USE-7, CLEAN |
| 38 | In the first 15.7% `UTI_diag` = `abx` in every training row and `alt_diag` is 0 (CC-5) | Equality and `alt_diag` mean | holds | Training: 10,097 rows, equal 1.000, `alt_diag` 0.000. Validation: 2,525 rows, 0.989 and 0.0004. After 15.7%: 0.585. | — |
| 96 | PR body: in "the first 26%" the diagnosis copies the antibiotic column | Same test over 0-0.26 | **refuted** | Equality over 0-0.26 is 0.839 (training) and 0.870 (validation); it is total only up to 15.7%. The definition (claim 38) is right; the PR body is not. | — |
| 39 | Table 3's 6,717 positives with a UTI diagnosis are reached (6,719) only without the first 15.7% (CC-5) | Read Table 3 (image) and count both columns | holds, with stronger evidence | Table 3 "Documented UTI Diagnosis": 4,152 negative / 6,717 positive. File without the first 15.7%: 4,209 / 6,719. Full file: 9,598 / 7,568. The negative column matches too, which the claim did not use. | USE-7 |
| 40 | Cause: early months were not linked to the diagnosis and microbiology tables (CC-5, inference) | Reproduce the paper's text figures | **holds as inference, but the story changes** | The paper's validation-cohort figures, "1616 (22.1%) admitted ... 1712 (20.1%) discharge visits were diagnosed with UTI" with antibiotics given in "1610 (99.6%) and 1693 (98.9%)", reproduce **exactly** from the full validation block **including** the defective rows. Without them it is 911/1,236. The paper's 18,284 positives and "History of UTI" (2,764/2,025) are also full-file counts. So the defect was already in the authors' analysis data and their published comparisons; it is not a fault of the release. Table 3's diagnosis row alone comes from a cleaner source. | USE-7, TP-11 |
| 20 | `UTI_diag` adds nothing: ROC AUC 0.887 with and without, within 0.0016 per window (CC-1) | Rerun with `UTI_diag` kept | holds (bound slightly off) | Without 0.8872, with 0.8863. Per-window difference -0.0024 to +0.0008 (the claim says 0.0016). | EV-1 |
| 23 | `abxUTI` = `UTI_diag` OR `abx` in every row (CC-2) | Check every row | holds | Equal in 1.000 of rows | LEAK-10 |
| 24 | ANTIBIOTICS Yes 46.8% with ED antibiotics vs 1.4% without; the other two classes 1.9/0.1% and 3.0/0.1% (CC-2) | Crosstab | holds | ANTIBIOTICS 0.4685 / 0.0141; ANTIINFECTIVES 0.0193 / 0.0007; ANTIINFECTIVES_MISCELLANEOUS 0.0299 / 0.0007 | LEAK-10 |
| 25 | ANTIFUNGALS rises 2.8-3.1x and ANESTHETICS 2.85x with ED antibiotics | Raw ratio | partly tested | Raw ratios: ANTIFUNGALS 0.1375/0.0447 = 3.1, ANESTHETICS 0.1168/0.042 = 2.8. Not adjusted for the class-count rise. | — |
| 27, 89 | Dropping all 45 medication classes leaves ROC AUC at 0.887 (-0.0016 to +0.0011 per window) | Rerun without the 45 classes | holds | 0.8872 to 0.8864; per window -0.0021 to +0.0003 | LEAK-10 |
| 28, 29, 78 | PATID: falls once, 13,891 multi-visit PATIDs with gender agreeing 46%, race 29%, age span median 30; rows consecutive; numbering continues across blocks | Count | holds | Falls once. 13,891 multi-visit PATIDs: gender 0.456, race 0.288, median age span 30. Consecutive 0.99993. Ranges 1-43,940 (training) and 43,940-55,365 (validation). | LEAK-33 |
| 41, 86 | Log loss and ROC AUC by cut: 0.3699/0.8852 (no cut), 0.3645/0.8870 (15.7%), 0.3622/0.8877 (26%), 0.3630/0.8872 (32%); the defect costs 3% of the gain (CC-5, R-Ans) | Rerun the four cuts on the same newest 28,800 rows | holds (my log loss is about 0.001-0.002 higher, same ranking) | 0.3710/0.8846, 0.3658/0.8861, 0.3634/0.8872, 0.3651/0.8857. The 26% cut is best on both metrics. Cost: (0.3710-0.3634)/(0.601-0.3634) = 3.2%. | EV-1 |
| 53, 91, 93 | ROC AUC 0.887 (0.875-0.894); 27.5% positive; 57,861 rows | Baseline rerun | holds | 0.8872 (0.8768-0.8938); 0.2747 positive. The task probe gives LightGBM 0.889 and linear 0.878. | — |
| 57 | Rules: LE grade + 3 x nitrite 0.815 (0.807-0.825); nitrite or LE 0.747 | Score the rules on the windows | holds | 0.8147 (0.807-0.825); 0.7474 | TP-4 |
| 60, 64, 92 | Training sides 50-94%; windows 27-30% positive | Count | holds | Training fraction 0.502-0.945; window positive rates 0.272-0.304 | SPLIT-14 |
| 63 | About 2,000 kept visits a month | 57,861 / (0.74 x 39 months) | holds | 2,003 per month (assumes an even volume, which claim 35 drops) | — |
| 43, 44 | 1,624 kept duplicates; 69% of duplicate sets adjacent; 113 conflicting sets (226 rows) | Hash rows | holds | 1,624; 2,245 sets, 0.697 adjacent; 113 / 226 | LEAK-18 |
| 45 | Vital copies, O2_Dependency_First/Last and GCS_First/Last are identical in every row | Compare as strings | holds | All True | — |
| 15, 17, 49, 50 | Present-only flags; 15 "4+" ketones; 999 `ua_blood` "other"; 150 nitrite "other"; 199 specific gravities from 0.018 to 5.5 | Counts | holds | Exactly as stated | CLEAN-10/11/14 |
| 51 | 724 visits with every registration field missing, 21.0% vs 27.5% positive | Count on the output | holds | 724; 0.210 vs 0.275 | CLEAN-10 |
| 22 | Kept rows: 16.4% with UTI diagnosis, 65.1% positive vs 20.1% | Count after the cut | holds | 0.164; 0.649; 0.201 | — |
| 59, 80 | 45% admitted; UTI diagnosis sensitivity 41.3%, Yes rows 44.1% positive | Count | holds | Admit 0.454; 7,568 / 18,284 = 41.4%; 7,568 / 17,166 = 44.1%; specificity 84.5% against 84.7% claimed | — |
| (implied) | The past-UTI history column is not this visit's diagnosis | P(history \| `UTI_diag`) | holds | `Urinary_tract_infections` is Yes in 12.0% of diagnosed visits vs 5.7% of the rest. A copy of the current diagnosis would be near 100%. | LEAK-10 |
| 19, 46, 58, 62, 2, 47, 56, 83 | Paper quotes: provider knowledge, "until the time of admission or discharge", CFU/HPF vs cfu/mL, mixed flora, "build their own models", 24-48 h, k-means k = 5, random 80/20, XGBoost 0.904 / 0.877 | PLOS full text; `S2 File.R` line 36 | holds | All verbatim. The R formula `UCX_abnormal ~ . ... - PATID - ID - abx - dispo - UTI_diag - abxUTI` keeps `alt_diag` and `disposition` as inputs, which supports "not like for like". | MET-1 |
| 70 | Metric ROC AUC, from the paper | Paper's Methods; per-window counts | holds | "as the primary measure of model prediction" (AUC of ROC). Every window holds both classes (smallest class 905 rows per the task probe). No sample weight, no scoring columns. | MET-1, MET-2 |
| 37, 66, 87 | Model obs/exp per bin in the cut part; the 200-visit gap effect; 4,541 visits at 26-32% | — | untested | Rerun skipped for time. The model-free nitrite curve above supports claim 37 directly. | — |

**Refuted and untested, ranked**

1. **Claim 96 (PR body): "in the first 26% the diagnosis copies the antibiotic column"** is wrong; that holds only up to 15.7% (0.84-0.87 equal over 0-26%). It changes no data. Remedy: fix the PR body to "first 15.7%", as the claims note already says.
2. **Claim 40 (the cause of the defect) needs a new line.** The paper's own validation figures (1,616 / 1,712, 99.6% / 98.9%) and its 18,284 positives reproduce exactly only **with** the defective rows. So the authors analysed and published on the defective data; only Table 3's diagnosis row (4,152 / 6,717) matches the cleaned subset (4,209 / 6,719). This does not change our cut, which is if anything better supported. It does change two things:
   - The paper's 0.904 and its comparator numbers were measured on defective labels, so TP-11 "not like for like" is stronger than the definition states.
   - "The early months were not linked" should read as a defect in the source's analysis data, not in the release.

   Remedy: add one sentence to CC-5 with these counts. Keep `Data Quality Issue`.
3. **Claim 21: "culture and antibiotic rates stay" at the `UTI_diag` step** overstates. Positives rise 2-4 points (0.267 to 0.290 and 0.255 to 0.293) and `abx` rises 2-3 points (0.583 to 0.616 and 0.505 to 0.529). The coding-change reading still holds because they move against `UTI_diag`. Remedy: write "change by less than 4 points, against the diagnosis's fall". The change point is 0.739, not 0.731, in my scan (0.736 in validation agrees).
4. **Claims 20 and 27: the per-window bounds** (within 0.0016; -0.0016 to +0.0011) come out at 0.0024 and -0.0021 to +0.0003 in my rerun. The substance holds and both variants score slightly worse. Remedy: quote "within about 0.002".
5. **Claims 34 and 35: the ICD-10 identification is not unique.** The even-volume date (0.795) fits the GCS step (0.80) better than the `UTI_diag` step (0.74), and the paper reports no volume growth. The definition already limits the claim to "agrees, does not prove", and the split counts rows, so nothing changes. Remedy (optional): note that the 0.80 GCS step sits where Oct 2015 falls at an even volume.
6. **Claim 36: the quoted ranges are slightly narrow at the edges.** Bin 11 of training is 18.8% positive, inside the cut; later validation bins reach 33.9%. Remedy: none needed beyond rounding.
7. **Untested: claims 37, 66, 87** (model obs/exp, the gap effect, the 26-32% undercount). The model-free nitrite-positive curve, flat at about 0.80 from 0.26 on, already backs the cut point.

**Unwritten claims attacked and found to hold:**
- The order is visit time, not patients sorted together: adjacent-row demographic matches are at chance after removing duplicates.
- Both blocks share one order: the single sharp steps sit at the same relative positions.
- No exact copy spans the split: the leak probe found 0.0%, and duplicates are dropped before the split.
- The history columns do not copy this visit's diagnosis.
- The metric is computable on every window.

The one open unknown is vitals and blood-lab timing, which the definition already declares as a kept potential leak.

</details>

<details><summary>Second round 2026-12-01: Column audit</summary>

**Column audit: ed_uti_urine_culture_prediction (fresh panel, phase A, 2026-12-01)**

I worked on today's definition. I did not read the record's `## Review` or `decisions.md`. The frame was loaded with `data_foundry.probes.inputs.from_definition`: 57,861 rows, 179 columns, 177 model inputs (`visit_order` is excluded as `time_of="label"`; probe leak.log also counts 177 features).

**Files**

The figshare API (article 5959417) lists 4 files: `S1 File.csv` (85,690,524 bytes), `S2 File.R`, `S1 Table.docx`, `S2 Table.docx`. `_load_raw` reads `S1 File.csv`, and `curation_comments` explains why each of the other three is left out (code, variable list, ICD codes). No file is missing. The "codebook" (S1 Table) gives only variable names and groups, no meanings. Meanings below therefore come from the paper's Methods ("current outpatient medications, past medical history, chief complaint, and structured historical and physical exam findings"; "Only data available during the ED visit until the time of admission or discharge"; k-means with k = 5 for continuous data) and from the data.

**Column table** (columns with identical facts and verdicts are grouped; every column of the frame is covered)

| column(s) | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `UCX_abnormal` | target: culture > 10^4 CFU | outcome, 24-48 h later | category yes/no, 27.5% yes | fine | – |
| `visit_order` | rebuilt position (relative position in each `split` block, interleaved) | not an input | int64, `time_of="label"` | fine. New support: three more change points sit at the same relative position in both blocks (below) | SPLIT-22 |
| `ua_bacteria` | microscopy bacteria grade | yes (the urinalysis is the prediction point) | ordered none<few<moderate<many<marked; positive rate 0.093, 0.29, 0.47, 0.73, 0.72 (monotone up to the top level); 36% missing (not reported) | fine | CLEAN-14 |
| `ua_bili`, `ua_blood`, `ua_epi`, `ua_glucose`, `ua_ketones`, `ua_leuk`, `ua_protein`, `ua_rbc`, `ua_wbc` | dipstick or microscopy grades | yes | ordered negative<small<moderate<large; "other" is missing; ketone "4+" goes to large. The order is right (leuk 0.09 to 0.72, wbc 0.08 to 0.81 positive). No unknown code is left as a level | fine | CLEAN-14, CLEAN-10 |
| `ua_nitrite`, `ua_clarity`, `ua_urobili`, `ua_color` | nominal urinalysis results | yes | category; nitrite "other" is missing; colour "other" (98) stays as a colour outside the list | fine | – |
| `ua_ph`, `ua_spec_grav` | pH; specific gravity | yes | float; "other" is missing; spec_grav outside 1.000-1.060 is missing | fine | CLEAN-11 |
| `CVA_tenderness` … `polyuria` except `ams` and the four flags below (23 columns) | structured history and exam findings, 0/1, `not_reported` set to missing | probably (provider note; when it was documented is not stated) | category 0/1/missing. With no flags: log loss -0.0018 to +0.0019 per window, AUC 0.8866 against 0.8868 | fine | – |
| `ams` | altered mental status flag | as above | 0/1/missing, **but "0" stops being recorded at 0.84-0.86 of both blocks** (share of "0" 0.05-0.06, then 0.00-0.01), inside the newest ~20% of the kept rows, i.e. the last 3-4 test windows. Missing goes from 0.87 to 0.95 | cleaning problem (recording change in the test period) | step 4; CLEAN-10 |
| `abd_soft`, `gen_neg`, `alert`, `oriented` | present-only exam flags | as above | "1" or "not documented" | fine | CLEAN-10 |
| `abd_distended2` | a second distension flag; source unknown | as above | agrees with `abd_distended` where both are set (5,858 agree, 419 disagree) | fine; its meaning is unknown | – |
| `chief_complaint` | triage complaint, 21 levels incl. "other" | yes (triage) | category | fine | – |
| `age` | age in years | yes | int, 18-109; 3,320 rows over 89 (not top-coded in the release) | fine (note: not HIPAA top-coded, but it is the authors' published file) | – |
| `gender`, `lang`, `insurance_status`, `arrival` | registration | yes | category; 724 rows with every registration field missing (failed join, noted) | fine | – |
| `race`, `ethnicity`, `maritalStatus`, `employStatus` | registration | yes | **"Unknown" (250, 176, 78, 82 rows) and "Patient Refused" (race 601, ethnicity 100) stay as levels** | cleaning problem (minor) | CLEAN-10 (table at line 96: "don't know, refused, not asked" become missing) |
| `Temp_First`, `HR_First`, `SBP_First`, `DBP_First`, `RR_First`, `O2_Sat_First`, `GCS_First` | k-means cluster ID (1-5) of the vital; which reading is unknown | unknown: the paper says "until the time of admission or discharge". First/Last/Max/Min/Mean are identical in every row, so one value was copied | unordered category. The dtype probe flags `numeric_levels`; cluster IDs are not in value order (fever 0.82 in cluster 3, 0.53 in 2, 0.15 in 1, 0.06-0.07 in 4/5), so nominal is right. `GCS_First` missing steps from 0.58 to 0.69 at 0.80 of both blocks (already in the notes) | potential leak kept with a note (as declared); the notes cover the GCS step | LEAK-10 note, LEAK-30 |
| `O2_Amount_First` | cluster of the O2 flow | as above | 88.5% missing (no O2 = not recorded). Probe flag `quantity_words`: cluster IDs, so nominal is right. **3,603 rows have an O2 amount while `O2_Dependency_First` is ROOM**, so the two "First" values may come from different times | fine; a question on which reading was taken | – |
| `O2_Dependency_First` | O2 device | as above | category, rare free-text levels ("blow by", "T- piece") | fine | – |
| 28 blood labs (`Absolute_Lymphocyte_Count` … `WBC`) | k-means cluster IDs of the labs | unknown time ("until admission or discharge") | unordered category (the probe's 28 `numeric_levels` and `quantity_words` flags: cluster IDs, nominal is right). Without vitals and labs Andrej measured 0.886 against 0.887 | potential leak kept with a note (declared) | LEAK-10 note, LEAK-30 |
| `Basophils` | lab cluster | as above | **cluster 1 drops from 0.47 to 0.33 and cluster 3 rises from 0.21 to 0.34 at 0.60 of both blocks** (kept order ~46%, just before the first test window at 50%). Missing does not change, so it is a reporting or analyser change that moves the same patients to another cluster; the test windows are all in the new regime | keep with a note, or question | step 4 |
| `RDW` | lab cluster | as above | **missing steps from 0.11 to 0.29-0.30 at 0.46-0.48 of both blocks** (kept order ~28%, training only; every test window is in the new regime). Partial step; `dataset check` misses it | keep with a note | step 4 |
| 40 past-history CCS groups (`Abdominal_hernia` … `Urinary_tract_infections`) | past diagnoses from the EHR | yes: they do not include the current visit. A history of UTI is Yes in 12.0% of visits with a UTI diagnosis this visit (5.7% without); a current-visit code would make it ~100%. History of Abdominal_pain is Yes in 2.0% of abdominal-pain complaints | Yes/No; filling over time (UTI history 5.6% to 7.6% over the kept rows), shared by the next visits. The check's rare-rate info is this filling | fine. Without them: log loss -0.0008 to +0.0046 per window | – |
| 45 outpatient medication classes (kept) | Epic therapeutic classes on the "current outpatient medications" list | **undocumented**; tests below | Yes/No | potential leak kept with a note: consistent with LEAK-10's second clause (the traceable part is dropped, the rest shows no gain); note's figures need correcting (below) | LEAK-10, LEAK-6 |
| `ID`, `PATID`, `split` | row number, unkeyed patient number, paper split | – | dropped | fine | LEAK-33 |
| `UTI_diag`, `abx`, `abxUTI`, `alt_diag`, `dispo`, `disposition`, ANTIBIOTICS, ANTIINFECTIVES, ANTIINFECTIVES_MISCELLANEOUS | decision and after | no | dropped | fine | LEAK-10 |

**The 45 medication classes (what the main session asked about)**

Test: within discharged and within admitted visits (kept rows), I computed the Mantel-Haenszel odds ratio of each class against ED antibiotics (`abx`), the UTI diagnosis and the culture, stratified by the number of other classes on the list. This separates "this visit's prescription" from "sicker patients have longer lists". A discharge prescription can only show among discharged visits, so the ratio Discharged/Admitted is the signature.

| class | prevalence | OR abx, discharged | OR abx, admitted | Dis/Adm |
|---|---|---|---|---|
| ANTIBIOTICS (dropped) | 0.30 | 113.4 | 27.9 | 4.06 |
| ANTIINFECTIVES (dropped) | 0.01 | 66.8 | 6.0 | 11.07 |
| ANTIINFECTIVES_MISC (dropped) | 0.02 | 35.2 | 10.0 | 3.53 |
| IMMUNOSUPPRESANT | 0.02 | 2.84 | 2.15 | 1.32 |
| ANALGESIC_AND_ANTIHISTAMINE | 0.003 | 2.29 | 0.76 | 3.01 (161 Yes rows) |
| BIOLOGICALS | 0.01 | 1.72 | 1.14 | 1.52 |
| ANESTHETICS | 0.10 | 1.48 | 1.32 | 1.12 |
| ANTIFUNGALS | 0.11 | 1.47 | 1.62 | 0.91 |
| ANALGESICS (would hold phenazopyridine) | 0.52 | 0.99 | 1.06 | 0.93 |
| the other 36 | | 0.56-1.43 | | 0.57-1.22 |

- No kept class with ≥1% prevalence shows the discharge-only signature of the three dropped ones. ANESTHETICS and ANTIFUNGALS rise about equally in admitted visits, which have no ED discharge prescription. Against the UTI diagnosis the ORs are 0.27-1.87, and against the culture 0.49-2.21 (the extremes are in classes under 0.5%). The note's "ANTIFUNGALS 2.8-3.1 times, ANESTHETICS 2.85 times" are unstratified. Once list length is held fixed they fall to about 1.5, so most of the rise comes from list length.
- Gain on the nine windows (LightGBM, 400 trees): full AUC 0.8868 / log loss 0.3634; without the 45: 0.8870 / 0.3632 (per window AUC -0.0008 to +0.0022, log loss -0.0025 to +0.0016). Andrej's no-gain claim reproduces, on log loss too.
- Open point (a question, not a finding): the list's **length** follows the ED decision. Within every age band and both dispositions, visits with ED antibiotics have 1.4 to 2.6 more of the 45 classes (discharged 18-30: 1.83 against 2.57; 45-60: 4.12 against 6.65). An empty list is 25.8% (no abx) against 17.0% (abx) among discharged visits, and 9.4% against 4.8% among admitted ones. Case mix may explain it. Medication reconciliation done when prescribing or admitting (after the prediction point) would explain it too, and the release cannot tell the two apart. The measured gain is nil either way.
- A fact against the note's reasoning, which does not change the drop: ANTIBIOTICS rises with ED antibiotics among **admitted** visits too (OR 27.9), where no ED discharge prescription exists. So it is not only this visit's discharge prescription. It is either a course the patient was already on (culture positive in 0.29 against 0.45 of discharged visits with ED antibiotics: an earlier antibiotic would suppress the culture), or the list as updated later. Both are reasons to keep it dropped.

**Anything recorded after the urinalysis result**

- The decision columns are all dropped. History does not include the current visit (12% UTI history among UTI-diagnosed visits).
- The vitals and labs remain the open timing point. The paper only says "until the time of admission or discharge". All five summaries are identical in every row, and 3,603 rows have an O2 amount with room air recorded, so which reading the "First" columns hold is unknown, and they may come from different times. The notes declare this as a potential leak kept on purpose. Andrej's test (0.886 without vitals and labs, against 0.887) shows they carry almost nothing.
- The exam and symptom flags carry nothing measurable (no-flags variant above).

**Problems, ranked (principles.md: P4, then P7)**

1. **P4, step 4 / SPLIT: `ams` stops recording "0" inside the test period.** The share of "0" falls from 0.05-0.06 to 0.00-0.01 at 0.84-0.86 of both blocks. The test windows covering the newest ~20% of kept rows see a present-only flag, while training learned 0 / 1 / missing. Measured effect is small: recoding `ams` as present-only throughout gives AUC 0.8874 and log loss 0.3630 against 0.8868 and 0.3634 (per window log loss -0.0023 to +0.0027). Mildest remedy: add `ams` to `PRESENT_ONLY_FLAGS` (1 against "not documented" over the whole history), or note it. `dataset check` did not flag it: the value vanishes, not the column.
2. **P4, LEAK-10 note: the 45 medication classes.** Keeping them with the note holds: no discharge signature, no gain. Remedy, a note correction: replace the unstratified "2.8-3.1 / 2.85 times" with the list-length-stratified ORs (ANESTHETICS 1.48/1.32, ANTIFUNGALS 1.47/1.62). Add that the list length rises with ED antibiotics by 1.4-2.6 classes, and that ANTIBIOTICS also rises among admitted visits (OR 27.9), so "this visit's prescription" is one of two readings. Question for the curator only if they want the list-length point weighed; the measured gain is nil.
3. **P4, step 4: partial recording steps before the test period** (`Basophils` cluster shift at 0.60, `RDW` missing 0.11 to 0.30 at 0.46-0.48). Both land before the first test window, so training mixes two regimes and testing sees only the new one. Remedy: a line in the notes. A plus for SPLIT-22: both steps, and the `ams` step, sit at the same relative position in both `split` blocks, three more aligned change points backing the rebuilt order.
4. **P7, CLEAN-10: proxy missing codes in registration.** "Unknown" (race 250, ethnicity 176, maritalStatus 78, employStatus 82) and "Patient Refused" (race 601, ethnicity 100) stay as levels. The rule's table says a code that only means unknown (don't know, refused, not asked) becomes missing. Cheap fix in `_clean`; or record an exception if refusal is judged informative.
5. **P7, questions without a remedy:** what `abd_distended2` is (a second source of the same finding; agrees in 93% of rows where both are set); which reading the vital "First" columns hold (the O2 amount/room-air conflict). Ages up to 109 are not top-coded; that is the authors' release, for information only.

**Checked, nothing found:** the file list is complete. `visit_order` is not an input. Ordinal orders match the dipstick scales, positive rates rise with grade, and no unknown code is left in an ordinal. The 35 dtype-probe flags are all k-means cluster IDs, correctly nominal. No column copies another after the drops (only the declared vital copies were identical). The history columns do not include the current visit. The later-rows probe finds no unit, and hidden-groups finds no entity. The only check info is the history and medication filling, which the notes already explain.

</details>

<details><summary>Second round 2026-12-01: Split audit</summary>

**Split audit: `ed_uti_urine_culture_prediction` (fresh panel, phase A, 2026-12-01)**

**Verdict: right with notes.** I tested the rebuilt visit order against three independent kinds of evidence and all three agree with time order. The tree leads to the leaf the definition names. The nine windows meet the floor and the count target. Using the order as time costs almost nothing in score: a model trained on a random sample that includes later visits scores the same on each window as the forward model. Three things go to the curator: a window length the source does not give, a missing gap that is no longer free to add, and a `time_of="label"` declaration that does not describe this column.

**The tree (SPLIT-36), walked from the record's type `Clinical Study`**

- CLI.meets: later patients at the same clinic. The paper says "institutions could take the methods and variables used here and build their own models" and that the models "would require further validation at other institutions". Both describe a site fitting its own model on its own past visits. The release names no ED, so another site could not be tested anyway.
- CLI.dated: no. There is no date in the release.
- ORDER.order: yes, rebuilt from the file and checked against dated facts and against evidence only a time order explains (next section).
- ORDER.windows: yes, nine windows of 3,200 visits.
- ORDER.small: no. The table is large.
- **Leaf reached: L-ORDER.windows.** It matches `split_leaf`, the `splits_comment` and the shipped `temporal` declaration (`Non-IID (Temporal)`). It is not a forced leaf and other definitions already reach it.
- A note on the type: this is a health system's EHR extract rather than a study. Database snapshot → [DB.meets] "new cases that arrive one by one" leads to the same leaf, so the type does not change the outcome.

**Is the rebuilt order really time? (SPLIT-22)**

My own tests, run on `S1 File.csv`, split into the two `split` blocks and compared at the same relative position:

| Test | Result | What it rules out or supports |
|---|---|---|
| Seasonality at a fixed 12-month period. Position mapped to months, either at an even volume or anchored at ICD-10 = 0.733; cubic trend plus sin/cos; F test on 2 and 114 degrees of freedom over 120 bins | Shortness-of-breath complaint F = 7.9 (p ≈ 0.001), peak in January. Falls F = 7.5 on the kept rows, peak December to February. Positive culture (kept rows) F = 3.9 (p ≈ 0.02), peak in August. Fever complaint and the temperature cluster are flat (F 0.0-1.3) | Respiratory visits peaking in winter, falls in winter and UTI positivity in summer all land in the phase time order predicts. This is time-specific evidence, independent of the reporting changes. |
| Short reporting outages | `ua_urobili` "not_reported" jumps for one 2% bin only: 5.1% and 5.6% at bin 31 (rel 0.62), 18.5% and 18.6% at bin 42 (rel 0.84), against 0-1% around them, in the training and validation blocks | A transient event of a few weeks shows at the same position in both blocks: a shared calendar order. The second outage is the PSI 0.33 drift `dataset windows` shows in window 3. |
| Sorted by site, then date? | Outpatient medication count per visit rises smoothly from 3.5 to 7.1 over 39 bins in both blocks, with no saw-tooth | Site blocks would reset the record fill at each boundary. Ruled out. |
| Sorted by patient? | Adjacent rows (exact copies excluded) that look like the same patient (same 7 demographic fields, age within 3 years, same history): 0.21%, against 0.06% for random pairs and 0.13% at a distance of 2 | Under a patient sort, about 30% of adjacent rows would be repeat visits. Ruled out. The small excess at distance 1 is 164 near-copies that differ in one column. |
| Revisit fingerprint by distance | Twin rate 0.00007 at distances 21-2,000 rows, 0.00003 at 8,000-30,000 and 0.00003 for random pairs | A weak excess that fades with distance, as returns cluster in time. Weak evidence. |

The definition's own evidence (ICD step at 0.731 and 0.736, GCS step at 0.802 and 0.803, block profiles correlating at 0.96) agrees, with one limit: the 0.96 correlation is almost all trend. With the trend removed (first differences), the medication-class profiles correlate between -0.16 and +0.19. The steps and the outages are what tie the blocks together.

Alignment error from interleaving by relative position: the validation block has 16,077 rows, so a quantile is off by about sqrt(0.25/16,077) ≈ 0.004 of the history. That is about 5 days, so the comment's "about a week" holds.

**Windows (checked by rebuilding the split from the definition, and with `dataset windows`)**

| Window (newest first) | Train share | Test visits | Positive | Rel. position in block |
|---|---|---|---|---|
| 0 | 0.945 | 3,200 | 911 (28.5%) | 0.959-1.000 |
| 1 | 0.889 | 3,200 | 974 (30.4%) | 0.918-0.959 |
| 2 | 0.834 | 3,200 | 905 (28.3%) | 0.877-0.918 |
| 3 | 0.779 | 3,200 | 942 (29.4%) | 0.836-0.877 |
| 4 | 0.723 | 3,200 | 957 (29.9%) | 0.795-0.836 |
| 5 | 0.668 | 3,200 | 909 (28.4%) | 0.754-0.795 |
| 6 | 0.613 | 3,200 | 940 (29.4%) | 0.713-0.754 |
| 7 | 0.558 | 3,200 | 872 (27.3%) | 0.673-0.713 |
| 8 | 0.502 | 3,200 | 875 (27.3%) | 0.632-0.673 |

- **Floor (SPLIT-14):** every window trains on at least 50% (lowest 0.502). No exception and no `splits_train_under_half` warning. Each window holds 3,200 scored visits, far above 33.
- **Count (SPLIT-15):** the target is 9. Two thirds of 57,861 is about 38.6k units, which SPLIT-33 gives 3 × 3 folds. The definition ships 9.
- **What stops more windows:** the floor. `dataset windows` lists 12 candidates; candidates 9-11 train on 44.7%, 39.2% and 33.6%. The newest window is chosen, and the chosen windows are all the candidates above 50%, so walking back from the newest is forced, as the comment says.
- No model score chose the windows.

**Newest period complete?** In the newest window 28.5% of cultures are positive, against 27.3-30.4% in the others. In leak probe 13 the newest 8 of 40 periods sit at z +0.3 to +3.0, higher, not lower, so there is no sign of a cut at the release end. Rows per day cannot be measured without dates, and `time_newest_period_short` cannot run.

**Regime:** a known-entity stream. Patients return (55,365 patients for 80,387 visits) but cannot be identified, because `PATID` keys no patient. With forward windows, a returning patient's earlier visits sit in training, which is the use case (USE-10). On the three tests of LEAK-42/43: the link cannot be rebuilt reliably; the fingerprint excess is weak (about 2× chance); and the order goes the right way, earlier visits training later ones. Nothing to fix. LEAK-44 check: the past-UTI history column is Yes in 12.0% of visits with this visit's UTI diagnosis and 5.7% without, so it does not carry this visit's diagnosis.

**The alternative split I fitted** (LightGBM, 400 trees, the same 177 features)

| Setting | ROC AUC | Log loss |
|---|---|---|
| Shipped forward windows (mean of 9) | 0.8873 | 0.3623 |
| Same test windows, random training rows of the same size, later visits included | 0.8879 | 0.3612 |
| Random-minus-forward ROC AUC, paired over the 9 windows | mean +0.0006 (range -0.0018 to +0.0031) | |
| IID 3 × 3 stratified folds | 0.8889 | 0.3525 |

The relation is stationary over the kept period (about 2014 to May 2016). The temporal split stands for the use case and costs no score. If the order were wrong, the benchmark would barely move. That lowers the stakes of the SPLIT-22 question but does not remove it: the declaration should still be true.

**Problems, ranked (all P4, none blocking)**

**1. The window length is our assumption and looks sized to the count (SPLIT-12 and SPLIT-15, Should; a person's sign-off).**
- The source gives no refit cadence; the only times it states are the culture delay (24-48 h) and the study span.
- 9 × 3,200 = 28,800 rows, which is the 50% floor exactly (28,930). The length reads as derived from the count, which SPLIT-15 says the length must not be.
- The calendar length also depends on the volume assumption. The comment says "about seven weeks" and "March 2015 to May 2016" at an even volume. The notes' own anchor (ICD-10 at 0.733 = 1 Oct 2015, end = May 2016) gives 1.4 times the visits per month after October 2015. Under that anchor a window is about 7 weeks before October 2015 and about 5 weeks after, and the nine windows cover about late May 2015 to May 2016, about 12 months, so still every season once.
- Remedy: none to the split. The curator signs off the length. Fix the comment's calendar to "5-7 weeks, about 12-14 months" and name the cadence as assumed.

Options for the `**Horizon:**` block:

| Window | Windows above 50% | Test visits per window (positives) | Span covered (ICD-anchored / even volume) | Notes |
|---|---|---|---|---|
| 2,000 visits (about 3-5 weeks) | 14 (9 chosen) | 2,000 (about 570) | newest 9: about mid-Nov 2015 to May 2016 / about 9 months | Monthly refit. The newest 9 miss summer, so older windows would be needed to cover the year. |
| **3,200 visits (implemented, about 5-7 weeks)** | 9 | 3,200 (872-974) | about late May 2015 to May 2016 / about 14 months | Meets the count; every season once; contiguous because of the floor. |
| 6,400 visits (about 2.5-3.5 months, about a quarter) | 4 | 6,400 (about 1,800) | about mid-Jul 2015 to May 2016 / about 12.5 months | Quarterly refit; under the count of 9. |
| 9,600 visits (about 4-5 months) | 3 | 9,600 (about 2,700) | about late May 2015 to May 2016 / about 14 months | Windows the size of a season; the minimum of 3 windows. |

Recommendation: keep 3,200, signed off as an assumed refit about every 1-2 months.

**2. No gap against a 24-48 h culture delay, and `time_of="label"` does not describe this column (SPLIT-10, Should).**
- The paper: the culture "is usually not available for 24–48 hours". At about 65 kept visits a day before October 2015 and about 88 after (ICD anchor), that is 130-180 visits whose label is still pending at each window's start: 4-6% of a window, under 0.6% of a training side.
- The definition measured a 200-visit gap at -0.0003 ROC AUC. Under amended SPLIT-10, where measurements decide, no gap is defensible.
- `visit_order` is the visit's order, the prediction point, not the moment the label arrived. `time_of="label"` is used to keep the column out of the inputs, as fremtpl2 does, but it also asserts that every training label was known at the window's start, which is false for the last 1-2 days.
- Adding the gap now has a cost: the oldest window would train on 57,861 - 28,800 - 200 = 28,861 rows (49.88%), under the floor. Windows of about 3,180 visits, or 8 windows, would make room for it.
- Remedy, mildest first: keep no gap. Reword the `time_of` comment to say the column is the visit order, declared as `label` only to keep it out of the inputs, and that the 130-180 pending cultures are accepted because of the measured -0.0003. Alternatively, a 180-visit gap with windows of 3,180 visits.

**3. The `splits_comment` leaves out the strongest evidence for the order (SPLIT-22, a note).**
- The comment rests on the ICD and GCS steps and on the 0.96 correlation, which is mostly trend.
- It should also cite:
  - the winter peaks (shortness of breath, falls) and the summer peak in positive cultures, at the phases time order predicts;
  - the two one-bin urobilinogen outages at the same positions in both blocks;
  - the ruled-out site sort and patient sort.
- What would overturn the order stays as written.
- Remedy: a note only.

**Checked and holding:**
- The newest window is among the chosen ones.
- The windows carry no season-shaped artefact; positive-culture seasonality is small (amplitude 0.009 on 0.27).
- No input is issued ahead of the time column.
- No time on risk or training weight.
- No hidden groups or near copies across the windows (hidden-groups probe: 0.0% of test rows seen in training).
- The first-26% cut lies entirely before the windows, so it does not touch the split.

</details>

<details><summary>Second round 2026-12-01: Domain practitioner</summary>

**Use-case reviewer, fresh panel (phase A): `ed_uti_urine_culture_prediction`**

I read `dataset.py`, the README, and the record's front matter and `## Comments`, not its `## Review` or `decisions.md`. I also read the Taylor et al. 2018 paper (PLOS ONE, fetched) and the rules in `use_case.md` and `metrics.md`. I ran one test. It used the column auditor's frame and splits, LightGBM (300 trees) against an L2 logistic regression, on the nine declared windows. No repository file was edited.

**Fit: approximate. I agree with the declared fit.** The actor is the ED provider (or the health system's decision support) with a urinalysis back and a culture sent. The decision is whether to treat a UTI empirically before the culture returns in 24 to 48 hours. One row is one such visit, and the windows are this system's next seven weeks. That is a real decision (USE-1). It stays approximate under USE-8 for three reasons: the time axis is rebuilt, the label is a stand-in (a culture count at an ambiguous unit), and the vitals and labs have no timestamps.

**My answers as the actor**

1. **Inputs at the prediction point.**
   - What I have: the urinalysis, chief complaint, symptoms and exam, demographics, arrival mode, past diagnoses and outpatient medications.
   - What I might not have yet: the vitals and blood labs. The paper says only "data available during the ED visit until the time of admission or discharge", so some may postdate my decision. This is named in the notes as kept on purpose. The 45 outpatient medication classes may also hold this visit's discharge prescriptions; the notes measure −0.0016 to +0.0011 ROC AUC per window without them.
   - What I would always have but the release lacks:
     - the raw vital and lab values (only the authors' k-means codes, fit on every visit, LEAK-30);
     - this patient's earlier cultures and their organisms and resistance;
     - the collection method (clean catch or catheter), an indwelling catheter, pregnancy;
     - triage acuity, the ED site, the date or season.
   - Without a patient key (PATID is broken), I also cannot use the patient's own earlier visits (USE-10).
2. **Target.** I act on "UTI that needs antibiotics". A positive culture (>10^4, unit stated as CFU/HPF in Methods and cfu/mL in Limitations) is the standard reference in this literature, but it is a proxy (USE-5). In a cohort that is 45% admitted, some positives are colonisation or contamination, and the paper admits "no clear accepted level for a positive urine culture". I want a calibrated probability that I can hold against my own treatment threshold, not a class.
3. **Unit and test data.** One row is one visit and one decision. The cohort is cultured symptomatic visits, which is the setting the tool would meet once a culture is sent, so `Selection Bias` is named but is not a gap here. Expanding-window training on the past, tested on the next ~3,200 visits, is how a health system deploys a local model. The paper itself says other institutions must "build their own models". The step to another site cannot be tested.
4. **Would I use it?** Probably, as a second opinion.
   - In favour: on my run it reaches specificity 0.66 at sensitivity 0.90. The best simple urinalysis rule, nitrite or LE, has specificity 0.63 at sensitivity 0.86 (notes table).
   - Calibration holds: mean predicted 0.286 against 0.288 observed over the nine windows, and within 0.02 in every window.
   - Net benefit at a 20% treatment threshold is 0.199, against 0.110 for treating everyone.
   - What would make me distrust it: vitals and labs that could be recorded after the diagnosis, and k-means codes I cannot reproduce at the bedside without the authors' cluster centres. I would also want my own lab's threshold and the collection method to be in it.

**Gaps between the dataset and the real decision, by how much they change the task**

1. **The label is a proxy (USE-5).** It is a culture count with an unsettled unit, and the mixed-flora rule counts as positive only if E. coli is present. It does not separate colonisation or contamination from a UTI that needs treatment. This changes what "correct" means, so the fit is approximate on its own. It is already named in `fit_reason`.
2. **Missing inputs I would always hold.** Prior cultures and resistance, catheter or collection method, pregnancy, raw vitals and labs, the patient's own history. These are not leaks, but the benchmark task is weaker than the real one. A model here ranks visits that a real clinician could separate further. The notes name collection method, pregnancy and earlier cultures. The missing raw values and the missing patient history (no key) belong in `fit_reason` too.
3. **The prediction point is blurred.** The use case says "before the provider records a diagnosis". The inputs, though, run "until admission or discharge" (vitals, labs, and possibly structured exam fields charted at disposition). The notes measure a small effect (without vitals and labs 0.886 against 0.887), so this hurts realism more than the scores. Named and kept, as LEAK-10 and USE-3 allow.
4. **The time axis is rebuilt from row position (SPLIT-22, `Time: Inferred`).** The windows count visits, not days. The ICD-10 check agrees with the order. This matters for the split more than for the decision.
5. **Framing within the family.** Since 2026-12-01 `UTI_diag` is no input. This is right under USE-6 and the 2_month_survival_rate_prediction precedent: the paper uses the diagnosis only as its comparator. But the dataset is now a plain diagnostic-prediction task, not a "clinical decision correction" task like the other four in PR #169. The PR and record text should stop presenting it as one of the correction datasets. Nothing in the definition needs to change.

**What a domain expert would change**
- State the threshold as 10^4 cfu/mL in the predicted line, with the CFU/HPF typo noted. That is already done in the notes.
- Add to `fit_reason` that the vitals and labs ship only as the authors' all-visit k-means codes, and that the patient's prior culture history is unavailable.
- Accept that the test cannot show the move to a new hospital, which is the main open risk for deploying UTI models (the paper says it "would require further validation at other institutions"). The Rockenschaub et al. 2023 abstract (PLOS Digital Health, linked below) reports performance that varies by patient group (AUC 0.797 where UTI was suspected).
- Nothing in the row cut, the split or the dropped decision columns needs changing from the use-case side.

**Metric: partly. Keep `roc_auc`.**
- **Why ROC AUC stays:** the paper names ROC AUC as "the primary measure of model prediction" (MET-5, a deliberate choice). It reports sensitivity and specificity only "at the optimal threshold for AUC" and at operating points matched to the provider's diagnosis. It fixes no cost or treatment threshold, so MET-6 and MET-7 give no threshold metric, and inventing one is barred. MET-9 does not apply: positives are 27%. MET-18 does not apply: I act per visit, not inside groups.
- **Why only partly:** I would choose a model by a proper score of the probability, log loss (MET-8), or by net benefit across treatment thresholds of 0.2 to 0.5. The tool's value is a pretest probability I hold against my own threshold, and ROC AUC ignores calibration.
- **Test:** on these windows the two choices agree (table below), so ROC AUC loses little here and keeps the source's choice.

| Nine windows, mean | ROC AUC | log loss | Brier | net benefit at p_t 0.2 / 0.3 | spec. at sens. 0.90 |
|---|---|---|---|---|---|
| LightGBM | 0.8873 | 0.3629 | 0.1132 | 0.1991 / 0.1713 | 0.659 |
| Logistic regression | 0.8772 | 0.3784 | 0.1179 | 0.1958 / 0.1674 | 0.629 |
| LightGBM better in | 9 of 9 | 9 of 9 | 9 of 9 | 8 / 7 of 9 | 9 of 9 |

Treating everyone has net benefit 0.110 at p_t 0.2.

**Rules cited:** USE-1, USE-3, USE-5, USE-6, USE-8, USE-10; MET-1, MET-5, MET-6, MET-7, MET-8, MET-9, MET-18; plus LEAK-10, LEAK-30 and SPLIT-22 as the notes use them.

**Sources**
- [Taylor et al. 2018, PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0194085) ([PMC5841824](https://pmc.ncbi.nlm.nih.gov/articles/PMC5841824)): aim, variables and timing, AUC as primary, operating points, threshold wording, limitations.
- [Rockenschaub et al. 2023, PLOS Digital Health](https://doaj.org/article/1cbfae80ed4043d7acc75f9a56a68bdc) ([PDF](https://discovery.ucl.ac.uk/10172598/1/journal.pdig.0000261.pdf)): performance varies by patient group, AUC 0.797 where UTI was suspected. Abstract via search only.
- [UK ED urine culture prediction protocol](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7493920/) and [JMIR AI 2026](https://ai.jmir.org/2026/1/e91148/XML): context on over- and underdiagnosis compared with physicians and a 28% treatment threshold. Search snippets only, not read in full.
- [UTI ML review, PMC11362637](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11362637/): from search, not read in full.

</details>

<details><summary>Second round 2026-12-01: Blind review</summary>

**Verdict:** include with changes. The task is real and has useful signal (temporal holdout AUC 0.885 with LightGBM), but the preparation removed 28% of the source visits without saying so, and `visit_order` is a reconstructed proxy, not a date. task.md has to document both before the dataset goes in.

**What the task is.** This is the Taylor et al. 2018 PLoS One data (Yale-system EDs, Mar 2013 to May 2016, figshare 5959417, CC BY 4.0). An ED clinician predicts whether the urine culture will come back positive before leaving the ED. At that point the urinalysis, first vitals, labs, symptoms, exam findings, home medications and problem-list history are known, and the culture result is 24 to 48 h away. The decision is whether to start antibiotics. This is a genuine, well-motivated clinical use. The source says predictors come from data available "until the time of admission or discharge."

**Concerns, most serious first**

1. **Undocumented row removal that changes the population and the label rate.**
   - Evidence:
     - The source CSV has 80,387 rows; the prepared table has 57,861.
     - I matched rows back to the source (98.5% matched uniquely).
     - The prepared table drops source IDs 1 to 16,721 (the first block of the authors' training part) and about 4,180 rows at the start of their validation part (IDs 64,311 to about 68,491). It also drops about 1,800 scattered rows, which are probably the source's 1,473 exact-duplicate rows plus others.
     - Dropped rows are 11.2% positive; kept rows are 27.5% positive. The paper reports 22.7% (18,284 of 80,387).
     - The early source rows really do look like a different regime: positive rate per 4,000-row block in the training part is 0.105, 0.080, 0.059, 0.120, then 0.24 to 0.29. Missingness patterns shift too (GCS missing 33% rising to 56%).
     - Cutting the early regime may be defensible, perhaps a change in how cultures were reported or labelled, but nothing in task.md mentions it.
   - Change: document the filter and why it was applied, with the rule (which source IDs). Alternatively keep all rows and let the temporal split carry the drift. Either way, state that the prevalence differs from the paper's.

2. **`visit_order` is a reconstructed order, not a timestamp, and it does not "date the label."**
   - Evidence:
     - The source has no dates. Its R code says the split came from "random sampling of entire data set in a 80/20 split".
     - Within each part, rows are grouped by patient: 99.998% of patients occupy a contiguous run of IDs.
     - The prepared `visit_order` interleaves the two parts proportionally. Correlation of `visit_order` with source ID is 0.64; each decile mixes about 81% training-part and 19% validation-part rows.
     - The order is plausibly time-like (patients probably sorted by first visit). Prior-UTI history rises from 2.8% to 8.7% along it, and visits per patient fall from about 2.6 to 1.6 at the end.
     - But a patient's later visits, possibly in 2016, sit next to their first visit. So the "test window after training rows" is really a test on later-enrolled patients, not on later visits.
     - On the plus side, this keeps a patient's visits together, which limits patient leakage: there are 55,365 patients for 80k visits, and `PATID` is dropped. In the prepared order a patient's visits span a median of 0 rows (99th percentile 15, max 519).
   - Change: describe the split in task.md as "approximate patient-cohort order reconstructed from source row order," not a date. Better still, keep `PATID` as a group key so any split can be patient-grouped. A plain random split on this table without `PATID` would leak repeat patients.

3. **Some medication columns may include drugs given or prescribed at this visit.**
   - Evidence: the source `ANTIBIOTICS` "outpatient medication" flag is "Yes" for 97.7% of visits where antibiotics were given in the ED (versus 40.7% when the flag is "No"). That flag is post-prediction information.
   - The preparation correctly dropped `ANTIBIOTICS`, `ANTIINFECTIVES` and `ANTIINFECTIVES_MISCELLANEOUS`, as well as `abx`, `UTI_diag`, `abxUTI`, `dispo`/`disposition`, `split` and all Last/Max/Min/Mean vitals.
   - The remaining medication classes show only modest links to ED antibiotics (P(abx | yes) 0.63 to 0.85 against about 0.47 to 0.56), which is consistent with sicker patients. I judge any residual leak to be small.
   - Change: note that medication lists may include visit-time prescriptions.
   - `Urinary_tract_infections` (history) is fine: its rate does not rise with the visit number within a patient (6.0%, 6.1%, 5.7%), so it is not this visit's diagnosis.

4. **The urinalysis carries most of the signal.**
   - On the last 20% in order: all features AUC 0.885; urinalysis columns only 0.879; everything except urinalysis 0.745. A random split gives 0.891, and the paper reports XGBoost 0.904.
   - It is not trivial, and the other features add a little, but method differences will be compressed. It is acceptable for a benchmark. Positive rate by decile is stable (0.25 to 0.30).

5. **Minor preparation points.**
   - Labs and vitals are k-means cluster codes 1 to 5 (per the paper), and the codes are not ordered by value. For example, Hemoglobin cluster 1 overlaps Hematocrit clusters 1 and 3, and O2-sat clusters 1 to 5 have mean ages 71, 53, 45, 61 and 48. Treating them as nominal categories is correct; they must not be cast to ordinal or numeric.
   - "not_reported" became NaN everywhere except `gen_neg`, `alert` and `oriented`, which keep "not documented". This is inconsistent but harmless.
   - Missing urinalysis microscopy values (26 to 36%) are informative missingness (reflex testing). Keeping them as NaN is fine.
   - There are 63 pairs of identical rows (ignoring `visit_order`). This is negligible.

**Training weight:** task.md names no weight column, so there was nothing to check.

**What I could not check:**
- Why rows were dropped. No reason is documented, and I could not tell whether it was a deliberate regime cut, a stray filter, or about 900 prepared rows (1.5%) that I could not match back.
- Whether the source row order truly follows calendar time; there are no dates anywhere.
- Which lab value (first or otherwise) feeds each binned lab.
- The cluster centres of the k-means bins.
- The S1 Table docx (variable definitions), which I did not open.

</details>

<details><summary>Second round 2026-12-01: Task gamer</summary>

**Verdict:** I could not game this task. None of the attacks moved the mean AUC by more than the noise of a random column (about ±0.001 on the mean, ±0.003 per split). The kit is clean to within noise.


**Honest baseline.** An untuned LightGBM on `features()` over the 9 temporal windows scores mean AUC **0.8873**. Per split: 0.8831, 0.8931, 0.8877, 0.8860, 0.8932, 0.8900, 0.8845, 0.8924, 0.8761.
- **Noise check:** I added a column of random numbers three times. The mean changed by −0.0001, −0.0005 and −0.0008, and per split by −0.0029 to +0.0015.
- **Tuned honest model** (learning rate 0.02, 800 trees, 15 leaves, `work/honest.py`): 0.8878, which is +0.0005 and inside the noise.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Outpatient-medication columns that carry the ED treatment decision | work/meds.py | 0.8873 without meds | 0.8873 with meds | +0.0001 (−0.0028 to +0.0016) | Partly not: the lists appear to include drugs prescribed at this visit | Drop the 45 medication columns, or keep only meds dated before arrival |
| – | Nothing else gained above noise | – | – | – | – | – | – |

**Finding 1: medication columns.** The task says the prediction is made before any treatment is recorded. The paper describes the medication columns as "current outpatient medications". In the source file they track the ED antibiotic decision (`abx`), even after holding the culture result fixed:
- Among culture-negative visits, ANTIFUNGALS is present in 15.8% of visits that got antibiotics against 4.3% of those that did not.
- ANALGESICS: 62% against 39%. ELECT_CALORIC_H2O: 34% against 17%.
- The dropped ANTIBIOTICS column is present in 56% of visits that got antibiotics and 1–3% of those that did not.

So the medication lists were most likely pulled after the visit and include discharge prescriptions, which are post-prediction-point information. The preparation dropped ANTIBIOTICS and ANTIINFECTIVES but kept the other 45 classes. It is harmless here:
- Medications alone score AUC 0.582.
- Dropping all 45 leaves the mean at 0.8873.
- Adding a count of meds scores −0.0003.

Mildest fix: drop the medication block, or document it as possibly including meds from this visit. What would settle it is whether the source's med list is as of arrival.

**Flaws that hurt an honest model**

None found.
- Dropping the last 150 training rows, whose cultures would still be pending at the window start: −0.0004.
- Training only on the most recent 20,000 rows: −0.0037.

**What the preparation changed (kit against the figshare S1 File)**

- **Rows:** the kit keeps 57,861 of 80,387 rows. The dropped rows sit in contiguous source-ID blocks (IDs 1 to about 16,700, and about 62,000 to 68,000) with a 9.5% positive rate, against 27.4% in the kept rows. The filter changes the label rate but is not something a model can use.
- **`visit_order`:** it interleaves two ascending source-ID streams. IDs 16,722 to 64,310 are the paper's random "training" partition (IDs 1 to 64,310) and IDs 68,492 to 80,387 are its "validation" partition. So `visit_order` is a constructed order, not a real date. It is correctly excluded from the features.
- **Columns dropped:** the post-prediction columns are gone: Last/Max/Min/Mean vitals, `abx`, `dispo`, `UTI_diag`, `abxUTI`, `alt_diag`, ANTIBIOTICS and ANTIINFECTIVES.
- **Recoding:** "not_reported" became NaN or "not documented".
- **Labs:** they are k-means bins (k=5) fitted on the whole source table, a transform over all rows. The bins are coarse and I found no way to exploit them.
- **Patient ID:** the source `PATID` is not a real patient key. Within a `PATID`, gender agrees only 72% of the time and age differences have SD 25 years. So patients cannot be rebuilt from the source either.
- **Row lookup:** 99.8% of kit rows match a source row on the normalised features. Looking up the source row works, as for any public dataset; it is not ranked here.

**Attacks that found nothing (mean gain over baseline)**

- **Formats:**
  - `ua_spec_grav` written with 2 decimals has a 29.5% positive rate against 27.2% with 3 decimals. That is an instrument difference, already captured by the value.
  - `ua_ph` takes only half-step values.
  - A missingness-only model scores 0.729. That is legitimate: urine microscopy is run when the dipstick is positive, and the urinalysis result is known at the prediction point.
- **Order:**
  - Adjacent labels barely agree (lag-1 correlation 0.007).
  - Position within the test window gives AUC 0.48–0.51.
  - The label rate drifts slowly from 0.24 to 0.30 across `visit_order`.
  - Gaps in `visit_order` carry no signal.
- **Copies across the split:**
  - No exact copies of test rows in training, in any split.
  - The nearest training row (cosine on one-hot) has similarity at most 0.966, so no near copies.
  - The nearest neighbour's label alone scores 0.63–0.68, and 10 neighbours 0.80–0.82, both below the model.
- **Rebuilt patient key** (demographics, age and the 40 diagnosis flags):
  - Prior label rate from training rows with the same key: −0.0002.
  - Adding the key's total count over training and test rows together: +0.0002.
- **Counts over all rows:** value counts of the full row and of the demographic key, computed on training and test together: −0.0001.
- **Train against test classifier:** AUC 0.67–0.69. It is driven by gradual drift in the lab bins, specific gravity and age, and does not give the label away.
- **Single columns:** the best are `ua_wbc` (0.796), `ua_leuk` (0.776) and `ua_bacteria` (0.771). All are urinalysis results available at the prediction point.
- **Past medical history:** a history of "Urinary_tract_infections" (47% positive against 26%) is not tied to the current visit's UTI diagnosis once the culture result is held fixed. Dropping meds and diagnosis history together loses only 0.001.

**What I could not check**

- **Visit dates:** the source file has none, so I could not tell whether `visit_order` reflects real time or only source-ID order within the paper's two random partitions. If those partitions were random rather than by date, the "temporal" windows are effectively random and the regime label is wrong. That would make scoring easier but would not leak the label.
- **Medication timing:** I could not confirm when the medication lists were extracted.

**Web search:** I found no leak or "magic feature" threads and no criticism of this dataset.


Sources:
- [Taylor et al. 2018, PLOS ONE (PMC5841824)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5841824/)
- [figshare article 5959417](https://api.figshare.com/v2/articles/5959417)
- [Rockenschaub et al. 2023, PLOS Digital Health](https://discovery.ucl.ac.uk/10172598/1/journal.pdig.0000261.pdf)

</details>

<details><summary>Second round 2026-12-01: Precedents</summary>

**Consistency check, `ed_uti_urine_culture_prediction`, fresh panel (phase A), 2026-12-01**

I read the definition, plus the record's front matter and `## Comments`. Following the brief, I did not read `## Review` or `decisions.md`. I also read the decision register (dataset entries and flags), the rule texts and their Cases tables, and the sibling and precedent records. I edited no files.

**Summary**

| Decision (Andrej) | Result | Closest precedents |
|---|---|---|
| Drop the provider's UTI diagnosis (`UTI_diag`), 2026-12-01 | consistent | 2_month_survival_rate_prediction (2026-10-26, Lennart); pips2 (2026-11-30, Andrej) set apart by a stated fact |
| Cut the first 26% of each block, 2026-12-01 | consistent in outcome (LEAK-25 recovered); the definition cites the wrong rule | fraud_detection_in_electricity_and_gas_consumption, account_debt_south_africa, caracas_cervical_cancer (LEAK-25 amended 2026-10-21, Lennart); allstate 2007 cut (LEAK-24, 2026-11-03, Andrej) |
| `Data Quality Issue` marker, 2026-12-01 | departs, and the reason given is not a reason for the marker | without the marker: the three LEAK-25 recovered cases and noaa_storm_events_damage (Andrej); with it: american_companies_bankruptcy |
| Rebuilt visit order as time (SPLIT-22, `time_of="label"`), 2026-11-30 | consistent | wine_quality, fremtpl2, diabetes_130_us (SPLIT-22 Cases) |
| Keep the 45 outpatient medication classes with a note, 2026-12-01 | consistent, with a caveat on the test | onlinenewspopularity (LEAK-10 second clause, 2026-10-21, Lennart); house_sales |
| ROC AUC from the source (MET-5), 2026-11-30 | consistent | MET-5 Cases (labour_inspection_compliance); the siblings' log loss rests on sources without a unique metric |
| `Selection Bias` for the cultured cohort, 2026-11-30 | departs without a stated reason, against the written "No marker when" clause | heart_disease (no marker); selection.md's "only granted loans have a repayment outcome" (Andrej, 2026-10-15); fit_reason says the use case shares the selection |

**1. Provider's diagnosis dropped (USE-6, LEAK-10): consistent**

- Follows **2_month_survival_rate_prediction** (USE-6 Cases, 2026-10-26, Lennart). The source uses the physicians' estimate only as its comparator, so it is not an input. Taylor et al. do the same with `UTI_diag`: they left it out "to eliminate the influence of provider knowledge", and their R code drops it.
- Against the sibling **pips2_clinician_survival_predictions** (2026-11-30, Andrej), which keeps the clinicians' estimate as an input. A written fact separates them. In pips2 the actor is the team that made the estimate. Here the prediction point is the urinalysis result, which comes before the diagnosis is recorded, so the diagnosis is a later value (LEAK-10). The notes add two measured reasons: no gain (ROC AUC 0.887 with and without it, within 0.0016 in every window), and a coding step at 0.73 of each block (the ICD-9 to ICD-10 switch) that falls inside the test windows.
- The register files this as USE-6 "keep" and pairs it with 19 keep decisions. The outcome was a drop, so that flag pairs nothing real. The one real pair, pips2, is covered by the fact above.
- A portfolio point, not a departure: with the diagnosis gone, this is no longer a "clinical decision correction" dataset, which is the premise of PR #169 and of replacing breast_cancer_prediction. The 2026-11-30 screening in `## Comments` still calls it one of "this run's correction tasks".

**2. The 26% cut: consistent in outcome, cited under the wrong rule**

- The mechanism is LEAK-25 (Must, amended 2026-10-21, Lennart): "no event" mixed with "not recorded". In the early period a culture that was never linked reads as negative: 5-17% positive per 2% bin there, against 23-29% from 26% on, and 19-73% of nitrite-positive visits culture-positive there, against 76-87% later. The amended rule recovers such a dataset by dropping the located rows. The closest precedent is **fraud_detection_in_electricity_and_gas_consumption_1m**. It cut by period (last invoice date) and also dropped a partly depressed band (2013-2014 leavers at 4.7% against 7.8%), which matches the 15.7-26% band here. account_debt_south_africa and caracas_cervical_cancer are the other two cases. allstate_claim_prediction_challenge_1m (2007 dropped for incomplete large claims, LEAK-24, Andrej 2026-11-03) points the same way.
- The cut is by position and reads no row's label, so it meets "a rule that does not read the label". The label rates were used to place the boundary, as in fraud_detection. The remaining undercount (observed/expected 0.94-0.95 at 26-32%) is a weighing call, and the notes say so.
- The citation is the problem. The notes and the register issue cite USE-7 and USE-5. USE-7 ("a row that lacks the input the prediction acts on") fitted only the 15.7% part, and only while `UTI_diag` was an input. Since the 2026-12-01 drop it no longer applies. Citing LEAK-25 would put this case with its three precedents for `decision_register.py --rule LEAK-25`. This is a wording fix, not a departure, so I drafted no prompt for it.

**3. `Data Quality Issue` marker: departs without a reason for the marker**

- selection.md defines the marker as "damage that cannot be undone or repaired". None of the LEAK-25 recovered datasets carry it: caracas_cervical_cancer, account_debt_south_africa, fraud_detection_in_electricity_and_gas_consumption (all `Yes`). Neither do LEAK-24's allstate_claim_prediction_challenge and sf_permit_time, nor Andrej's own LEAK-25 case noaa_storm_events_damage (2026-11-02).
- One precedent keeps the marker after a repair: american_companies_bankruptcy (decimal points repaired, PROV-13).
- Andrej's CC line explains why the dataset ships: the defect is confined to the cut period, cannot be exploited and costs at most 3%. That is a reason to ship, not a reason for a marker that says the damage remains. The definition does contain a fact that could justify the marker: the remaining undercount just after the cut, plus an extraction defect that is only inferred. But nobody has stated it as the reason.

**4. Rebuilt visit order as time (SPLIT-22, Should): consistent**

- It follows **wine_quality** (an order judged from internal evidence alone) and **fremtpl2** (rebuilt blocks, `time_of="label"`). Like **diabetes_130_us**, it adds a check against a dated fact: the ICD-10 switch at 0.731 and 0.736, and the GCS step at 0.802 and 0.803, at the same place in both blocks.
- New here, without a direct precedent: the two `split` blocks are interleaved by relative position. That assumes the paper's random 80/20 split kept each block in time order over the same period. The matching change points in both blocks support this, and the notes name what would overturn it. Not a departure.

**5. The 45 outpatient medication classes kept with a note (LEAK-10 second clause, LEAK-6): consistent, with a caveat**

- The clause: when late values cannot be located row by row, the columns stay with a note only if the traceable part shows no gain (**onlinenewspopularity**, "go with (a)", 2026-10-21, Lennart). They go when they may carry a gain (**distribution_transformers_at_cauca_department**). Here the timing is undocumented, and dropping all 45 leaves ROC AUC at 0.887 (-0.0016 to +0.0011 per window). Since the all-45 drop contains the suspect classes, it bounds their gain too.
- Caveat: the clause adds that "a 'removing it changes no score' test alone is still no reason to keep". The notes name a traceable part (ANTIFUNGALS 2.8-3.1 times and ANESTHETICS 2.85 times more often Yes with ED antibiotics) but do not test it on its own, for example its gain on the visits with ED antibiotics. The outcome matches onlinenewspopularity. Testing that part directly would make the match exact. Dropping the three anti-infective classes (46.8% Yes with ED antibiotics against 1.4% without) and keeping the 2.8-3 times classes is a defensible line under LEAK-6's severity grading.

**6. ROC AUC from the source (MET-5, Should): consistent**

- The paper says it reports ROC AUC "as the primary measure of model prediction", a named criterion like labour_inspection_compliance's. Under the metric Tensions row, the source's single deliberate choice wins, and the amendment that lets a metric yield to context covers only competitions of lesser standing.
- The siblings that moved to log loss from context all had sources without a unique metric, which is the fact that sets them apart. danish_ed_triage_30day_mortality reports ROC AUC and Brier side by side. nhamcs_ed_death_after_triage (Raita 2019) reports ROC AUC with net benefit. pips2 reports C-statistics, % correct and Brier/IPA. All are Andrej, 2026-11-30 and 2026-12-01. ROC AUC is also the binary fallback, so the call is the same either way.

**7. `Selection Bias` for the cultured cohort: departs without a stated reason**

- selection.md, "No marker when": "the selection is how the label comes to exist, so every dataset of the task has it (only granted loans have a repayment outcome, Andrej 2026-10-15; only patients referred for angiography have its result, `heart_disease`)". A culture result exists only for a visit with a culture sent, which is the same mechanism. heart_disease (`Yes`) carries no Selection Bias. Neither does amr_uti_antibiotic_resistance, another culture-selected cohort. lt_vehicle_loan_default_prediction (USE-8 Cases, 2026-11-05, Lennart) draws the same line: no marker where "we have the data we want to use".
- The definition's own `fit_reason` says the selection matches the use case: "The cohort exists because a culture was sent, as in the use case". The use case is likewise written for visits where a culture is sent. The 2026-10-31 screening concluded "no `Selection Bias` marker".
- The CC line (2026-11-30) adds the marker "for the cultured cohort" without a fact that sets this cohort apart. The no-marker clause partly rests on Andrej's own 2026-10-15 decision, so this is also a same-curator inconsistency on the same mechanism. The register sees no drift only because the issue is filed under USE-8.
- A fact that could set it apart, unstated so far: the authors' second filter, "symptoms potentially attributable to a UTI" (80,387 of 560,515 visits), which the use case may not apply the same way. The 26% period cut is a third candidate. Neither is the reason as written.

**Drift and third exceptions**

- Same curator, opposite calls on the same mechanism: decision 7 (Andrej's 2026-10-15 no-marker stance against this marker) and, more weakly, decision 3 (noaa_storm without the marker, this dataset with it). The register's Andrej drift flags (LEAK-4/11/16/19/20/31/39/40, PROV-2, SEL-7, SEL-14, SPLIT-7) do not touch this dataset's decisions.
- No third exception of one kind found. The decisions here are applications or departures without a recorded exception, so no amendment is due.

**Reflection prompts, drafted as review issues (for the departures without a reason)**

1. **Keep `Selection Bias` on a cohort selected by the culture that gives the label?**

   * **Problem:**
     * The marker was added "for the cultured cohort" (2026-11-30), but selection.md's "No marker when" covers exactly that: a selection that is how the label comes to exist (footnote s1).
     * heart_disease (angiography referral) and the granted-loans clause (Andrej, 2026-10-15) carry no marker, and this definition's `fit_reason` says the use case shares the selection (footnote s2).
     * Nothing written sets this cohort apart.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the marker with a stated fact (implemented): the authors' symptom filter (80,387 of 560,515 visits) is narrower than the visits a health system would score once a culture is sent | an exception recorded in the notes and the Cases table | the marker then says something specific about these rows | the filter is the paper's cohort definition and may well match the use case; needs a check |
     | b | Treat it like heart_disease: remove the marker | front matter only | follows the written clause and Andrej's 2026-10-15 stance; matches `fit_reason` | loses the flag if the symptom filter does differ from practice |
     | c | Reopen heart_disease and the loan datasets to match | issues on those records | one stance across all | goes against a standing clause for one case |
     | d | Amend the "No marker when" clause (label-existence selections get the marker) | a rule change, then a register sweep | deliberate and uniform | many shipped datasets to revisit |

   * **Recommendation:** b, unless the curator can name a gap between the authors' cohort and the cultured visits a health system scores, which would make it a. **Decision:** a, b, c or d?

   Footnote s1: **selection.md, "Selection bias", No marker when** (pattern under USE-8): no marker when the selection is how the label comes to exist (granted loans, Andrej 2026-10-15; angiography referral, heart_disease).
   Footnote s2: **USE-8** (Must): a selection is judged against the use case's setting; the marker records a selection that sets the data apart from that setting.

2. **Keep `Data Quality Issue` now that the defective period is cut?**

   * **Problem:**
     * The marker means "damage that cannot be undone or repaired" (footnote d1), but the unlinked culture results are located by position and dropped, which LEAK-25 counts as recovered (footnote d2).
     * The recovered LEAK-25 cases carry no marker: caracas_cervical_cancer, account_debt_south_africa, fraud_detection_in_electricity_and_gas_consumption, and Andrej's noaa_storm_events_damage. american_companies_bankruptcy keeps the marker after a repair.
     * The CC line of 2026-12-01 gives reasons to ship, not a reason for the marker.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the marker with a stated fact (implemented): a measured undercount remains after the cut (observed/expected 0.94-0.95 at 26-32% of the training blocks), and the extraction defect is inferred, not documented, so some damage may remain in the shipped rows | an exception recorded in the notes and the Cases table | honest about the leftover | sets it apart from fraud_detection, whose partly depressed band was simply dropped |
     | b | Treat it like the LEAK-25 recovered cases: remove the marker | front matter only | follows three precedents and Andrej's noaa_storm | hides that the cut point is a weighing call |
     | c | Reopen the LEAK-25 recovered cases to add the marker | issues on three records | one stance | relabels shipped datasets |
     | d | Amend the marker's meaning to include repaired or cut damage (american_companies_bankruptcy as the case) | a rule change | settles the split between the precedents | broadens a retirement marker into a note |

   * **Recommendation:** a if the curator holds that the post-cut undercount is real damage; otherwise b. **Decision:** a, b, c or d?

   Footnote d1: **selection.md, marker table, `Data Quality Issue`**: damage that cannot be undone or repaired (LEAK-27, PROV-3).
   Footnote d2: **LEAK-25** (Must, amended 2026-10-21, Lennart): "no event" mixed with "not recorded" is recovered when the unrecorded rows are located by a rule that does not read the label and dropped.

**Notes for the main session (not departures)**

- Re-cite the row cut under LEAK-25 rather than USE-7 in the definition's notes and the issue footnotes. USE-7 no longer applies once `UTI_diag` is not an input.
- The register's USE-6 entry records the diagnosis decision as "keep", but the outcome was a drop. The parser probably reads the question text rather than the chosen option.

</details>

<details><summary>Second round 2026-12-01: Advocate</summary>

**Advocate, opening brief: `ed_uti_urine_culture_prediction` (second round, PR #169)**

**Position:** ship. Two of Andrej's decisions need changes. I concede the `Selection Bias` marker. The `Data Quality Issue` marker needs its reason written down. Everything else is text. No validity rule (P1-P5) fails. Sources: the five reports then in, the decisions on trial, the claims list, the split auditor's windows table, the column auditor's summary, the devil's advocate's seasonal test and `principles.md`. The split auditor, column auditor and task gamer reports were still missing. I ran no new experiment, because the order question is already settled by measurements in the claim auditor's and devil's advocate's work.

**1. A real task the benchmark lacks, and not trivial (P3 USE-1 Must; P6 TP).**
- **The task:** an ED provider with a urinalysis result and a culture sent decides whether to treat empirically before the culture returns 24-48 h later. The domain practitioner calls this a real decision and would use the model as a second opinion.
- **Model against rules:** untuned LightGBM reaches ROC AUC 0.887 (0.877-0.894). The best published unfitted rule (LE grade + 3 x nitrite) reaches 0.815, and LightGBM's log loss is 16-33% below every rule in all nine windows. The claim auditor reproduced both numbers within 0.001.
- **Calibration and net benefit:** mean predicted 0.286 against 0.288 observed, within 0.02 in every window. Net benefit at a 20% threshold is 0.199, against 0.110 for treating everyone.
- **The gap it fills:** the only UTI sibling, `southern_denmark_hospital_uti`, is a different task (hospital-acquired UTI at admission).
- **Answers devil's advocate O1** (the "clinical decision correction" purpose is gone and ARMD was never compared). I concede the framing: the PR and record should stop listing this dataset as a correction task. But this is an independent failure, not a conflict. TP-6/USE-4 replace a dataset only with a better version the source defines. ARMD is another source, and nobody has tested whether it has a urinalysis-time prediction point. The mildest remedy is the devil's advocate's own option B: ship, and screen ARMD as a new candidate.

**2. The rebuilt order is visit time, not patients grouped (issue 3 A; SPLIT-22 Should; EV-1/EV-2).** This is where the blind reviewer and the claim auditor disagree. The blind reviewer's reading does not hold:
- **The 99.998% contiguity is an artefact.** `PATID` rises with the row number and falls once in 80,386 steps, so any value of it is contiguous by construction. Contiguity therefore says nothing about patients.
- **`PATID` is no patient key.** Within the 13,891 multi-visit PATIDs, gender agrees in 46%, race in 29%, and the age span has a median of 30 years. PATID 31172 holds 66 rows aged 18-94. The claim auditor reproduced all of this.
- **The decisive test was already run.** Once exact duplicates are removed, adjacent rows agree on seven registration fields and age at chance (0.0026 against 0.0014 for random pairs in training; 0.0024 against 0.0022 in validation), and from lag 2 on agreement is at chance. If the file grouped a patient's visits together, adjacent rows would match far above chance.
- **Independent time signals:**
  - Single sharp reporting steps at the same relative position in both blocks (urobilinogen at 5.5%, GCS at 0.802/0.803, RDW at about 46%).
  - An annual cycle the devil's advocate found: fever's strongest period is 11.5 months (p = 0.004) and peaks around February in both blocks; shortness-of-breath complaints peak in December in both blocks.
- **What I concede:** the order is inferred, not dated. That is already declared (`Time: Inferred`, and `fit_reason` says "rebuilt, not dated").
- **Returning patients:** with no patient key, a patient's earlier visits can train a window that tests a later visit. That is what a locally deployed model meets. The tension "temporal against grouped" is settled as one regime, the one the use case implies (Lennart, 2026-10-12). The blind reviewer's "keep PATID as a group key" would ship a key that does not identify patients.

**3. The 26% row cut (issue 1 D) is a LEAK-25 recovery (Must, amended 2026-10-21).**
- **Model-free evidence:** nitrite-positive visits are 0.14-0.60 culture-positive before 0.26, then flat at about 0.80. The cut is placed by position, so it does not read any row's label.
- **The paper's own table agrees:** Table 3's 4,152 / 6,717 is reached only without the early rows (4,209 / 6,719). The claim auditor found the negative column matches too, which strengthens the claim.
- **The cut point is best:** in the claim auditor's rerun the 26% cut beats no cut, 15.7% and 32% on both ROC AUC and log loss. The devil's advocate finds the kept rows flat: observed/expected 0.95-1.06, residual trend +0.024 (SE 0.042).
- **Precedents:** fraud_detection_in_electricity_and_gas_consumption also dropped a partly depressed band. caracas_cervical_cancer and account_debt_south_africa were recovered the same way.
- **What I concede (text only):**
  - Cite LEAK-25 instead of USE-7. USE-7 lapsed when `UTI_diag` was dropped.
  - The PR body's "first 26%" for the diagnosis copying `abx` should read "first 15.7%".
  - Add the claim auditor's new fact to CC-5: the authors' published validation figures and their 18,284 positives include the defective rows. This supports the cut further, and makes the "not like for like" comparison with the paper's 0.904 stronger.

**4. Dropping `UTI_diag` (issue 2 B; USE-6, LEAK-10).**
- The paper excluded the diagnosis "to eliminate the influence of provider knowledge". This follows 2_month_survival_rate_prediction (Lennart, 2026-10-26).
- pips2 is set apart by a stated fact: there the actor is the team that made the estimate.
- The diagnosis adds no signal: ROC AUC 0.8872 without against 0.8863 with. Its coding steps inside the test period.
- The precedent checker and the devil's advocate both find the decision consistent.
- **Concede:** the per-window bound should read "within about 0.002" (measured 0.0024). Claim 21's "culture and antibiotic rates stay" should read "change by under 4 points, against the diagnosis's fall".

**5. Keeping the 45 medication classes with a note (issue 4 A; LEAK-10 second clause, Should).**
- **The precedent checker's caveat:** the traceable part was never tested on its own. The devil's advocate has now tested it. A discharge prescription exists only for discharged visits, so a leaking class would rise with ED antibiotics far more among discharged visits than among admitted ones.
  - The three dropped anti-infective classes show this pattern (discharged/admitted 3.6-13.4).
  - The kept classes do not: ANTIFUNGALS 1.05, ANESTHETICS 1.26, nearly all 0.9-1.5.
  - At a negative culture, the kept classes do not rise with the diagnosis (ratio about 1.0).
- **Score effect:** dropping all 45 changes ROC AUC by -0.0005 to -0.0008 and log loss by +0.0002 to +0.0003.
- This matches onlinenewspopularity. The remedy is one line in the note saying that the discharge signature was tested and is absent.

**6. ROC AUC from the source (issue 5 A; MET-5 Should over MET-8).**
- The paper says it reports ROC AUC "as the primary measure of model prediction", and the authors' R code tunes with `metric="ROC"`. That is a deliberate choice.
- The siblings that moved to log loss had sources without a single metric.
- On these windows LightGBM beats logistic regression in 9 of 9 windows on ROC AUC, log loss and Brier, so the domain practitioner's preferred log loss would rank models the same way. No objection holds.
- The horizon (nine windows of 3,200 visits, no gap) is unchallenged: a 200-visit gap changes ROC AUC by -0.0003, and the positives per window are 872-974.

**7. The markers. I concede one and defend the other with a stated fact.**
- **`Selection Bias` (issue 6 B): concede.** selection.md's "No marker when" covers a selection that is how the label comes to exist (heart_disease; granted loans, Andrej 2026-10-15). The definition's own `fit_reason` says the use case shares the selection. The USE-8 line Andrej cited ("the marker stays", 2026-10-27) is about selections that are not label-existence selections (infrared_thermography, superconductivity). The mildest remedy is to remove the marker in the front matter. Option (a), keeping it, holds only if someone shows that the authors' symptom filter (80,387 of 560,515 visits) differs from what a health system would score, and nobody has checked that.
- **`Data Quality Issue` (issue 1 D): defend, as option (a) of the precedent checker.**
  - The fact to record: the cause is inferred, not documented. The defect sits in the authors' own analysis data and published figures. A residual undercount just after the cut is measured (observed/expected 0.94-0.95 at 26-32%; 0.95-0.98 in the first 15% of the kept order).
  - That sets this case apart from caracas and fraud_detection, where the unrecorded rows were located exactly.
  - If Lennart reads the marker strictly as "cannot be repaired", option (b), removing it, is the alternative.
  - Either way the dataset ships.

**Text changes no decision needs:**
- `fit_reason`: add that the vitals and labs ship only as the authors' all-visit k-means codes, and that the patient's prior cultures are unavailable (domain practitioner).
- Add a one-line note on the RDW reporting step at about 46%.

**Judgment record**
```text
Verdict: ship after changes.
Validity: USE-1 holds (approximate fit); USE-6/LEAK-10 holds (`UTI_diag` dropped); LEAK-25 triggered, recovered (26% cut; re-cite from USE-7); LEAK-10 second clause, 45 classes kept with a note (discharge signature absent); SPLIT-22 holds (order is visit time: adjacent-row agreement at chance, annual cycle in both blocks).
Value: TP, real signal over the published rules (0.887 vs 0.815); MET-5, ROC AUC from the source.
Quality: CLEAN-10/11/14 applied.
Markers: `Selection Bias` remove (selection.md no-marker clause); `Data Quality Issue` keep with the stated fact, or remove (Lennart's call).
For the curator: the Data Quality Issue reason; screen ARMD as a separate candidate.
```

</details>

<details><summary>Second round 2026-12-01: Critic</summary>

**Critic, opening brief: `ed_uti_urine_culture_prediction` (second round, PR #169)**

**Position:** ship after changes. The task, the split and the row cut hold up. No point below calls for exclusion. What is wrong: a rule cited wrongly, two record markers that go against the written marker rules, a purpose the PR still claims after issue 2 removed it, and stale text. I read `dataset.py`, `principles.md`, `selection.md` and `leak_checks.md`, and every report then in (devil's advocate, blind reviewer, claim auditor, domain practitioner, precedent checker). The split-auditor and column-auditor reports were not in yet, so I used only their raw outputs.

**The disputed fact, weighed first: is the file order patients or visit time?** It is time, so I drop it as a point.
- The blind reviewer's "99.998% of patients on a contiguous run" counts `PATID` runs. But `PATID` rises with the row number and falls once in 80,386 steps. So contiguity follows by construction and says nothing about patients.
- `PATID` is not a patient key. Within multi-visit PATIDs, gender agrees in only 46% and race in 29%, and age spans a median of 30 years (claim auditor, claims 28-29).
- Adjacent rows agree on demographics at chance once exact duplicates are removed: 0.0026 vs 0.0014 random in training, 0.0024 vs 0.0022 in validation, and lag 2 is already at chance (claim auditor).
- An order independent of the ICD check shows an annual cycle. Fever has its strongest period at 11.5 months (p = 0.004), peaking in Feb-Mar in both blocks. Shortness of breath peaks in December (devil's advocate, D3).
- The blind reviewer's remedy, keeping `PATID` as a group key, would group strangers.
- What remains is that a returning patient can appear in both training and test, with no key to stop it. SC already names this (claim 69).
- The blind reviewer's "undocumented row removal" is an artefact of the clean room: its `task.md` carries no notes by design. TS.row and CC-5 document the cut.

**1. The row cut cites the wrong rule: USE-7 instead of LEAK-25 (Must).**
- **Problem:** the rows bullet in `dataset.py` ends "(USE-7)". USE-7 covers a row "that lacks the input the prediction acts on". It fitted only the 15.7% part, and only while `UTI_diag` was an input. Since issue 2 B the cut rests entirely on labels that read "negative" where the culture was never linked. That is LEAK-25's mechanism ("no event" mixed with "not recorded").
- **Effect on the task:** none on the data, since the cut is right. But the decision register files it outside LEAK-25's cases. The precedent checker shows it matches the recovered pattern: fraud_detection_in_electricity_and_gas_consumption_1m, account_debt_south_africa, caracas_cervical_cancer.
- **Evidence:**
  - Nitrite-positive visits are culture-positive at 0.14-0.60 before 0.26 and about 0.80, flat, after it (claim auditor).
  - After the cut the slope is not significant (z +0.27) and obs/exp runs 0.95-1.06, with a residual trend of +0.024 (SE 0.042) (devil's advocate).
  - So I do not ask for a deeper cut.
- **Rule:** LEAK-25 (Must, amended 2026-10-21): recovered by dropping the rows located by a rule that does not read the label.
- **Remedy (repair):** cite LEAK-25 in the rows bullet and in the issue 1 footnotes. Keep USE-7 only for the 15.7% diagnosis copy, as history.

**2. `Selection Bias` goes against the written "No marker when" clause.**
- **Problem:** selection.md says there is no marker when "the selection is how the label comes to exist (only granted loans have a repayment outcome, Andrej 2026-10-15; ... angiography ... `heart_disease`)". A culture result exists only when a culture is sent, which is the same mechanism.
- **The definition argues against its own marker:** its `fit_reason` says "The cohort exists because a culture was sent, as in the use case". The 2026-10-31 screening concluded no marker.
- **Precedents:** heart_disease and amr_uti_antibiotic_resistance (also a culture-selected cohort) carry no marker. The issue 6 decision cited USE-8 / infrared_thermography and gave no distinguishing fact. It is the same curator taking the opposite call on the same mechanism (precedent checker, item 7).
- **Effect on the task:** none on the scores. The marker misleads anyone who filters by it.
- **Rule:** USE-8 (Must) with selection.md's clause. Under `principles.md`, a departure without a distinguishing fact is a departure without a reason.
- **Remedy (mildest):** remove the marker. Or keep it and write the fact that sets this cohort apart. The one candidate is the authors' symptom filter (80,387 of 560,515 cultured-or-not visits), if it is narrower than the visits a health system would score once a culture is sent. Then add the case to the USE-8 Cases table.

**3. `Data Quality Issue` gives no reason that fits the marker's meaning.**
- **Problem:** the marker means "damage that cannot be undone or repaired" (selection.md marker table). The defect is located by position and dropped, which LEAK-25 counts as recovered.
- **Precedents:** none of the recovered cases carries the marker: caracas, account_debt, fraud_detection, and Andrej's own noaa_storm_events_damage. The CC line of 2026-12-01 gives reasons to ship ("confined, cannot be exploited, 3%"), not a reason for the marker.
- **Effect on the task:** none on the scores. It mislabels a repaired dataset as damaged.
- **Evidence for keeping it, which I grant exists:**
  - The cause is inferred, not documented.
  - The claim auditor found that the authors' own published figures reproduce only with the defective rows. That shows the defect sits in the source's analysis data.
  - Only in favour of keeping, I note that the residual undercount just after the cut is weak (point 1).
- **Rule:** selection.md marker table (LEAK-27 / PROV-3 sense), and LEAK-25's recovered cases.
- **Remedy:** remove the marker. Or keep it with the stated fact (the cause inferred and the defect in the source's analysis data), following american_companies_bankruptcy, which kept the marker after a repair. Either way, write the reason down.

**4. The dataset no longer serves the purpose the PR adds it for, and the better-data check was never re-run.**
- **Problem:** PR #169 adds this as a "clinical decision correction" dataset that replaces breast_cancer_prediction. The record's 2026-11-30 screening still lists it among "this run's correction tasks". After issue 2 B (`UTI_diag` dropped), it is a plain urinalysis-to-culture diagnostic task. Three reports agree: devil's advocate O1, domain practitioner gap 5, precedent checker item 1.
- **What else issue 2 removed:** the screening turned down the ARMD culture releases because they had no clinician-diagnosis column. Issue 2 removed that reason, and nobody re-ran the comparison.
- **Effect on the task:** the task is still real and non-trivial. LightGBM reaches 0.887, against 0.747 for the best published "nitrite or LE" rule, with log loss 16-33% lower than every rule in every window. It is also distinct from `southern_denmark_hospital_uti`. So it ships on its own merits, but the correction gap counts one dataset fewer than the PR says.
- **Rule:** selection.md "Small or dated ... better data" (screening step 3: a hit is its own record, and the old record keeps the verdict its data earns). Value ranks below validity, so this is not a blocker.
- **Remedy (a note):**
  - Correct the PR body and the record so the dataset stops counting toward the correction gap.
  - Screen ARMD urine cultures as their own candidate record. The open question is whether ARMD has urinalysis and symptoms at a comparable prediction point (untested).
  - Do not park this dataset.

**5. The "not like for like" comparison to the paper understates the gap, and the defect's cause is told wrongly.**
- **Problem:** CC-5 says the early months "were not linked" in the extraction, as if the release were at fault. But the paper's own figures reproduce exactly only from the full file, defective rows included:
  - validation 1,616 / 1,712 diagnosed with UTI, and antibiotics 99.6% / 98.9%; without the defective rows it is 911 / 1,236;
  - the 18,284 positives;
  - History of UTI 2,764 / 2,025.

  Only Table 3's diagnosis row matches the cleaned rows (claim auditor, claim 40).
- **Effect on the task:** the paper's 0.904 was measured on defective labels as well as with `alt_diag` and `disposition` as inputs. Anyone comparing a model with the paper is misled further than CC-12 says.
- **Rule:** TP-11 (comparison with the source, like for like); EV-1 (a claim must hold as worded).
- **Remedy (repair):** add one sentence to CC-5 and CC-12: the defect is in the authors' analysis data, and their published numbers include it.

**6. Two notes need what the panel has now measured.**
- **Medication note (LEAK-10, second clause):** the clause says "a 'removing it changes no score' test alone is still no reason to keep". The traceable part (ANTIFUNGALS and ANESTHETICS rising with ED antibiotics) was not tested on its own (precedent checker, item 5).
  - The devil's advocate has since tested it. Comparing discharged with admitted visits, the dropped three show the discharge-prescription signature at 3.6-13.4. The kept classes show none: ANTIFUNGALS 1.05, ANESTHETICS 1.26, most 0.9-1.5.
  - With the diagnosis at a negative culture the ratio is about 1.0, and dropping all 45 changes ROC AUC by -0.0005.
  - Remedy: add that test to the note. The keep decision then meets the clause as written.
- **`fit_reason` (USE-8, Must, which says to write the fit and its gaps):** the domain practitioner names two gaps the actor would always have closed and the release cannot.
  - Vitals and labs ship only as the authors' all-visit k-means codes; the raw values are absent.
  - There is no patient history: `PATID` is broken, so no earlier cultures (USE-10).
  - Remedy: add both to `fit_reason`.
  - Optionally, note the RDW "not reported" step at about 46% of both blocks (devil's advocate; RDW also tops the windows' drift list of the split auditor), as a recording change the model would also face.

**7. Wrong or stale numbers in the text (EV-1, text only).**
- PR body: "in the first 26% the diagnosis copies the antibiotic column". It is 15.7%: equality is 0.84 / 0.87 over 0-26% and 1.000 / 0.989 up to 15.7%.
- CC-1, claim 21: "culture and antibiotic rates stay" at the `UTI_diag` step. In fact positives rise 2-4 points and `abx` 2-3 points, in the opposite direction to the diagnosis, so the reading still holds but the wording does not. The change point is 0.739 in training (claimed 0.731).
- CC-1 and CC-2 per-window bounds: "within 0.0016" should read about 0.002 (rerun -0.0024 to +0.0008), and "-0.0016 to +0.0011" should read -0.0021 to +0.0003.
- Optional: the GCS step at 0.80 fits the even-volume ICD date (0.795) better than `UTI_diag` at 0.74. The ICD attribution is not unique, and the "agrees, does not prove" wording already covers this.
- **Remedy:** correct the text and regenerate the README. No decision is needed.

**Not pressed, though checked:**
- Keeping ROC AUC: MET-5. The paper calls it "the primary measure of model prediction" and its R code tunes on it. LightGBM beats logistic regression on ROC AUC, log loss and Brier in 9 of 9 windows.
- Dropping `UTI_diag`.
- The horizon: a 200-visit gap changes ROC AUC by -0.0003.
- Vitals and lab timing: without vitals and labs ROC AUC is 0.8863 against 0.8871.

</details>

<details><summary>Second round 2026-12-01: Advocate rebuttal</summary>

**Advocate, rebuttal: `ed_uti_urine_culture_prediction` (second round, PR #169)**

The critic and I agree on almost everything. We both say ship after changes. We agree that the file order is visit time, not patients grouped together, and that the blind reviewer's 99.998% contiguity is an artefact of `PATID` rising with the row number. We agree to keep the row cut, the dropped `UTI_diag`, ROC AUC and the horizon. One real dispute remains: whether to keep the `Data Quality Issue` marker (point 3).

**1. Cite LEAK-25 for the row cut instead of USE-7: concede.**
This was already in my point 3. It is a repair with no data change. The cut stays at 26%: after it, the observed/expected ratio runs 0.95-1.06 and the slope has z +0.27. Keep USE-7 only as history for the 15.7% part.

**2. `Selection Bias` goes against the "No marker when" clause: concede.**
This was already in my point 7. A culture result exists only when a culture is sent, so the selection is how the label comes to exist. heart_disease and amr_uti_antibiotic_resistance carry no marker for the same reason, and our own `fit_reason` says the use case shares the selection. Remove the marker. Keeping it would need the symptom-filter fact checked first, and nobody has checked it.

**3. `Data Quality Issue` has no reason that fits the marker: partly concede, partly dispute.**
- **Concede:** the CC line of 2026-12-01 gives reasons to ship, not a reason for the marker. Whichever way Lennart goes, the reason has to be written down.
- **Dispute that the case is plainly "recovered" like caracas, account_debt and fraud_detection:**
  - In those three, the unrecorded rows were located by a documented rule: a skipped question, file runs without debt data, an invoice date.
  - Here the boundary is read off the label rates, and the cause is only inferred.
  - The claim auditor shows that the defect is in the authors' own analysis data and in all their published figures except Table 3's diagnosis row. So the source cannot be repaired from its origin. This is the PROV-13 sense of damage that stays.
  - american_companies_bankruptcy kept the marker after a repair. That is a written precedent for exactly this split.
- **What decides it:** rules beat precedents, and the marker table says "cannot be undone or repaired". The rows were dropped, not repaired, and the source's own numbers stay contaminated. That fits "cannot be repaired" at least as well as "recovered".
- **Concede the critic's framing:** this is a weighing call for Lennart. Neither choice changes the data or the scores.
- **My recommendation:** keep the marker with the stated fact (option a).

**4. The dataset no longer serves the correction purpose, and ARMD was never compared: concede.**
This was already in my point 1. Correct the PR and the record so the dataset no longer counts toward the correction gap. Screen ARMD as its own candidate, and do not park this dataset.
One factual correction: the best published rule is not "nitrite or LE" at 0.747. It is LE grade + 3 x nitrite at 0.815 (CC-13; the claim auditor got 0.8147). The gap to LightGBM's 0.887 is smaller than the critic states, but it is still clear: lower log loss in every window by 16-33%. The conclusion does not change.

**5. The paper's figures include the defective rows, so "not like for like" understates the gap: concede.**
Add one sentence to CC-5 and CC-12, as the claim auditor proposed. This fact also supports my reading on point 3.

**6. Add the discharge-signature test to the medication note, and the k-means codes and missing patient history to `fit_reason`: concede.**
With the devil's advocate's test written in the note, the medication decision meets the LEAK-10 clause as worded. I agree the RDW note is optional.

**7. Stale numbers in the text: concede all of them.**
- The PR body's 26% should be 15.7%.
- Claim 21's wording at the `UTI_diag` step, and the change point at 0.739.
- The per-window bounds: about 0.002, and -0.0021 to +0.0003.
- Then regenerate the README.

**Net result.** The only open call for Lennart is whether the `Data Quality Issue` marker stays (a weighing call). Everything else is a change to make now.

</details>

<details><summary>Second round 2026-12-01: Critic rebuttal</summary>

**Critic, rebuttal: `ed_uti_urine_culture_prediction` (second round, PR #169)**

We agree on almost everything. The one point still in dispute is the `Data Quality Issue` marker (advocate's point 7b). No new facts came in: the reports folder still has no split-auditor, column-auditor or task-gamer report.

**1. Real task, not trivial; ARMD (advocate 1): concede.** The advocate concedes the framing and agrees to option B, which is my point 4. What remains is text only:
- The PR and the record stop counting this dataset toward the correction gap.
- ARMD urine cultures get screened as their own record.

**2. The order is visit time (advocate 2): concede.** This is the same reading I gave in my opening brief, on the same evidence:
- `PATID` is contiguous only because of how it was built.
- Adjacent rows agree no more than chance once the duplicates are removed.
- There is an annual cycle of fever and shortness of breath.

The returning-patient residual is already named in SC.

**3. The 26% cut as a LEAK-25 recovery (advocate 3): concede.** That covers the re-citation, the PR body's 15.7%, and the CC-5 sentence saying the authors' published numbers include the defective rows (my points 1, 5 and 7).

**4. `UTI_diag` dropped (advocate 4): concede,** including the wording fixes (my point 7).

**5. The 45 medication classes (advocate 5): concede.** The line saying the discharge signature was tested and is absent closes the LEAK-10 second-clause caveat (my point 6).

**6. ROC AUC and the horizon (advocate 6): concede.** I did not press either.

**7a. `Selection Bias` (advocate 7): we agree.** Remove it from the front matter, unless someone shows that the symptom filter differs from the visits a health system would score.

**7b. `Data Quality Issue`, kept with a stated fact: dispute.** The marker should go. If Lennart keeps it, the reason has to be a different one, written down. The advocate gives three facts. None of them is damage that remains in the shipped rows, and the marker means "damage that cannot be undone or repaired" (selection.md marker table).
- **"The defect sits in the authors' analysis data and published figures."** That is true, but it describes the source's paper, not our rows. The cut removed those rows. The right place for this fact is CC-5 and CC-12, as a "not like for like" note (TP-11), and both of us already ask for that.
- **"A residual undercount just after the cut (0.94-0.95)."** This contradicts the advocate's own point 3, which defends 26% because "the kept rows are flat":
  - The devil's advocate's test on the kept order finds a residual trend of +0.024 with SE 0.042, which is not significant.
  - Among nitrite-positive visits the slope gives z +0.27, again not significant.
  - The 0.94-0.95 figure is a model ratio. Claim 87 puts it at about 190 positives in 58,441 labels (0.3%), all on the training side, and no test row sits there.

  If that counted as damage, the cut point would be wrong and point 3 would weaken. Point 3 holds, so this is not damage.
- **"Unlike caracas and fraud_detection, the rows were not located exactly."** fraud_detection placed its cut by date and also dropped a partly depressed band (4.7% against 7.8%). That is the same situation as the 15.7-26% band here, cut by position. The two cases are not set apart by a fact.

The rule that wins is LEAK-25 (Must, amended 2026-10-21): a located and dropped defect is recovered, and the recovered cases carry no marker. Those are caracas, account_debt_south_africa, fraud_detection, and Andrej's own noaa_storm_events_damage. The marker is a Should-level label, so keeping it would be a departure that needs a stated fact and a row in the Cases table. The only fact that could carry it is "the cause is inferred". That holds for many of the recovered cases too.

**Remedy:** remove the marker (option b). If Lennart reads the marker more broadly than "cannot be repaired", the honest route is a rule amendment (precedent checker's option d, with american_companies_bankruptcy as the case). That is a knowledge-skill item, not a per-dataset exception.

**Text changes (both sides agree):**
- Add the k-means-only vitals and labs, and the missing patient history, to `fit_reason`.
- Add the RDW step note.
- Correct the stale numbers in CC-1 and CC-2.
- Regenerate the README.

**Verdict:** ship after these changes. The only issue left for Lennart is the `Data Quality Issue` marker.

</details>
