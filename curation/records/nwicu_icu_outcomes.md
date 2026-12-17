---
unique_name: nwicu_icu_outcomes
name: Northwestern ICU database (NWICU)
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
- 'Entities: Recur'
original_source: Other
year: '2024'
collection_period: 2020-2022
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/nwicu-northwestern-icu/
- https://doi.org/10.13026/s84w-1829
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Northwestern ICU database, over 25,000 patients of Northwestern Medicine ICUs in the COVID years (2020-2021 or 2020-2022, the page gives both) in the MIMIC-IV layout; a third MIMIC-shaped ICU database without a task of its own, a first v0.1.0 release with no data paper, and deaths outside the hospital not captured.
- Source: Moukheiber, Temps, Molgi, ... Pollard, Luo, Kho, Mark, NWICU on PhysioNet (v0.1.0 of 19 Nov 2024, the only version; doi 10.13026/s84w-1829). As published: "over 25,000 patients"; 12 tables, hosp: patients, admissions, diagnoses_icd, labevents, prescriptions, emar (and dictionaries), icu: icustays, chartevents, procedureevents (and d_items); keys subject_id, hadm_id, stay_id. Task tables: icustays N:1 admissions N:1 patients, 1:N labevents, 1:N chartevents, 1:N prescriptions/emar: 5-6; entity the ICU stay (count not stated; over 25,000 patients); the merge is non-trivial.
- Use case: an ICU clinician at 24 h estimating in-hospital death or stay (our reading; the page names COVID research, ML and multi-centre analyses with MIMIC, no decision); fit approximate. Collection: admissions over 2020-2022, de-identified by Safe Harbor (date handling not stated); outcomes after a varying delay; patients recur; type Clinical Study.
- Split: leaf [L-PLACE.units] because the use case meets another hospital ([CLI.meets] another site), the release is one health system ([PLACE.several] no; hospital within the network not checked) and patients recur ([PLACE.units] yes). Open: whether a shared calendar survives (then [CLI.dated] yes and a Dated Event Log with later patients).
- Siblings and duplicates: `mimic_iv` (`TBD -> 2nd Tier`, 1; the same layout, another hospital), `mimic_iv_icu_in_hospital_mortality_30d` (2), `eicu_collaborative_research_database` (2): no duplicate (PROV-4); with the MIMIC schema a cohort script ports across, so the curator may want one ICU-mortality task, or this one as a transfer target. External collections: none found.
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: https://physionet.org/content/nwicu-northwestern-icu/ (no data paper found).
- Metric: none found (PhysioNet page), so the fallback.
- Risks for /add-dataset: COVID-era case mix (a narrow, unusual period, `Not Representative` to weigh); v0.1.0 may change; out-of-hospital deaths missing, so mortality is in-hospital only. **How the data is fetched:** PhysioNet credential, CITI training and the Credentialed Health Data DUA 1.5.0; no redistribution; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical not thin), use case 0 (no decision named), source + (PhysioNet page by MIT-LCP and Northwestern), shape + (over 25,000 patients, 5-6 joined tables), risk - (task to define, COVID-era mix, early version): 2.
