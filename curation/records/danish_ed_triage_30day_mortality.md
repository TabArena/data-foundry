---
unique_name: danish_ed_triage_30day_mortality
name: Danish ED triage, 30-day mortality (Nordsjælland)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Fixed Delay'
- Clinical Study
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
- Split: leaf L-FORCED.periods or L-FORCED.too-small (Forced step) because the use case meets later patients of the same ED (CLI.meets), the per-row date is unread (CLI.dated: if the .rda files record an arrival date the type becomes `Dated Event Log` and the order step applies) and two cohorts give two periods, too few for three windows (ORDER.windows); open: the per-row date, readmissions (the paper's patients carry CPR numbers; whether an id ships is unread), and the source's own split, train on 2010 and test on 2013, which a v0.2 split must be tested against first.
- Siblings and duplicates: `nhamcs_ed_death_after_triage` (`TBD -> Yes`, priority 2; US survey, death seen only in the ED or for admitted patients) and `mimic_iv_ed_triage` (`TBD -> Yes`, priority 4; credentialed): same task family, other sources, no duplicate (PROV-4); `curial_covid_ed_triage`, `crash2_trauma_early_death` (other emergency tasks); `breast_cancer_prediction` (`No (Retired)`, `Trivial`): the precedent where no model beat the expert's category rates on log loss; here the paper's Brier score drops from 3.85% (triage) to 3.40% (all inputs) in the 2013 cohort. External collections: none found.
- Better data: none new found (quick look: Dryad and the citing papers' data sections; Danish registry data are not public); `mimic_iv_ed_triage` already has a record. Found as better data for `nhamcs_ed_death_after_triage`.
- Papers and pages: the paper above (PMC5704435, read 2026-11-30); Barfod et al., Scand J Trauma Resusc Emerg Med 20:29, 2012 (the 2010 cohort); Plesner et al., Scand J Trauma Resusc Emerg Med 23:106, 2015 (the 2013 cohort); Dryad record (read 2026-11-30).
- Metric: none set as one ranked criterion: the paper reports ROC AUC and Brier score with calibration plots (two criteria, MET-5), so the fallback `roc_auc`; log loss also reported, as the test of whether models beat the triage category's rates (TP-4); inputs none.
- Risks for /add-dataset: the column list (read the two ReadMEs; whether vitals, presenting complaint, disposition or admission columns ship, the last ones known only after triage, LEAK-10, USE-3); HAPT and DEPT are two versions of the triage scale, so the category's meaning shifts between cohorts; patients without a full panel and fast-track patients are not in the task population (state it in the fit, USE-8); albumin's median differs between cohorts (42.0 against 37.2 g/L, an assay or calibration shift the paper had to recalibrate for); two periods only for a temporal split (SPLIT-14, SPLIT-16).
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case + (the paper names the triage decision and compares with the formal triage), source + (a peer-reviewed paper, CC0 data, two cohort papers), shape + (about 11,100 patients with a panel, 518 deaths, numeric labs with an ordinal triage category, two periods), risk - (columns unread, two triage versions, two periods only).

Found as better data for `nhamcs_ed_death_after_triage` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's assessment as an input, an outcome checked independently of it). Not screened yet.
