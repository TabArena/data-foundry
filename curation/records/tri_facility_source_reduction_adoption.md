---
unique_name: tri_facility_source_reduction_adoption
name: 'EPA Toxics Release Inventory Basic Plus files: facility, chemical reports, releases, transfers, source reduction'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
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
domain: environmental science & climate
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-plus-data-files-calendar-years-1987-present
- https://www.epa.gov/trinationalanalysis/source-reduction-activities-chemical-and-industry
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: EPA's Toxics Release Inventory Basic Plus files (ten file types per reporting year, 1987-2025) give a facility-chemical-year panel with releases, transfers, waste management and coded source-reduction activities, so "does the facility report a new source-reduction activity next year" can be built (about 8% of facilities a year); but the target is ours and no one named decides with it.
- Source: US EPA TRI Program, "TRI Basic Plus Data Files: Calendar Years 1987-Present" (read 2026-12-17): per year a zip of 10 tab-delimited files: 1A (on-site releases, max on-site amounts, off-site transfers, on-site recycling), 1B (chemical activities and uses), 2A (on-site waste management totals, one-time releases, source reduction activities and methods), 2B (on-site treatment details), 3A (off-site transfers by receiving location), 3B (POTW transfers 1987-2010), 3C (POTW transfers 2011-present), 4 (facility information, parent company), 5 (optional source reduction, recycling and pollution control text, RY2005-), 6 (miscellaneous optional, RY2010-); forms processed as of 2026-10-21, latest year 2025. Join keys are not named on the page (the Form R structure suggests the TRI facility id and the form's document control number; unverified). Tables the task needs: about 7 of 10 (4 facility; 1A, 1B, 2A one row per form; 2B, 3A, 3C one-to-many children per form: treatment steps, receiving sites), plus the facility's earlier years as the history; a non-trivial merge (facility 1-N chemical forms 1-N transfers/treatments, over years), count of rows per file unverified. Entity: the facility-year; EPA's national analysis: 1,770 facilities, "8% of all facilities that reported" in 2023, implemented new source reduction activities (so about 22,000 reporting facilities a year), and more than 24,000 facilities reported 480,000 activities over 1991-2023.
- Use case: none named. The scout's actor (EPA pollution-prevention outreach targeting facilities unlikely to adopt) is ours; EPA uses the data to describe and measure the effect of source reduction ("Measuring the impact of source reduction"), not to pick facilities. Fit approximate. Collection: annual self-reported Form R / Form A per facility and chemical; the label is the next reporting year's section 8.10 codes; type `Panel Data` (facility-years, shared calendar).
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, `[PAN.units]` same units, `[PAN.calendar]` shared: windows on the reporting year); open: whether new facilities are in the use case (then [L-PAN.new-units] is the alternative).
- Siblings and duplicates: none (grep toxics release, TRI); `epa_echo_facility_violation`, `icis_air_facility_hpv_violation` are other EPA programmes and targets. External collections: none found.
- Papers and pages: the Basic Plus page; EPA's TRI National Analysis "Source reduction activities by chemical and industry" and "Measuring the impact of source reduction" (summaries read). No ML paper on this target found (searched TRI + source reduction + prediction).
- Metric: none found (no task published); fallback `roc_auc` (MET-1).
- Risks for /add-dataset: the target is ours and self-reported (a facility may report or skip codes; Form A filers report no section 8 detail), USE-1/USE-5; "next-year releases rise by X%" variants are future values of a series (SEL-10, TP-10), so the adoption label is the one to keep; facilities reporting fewer chemicals over time; schema changes across 1987-2025 (3B/3C split in 2011, optional file 5 from 2005). Licence/access: US government work, public domain; open download per year, no sign-in.
- Priority: gap 0 (environmental science not thin), use case 0 (none named), source + (EPA file documentation), shape + (about 22,000 facilities a year, 7 of 10 files, transfer and treatment children), risk - (target ours and self-reported).
