---
unique_name: fmcsa_carrier_crash_involvement
name: FMCSA carrier census, inspections and crashes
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
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Read Later'
original_source: GOV Website
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://ai.fmcsa.dot.gov/SMS/Tools/Downloads.aspx
- https://catalog.data.gov/dataset/company-census-file
- https://catalog.data.gov/dataset/crash-file
- https://catalog.data.gov/dataset/vehicle-inspection-file
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: FMCSA's carrier census, roadside inspections and crashes, joined on the USDOT number, give a carrier's inspection and violation history to aggregate, and "crash involvement in the next 12 months" is what FMCSA's Safety Measurement System exists to anticipate; the target is ours and the inspection history in the current files is only 3 years deep.
- Source: US DOT Federal Motor Carrier Safety Administration, open data on data.transportation.gov (data.gov catalog read 2026-12-17): Company Census File (az4n-8mr2; "active, inactive, and pending entities", one row per USDOT number, refreshed daily), Vehicle Inspection File (fx4q-ay7w; "only three years of historical inspection data", `INSPECTION_ID` links the other Inspection Files: violations, units), Crash File (aayw-vxb3; one record per commercial vehicle in a crash, report number, crash date, USDOT number); the SMS downloads page (ai.fmcsa.dot.gov, 403 from here) adds the monthly SMS inputs and BASIC results. Tables and joins: census 1-N inspections (USDOT) 1-N violations (`INSPECTION_ID`); census 1-N crashes (USDOT): 4 tables, non-trivial merge (a carrier's inspection, out-of-service and violation history to aggregate as of a cut date). Entity: the carrier at a cut date; count not read (scout: 1-2M carriers in the census, about 0.5M with inspections, unverified).
- Use case: FMCSA prioritises carriers for interventions (warning letters, investigations) from SMS, which uses 24 months of inspections and crashes; the target "any reportable crash in the next 12 months after the cut date" is our rule, the quantity GAO (GAO-14-114) and Volpe tested SMS against; fit approximate (FMCSA ranks by BASIC percentiles, not by a crash probability). Collection: dated inspections and crashes over time, the census current only (`Features: Read Later`: power units, drivers, mileage as of today); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data; carriers scored at cut dates, windows on the cut date, gap = the 12-month label window); open: archived SMS or inspection snapshots for older cut dates, since the current inspection file holds 3 years.
- Siblings and duplicates: none (grep fmcsa, motor carrier); road-crash records `nhtsa_crss_crash_severity`, `fars_person_injury_severity` are crash-level, not carrier-level. External collections: none found.
- Papers and pages: GAO-14-114 (2014) and the FMCSA/Volpe SMS effectiveness tests (named, not read here).
- Metric: none found for this task (no competition; GAO compares crash rates of flagged carriers); fallback, or a top-k share of future crashes, as SMS flags a fixed share.
- Risks for /add-dataset: BASIC percentiles and SMS alerts already encode crashes (LEAK-10/LEAK-12: rebuild history from raw inspections up to the cut date); census fields as of today (LEAK-10 as-of); exposure (power units, VMT) self-reported; state crash reporting varies; carriers renamed or re-registered under new USDOT numbers. Licence/access: US government work, public domain; open Socrata download and API, no sign-in; older snapshots need the SMS archive or the Internet Archive.
- Priority: gap + (transport safety, thin `social science`), use case + (FMCSA names the decision: interventions on high-risk carriers), source + (FMCSA, documented files), shape + (hundreds of thousands of carriers with inspection histories, 4 tables), risk - (derived BASIC columns, 3-year history, target ours).
