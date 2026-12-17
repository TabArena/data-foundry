---
unique_name: fra_grade_crossing_incident_next_year
name: 'FRA safety data: grade crossing inventory, crossing incidents, rail equipment accidents, casualties, operational data'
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
- 'Features: Revised Later'
original_source: GOV Website
domain: social science
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://railroads.dot.gov/safety-data
- https://data.transportation.gov/d/m2f8-22s6
- https://data.transportation.gov/d/vhwz-raag
- https://data.transportation.gov/d/7wn6-i5b9
- https://railroads.dot.gov/elibrary/new-model-highway-rail-grade-crossing-accident-prediction-and-severity
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: collision at a public highway-rail grade crossing in the next year, the quantity FRA's own Accident Prediction model estimates for every crossing to rank them for safety funds, from the crossing inventory (with its dated update history) and the crossing's past incident reports; open federal data, hundreds of thousands of crossings.
- Source: US DOT Federal Railroad Administration, on data.transportation.gov (read 2026-12-17): Crossing Inventory Data (Form 71) - Current (m2f8-22s6, one record per crossing, 438,997 rows by the API's count, all crossings including private and grade-separated); Crossing Inventory Data (Form 71) - Historical (vhwz-raag, the dated versions of each crossing's inventory record; count unverified, the query timed out); Highway-Rail Grade Crossing Incident Data (Form 57, 7wn6-i5b9, 251,926 incidents 1975 on, keyed `gradecrossingid`, with date, train speed, warning devices, highway user, casualties); Rail Equipment Accident (Form 54) and casualty files on the same portal. Tables the task needs: 3 of ~5 (current inventory as the crossing list, historical inventory 1:N dated versions to read the crossing as of the cut, incidents 1:N dated by crossing), plus railroad and state lookups; a non-trivial merge (two dated histories). Entity: public at-grade crossing-year, about 200,000 open public at-grade crossings (unverified; the 438,997 include private and closed ones).
- Use case: FRA, state DOTs and railroads rank crossings for Section 130 hazard-elimination funds and warning-device upgrades; FRA's report "A New Model for Highway-Rail Grade Crossing Accident Prediction and Severity" (DOT/FRA/ORD-20/40, 2020) replaces the APS model "used by Federal, State, and local authorities to assess accident risk" (abstract), a zero-inflated negative binomial with an Empirical Bayes adjustment on past accidents: fit direct (a binary next-year collision for its expected count). Collection: dated incident reports and dated inventory revisions; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] ([LOG.meets] cases after the data; crossings scored at the start of each year, windows on the year); open: none beyond the windows check.
- Siblings and duplicates: none (grep grade crossing, Form 57); `chicago_traffic_crashes` is another crash task (accepted). External collections: none found.
- Papers and pages: FRA safety data page, the data.transportation.gov entries and their data dictionaries, the FRA ORD-20/40 report (abstract and contents read).
- Metric: none for a classifier; FRA's model is scored on count fit and ranking (report, not read in full); fallback `roc_auc` or `log_loss` (MET-1).
- Risks for /add-dataset: the current inventory is a snapshot written after the collisions (warning devices are often upgraded after a collision: build features from the historical inventory as of the cut, LEAK-10, `Features: Revised Later`); rare positives (~2,000 collisions a year over ~200,000 crossings, about 1%); crossing ids of closed crossings and the public/at-grade filter; incident reports are filed within 30 days and revised. Licence/access: US government work, public domain; open Socrata CSV/API, no sign-in; no AI/ML clause.
- Priority: gap + (social science thin), use case + (FRA's own crossing-ranking model), source + (FRA report and data dictionaries), shape + (hundreds of thousands of crossings, two dated histories), risk - (inventory snapshot leak, ~1% positives).
