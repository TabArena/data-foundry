---
unique_name: sicdb_icu_mortality
name: Salzburg Intensive Care database (SICdb)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Varying Delay'
original_source: Other
year: '2023'
collection_period: 2013-2021
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/sicdb/
- https://doi.org/10.13026/ezs8-6v88
- https://doi.org/10.1038/s41597-024-03164-9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Salzburg Intensive Care database, 27,350 ICU admissions at University Hospital Salzburg (2013-2021) with one-year mortality that includes deaths after discharge from government records; a true relational database (admission row plus lab, medication and hourly-signal children), but no task as published and access needs the contributors' review; screened like `hirid_icu` and `amsterdamumcdb`.
- Source: Rodemund, Kokoefer, Wernly, Cozowicz, SICdb on PhysioNet (earliest listed v1.0.5 of 14 Feb 2023, v1.0.8 of 10 Sep 2024, doi 10.13026/ezs8-6v88); data paper Rodemund, Wernly, Jung et al., "Harnessing Big Data in Critical Care: Exploring a new European Dataset", Sci Data 11:320 (2024). As published: "27,350" admissions, four ICUs (41 beds); tables `cases` (one row per admission, `CaseID`: binned demographics, diagnoses, scores, ICD-10, `OffsetOfDeath` capped at one year, `HospitalStayDays`, `KDIGO_AKI_168`), `laboratory`, `medication`, `data_float_h` (hourly aggregates), `data_range` (lines, drains), `data_ref`, lookup `d_references` (`ReferenceGlobalID`), minute-level `rawdata`; times as offsets in seconds from admission. Task tables: `cases` 1:N `laboratory`, 1:N `medication`, 1:N `data_float_h`, with `d_references` as a lookup: 4 tables plus a lookup, entity the admission (27,350 rows); the merge is non-trivial (one-to-many histories to aggregate over the first 24 h).
- Use case: an ICU clinician at 24 h after admission estimating death within the year, hospital stay or AKI by 168 h (our reading: the page names "mortality prediction, sepsis detection, and AKI prediction" as fields of research, no decision); fit approximate. Collection: admissions arrive over 2013-2021, times are offsets from admission (an admission year column not checked); the outcome arrives after a varying delay (up to one year); patient linkage across admissions not checked; type Clinical Study.
- Split: leaf [L-PLACE.random] or [L-PLACE.units] because the use case meets another ICU ([CLI.meets] another site) and the release is one hospital ([PLACE.several] no); open: whether admissions link to patients ([PLACE.units]), and whether an admission year exists, which would make it a Dated Event Log ([CLI.dated]).
- Siblings and duplicates: `hirid_icu`, `amsterdamumcdb`, `eicu_collaborative_research_database` (all `TBD -> 2nd Tier`, 2), `mimic_iv` (`TBD -> 2nd Tier`, 1): other hospitals, no duplicate (PROV-4). External collections: none found (YAIB and ricu do not list it on the pages read).
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: https://physionet.org/content/sicdb/ ; Sci Data 11:320 (2024).
- Metric: none found (PhysioNet page, data paper abstract), so the fallback for a binary target.
- Risks for /add-dataset: a cohort, prediction point and target to define (mortality is `OffsetOfDeath` within one year; hospital mortality needs the discharge offset); medication and lab rows after the prediction point must be cut (LEAK rules on time); demographics are binned. **How the data is fetched:** PhysioNet credential, CITI "Data or Specimens Only Research", the Contributor Review Health Data DUA 1.5.0 and a research request approved by the authors; no redistribution of the rows; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical, binary not thin), use case 0 (no decision named), source + (PhysioNet page and Sci Data paper), shape + (27,350 admissions, 4 joined tables, mixed types), risk - (contributor-review access, a task to define): 2.
