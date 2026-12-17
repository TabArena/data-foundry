---
unique_name: fda_inspection_oai_outcome
name: FDA inspection classification database
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Target: Varying Delay'
original_source: GOV Website
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://datadashboard.fda.gov/oii/cd/inspections.htm
- https://datadashboard.fda.gov/oii/api/api-definitions-inspections.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: FDA's inspection classifications (NAI / VAI / OAI per facility inspection, fiscal years 2009 on) with the firm's earlier inspections, Form 483 citations, compliance actions and recalls keyed by FEI number, a genuine relational task: predict an inspection's outcome from the facility's history, the risk-based site selection FDA itself does.
- Source: US FDA Office of Inspections and Investigations, FDA Data Dashboard (datadashboard.fda.gov/oii, updated weekly): Inspections (one row per project-area classification; FEI number, firm name, city/state/country, product type, project area, fiscal year, inspection end date, classification NAI/VAI/OAI), Citations ("Entire Citations Dataset", Form FDA 483 citations with CFR section, by inspection), plus the dashboard's Compliance Actions (warning letters, seizures, injunctions) and Recalls, both keyed by FEI. Tables the task needs and joins: inspections (entity) N-1 firm (FEI) 1-N earlier inspections, 1-N earlier citations, 1-N earlier compliance actions and recalls: 4-5 tables, the firm's dated history to aggregate before each inspection's date, a non-trivial merge. Entity the classified inspection, order of 100,000-200,000 rows since FY2009 (not counted; "the number of classifications may exceed the Inspection count").
- Use case: FDA chooses which facilities to inspect first, and a firm's compliance history is the input of CDER's risk-based site selection model (MAPP 5014.1, not read here); the actor and decision are FDA's, fit direct for prioritising inspections, approximate in that only inspected facilities have a label. Collection: inspections dated by end date, firms recur, the classification is finalised weeks to months after the inspection ("Only final actions appear"); type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal, windows on the inspection end date) because the use case meets later inspections [LOG.meets] and every row is dated [ORDER.order]; open: whether the use case also meets firms never inspected before (then a check of first inspections only), the gap of the classification delay (SPLIT-10).
- Siblings and duplicates: none (grep inspection classification, datadashboard); `fda_drug_enforcement_recalls`, `fda_food_enforcement_recalls` are openFDA recall tables with another target; `chicago_food_inspections`, `ofsted_school_inspection_outcomes`, `labour_inspection_compliance` are inspection-outcome tasks of other regulators. External collections: none known.
- Better data: none found (the dashboard is FDA's own release; older ORA Inspection Classification Database files are its predecessor).
- Papers and pages: the dashboard pages (inspections, API definitions, glossary, FAQ); FDA's risk-based site selection model for drug manufacturing sites (MAPP 5014.1).
- Metric: none found (dashboard), so the fallback.
- Risks for /add-dataset: the citations of the same inspection are written during it and nearly decide VAI/OAI (only earlier inspections' citations are inputs; LEAK checks); the dashboard excludes state, pre-approval, mammography, nonclinical lab inspections and those awaiting final action (a selection the record must state); several project-area rows per inspection (one label per inspection, or the worst; group by FEI for a check); OAI is rare. Licence/access: US government work, public domain; open spreadsheet download from the dashboard (Inspections, Citations, Compliance Actions, Recalls); the API needs OII Unified Logon credentials, the spreadsheet does not (check a scripted fetch of the xlsx links).
- Priority: gap 0 (binary; multiclass + if NAI/VAI/OAI is kept), use case + (FDA's own site selection), source + (FDA dashboard with glossary and API definitions), shape + (4-5 tables, firm histories), risk - (same-inspection citations leak).
