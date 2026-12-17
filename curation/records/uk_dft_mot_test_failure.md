---
unique_name: uk_dft_mot_test_failure
name: UK DVSA anonymised MOT test results
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 2005-2023
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.gov.uk/dataset/e3939ef8-30c7-4ca8-9c7c-ad9475cc9b2f/anonymised_mot_test
- https://data.dft.gov.uk/anonymised-mot-test/test_data/mot-testing-data-user-guide-v5.1.odt
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: every MOT roadworthiness test in Great Britain 2005-2023 with its reasons for rejection and a vehicle id that links a vehicle's yearly tests; "will this vehicle fail its next MOT" from its own earlier tests and defects is a real history-aggregation task, though the target and use case are ours and the data is very large.
- Source: Department for Transport / DVSA, "Anonymised MOT tests and results", data.gov.uk (Open Government Licence; page last updated 29 February 2024): "All MOT tests and outcomes, including make and model of vehicle, odometer reading and reasons for failure, since the MOT system was computerised in 2005"; yearly `test_result` and `test_item` files 2005-2023 plus `lookup.zip`. User guide v5.1 (read 2026-12-17): "This version of the dataset has introduced a new unique ID variable in the Vehicle Test Result table. This allows users to identify tests for the same vehicle and therefore track it across time"; pipe-delimited; computerisation complete only from 1 April 2006; the 2018 EU roadworthiness directive introduced dangerous, major and minor defects; mileage sometimes in km before 2022.
- Tables and joins: `test_result` (one row per test: test id, vehicle id, date, class, type, result P/F/PRS/ABA/ABR, mileage, postcode area, make, model, colour, fuel, cylinder capacity, first-use date), `test_item` (n per test on test id: RfR id, type F/P/A/minor, location id, dangerous marker), and the lookups `test_item_detail`, `test_item_group` (a hierarchy) and failure location: 5 tables. Entity: a vehicle at a test (or a test), tens of millions a year (not counted; file sizes not obtained). Merge non-trivial: each vehicle's earlier tests and their failure and advisory items are child histories to aggregate (via vehicle id), the lookups decode the items.
- Use case (written by the curation; the source names no prediction): an owner, a fleet manager or a garage, before a vehicle's next MOT, estimates whether it will fail, to schedule a pre-test repair; or an insurer reads roadworthiness risk. Fit approximate. Collection `Samples: Over Time`, `Time: Dated` (test date), `Entities: Recur` (vehicle id over the years); the result exists with the test, so no target tag; type `Panel Data` (vehicles at yearly statutory tests, identified by the vehicle id).
- Split: leaf [L-ORDER.windows] because [PAN.when] predict after the data, [PAN.units] the same vehicles and new ones, [PAN.calendar] a shared calendar (test dates), then windows on the test date; open: whether the vehicle id is stable across all yearly releases (the guide calls it new "in this version"), and the 2018 regime change.
- Siblings and duplicates: none (grep MOT, DVSA, roadworthiness). External collections: none found.
- Papers and pages: the user guide v5.1; DVSA's yearly MOT statistics; published analyses of MOT failure by make and age exist (not read).
- Metric: none found (data.gov.uk page and user guide), so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: the test's own items and its result never enter as features (LEAK-10); PRS (fail repaired within the hour) is a fail at the start of the test, so the binary target needs a stated definition, and retests (PL, PV, RT) are not new prediction points; mileage in km in some pre-2022 rows (CLEAN); the dangerous-marker field changed meaning in 2018; size (sample by vehicle id, row budget); the target and use case are ours (USE-1). Open download, OGL v3; a script can fetch the yearly zips from data.dft.gov.uk.
- Priority: gap 0 (binary and temporal are covered; no domain value fits), use case 0 (ours), source + (DfT user guide with schema), shape + (millions of tests, 5 tables with vehicle histories), risk - (our own target, retest and PRS definitions, size).
