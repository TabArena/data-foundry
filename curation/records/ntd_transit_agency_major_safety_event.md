---
unique_name: ntd_transit_agency_major_safety_event
name: 'FTA National Transit Database annual data: agency, service, expenses, funding, fleet, employees, breakdowns, safety events'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.transit.dot.gov/ntd/ntd-data
- https://data.transportation.gov/d/9ivb-8ae9
- https://data.transportation.gov/d/urir-txqm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 3: FTA's National Transit Database is a large open schema (annual agency/mode tables for service, expenses, funding, vehicles, employees, stations, track; plus 118,161 dated major safety events since 2014), but "a major event next year" for an agency-mode is driven by exposure and is close to next year's value of a count series; no actor is named for the prediction.
- Source: US DOT Federal Transit Administration, NTD on the DOT Open Data Portal (catalog read 2026-12-17, Socrata ids): Major Safety and Security Events (9ivb-8ae9; "one entry per event", 2014-present, monthly refresh; 118,161 rows; 80+ columns: NTD id, mode, type of service, date and time, event type, collision, injuries, fatalities, weather, vehicle); Non-Major Safety and Security Events (urir-txqm; 114,330 rows); annual tables: Agency/Mode/Type of Service List, Reporter Agency Information, Service (by mode and time period), Operating Expenses, Capital Expenses, Funding Sources, Federal Funding Allocation, Revenue Vehicle Inventory / Vehicles and Energy Consumption, Employees (by mode), Stations and Facilities, Track & Roadway, Transit Way Mileage, Metrics, Monthly Ridership; 20+ distinct tables seen (several split by year, 2022-2025 in the new portal; the older Annual Database 2021 tables too); a "breakdowns" table not seen by name (mechanical failures sit in the service tables, unverified). Tables the task needs: about 8 of 20+ used: agency list (lookup), service, operating expenses, revenue vehicles, employees, stations/track (agency-mode-year children, one-to-many by mode and type of service: pivots, not histories), and the two event tables (dated one-to-many histories to aggregate per agency-mode-year): 2 histories, the rest lookups/pivots. Entity: agency-mode-type-of-service-year (count unverified; the scout's 2,500 reporters and 6-8k agency-mode rows a year are a guess); join on the 5-digit NTD id + mode + type of service + year.
- Use case: FTA and State Safety Oversight Agencies oversee safety plans, and agencies set safety performance targets (rates per vehicle revenue mile) under the Public Transportation Agency Safety Plan rule; the scout's "prioritise oversight" is ours, and the source names no prediction. Fit approximate. Collection: annual agency reports and monthly event reports, dated; type `Panel Data` (agency-mode-years; events are the history).
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, same units, shared calendar: windows on the report year); open: the 2020-2021 service collapse in a window; rural/reduced reporters with partial data.
- Siblings and duplicates: none (grep transit database, ntd); road and aviation safety siblings `fmcsa_carrier_crash_involvement`, `ntsb_aviation_fatal_injury`. External collections: none found.
- Papers and pages: the DOT portal entries; FTA "Accessing and Using Safety and Security Event Data" (PDF, not read).
- Metric: none found; fallback `roc_auc` for the binary label, or Poisson deviance for a count (MET-1, MET-8).
- Risks for /add-dataset: exposure drives the label (big agency-modes have events every year: the label must be a rate above a threshold or restricted to small reporters, otherwise TP-4 by size alone); a count or rate next year is a future value of the agency's series (SEL-10; must pass TP-10 against each agency's naive profile); reporting thresholds changed (assault flag, 2023 rule; "values before the reporting change were misleading", catalog note); reduced reporters lack detail. Licence/access: US government work, public domain; open Socrata CSV/API, no sign-in.
- Priority: gap + (social science thin), use case 0 (none named), source + (FTA catalog with field definitions), shape + (20+ tables, two dated event histories), risk - (exposure-driven, series-like target).
