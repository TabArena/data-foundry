---
unique_name: aact_trial_termination
name: AACT (ClinicalTrials.gov relational database)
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
- 'Features: Revised Later'
original_source: Other
year: '2012'
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://aact.ctti-clinicaltrials.org/
- https://aact.ctti-clinicaltrials.org/points_to_consider
- https://doi.org/10.1038/s41598-023-27416-7
- https://doi.org/10.1038/s41598-021-82840-x
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: AACT, CTTI's daily relational copy of ClinicalTrials.gov (40+ tables on nct_id); trial termination (terminated or withdrawn vs completed) from design, eligibility, sponsors, sites, arms and interventions at registration is a published task with sponsors and investigators as actors, but AACT holds each record's current state, so registration-time features must be reconstructed or accepted as revised.
- Source: Clinical Trials Transformation Initiative (CTTI, Duke), AACT, first described by Tasneem et al., PLoS ONE 2012 (not reopened); "40+ connected tables", "refreshed daily from the ClinicalTrials.gov registry". Tables the task needs and joins: studies (one row per nct_id: phase, study type, start and first-submitted dates, anticipated enrollment, overall_status) 1-N sponsors (lead/collaborator, agency class), 1-N facilities (sites, countries), 1-N conditions, 1-N interventions, 1-N design_groups, 1-1 designs (allocation, masking), 1-1 eligibilities (age, sex, criteria text), calculated_values (number of facilities etc.): 6-8 tables, one-to-many children to count and encode; sponsor history (the lead sponsor's earlier trials and their outcomes) is a further non-trivial aggregate. Entity the interventional trial with a final status; Kavalci and Hartshorn used AACT of 2022-07-06 with 420,268 studies; trials with completed/terminated/withdrawn status are a large share of these (not counted).
- Use case: a sponsor or investigator at registration judges the risk of early termination to change the design (Kavalci and Hartshorn, Sci Rep 2023, "Improving clinical trial design using interpretable machine learning based prediction of early trial termination"; Elkin and Zhu, Sci Rep 2021, 68,999 studies, AUC above 0.73); fit direct for the decision, approximate for the features (current, not registration-time). Collection: registrations dated by study_first_submitted_date and start_date; the final status arrives years later; sponsors edit records (enrollment becomes actual, dates and arms change); type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal, windows on the first-submitted date) because the use case meets newly registered trials [LOG.meets] and each study is dated [ORDER.order]; open: trials still recruiting in recent windows have no final status (keep only windows whose trials have mostly finished, SPLIT-9; terminated trials finish earlier, so a cut by completion would bias the label), and the gap (years).
- Siblings and duplicates: `clinical_trials` (Kaggle extract, `TBD -> 2nd Tier`, `No Good Target (yet)`; its screening says a termination task "would need its own build from the registry ... AACT"), `trialbench_trial_approval` (`TBD -> Yes`, 2; approval labels from TrialTrove plus registry termination reasons, one table), `covid_trials` (`No`); this record is the build those point to, a different label from TrialBench's. External collections: RelBench rel-trial (15 tables of AACT, tasks study-outcome, study-adverse, site-success, AUROC; licence "Not specified") uses the same registry for other targets.
- Better data: none beyond AACT itself (ClinicalTrials.gov API v2 serves the same records, and its record history could give registration-time versions).
- Papers and pages: Kavalci and Hartshorn 2023 (doi 10.1038/s41598-023-27416-7); Elkin and Zhu 2021 (doi 10.1038/s41598-021-82840-x); Geletta et al., BMC Med Inform Decis Mak 2019 (LDA on narratives); "What Are We Actually Predicting? A Leakage Audit of Clinical Trial Outcome Prediction" (NeurIPS 2026, from its abstract only) notes that AACT is the record's current state, not a snapshot at registration; RelBench (Robinson et al. 2024).
- Metric: Elkin and Zhu report balanced accuracy and AUC; Kavalci and Hartshorn not read for their ranked metric; one of several, so the fallback until read.
- Risks for /add-dataset: why_stopped, results tables (outcomes, reported_events, participant_flows), actual enrollment and completion dates, last_update dates and the number of record versions are post-outcome (LEAK checks); current-state features revised after registration (`Features: Revised Later`; the ClinicalTrials.gov history API is the repair); withdrawn trials (never enrolled) may need their own class or exclusion; free-text titles, summaries and criteria (SEL-12). Licence/access: ClinicalTrials.gov content is public US government data; AACT asks for a free account for cloud access and full snapshot downloads (registration, scripted afterwards); the registry's own API v2 is open without an account.
- Priority: gap 0, use case + (sponsor design decision, two papers), source + (CTTI documentation, paper), shape + (6-8 tables, hundreds of thousands of trials), risk - (current-state features, leak columns).
