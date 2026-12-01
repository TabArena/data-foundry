---
unique_name: physionet_challenge_2012_icu_mortality
name: 'PhysioNet/Computing in Cardiology Challenge 2012 (Predicting mortality of ICU patients) / PhysioNet/CinC Challenge 2012: Predicting mortality of ICU patients'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Time: Within Entity'
- 'Target: Varying Delay'
collections:
- https://arxiv.org/abs/2610.39065
original_source: Other
year: '2012'
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://physionet.org/content/challenge-2012/1.0.0/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3965265
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 3: the PhysioNet/CinC Challenge 2012, 12,000 adult ICU stays from MIMIC II v2.6 labelled with in-hospital death after the first 48 hours, open (ODC-BY 1.0) with outcome files for all three sets; a real, well-documented task, but the rows are per-stay 48-hour series we would summarise into a table ourselves, and the accepted `gossis_icu_hospital_mortality` holds the same task with many more stays.
- Source: PhysioNet, "Predicting Mortality of ICU Patients: the PhysioNet/Computing in Cardiology Challenge 2012" (v1.0.0, published 2012-01-20, Open Data Commons Attribution 1.0); paper Silva, Moody, Scott, Celi and Mark, Computing in Cardiology 39:245-248 (2012), PMC3965265, Section 2: "The ICU data used for the challenge were extracted from the MIMIC II Clinical Database, version 2.6"; 12,000 patients drawn at random from 12,753 eligible (age 16 or older, an initial ICU stay of at least 48 hours, data from "the first 48 hours of the first ICU stay"), divided "randomly into three groups of 4000 (training set A, open test set B, and hidden test set C)". As published: one text file per stay in long format (time since ICU admission, parameter, value): six descriptors at admission (RecordID, Age, Gender, Height, ICUType, Weight) and up to 37 time-stamped variables of the first 48 hours (vitals, labs, ventilation; -1 for missing); Outcomes-a/b/c.txt with SAPS-I, SOFA, length of stay, survival and in-hospital death (all three listed for download, although the page text still says the B and C outcomes are withheld); 14.2% mortality (run's note).
- Use case: the challenge's: "patient-specific prediction of in-hospital mortality" (Silva et al., Section 1), against acuity scores such as SAPS that compare populations; the page: "risk estimates should accurately reflect individual patient risks". An ICU team at hour 48 of a stay judging the patient's risk; fit direct for that landmark. Collection: patients arrived over time at one hospital (MIMIC II, Beth Israel Deaconess), calendar dates removed, time kept only since ICU admission within each stay; the target after a varying delay (death or discharge); one (first) stay per patient; type `Clinical Study`.
- Split: leaf [L-FORCED.random] (Random · `ForcedIIDFromTemporal`) likely: [CLI.meets] later patients at the same clinic (the source states no other site) → [CLI.dated] no (no calendar date per stay) → [ORDER.order]: whether RecordID (132539 onward) was issued in admission order is not documented; open: a rebuilt RecordID order and what could check it (SPLIT-22), and [FORCED.reason] (a person's `AssumedStationaryRelation` for ICU physiology of MIMIC II's years). ICUType (four units) is too few groups for the place step.
- Siblings and duplicates: no earlier record of the challenge. The same task: `gossis_icu_hospital_mortality` (`Yes`, first-24-hour ICU mortality across many hospitals), `wids_icu_hospital_death` (`No`), `eicu_collaborative_research_database` and `mimic_iv` (`TBD -> 2nd Tier`, credentialed), `icu_length_of_stay_icu_mortality` (MIMIC-III through TableShift; MIMIC-III's 2001-2008 CareVue patients are the MIMIC II population, so a PROV-6 question for the curator, though the 48-hour landmark and the open release differ, PROV-7), `sepsis_prediction` (PhysioNet challenge 2019, `Yes`), `mimic2_iaccd_arterial_catheter_mortality` (another MIMIC II cohort and target). External collections: the time-series benchmarks that use it as "P12" (GRU-D, SeFT, Raindrop); the TFM calibration paper in `collections` (arXiv 2610.39065, 27 summaries of its own).
- Better data: the same task with more units and later years already has records: `gossis_icu_hospital_mortality` (accepted), `mimic_iv`, `eicu_collaborative_research_database`; no new hit.
- Papers and pages: Silva et al. 2012 (above); the challenge's entries on PhysioNet (top final Event 1 score 0.5353, Event 2 17.88, per the MIT DSpace record of the paper); arXiv 2610.39065.
- Metric: the challenge scored two events (Silva et al., Section 3): Event 1 Score1 = min(Se, +P) on hard labels, with the threshold left to the entrant; Event 2 the H statistic of Hosmer-Lemeshow over risk deciles of 400, normalised by the spread of the top and bottom deciles' mean risk (lower is better). Competition metrics (MET-4), but two, Event 1 a threshold metric without a fixed threshold (MET-6) and Event 2 calibration only; the add stage argues between them and the fallback on probabilities (log_loss scores both discrimination and calibration); inputs none.
- Risks for /add-dataset: the table is ours to derive from the 48-hour series (which summaries; documented in the definition) and whether a sequence model clearly beats boosted summaries (SEL-12, to measure); SAPS-I, SOFA, length of stay and survival in the outcome files are no inputs (LEAK-10); missing coded -1; Weight recorded over time; the RecordID order (SPLIT-22); PROV-6 against the MIMIC-III record.
- Priority: gap 0 (medical & healthcare and binary classification are not thin), use case + (the challenge names patient-specific mortality prediction at hour 48), source + (PhysioNet page and the paper), shape + (12,000 stays, about 40 variables of mixed kinds), risk - (better data accepted for the task, and a table we derive).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 2: "Tabular foundation models are not a shortcut to calibrated clinical risk prediction: a pre-registered simulation against the true risk" (https://arxiv.org/abs/2610.39065); item 13: "Bio Stuff pointers" ().
- PhysioNet/Computing in Cardiology Challenge 2012 (Predicting mortality of ICU patients): binary: in-hospital death, from 27 summaries of the first 48 ICU hours (SAPS variable list); 12,000 ICU stays in sets A, B, C (4,000 each); access: open (PhysioNet, ODC Attribution); the paper's use: Development in sets A and B, validation on held-out set C; median imputation plus missing indicators; plasmode tier. TFMs lower ICI than FLIC at small n, gap shrinks with n; remarks: Raw data are per-patient time series (up to 48 h of measurements); the tabular form is a derived summary table (paper's own, 27 summaries). Related records only: sepsis_prediction (PhysioNet challenge 2019, 'Yes'), wids_icu_hospital_death, gossis_icu_hospital_mortality, eicu/mimic records (MIMIC-derived, different source). Challenge sets A/B/C come from MIMIC-II.
- PhysioNet/CinC Challenge 2012: Predicting mortality of ICU patients: CL1 open variant: in-hospital death; binary; 12,000 stays, 14.2% mortality; access: open (ODC-BY 1.0); the paper's use: Proposal only, no experiments: the open CL1 option; remarks: Time series of the first 48h; tabular summary must be derived. No record found (grep challenge-2012, 'Challenge 2012').
