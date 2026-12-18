---
unique_name: uk_biobank_hes_gp_incident_disease
name: UK Biobank participants with hospital episode statistics, primary-care records, deaths and cancer registry
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Available on Request
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
original_source: Website
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://biobank.ndph.ox.ac.uk/showcase/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: UK Biobank links about 500,000 participants' baseline assessment to hospital episodes, primary-care events and prescriptions, deaths and cancer registrations, so incident disease after a cut date can be predicted from a person's own coded history, the task GP-record risk scores (QRISK-style) serve; individual-level data cannot be downloaded (analysis inside the UK Biobank Research Analysis Platform only), so the record is blocked on data for /add-dataset.
- Source: UK Biobank (Oxford), Data Showcase (biobank.ndph.ox.ac.uk/showcase); recruitment 2006-2010 at 22 assessment centres. Same cohort as `ukb_ppp_olink_incident_disease` (`TBD -> Yes`, priority 3), whose task is proteomics (Olink panel on about 54k participants) for incident disease; this record's task uses the linked health records of the whole cohort instead, a distinct task (PROV-7), no `Duplicate`. Tables the task needs (names from the showcase's record-level tables as known, count unverified; the showcase pages were not read here): participant baseline (one row per `eid`), `hesin` (hospital episodes) 1-N `hesin_diag` and `hesin_oper` (also `hesin_critical`, `hesin_maternity`, `hesin_psych`, `hesin_delivery`), `gp_clinical` (coded primary-care events), `gp_scripts` (prescriptions), `gp_registrations`, `death` 1-N `death_cause`, cancer registry fields: about 7 of 12+ used, 5 or more dated one-to-many histories to cut at the prediction date; joined on `eid`: a non-trivial merge. Entity: the participant, about 500,000 (primary-care data for a subset, about 45% as I recall; unverified).
- Use case: a GP or health system scores a person's risk of a disease (dementia, heart failure, CKD) from their recorded history to decide screening or prevention, as QRISK and QDiabetes do on primary-care records; fit direct for primary-care risk scores, approximate for the volunteer cohort. Collection: baseline dated per participant, hospital and GP events dated, outcomes accrue by linkage (censored at the linkage cut-off); type `Dated Event Log` (participant rows with recorded dates; `ukb_ppp_olink_incident_disease` chose `Clinical Study` pending the date check).
- Split: leaf [L-PLACE.groups] (assessment centres held out) or [L-ORDER.windows] on the prediction date, via `[LOG.meets]`; open: whether the use case is a later person or another region (the two records should take the same answer).
- Siblings and duplicates: `ukb_ppp_olink_incident_disease` (above); other cohorts `aric_somascan_proteomics`, `qatar_biobank_t2dm_onset`, `rich_healthcare_china_incident_diabetes`. External collections: none found.
- Papers and pages: UK Biobank showcase; the many UKB EHR risk-prediction papers (none read here).
- Metric: none from the source; fallback `roc_auc` on a fixed-horizon incident event (MET-1), the C-index papers score being one of several.
- Risks for /add-dataset: access: individual-level data cannot be downloaded from UKB-RAP (models train inside RAP, only aggregate outputs leave); RAP closed and re-opening phased from September 2026; an approved application and fee; no redistribution, so the task cannot ship as a public container (**blocked on data**: /add-dataset agents cannot fetch or check anything). Task: codes recorded after the prediction date (LEAK-10, cut every history by date); prevalent disease at baseline must be excluded (SEL-7); volunteer cohort healthier than the population (`Selection Bias` to check); coding changes (Read v2/CTV3, ICD-9/10) across the GP suppliers.
- Priority: gap 0 (medical not thin), use case + (primary-care risk scores, direct), source + (UK Biobank showcase documentation), shape + (about 500,000 participants, 5+ dated histories), risk - (no download, blocked on data).
