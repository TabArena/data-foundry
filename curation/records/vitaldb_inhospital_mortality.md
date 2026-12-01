---
unique_name: vitaldb_inhospital_mortality
name: VitalDB
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2022'
collection_period: Aug 2016 - Jun 2017
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://physionet.org/content/vitaldb/1.0.0/
- https://vitaldb.net/dataset/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: in-hospital death after 6,388 non-cardiac operations at Seoul National University Hospital from the case's pre-operative and intra-operative columns; open and documented, but only 57 deaths (0.9%), so the task is `Too Small` territory and shares its table with `vitaldb_postoperative_icu_admission`.
- Source: Lee, Jung et al., "VitalDB, a high-fidelity multi-parameter vital signs database in surgical patients", Scientific Data 9:279 (2022, doi 10.1038/s41597-022-01411-5); PhysioNet v1.0.0 (21 September 2022, CC BY 4.0, open access, DOI 10.13026/czw8-9p62); first released at vitaldb.net in 2018. As published: 6,388 cases chosen from 7,051 eligible ones, August 2016 to June 2017; `clinical_data` (https://api.vitaldb.net/cases) holds one row per case: identifiers, offsets in seconds (casestart, opstart, adm, dis), icu_days, death_inhosp, age, sex, BMI, ASA, emergency flag, department, operation, approach, anaesthesia type, 13 pre-operative labs, airway and line columns, and intra-operative bleeding, urine, transfusion, fluids and drug doses; plus waveform tracks (not used).
- Previewed: the cases file read in full (about 1 MB, nothing built): 6,388 rows, 6,090 patients (298 cases belong to repeat patients), `death_inhosp` = 1 in 57 cases (0.9%); TabBioMed's grouped split puts 41/9/7 deaths in train/validation/test and 57 cases of 48 patients.
- Use case: not in the source (its aims are biosignal ML and outcome studies); an anaesthetist or ward planner flagging high-risk patients at the end of surgery for closer monitoring is our reading, fit approximate (the features are pre- and intra-operative, known at the end of the case). Collection: `Samples: Over Time` (Aug 2016 to Jun 2017), no calendar date released (only offsets), the target (death before discharge) arrives after a varying stay (`Target: Varying Delay`), 298 repeat-patient cases (`Entities: Recur`); type `Clinical Study` (a clinic's case series, no date per row, SPLIT-34).
- Split: Order and windows step reached through [CLI.meets] later patients of the same clinic and [CLI.dated] no raw date (the case id is the candidate order, not documented to track time), else [L-PLACE.random] with groups by `subjectid` (SPLIT-29); open: whether `caseid` tracks the recording date, and whether 7 test deaths per grouped fold can score anything (TP-5, TP-9).
- Siblings and duplicates: `vitaldb_postoperative_icu_admission` (same clinical table, target ICU admission; PROV-7 another task, `TBD -> Yes` priority 2), `inspire_surgical_case_duration` (same hospital, 2011 to 2020, credentialed, may share cases: PROV-4), `mover_perioperative_outcomes`, `gossis_icu_hospital_mortality`, `physionet_challenge_2012_icu_mortality`, `mimic_iv_icu_in_hospital_mortality_30d` (in-hospital mortality, ICU). External: TabBioMed task #94.
- Better data: INSPIRE (Seoul National University Hospital, about 130,000 operations 2011 to 2020, in-hospital mortality recorded; PhysioNet credentialed access, record `inspire_surgical_case_duration`) and MOVER (UC Irvine, 64,354 surgeries, record `mover_perioperative_outcomes`) hold the same decision on more patients; neither is screened for this target yet.
- Papers and pages: the PhysioNet page and vitaldb.net (read), the Sci Data paper (not read), the cases API (read in full); TabBioMed (arXiv 2611.23779), task #94.
- Metric: none found (the PhysioNet page and vitaldb.net define no prediction task; the Sci Data paper not read), so the fallback `roc_auc` (MET-8); TabBioMed scores ROC-AUC. Inputs none.
- Risks for /add-dataset: `Too Small` (TP-5, TP-9): 57 deaths, 7 in TabBioMed's test; leaks: `icu_days`, `dis`, `adm` and other post-operation offsets must stay out of X (LEAK), and intra-operative drug and transfusion columns are known at the end of the case; repeat patients (SPLIT-29); better data exists (INSPIRE, MOVER).
- Priority: gap 0, use case 0 (ours), source + (Sci Data, PhysioNet), shape + (6,388 rows, 57 mixed columns), risk - (57 events, better data larger): 2.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- VitalDB: binary; 6388 x 57; domain clinical & healthcare. VitalDB perioperative in-hospital mortality classification using 57 features available by the end of the operative/anesthesia case. ICU stay, hospital length of stay, admission/discharge timestamps and patient/case identifiers are excluded from X. Device/procedure indicators, grouped diagnoses and perioperative durations are retained; two invalid anesthesia durations are missing. ASA and laborator; access: open (CC-BY-4.0); the paper's use: TabBioMed task #94: The stored patient-grouped, outcome-stratified fixed split is unchanged: 4,442/978/968 training/validation/test cases, containing 41/9/7 mortality-positive cases (57 cases from 48 patients); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `vitaldb_postoperative_icu_admission` (TBD -> Yes); remarks: Only 57 deaths in 6,388 cases (7 in test).
