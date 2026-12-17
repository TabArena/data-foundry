---
unique_name: mc_med_ed_admission
name: 'MC-MED: multimodal clinical monitoring in the ED'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Other
year: '2025'
collection_period: Sep 2020 - Sep 2022
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/mc-med/
- https://doi.org/10.13026/wvyw-g663
- https://doi.org/10.1038/s41597-025-05419-5
- https://arxiv.org/abs/2311.04937
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: MC-MED, 118,385 adult ED visits of 70,545 patients at Stanford (Sep 2020 - Sep 2022) with ED disposition (discharge, observation, inpatient, ICU), revisit and length of stay, and patient-level history tables that join one-to-many to the visit; the MC-BEC benchmark defines disposition, decompensation and revisit tasks, and the release ships random and chronological splits.
- Source: Kansal, Chen, Jin, Rajpurkar, Kim, MC-MED on PhysioNet (v1.0.0 of 3 Mar 2025, v1.0.1 of 25 Sep 2025, doi 10.13026/wvyw-g663); data paper Kansal et al., "MC-MED, multimodal clinical monitoring in the emergency department", Sci Data 12:1094 (2025); benchmark Chen, Kansal et al., "Multimodal Clinical Benchmark for Emergency Care (MC-BEC)", NeurIPS 2023 Datasets and Benchmarks (arXiv 2311.04937; 102,731 visits of 63,389 patients, an earlier cut). As published: `visits.csv` (CSN, MRN, triage data, `ED_dispo`: Discharge 59.34%, Inpatient 24.90%, Observation 13.42%, ICU 2.34%; `DC_dispo`, `Admit_service`, `ED_LOS`, `Hosp_LOS`, `Hours_to_next_visit`, `Dispo_class_next_visit`), keyed by CSN: `orders`, `labs`, `rads`, `numerics`, `waveform_summary`; keyed by MRN: `pmh` (past medical history), `meds`; WFDB waveforms; `split_random_*` (patient-level 80/10/10) and `split_chrono_*` (78/11/11 after removing 13,007 visits). Task tables at triage: `visits` with `pmh` (1:N on MRN) and `meds` (1:N on MRN): 3 tables; with an early prediction point (e.g. 1 h after arrival) add `labs`, `orders`, `numerics` (1:N on CSN): 6. Entity the ED visit, 118,385 rows; the merge is non-trivial (patient histories and in-visit events to aggregate).
- Use case: the page's "early detection of critical illness, patient risk stratification, and clinical decision support"; an ED clinician at triage (or after the first hour) deciding admission, ICU bed or discharge; fit direct for disposition. Collection: visits arrive over two years with a chronological order the release uses for its split; disposition arrives at the end of the ED stay, revisit later (varying delay); patients recur (1.7 visits each); type Dated Event Log.
- Split: leaf [L-ORDER.windows] because [LOG.meets] is cases after the data (later ED arrivals) and the release orders visits in time (its chronological split); the source's chrono split also keeps patients apart. Open: whether the arrival times are shifted per patient (the chrono split suggests a shared calendar), and whether two years hold three test windows of the use case's size.
- Siblings and duplicates: `mimic_iv_ed_triage` (`TBD -> Yes`, 3; Beth Israel 2011-2019, the same triage-disposition task at another site, no duplicate, PROV-4: the curator may keep one ED-disposition task), `nhamcs_ed_hospitalization` (`TBD -> Yes`, 3, national survey), `danish_ed_triage_30day_mortality`, `curial_covid_ed_triage` (other outcomes). External collections: MC-BEC.
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: https://physionet.org/content/mc-med/ ; Sci Data 12:1094 (2025); MC-BEC (NeurIPS 2023).
- Metric: MC-BEC reports baselines per task (metrics not read: full paper not opened); none fixed on the PhysioNet page; check the paper before /add-dataset (MET-1).
- Risks for /add-dataset: in-visit tables (`orders`, `labs`, `rads`, `numerics`) must be cut at the prediction point, and an admission order is near the label (LEAK rules on time); `ED_LOS`, `DC_dispo`, `Admit_service`, `Hosp_LOS` are post-outcome; the chrono split drops 13,007 visits (why not read). **How the data is fetched:** PhysioNet credential, CITI training and the Credentialed Health Data DUA 1.5.0; no redistribution of the rows; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical not thin), use case + (the source names ED risk stratification and disposition at triage), source + (Sci Data paper, NeurIPS benchmark), shape + (118,385 visits, 3-6 joined tables, mixed types, dated), risk - (credentialed access; the same task as `mimic_iv_ed_triage`): 3.
