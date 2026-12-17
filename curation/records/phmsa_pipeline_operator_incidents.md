---
unique_name: phmsa_pipeline_operator_incidents
name: PHMSA pipeline incident and annual report data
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
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.phmsa.dot.gov/data-and-statistics/pipeline/source-data
- https://www.phmsa.dot.gov/data-and-statistics/pipeline/distribution-transmission-gathering-lng-and-liquid-accident-and-incident-data
- https://catalog.data.gov/dataset/pipeline-incident-flagged-files
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: fewer than 3 tables per system: an operator's annual report (mileage by material and decade, services, leaks) and its incident reports, joined on operator id and year; "a significant incident next year" is our target, rare per operator and driven by system size.
- Source: US DOT Pipeline and Hazardous Materials Safety Administration, pipeline source data (page 403 from here; data.gov and search results read 2026-12-17): incident data 2010-present in separate zips for gas distribution, gas transmission and gathering, hazardous liquid, LNG (each "a field-description file and a data file"), earlier format files back to 1970 (scout); annual report data 2010-present per system ("total pipeline mileage, facilities, commodities transported, miles by material, and installation dates"); the flagged files add cause and significance flags. Tables: annual report (operator-year, often by state) 1-N incidents (operator id, date): 2 tables per system, 3 with the flagged incident file; the merge counts incidents per operator-year (shallow), the annual reports themselves carry the history. Entity: the operator-year; count not read (scout unverified).
- Use case: PHMSA ranks operators by risk to schedule inspections (its risk-ranking model is named in PHMSA material, not read here); target ours; fit approximate. Collection: annual reports per operator and year, dated incidents; type `Panel Data` (operator-years).
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, `[PAN.units]` the same units, `[PAN.calendar]` shared calendar: windows on the report year).
- Siblings and duplicates: none (grep phmsa). External collections: none found.
- Papers and pages: PHMSA pages above.
- Metric: none found; fallback.
- Risks for /add-dataset: rare positives per system (TP-5); mileage dominates (an exposure-only model may match the methods, TP-4); form changes in 2010 and later revisions; operator ids merge and split with acquisitions. Licence/access: US government work, public domain; open download (the site blocks scripted fetches from here; a browser user agent may be needed).
- Priority: gap 0, use case + (PHMSA's risk-based inspection scheduling), source + (PHMSA field descriptions), shape 0 (2-3 tables, shallow merge), risk - (rare target, exposure-driven).
