---
unique_name: ehr_patient_treatment_inpatient_outpatient
name: PatientCare
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- Database Snapshot
- 'Target: Unknown'
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2020'
collection_period: Jan 2019
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/7kv3rctx7m/1
- https://doi.org/10.14569/IJACSA.2021.0120248
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 4,412 routine blood-test panels of a private hospital in Jakarta (January 2019) labelled inpatient or outpatient care, ten columns; a plausible triage task, but the label may be the setting the test was ordered in rather than a later decision, and no date or patient id ships.
- Source: Mujiono Sadikin, "EHR Dataset for Patient Treatment Classification", Mendeley Data v1, 2020-05-10, doi 10.17632/7kv3rctx7m.1 (CC BY 4.0; the page lists no files, rows or columns and names no paper); the paper behind it is Sadikin, Nurhaida and Sari, "Exploratory Study of Some Machine Learning Techniques to Classify the Patient Treatment", IJACSA 12(2), 2021 (read in full text). As published there: "80,000 patient's laboratory test daily recorded by the Hospital Information System (HIS) in January 2019" (raw columns Date, Test, Lab No., Age, Sex, Source, Result, Flag), pivoted to one row per lab number; "ignoring the records with missing value, the dataset finally contains 4412 instants" (1,784 inpatient, 2,628 outpatient), with HAEMATOCRIT, HAEMOGLOBINS, ERYTHROCYTE, LEUCOCYTE, THROMBOCYTE, MCH, MCHC, MCV, AGE, SEX; "labelling was manually performed in accordance with the patients' medical records". A Kaggle mirror (manishkc06/patient-treatment-classification) carries the same table with the target named SOURCE.
- Use case: a clinician or the hospital's lab flow, when the blood panel arrives, flags whether the patient will be treated as an inpatient (the paper: help doctors decide between hospitalisation and outpatient care); fit approximate. Collection: one month of HIS transactions, the raw rows carry a date and a lab number but the published table drops both (`Samples: Over Time`, `Time: Lost`); the care type is read from the medical records after the visit (`Target: Unknown`: the delay is not stated); patient ids were removed, so whether a patient appears in several rows is `Unknown`; type `Database Snapshot` (an organisation's records released as one extract with no date per row).
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [DB.meets] new cases arrive one by one, [ORDER.order] no (no date or lab number ships), [FORCED.test] nothing measurable, no person's reason, risk answered no, [FORCED.groups] no (no patient id); open: whether the raw `Source` (a source code, "UGD" in the paper's sample row) is the label's own origin, and whether patients recur.
- Siblings and duplicates: no record of this data (grep Sadikin, 7kv3rctx7m, patient treatment over curation/records/ and the draft PR records). Other hospital-triage records are different data. External collections: TabBioMed (task #78, ROC AUC); a Kaggle mirror.
- Better data: none found (a quick look for larger lab-panel to admission data: MIMIC-IV and eICU are the deep versions, credentialed, and have their records; this is a flat month-long panel).
- Papers and pages: the IJACSA paper (abstract: best accuracy 0.7579 with a tuned model; first-stage 10-fold CV testing accuracies up to 0.8009); Mendeley page https://data.mendeley.com/datasets/7kv3rctx7m/1; TabBioMed (arXiv 2611.23779).
- Metric: the paper uses accuracy over 10-fold cross-validation in its first stage and AUC-ROC for the two best tuned models on a random split (Sec. III.B.2-3), one of several, not a deliberate single metric (MET-5 not met); TabBioMed uses ROC-AUC; inputs none.
- Risks for /add-dataset: the label may follow the ordering setting (an emergency-unit sample is mostly drawn before admission, a ward sample after it; the raw `Source` field is not shipped but may be what was labelled), a leak to probe (USE-2, LEAK-3); no patient id, so a patient's several panels can sit on both sides (LEAK-17); `Time: Lost`; age bands and units of the lab values are not documented; only ten columns.
- Priority: gap 0 (binary, medical), use case + (admission triage), source + (named hospital and paper), shape 0 (4,412 x 10), risk - (label origin, no ids).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- PatientCare: binary; 4412 x 10; domain clinical & healthcare. PatientCare dataset for binary classification (0=out, 1=in); access: open (CC-BY-4.0); the paper's use: TabBioMed task #78: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Indonesian hospital lab tests -> in-care vs out-care (4,412 x 10); also widely mirrored on Kaggle ("patient treatment classification").
