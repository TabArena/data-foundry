---
unique_name: ed_uti_urine_culture_prediction
name: Predicting urinary tract infections in the emergency department with machine learning (Taylor et al. 2018), minimal dataset S1 File
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Non-IID (Grouped)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Clinical Study
original_source: Other
year: '2018'
collection_period: Mar 2013 - May 2016
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1371/journal.pone.0194085
- https://api.figshare.com/v2/articles/5959417
- https://ndownloader.figshare.com/files/10679215
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: re-screened as a clinical decision correction task, a positive urine culture with the ED provider's UTI diagnosis as an input; models beat the diagnosis's own rates by a third on log loss and rank visits well inside each diagnosis group, but the gain rests mostly on the urinalysis the provider also had, and vitals and labs may postdate the diagnosis.
- Source: Taylor, Moore, Cheung and Brandt, PLOS ONE 13(3):e0194085, 2018 (PMC5841824), S1 File on figshare (article 5959417, CC BY 4.0): one row per visit, 220 columns, no visit date and no ED or site column (header read 2026-11-30); `ID`, `PATID`, target `UCX_abnormal`, `UTI_diag`, `abx`, `abxUTI`, `alt_diag`, `dispo`, `disposition`, `split`. Cohort (Methods): "all visits for adult patients (≥18 years) who had a urine culture obtained during their ED visit" "who had symptoms potentially attributable to a UTI", four EDs, March 2013 to May 2016: 80,387 visits of 55,365 patients (of 560,515 ED visits), 18,284 positive cultures. Target: ">10^4 colony forming units (CFU)/high powered field (HPF)" (Methods) but "Our choice of 10^4 cfu/mL is a middle ground" (Limitations).
- Assessment as input: `UTI_diag`, the provider's UTI diagnosis from the ED diagnosis codes (the codes in the paper's S2 Table): No 63,221 visits (16.9% positive), Yes 17,166 (44.1%). The paper uses it as the comparator: "provider documentation of UTI diagnosis" had sensitivity 41.3% and specificity 84.7%; at matched sensitivity XGBoost raised specificity by 33 points. It excluded ED medications and diagnosis from its predictors "to avoid the influence of provider knowledge".
- Use case: at ED disposition, with the culture pending (it returns after one to three days), a model refines the provider's UTI diagnosis from the same visit's data, to flag missed infections and unneeded antibiotics (USE-6: the diagnosis is the provider's call, made before the culture result); fit approximate: the cohort exists because the provider ordered a culture, so the task holds for cultured symptomatic visits only; vitals come as First/Last/Max/Mean and labs "until the time of admission or discharge", so some may postdate the diagnosis. Collection: visits over 2013-2016, dates removed (`Time: Lost`); the culture result arrives after a varying delay; patients recur (1.45 visits each); type `Clinical Study`.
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
