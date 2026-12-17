---
unique_name: eia860_923_generator_retirement
name: EIA-860 / EIA-923 generator inventory and operations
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
collection_period: 2001-2025
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.eia.gov/electricity/data/eia860/
- https://www.eia.gov/electricity/data/eia923/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: EIA-860's annual generator, plant, utility, owner and environmental-equipment schedules joined on plant code and generator id, with EIA-923 monthly generation and fuel as the history; but no one named makes a decision with "retired within N years", and EIA-860 itself reports the operator's planned retirement year.
- Source: US Energy Information Administration, Form EIA-860 annual files (page read 2026-12-17): 2016-2025 current zips, 2001-2015 historical, 1990-2000 superseded 860A/860B; each zip: 1 Utility, 2 Plant, 3.1 Generator (Operable, Proposed, Retired and Canceled tabs), 3.2-3.5 Wind, Solar, Storage, MultiFuel, 4 Owner, 6.1/6.2 environmental equipment; final 2025 data released 2026-09-10; generators at plants of 1 MW or more. EIA-923 adds monthly generation and fuel per plant and generator (not opened). Joins: generator N-1 plant (plant code) N-1 utility (lookups), generator 1-N owners, generator 1-N monthly 923 rows: 4+ tables, the 923 history the one non-trivial merge. Entity: the generator-year; count not read (scout: tens of thousands of generators).
- Use case: the owner decides the retirement; grid planners, regulators and investors anticipate it, but the source names no such decision and the target is ours. Fit approximate. Collection: annual inventories of the same generators; type `Panel Data`.
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, same units, shared calendar: windows on the survey year); open: shared-year shocks (gas prices, rules) make few windows informative.
- Siblings and duplicates: `hifld_power_plants` (`TBD -> 2nd Tier`, capacity from EIA-860 through HIFLD), `hifld_electric_generating_plants`, `wri_global_power_plant_database` are one-table plant lists with other targets (PROV-7). External collections: Catalyst Cooperative's PUDL integrates EIA-860/923 into clean joined tables (a processed copy of the same source, CC-BY 4.0; not read).
- Papers and pages: EIA pages above; coal-retirement ML papers exist (the scout's claim, not read).
- Metric: none found; fallback.
- Risks for /add-dataset: the planned retirement year/month in the Operable tab is the operator's announced intent, near the target (LEAK-10 / TP-4 check); the Retired tab "lists only retired generators from the latest cycle" (the comprehensive list is in 860M from March 2017); schema drift over 2001-2025. Licence/access: US government work, public domain; open download.
- Priority: gap 0, use case 0 (no decision named), source + (EIA layouts), shape + (many generator-years, 4+ tables), risk - (planned-retirement column, shared-year shocks).
