---
unique_name: ashrae_global_thermal_comfort_db2
name: 'ASHRAE Global Thermal Comfort Database II v2.1: occupant comfort votes with indoor climate measurements'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2018'
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.6078/D1F671
- https://github.com/CenterForTheBuiltEnvironment/ashrae-db-II
- https://doi.org/10.1016/j.buildenv.2018.06.022
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 3: 109,033 occupant comfort votes from field studies worldwide, each with the indoor climate measured at the vote and the person's clothing and activity, the standard data for comfort models that replace PMV in HVAC control; `Yes` holds for one vote (thermal sensation or preference), the multi-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: ASHRAE Global Thermal Comfort Database II (ASHRAE RP-1656, IEA EBC Annex 69), Földváry Ličina et al., "Development of the ASHRAE Global Thermal Comfort Database II", Building and Environment 142 (2018) 502-512 (https://doi.org/10.1016/j.buildenv.2018.06.022); Dryad doi:10.6078/D1F671, first 2018-07-01, v2.1.0 of 2022-06-09 (`db_measurements_v2.1.0.csv.gz`, `db_metadata.csv`): 109,033 rows (77,304 from field studies, 25,288 from the older RP-884 database, 6,441 added in v2.1), harmonised from "the last two decades of thermal comfort field studies". Code book (GitHub CenterForTheBuiltEnvironment/ashrae-db-II): votes `thermal_sensation` (-3..+3), `thermal_acceptability`, `thermal_preference` (cooler / no change / warmer), `air_movement_acceptability`, `air_movement_preference`, `thermal_comfort` (1-6); measurements `ta`, `rh`, `vel` (and radiant temperature), `met`, `clo`; indices `pmv`, `ppd`, `set`; `building_id`, season (from the timestamp), and per study `country`, `year`, building type, cooling strategy. Licence not stated on the page (Dryad publishes under CC0).
- Multi-target set: the five votes of one person at one moment (sensation, acceptability, preference, air-movement acceptability and preference, comfort), mixed ordinal and binary and filled unevenly per study. Their joint distribution has meaning (preference follows sensation; acceptability and comfort are two readings of the same state), and a multi-task study predicts them together (arXiv 2204.12380, "Multi-task Learning for Concurrent Prediction of Thermal Comfort, Sensation, and Preference"); for an HVAC set-point decision per-target prediction of sensation or preference suffices.
- Use case: a building operator or a personal-comfort controller predicts how occupants will vote from the measured room climate, clothing and activity, and sets the HVAC; the database itself names no decision ("to support diverse inquiries about thermal comfort in field settings"), the control use comes from the papers that use it (models compared with PMV on this database). Fit approximate (field-study snapshots, not a control loop). Collection: votes taken over about two decades of separate studies, each row dated (season derived from the timestamp, study year in the metadata); buildings recur, and longitudinal studies repeat subjects; type `Survey` (questionnaires with measurements, compiled from many studies).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`) because [SUR.meets] the model is used in buildings the studies did not cover and [PLACE.several] `building_id` (some inferred, flag `building_id_inf`) and the study key hold many groups; open: building or study as the group, and whether a subject id ships for the longitudinal studies.
- Siblings and duplicates: none (grep thermal comfort, thermal sensation, ASHRAE, comfort database: only `ashrae_great_energy_predictor_iii`, meter readings, another task). External collections: none found.
- Better data: none found (Dryad and GitHub pages, the ML papers that use it; Database II is the largest public field database of its kind).
- Papers and pages: Földváry Ličina et al. 2018; the Dryad record; the multi-task paper above; studies reporting ML against PMV on this database (abstracts only, not read).
- Metric: none found as one ranked criterion (Dryad, the GitHub README, the data paper is descriptive; the ML papers report accuracy among several); fallback by the target chosen (`rmse` on sensation as a number, or `log_loss` on preference).
- Risks for /add-dataset: `pmv`, `ppd`, `set` are published formulas of the inputs (keep as features or drop; also the TP-4 baseline: PMV is the rule a model must beat); targets missing by study (the sensation vote is the fullest); measured radiant temperature and air speed missing in many studies; mixed measurement protocols across studies (Class-dependent Recording if a study's protocol tracks its vote mix, LEAK-13); the licence to confirm on Dryad.
- Priority: gap 0 (no domain or type thin), use case 0 (the control use is the papers', not the source's), source + (data paper, Dryad, code book), shape + (109,033 rows, mixed features, building groups), risk 0.
