---
unique_name: inspire_postop_icu_mortality
name: 'INSPIRE: perioperative data from Seoul National University Hospital'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Fixed Delay'
original_source: Other
year: '2024'
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/inspire/
- https://doi.org/10.1038/s41597-024-03517-4
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: INSPIRE (Seoul National University Hospital, ~131,000 operations 2011-2020, six linked tables) with in-hospital death and ICU admission within 24 hours recorded per operation, the outcomes the authors built an ML mortality model for; the larger data for the task of `vitaldb_inhospital_mortality` and `vitaldb_postoperative_icu_admission` (same hospital, 6,388 cases); credentialed access, no redistribution, no calendar time.
- Source: Lim, Lee et al., "INSPIRE, a publicly available research dataset for perioperative medicine", Scientific Data 11:655 (2024); PhysioNet v1.4.2 (read 2026-12-17). As published: `operations` (one row per operation: demographics, ASA, ICD-10-PCS, anaesthesia type, operation and anaesthesia times, `icuin_time`/`icuout_time` for ICU admission within 24 hours, in-hospital mortality, an all-cause mortality column since v1.3), and 1:N children `diagnosis` (ICD-10-CM, by subject), `labs` (6 months before to 6 months after discharge), `medications` (ATC), `ward_vitals`, `vitals` (intra-operative, 5-minute); keys `subject_id`, `hadm_id`, `op_id`. Tables the task needs: 5 of 6 (operations plus diagnosis, labs, medications, ward_vitals cut at the operation start; intra-operative `vitals` only for an end-of-surgery prediction): 4-5 one-to-many children, no lookups; a non-trivial merge. Entity: operation, N = 131,109 (paper, Table 1), a random 50% of patients.
- Use case: the anaesthetist and surgeon decide at the end of surgery (or at booking) on ICU versus ward and on monitoring; the PhysioNet page states the data "facilitate the development of novel predictive models", and the authors report an ML in-hospital mortality model (AUROC 0.944, page); fit direct for the end-of-surgery moment. Collection: times in minutes from each patient's first surgical admission, no calendar dates (`Time: Within Entity`); outcome by discharge; type `Clinical Study`.
- Split: [CLI.meets]: at another hospital → Place step with one hospital, leaf [L-PLACE.random]; for later patients at SNUH → [CLI.dated] no → order lost (relative times only) → Forced step; open: which of the two the curator takes, and whether patients with several operations are grouped (`subject_id`, SPLIT-24).
- Siblings and duplicates: `inspire_surgical_case_duration` (`TBD -> Yes`, priority 2): same source, another target (case duration), distinct task (PROV-7); `vitaldb_postoperative_icu_admission` (`TBD -> Yes`, 2) and `vitaldb_inhospital_mortality` (`TBD -> 2nd Tier`, 2): same hospital and targets on 6,388 VitalDB cases (2016-2017), a separate release, so not a `Duplicate`, but INSPIRE is the larger data for their task (the curator decides which enters; possible patient overlap unverified); `mover_perioperative_outcomes` (UC Irvine, same outcomes). External collections: none found.
- Papers and pages: the Scientific Data paper; PhysioNet project page and DUA.
- Metric: AUROC for the authors' mortality model (page); one reported figure, not a ranked criterion (MET-5); fallback `roc_auc`.
- Risks for /add-dataset: choose one target (in-hospital death, ~1% if like VitalDB, count unverified; or ICU admission within 24 hours, partly set by the operation type and planned ICU beds); post-operative labs, ward vitals, diagnoses and ICU times are known only later (cut at the prediction moment, LEAK-10, USE-3); `op_id` order not a time. Licence/access: PhysioNet credentialed access (credentialed user, CITI training, signed Korea Credentialed Health Data Agreement 1.0.0: "use the Data for research purposes only", "must not disclose the Data to anyone else"); no AI/ML clause in the DUA. **How the data is fetched:** a credentialed PhysioNet account and the signed DUA; the data cannot ship.
- Priority: gap 0, use case + (end-of-surgery triage, the authors' own model), source + (paper, schema), shape + (131,109 operations, 4-5 histories), risk - (credentialed, no redistribution, leak cut needed).
