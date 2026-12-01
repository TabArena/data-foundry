---
unique_name: armd_utsw_urine_culture
name: 'Antimicrobial Resistance Microbiological Dataset (ARMD-UTSW): A deidentified collection of electronic health records, from a quaternary, academic medical center, for antimicrobial resistance research, urine cultures'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Read Later'
- Dated Event Log
original_source: Other
year: '2025'
collection_period: Jan 2005 - Feb 2025
domain: medical & healthcare
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5061/dryad.0rxwdbsd5
- https://doi.org/10.1038/s41597-026-07892-y
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the UT Southwestern deposit of the ARMD schema, about 450,000 urine cultures (2005-2025) with negatives and pre-order EHR aggregates, CC0; secondary to the Stanford deposit it follows, with no vitals table and no same-day removal stated.
- Source: Cooper, Beauchamp, Diaz, Ingle, Hanna et al. (UT Southwestern Medical Center), Dryad doi:10.5061/dryad.0rxwdbsd5, published 2025-09-26 (4.4 GB, Dryad API version 5), licence CC0-1.0 (Dryad API); data paper "Antimicrobial Resistance Microbiological Dataset (ARMD-UTSW): Electronic Health Record Based Data for Research", Sci Data (2026-08-06), doi:10.1038/s41597-026-07892-y. As published: "774,149 unique urine (58.6%), blood (36.9%), and respiratory (4.6%) microbiological cultures from 566,969 unique encounters of 237,258 unique patients from 2005–2025" (Data Overview), 86,180 culture orders with an isolate. 14 CSVs: `cohort` (`ordering_mode`, `culture_description`, `was_positive`, `organism`, `antibiotic`, `susceptibility`), ADI, antibiotic class and subtype exposure, `comorbidity` (1.3 GB), `demographics`, `labs` (WBC, neutrophils, lymphocytes, Hgb, platelets, Na, HCO3, BUN, procalcitonin by `Period_Day`), `microbial_resistance`, `nursing_home_visits`, `prior_infecting_organism`, `prior_med`, `prior_procedures`, `ward_info`; no vitals table. Exclusion: "When multiple cultures of the same type and resulting in the same organism were obtained over a two-week period only the first one was used" (Methods). The paper notes a change of the laboratory information system in the resistance series (Fig. 4). README not downloaded (Dryad token); read from the rendered page.
- Use case: when a urine culture is ordered, the clinician chooses empiric antibiotics (or none) before the result, which arrives after about 1-3 days (general microbiology practice, not stated by the deposits); the Stanford data paper names "the development of predictive models for empirical antibiotic selection" (Usage Notes), and the publishers' follow-up papers predict susceptibility at the time of the culture (Amrollahi et al., AMIA 2025, PMC12919605; ARMD-Predict, arXiv:2610.32998, 2026). Two framings for /add-dataset: (a) the source's, resistance of the urine isolate to one first-line antibiotic (rows: positive cultures with that antibiotic tested); (b) the brief's, `was_positive` of the urine culture at order time (rows: all urine cultures, the `ed_uti_urine_culture_prediction` task without the urinalysis). Fit direct for (a), approximate for (b): no urinalysis, dipstick or symptom table is described in any README or paper, and the urinalysis carries most of ed_uti's signal; the cohort exists because a culture was ordered (the label's condition, no `Selection Bias` marker); collection: culture orders over 2005-2025 (`Samples: Over Time`), `order_time_jittered` (`Time: Dated`, offset by a random number of days per patient within two months, README; "offset values being identical within a patient's record", paper); result days later (`Target: Varying Delay`); 3.3 cultures per patient (`Entities: Recur`); comorbidity end days (`Features: Read Later`); type `Dated Event Log`.
- Split: leaf L-ORDER.windows (Temporal, windows on the culture order time) because the model meets later cultures at UTSW (LOG.meets), the shifted order time records an order within about two months (ORDER.order) and 20 years hold many windows (ORDER.windows); open: windows much longer than the two-month shift, the laboratory system change, the window length and cadence (SPLIT-12), the gap.
- Siblings and duplicates: the ARMD family: `armd_stanford_urine_culture` (Dryad doi:10.5061/dryad.jq2bvq8kp, the first deposit and the data paper), `armd_utsw_urine_culture` (doi:10.5061/dryad.0rxwdbsd5), `armd_ecuh_urine_culture` (doi:10.5061/dryad.7sqv9s55x) and `armd_mgb_urine_culture` (PhysioNet, credentialed); one record per site deposit: each has its own DOI, publisher, IRB, years and patients, so they are no versions or cuts of one dataset (PROV-4, PROV-6 do not apply; unlike heart_disease's three hospital files of one 1989 study, merged under PROV-6); they share the schema and the Stanford pipeline, so which site ships, or whether the sites are pooled with the site held out (L-PLACE.groups), is the curator's call at the add stage. `ed_uti_urine_culture_prediction`, `amr_uti_antibiotic_resistance`: as in `armd_stanford_urine_culture` (other sources, PROV-7). External collections: none found; ARMD-Predict (arXiv:2610.32998) pools four ARMD centres.
- Better data: the Stanford deposit of the same schema (https://doi.org/10.5061/dryad.jq2bvq8kp, record `armd_stanford_urine_culture`): about 375,000 urine cultures 1999-2024 against about 450,000 here 2005-2025, the first publication, with vitals and the same-day removal; not larger, but the pipeline's origin.
- Papers and pages: the ARMD-UTSW Sci Data paper (2026); the Stanford data paper (Sci Data 12:1299, 2025) for the shared pipeline; ARMD-Predict (arXiv:2610.32998).
- Metric: the data papers score no model (Stanford's and UTSW's Technical Validation: cross-checks, descriptive statistics, resistance rates against benchmarks). The publishers' follow-up papers score resistance by ROC AUC (AMIA 2025, Table 3, with PPV and NPV at 80% sensitivity beside it; ARMD-Predict, median AUROC per culture type, a 95%-PPV threshold called exploratory), so for (a) ROC AUC, one deliberate choice of the same group but not the data's first publication (MET-5); for (b) none found (Dryad pages, the data paper, the two follow-up papers), so the fallback (roc_auc, log loss). No threshold or cost is fixed (MET-6). Inputs: `anon_id` as the group, which ships.
- Risks for /add-dataset: what is known at culture order: the features are pre-aggregated per culture order relative to its time (labs 14 days and vitals 48 hours before, per the data paper; prior antibiotics, resistance, organisms, procedures, nursing-home visits as days to the culture), so check every `*_time_to_culturetime` and `Period_Day` for values at or after the order (LEAK-10, USE-3); no same-day (time 0) removal is stated for this deposit: check every window ends before the order; comorbidity rows carry end days after the culture (the ECUH README: negative end values mean the comorbidity ended after the culture order; NULL = ongoing), so an end date read at extraction: drop or cut at the order (`Features: Read Later`). `microbial_resistance` and `prior_infecting_organism` must hold only earlier cultures, never this order's own result (LEAK-10). Label timing: `was_positive` and the susceptibilities come 1-3 days after the order (`Target: Varying Delay`): a gap of a few days or training on closed cultures (SPLIT-10). Dates: shifted per patient, so the calendar order across patients carries the shift's noise (see Split). The cohort table is long (one row per culture x organism x antibiotic; negatives one row with NULL organism): aggregate to one row per `order_proc_id_coded` for (b), pick one antibiotic for (a) (CLEAN-18). Heavy joins across 14-16 tables keyed by `anon_id`, `pat_enc_csn_id_coded`, `order_proc_id_coded`, `order_time_jittered*`; ids are no features (LEAK-33). Patients recur (SPLIT-9: a test culture's own patient's later results never in training). Access and licence: see Source.
- Priority: gap 0, use case + (the family's empiric-selection use, direct for framing a), source + (Sci Data paper, README, CC0), shape + (about 450,000 urine cultures over 20 years, patients), risk - (joins over 14 tables, no same-day removal stated, end-dated comorbidities), better data - (the Stanford deposit, the pipeline's origin, ships with vitals and the same-day removal; the curator picks the sites).
