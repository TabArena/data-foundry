---
unique_name: fsis_establishment_salmonella_category
name: USDA FSIS establishment Salmonella verification testing, establishment demographics, noncompliance records, recalls
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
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
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.fsis.usda.gov/science-data/data-sets-visualizations/microbiology/salmonella-verification-testing-program-monthly
- https://www.fsis.usda.gov/policy/fsis-directives/10250.2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: USDA FSIS publishes, monthly, each poultry establishment's Salmonella category (1 at or below half the standard, 2 meeting it, 3 failing) over a rolling 52-week window; the proposed target, "moves to category 3 next period", is the next value of that rolling series, whose window shares about 48 of 52 weeks with the current one, and the published files are one establishment-by-product-class table per month: well below 3 real tables.
- Source: USDA Food Safety and Inspection Service, "Salmonella Verification Testing Program Monthly Posting" (the page returned 403; read through data.gov and FSIS file listings, 2026-12-17): "FSIS - Poultry Categorization Data (Individual Establishments)" and an aggregated version, CC0, monthly; files `Dataset_EstablishmentCategories_YYYYMM` (PDF, with xlsx) 2018-2025 found, columns Establishment Number, Name, City, State, District Number, Product Class (young chicken and turkey carcasses, raw chicken parts, NRTE comminuted poultry), Salmonella Category ("NA" when too few samples); category rules in FSIS Directive 10250.2. Tables the task needs: the monthly category files (entity: establishment and product class per month, a series of the same table), FSIS sample-level laboratory results (if published per establishment; not verified), the MPI establishment directory (size, activities; lookup): 1 to 3 tables, one of them a history of the same series; merge mostly lookups. Entity: a few hundred poultry establishment-product pairs (unverified). Fewer than 3 tables: a point off shape.
- Use case: FSIS schedules more verification sampling for category 3 establishments and publishes the categories; predicting a move to category 3 would let it sample earlier (the scout's reading; FSIS names no prediction). Fit: a reading. Collection `Samples: Over Time` (monthly postings), `Time: Dated`, `Target: Fixed Delay` (next period), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, the same establishments, shared months; open: windows must be at least 52 weeks apart, or the train and test categories share samples.
- Siblings and duplicates: none (grep salmonella, FSIS, poultry). External collections: none.
- Papers and pages: FSIS monthly postings, Directive 10250.2, data.gov entries.
- Metric: none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: overlapping rolling windows make next month's category almost the current one (Trivial risk, SPLIT-10 gap of a full window); the category is a rule on the window's sample counts (deterministic given the samples); few establishments; files are PDFs for some months. Licence/access: US government, CC0 on data.gov, open; the FSIS site refuses automated reads (403), so a script may need data.gov mirrors.
- Priority: gap 0, use case 0 (a reading), source + (FSIS directive and data.gov entries), shape 0 (one table series, a few hundred establishments), risk - (overlapping windows).
