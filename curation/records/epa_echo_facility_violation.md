---
unique_name: epa_echo_facility_violation
name: EPA ECHO enforcement and compliance data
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
domain: environmental science & climate
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://echo.epa.gov/tools/data-downloads
- https://doi.org/10.1038/s41893-018-0142-9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: EPA's ICIS-NPDES (Clean Water Act) facilities, permits, inspections, violations, discharge monitoring reports and enforcement give each permitted facility a long dated history, and "will an inspection find a violation" is the task Hino, Benami and Brooks (Nature Sustainability 2018) modelled for EPA's inspection targeting; heavy files (GBs) and leaky summary columns.
- Source: US EPA Enforcement and Compliance History Online, data downloads (read 2026-12-17): ECHO Exporter (one row per facility, 1.5M+, 130+ fields incl. inspection, violation and penalty summaries; FRS ID joins), FRS Facilities and Linkages, ICIS-NPDES Part 1 (permits, facilities, inspections, violations, enforcement; 301 MB) and Part 2 (effluent violations; 2.5 GB), DMR files by fiscal year (FY2009-FY2026, weekly from FY2023), National Permit Limits, ICIS-Air, RCRAInfo, ICIS FE&C, SDWIS. Tables for the NPDES task: facility/permit 1-N inspections 1-N violations; permit 1-N DMR values against limits; permit 1-N enforcement actions: at least 4 tables, non-trivial merge (monthly self-reported discharge histories and earlier inspections). Entity: the inspection of a permitted facility (Hino et al.) or the permit at a cut date; counts not read ("more than 300,000 facilities", under 10% inspected a year, per the paper's release).
- Use case: EPA regions and authorised states pick facilities to inspect; Hino et al. predict inspection failure from facility characteristics and history and reallocate inspections (abstract: about seven times the violations of current practice unconstrained, about double with constraints); actor, moment and decision named, fit direct. Collection: dated inspections, DMRs, violations; data before November 2000 "should be considered unknown" in quality (ECHO page); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on the inspection date); open: facilities recur (SPLIT-9), state programmes differ (a place split is the alternative use case).
- Siblings and duplicates: none (grep echo.epa, npdes); `osha_inspection_violations`, `labour_inspection_compliance` are the same inspection-targeting task at labour inspectorates (PROV-7). External collections: none found.
- Papers and pages: Hino, Benami, Brooks 2018, Nature Sustainability 1:583-588 (abstract and press release read, not the full text).
- Metric: Hino et al. evaluate detected violations under an inspection budget (abstract level; section not read); one of several; fallback roc_auc unless the curator takes a top-k measure.
- Risks for /add-dataset: the Exporter's 3- and 5-year counts are computed today and leak (LEAK-10: rebuild every history as of the inspection date from the raw tables); violations found by the inspection itself; self-reported DMRs (gaming); state data-entry differences; file sizes (DMRs several GB). Licence/access: US government work, public domain; open bulk download, no sign-in.
- Priority: gap 0 (environmental science not thin), use case + (EPA inspection targeting, Hino et al.), source + (EPA download summaries per file), shape + (hundreds of thousands of facilities, 4+ tables), risk - (leaky summary columns, heavy joins).
