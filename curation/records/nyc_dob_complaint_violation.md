---
unique_name: nyc_dob_complaint_violation
name: NYC Department of Buildings complaints, violations and permits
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
- 'Entities: Recur'
original_source: GOV Website
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.nyc.gov/site/buildings/dob/find-building-data.page
- https://catalog.data.gov/dataset/dob-complaints-received
- https://data.cityofnewyork.us/Housing-Development/DOB-Complaints-Received/eabe-havv
- https://data.cityofnewyork.us/Housing-Development/DOB-Violations/3h2n-5cm9
- https://data.cityofnewyork.us/Housing-Development/DOB-ECB-Violations/6bgk-3dad
- https://data.cityofnewyork.us/Housing-Development/DOB-Job-Application-Filings/ic3t-wcy2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: 3.17 million DOB complaints with their disposition (violation served or not), joined on the building id (BIN) to 2.48M DOB violations, 1.85M ECB violations and 3.09M job filings as the building's history; the target sits in the complaint row, the merge is a dated one-to-many history per building.
- Source: NYC Department of Buildings on NYC Open Data (Socrata metadata and counts read 2026-12-17): `DOB Complaints Received` (eabe-havv, 3,166,936 rows, 15 columns, daily: complaint number, date entered, BIN, community board, complaint category, unit, disposition date, disposition code "e.g., A1 for building violations served", inspection date; administratively closed "XX" complaints excluded), `DOB Violations` (3h2n-5cm9, 2,478,545), `DOB ECB Violations` (6bgk-3dad, 1,850,573), `DOB Job Application Filings` (ic3t-wcy2, 3,093,463). Joins: complaint N-1 building (BIN) 1-N violations, ECB violations, job filings, earlier complaints, each cut as of the complaint's date: 4 tables, non-trivial merge. Entity: the complaint (3,166,936 as published). Largest dispositions: I2 1.24M, C2 0.44M, A8 0.36M, H1 0.22M, L2 0.16M, A1 0.15M (code meanings to read from DOB's disposition list).
- Use case: DOB's complaint units decide which complaints to inspect first; DOB already assigns a priority (A-D) by complaint category; the model ranks complaints by the chance an inspection finds a violation. Actor and decision named by DOB, the target is our mapping of disposition codes; fit direct for inspected complaints. Collection: complaints over time with entry, inspection and disposition dates; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on date entered, gap by the disposition delay); open: the dates are text fields (span to check), and buildings recur (SPLIT-9).
- Siblings and duplicates: none of these tables (grep Department of Buildings); `chicago_building_permit_time`, `sf_permit_time` are permit-duration tasks in other cities (PROV-7). External collections: none found.
- Papers and pages: NYC Open Data pages above; none read on the task.
- Metric: none found; fallback (or precision at the inspection capacity).
- Risks for /add-dataset: which disposition codes count as a violation and which as no access (C2 "unable to gain access" is neither) (USE-5); the status and disposition are updated after entry (`Target: Varying Delay`); violations issued from the complaint's own inspection must not enter its history (LEAK-12, as-of on the issue date); 311 duplicates of one condition; the dates as text. Licence/access: NYC Open Data terms of use (free use, no sign-in), Socrata API without key.
- Priority: gap 0 (building regulation filed under `industry & manufacturing`, like chicago_building_permit_time), use case + (DOB's complaint triage), source + (DOB, column descriptions), shape + (3.2M complaints, 4 tables, dated), risk - (target mapping, as-of joins).
