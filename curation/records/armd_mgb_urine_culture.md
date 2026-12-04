---
unique_name: armd_mgb_urine_culture
name: Antibiotic Resistance Microbiology Dataset, Mass General Brigham (ARMD-MGB), urine cultures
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
collection_period: 2015-2024
domain: medical & healthcare
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/armd-mgb/2.0.0/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the Mass General Brigham sibling of ARMD on PhysioNet (200,543 patients, 353,603 culture orders, 12 hospitals, 2015-2024), credentialed; dates shifted per culture, which may break the order across a patient's cultures, and v1.0.0 had an identifier error.
- Source: Wei and Kanjilal, "Antibiotic Resistance Microbiology Dataset, Mass General Brigham (ARMD-MGB)", PhysioNet v2.0.0 (2026-11-02; v1.0.0 2025-12-05, whose counts were inflated by an identifier-assignment error; code for 1.0.0 does not run on 2.0.0), PhysioNet Credentialed Health Data License 1.5.0 with the DUA and CITI training. As published: 200,543 patients, 353,628 encounters, 353,603 culture orders, 12 academic and community hospitals in New England, 2015-2024; `microbiology_cohort.csv` (`culture_description`, `organism`, `antibiotic`, `ordering_mode`, `was_positive`, `susceptibility`, `order_time_jittered_utc_shifted`), `implied_susceptibility`, `labs` (14, 30 and 180-day windows, 62.1% of cultures), `vitals` (48 hours, 59.6%), demographics, comorbidity, ADI, ward type (no ICU flag), prior antibiotics, organisms, procedures, nursing-home visits, prior resistance. It uses the same inclusion and exclusion criteria and feature engineering pipeline as ARMD-Stanford (the page). Read from the PhysioNet page; files not accessed (credentialed).
- Use case: when a urine culture is ordered, the clinician chooses empiric antibiotics (or none) before the result, which arrives after about 1-3 days (general microbiology practice, not stated by the deposits); the Stanford data paper names "the development of predictive models for empirical antibiotic selection" (Usage Notes), and the publishers' follow-up papers predict susceptibility at the time of the culture (Amrollahi et al., AMIA 2025, PMC12919605; ARMD-Predict, arXiv:2610.32998, 2026). Two framings for /add-dataset: (a) the source's, resistance of the urine isolate to one first-line antibiotic (rows: positive cultures with that antibiotic tested); (b) the brief's, `was_positive` of the urine culture at order time (rows: all urine cultures, the `ed_uti_urine_culture_prediction` task without the urinalysis). Fit direct for (a), approximate for (b): no urinalysis, dipstick or symptom table is described in any README or paper, and the urinalysis carries most of ed_uti's signal; the cohort exists because a culture was ordered (the label's condition, no `Selection Bias` marker); collection: culture orders over 2015-2024 (`Samples: Over Time`), `order_time_jittered_utc_shifted` (`Time: Dated`; the page: shifted separately for each patient, encounter and culture, yet internally consistent for a given patient; magnitude not stated); result days later (`Target: Varying Delay`); 1.8 orders per patient (`Entities: Recur`); comorbidity end days as in the family (`Features: Read Later`, to confirm on the files); type `Dated Event Log`.
- Split: leaf L-ORDER.windows (Temporal, windows on the culture order time) because the model meets later cultures at MGB (LOG.meets), the shifted order time records an order (ORDER.order) and ten years hold enough windows (ORDER.windows); open: whether a per-culture shift keeps the calendar order at all (if not, ORDER.order is no and the forced step follows), whether a hospital column ships (12 hospitals: L-PLACE.groups for a new-hospital use case), the window length and gap.
- Siblings and duplicates: the ARMD family: `armd_stanford_urine_culture` (Dryad doi:10.5061/dryad.jq2bvq8kp, the first deposit and the data paper), `armd_utsw_urine_culture` (doi:10.5061/dryad.0rxwdbsd5), `armd_ecuh_urine_culture` (doi:10.5061/dryad.7sqv9s55x) and `armd_mgb_urine_culture` (PhysioNet, credentialed); one record per site deposit: each has its own DOI, publisher, IRB, years and patients, so they are no versions or cuts of one dataset (PROV-4, PROV-6 do not apply; unlike heart_disease's three hospital files of one 1989 study, merged under PROV-6); they share the schema and the Stanford pipeline, so which site ships, or whether the sites are pooled with the site held out (L-PLACE.groups), is the curator's call at the add stage. `amr_uti_antibiotic_resistance` (PhysioNet AMR-UTI, MGH and BWH 2007-2016, the same senior author, Kanjilal): the same health system with overlapping years 2015-2016, another cohort definition and release (PROV-7, not a duplicate; patients may overlap and cannot be linked). `ed_uti_urine_culture_prediction`: another source. External collections: none found.
- Better data: the Stanford deposit of the same pipeline (https://doi.org/10.5061/dryad.jq2bvq8kp, record `armd_stanford_urine_culture`): 751,075 cultures 1999-2024, open (CC0), with a data paper and a per-patient shift, against 353,603 orders 2015-2024 here, credentialed.
- Papers and pages: the PhysioNet page; the Stanford data paper for the shared pipeline; ARMD-Predict (arXiv:2610.32998, four centres, likely MGB among them, not named on its abstract page).
- Metric: the data papers score no model (Stanford's and UTSW's Technical Validation: cross-checks, descriptive statistics, resistance rates against benchmarks). The publishers' follow-up papers score resistance by ROC AUC (AMIA 2025, Table 3, with PPV and NPV at 80% sensitivity beside it; ARMD-Predict, median AUROC per culture type, a 95%-PPV threshold called exploratory), so for (a) ROC AUC, one deliberate choice of the same group but not the data's first publication (MET-5); for (b) none found (Dryad pages, the data paper, the two follow-up papers), so the fallback (roc_auc, log loss). No threshold or cost is fixed (MET-6). Inputs: `anon_id` as the group, which ships.
- Risks for /add-dataset: what is known at culture order: the features are pre-aggregated per culture order relative to its time (labs 14 days and vitals 48 hours before, per the data paper; prior antibiotics, resistance, organisms, procedures, nursing-home visits as days to the culture), so check every `*_time_to_culturetime` and `Period_Day` for values at or after the order (LEAK-10, USE-3); the dates are shifted per culture, so within-patient "days to culture" features and the order of a patient's cultures need a check that they survive the shift; a build needs an approved PhysioNet account (a release-checklist note, not a criterion, EV-4); comorbidity rows carry end days after the culture (the ECUH README: negative end values mean the comorbidity ended after the culture order; NULL = ongoing), so an end date read at extraction: drop or cut at the order (`Features: Read Later`). `microbial_resistance` and `prior_infecting_organism` must hold only earlier cultures, never this order's own result (LEAK-10). Label timing: `was_positive` and the susceptibilities come 1-3 days after the order (`Target: Varying Delay`): a gap of a few days or training on closed cultures (SPLIT-10). Dates: shifted per patient, so the calendar order across patients carries the shift's noise (see Split). The cohort table is long (one row per culture x organism x antibiotic; negatives one row with NULL organism): aggregate to one row per `order_proc_id_coded` for (b), pick one antibiotic for (a) (CLEAN-18). Heavy joins across 14-16 tables keyed by `anon_id`, `pat_enc_csn_id_coded`, `order_proc_id_coded`, `order_time_jittered*`; ids are no features (LEAK-33). Patients recur (SPLIT-9: a test culture's own patient's later results never in training). Access and licence: see Source.
- Priority: gap 0, use case + (the family's empiric-selection use), source + (PhysioNet page and documentation), shape + (353,603 orders over 12 hospitals and ten years), risk - (per-culture date shift, the v1 identifier error, joins over about 15 tables), better data - (the Stanford deposit, open and longer).
