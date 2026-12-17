---
unique_name: bpi2018_eu_farm_direct_payments
name: BPI Challenge 2018 (EU direct payments to farmers)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
original_source: Other
year: '2018'
collection_period: Jan 2015 - Jan 2018
domain: finance
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.4tu.nl/articles/_/12688355/1
- https://doi.org/10.4121/uuid:3301445f-95e8-4ff0-98a4-901f1f204972
- '# the challenge page with the process owner''s questions and the attribute list'
- https://ais.win.tue.nl/bpi/2018/challenge.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: 43,809 German farmers' applications for EU direct payments (2015-2017) with 2.5 million events, and the process owner's own question "can you draw a better sample of the same size (about 5%)" for penalties; a real inspection-selection decision, but the source is one event log (cases and events, fewer than 3 tables) and the outcome attributes sit beside the inputs.
- Source: BPI Challenge 2018, 4TU.ResearchData (Eindhoven University of Technology), data from data experts' profil c/s system, first published 2018-03-13, DOI 10.4121/uuid:3301445f-95e8-4ff0-98a4-901f1f204972, CC0. As published: one XES log (about 158 MB gz): 43,809 cases (one application of one applicant in one year), 2,514,266 events, 14 activities, 24-2,973 events per case; case attributes program-id, Department, year, number_parcels, area, basic_payment, greening, redistribution, small farmer, young farmer, applicant, and derived penalty_*, amount_applied*, payment_actual*, penalty_amount*, risk_factor, cross_compliance, selected_random/risk/manually, rejected; events carry the document type (Payment application, Parcel document, Geo parcel document, Control summary, Department control parcels, Entitlement application, Inspection, Reference alignment). Task tables: the application (43,809 rows) is the entity; its events join one-to-many on the case id (only events before the cut); the applicant's earlier years are a self-join on `applicant` (one-to-many). 2 tables (case and event level) plus a self-join: fewer than 3; non-trivial merge.
- Use case: the paying agency selects about 5% of applications for on-the-spot checks and wants the sample that finds the most penalties (challenge question 2); a second question asks to detect undesired outcomes (late payment) early; fit direct. Collection: applications over three years, events dated, penalties after the checks (varying delay), applicants recur across years; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the agency scores next year's applications ([LOG.meets]); open: three campaign years give at most two test windows ([ORDER.windows] → [ORDER.exception] or the forced step), and question 4 of the source names the years' differences as concept drift.
- Siblings and duplicates: no BPI record (`grep` BPI, 4TU); scout lead `bpi_challenge_2017_loan_applications` and BPI 2019 are other logs and tasks (PROV-7). External collections: process-mining benchmarks of outcome prediction use the BPI logs (not checked which use 2018).
- Better data: none found in a quick look.
- Papers and pages: challenge page; winning report Brils et al., "Business Process Intelligence Challenge 2018: Analysis and Prediction of Undesired Outcomes" (gradient-boosted trees for late cases; not read, the host was down).
- Metric: the challenge's question fixes the budget, a sample of about 5% judged by the penalties it finds: precision at the top 5% (deliberate in the question, MET-6, MET-7 with k fixed by the source); inputs none. No scoring rule was published for the challenge (a report contest).
- Risks for /add-dataset: penalty_*, penalty_amount, payment_actual, rejected and selected_* are outcomes or the current selection (LEAK-10), and risk_factor is the agency's existing score (a feature only if known at selection); penalties are observed mostly for selected applications, so the label depends on the old selection (`Selection Bias`; selected_random marks an unbiased subsample); the cut point in the event history must precede the checks. Licence/access: CC0, open download.
- Priority: gap 0, use case +, source +, shape 0 (fewer than 3 tables: one event log; 43,809 cases), risk - (outcome attributes and selection-dependent labels).
