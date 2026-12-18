---
unique_name: boston_food_inspections_ocel
name: OCEL 2.0 Boston Food Establishment Inspections (real)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
domain: social science
original_data_state: One Table
source_links:
- https://zenodo.org/doi/10.5281/zenodo.23879897
- https://data.boston.gov/dataset/food-establishment-inspections
- https://github.com/drivendataorg/keeping-it-fresh
- https://blog.drivendata.org/blog/keeping-it-fresh-results
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: an OCEL 2.0 re-encoding (Zenodo, November 2026) of the City of Boston's food establishment inspections, 2006-2026, as inspections, food licences, properties and findings; the source is one flat city table (one row per finding), so the "tables" are objects split out of it, and the task, whether an establishment fails or has violations at its next inspection, is `chicago_food_inspections`'s task in another city; Boston's own use case is on record (DrivenData's "Keeping it Fresh", 2015).
- Source: Alessandro Berti, "Boston Food Establishment Inspection Results and Findings in OCEL 2.0", Zenodo 10.5281/zenodo.23879897, v1 2 November 2026, CC BY 4.0 (the municipal data under ODC PDDL); built from a snapshot of 907,385 rows of the City of Boston "Food Establishment Inspections" (Analyze Boston, Inspectional Services Department; the city page returned 403). Two logs: History (2006-04-04 to 2026-10-31; 220,270 events of 18 types; objects Inspection 220,270, FoodLicense 11,324, Property 4,514) and Findings (2022-2025; 60,304 inspections, 8,341 licences, 3,911 properties, 167,255 findings), in JSON, OCEL CSV, SQLite and XML; "must not be concatenated". Tables the task needs: licence (entity) 1:n inspections 1:n findings, n:1 property: 3 object types, all derived from one source table (grouping, not joins); about 11,000 licences. Original data state corrected to `One Table` (the city's file).
- Use case: Boston's inspectors choosing which establishments to inspect first; DrivenData and Yelp's "Keeping it Fresh" competition (2015) predicted violation counts at upcoming Boston inspections from inspection history and Yelp reviews, and the city took part ("Boston could catch the same number of health violations with 40 percent fewer inspections", Mike Luca on the winning model, DrivenData blog). Fit direct for the inspection-targeting decision. Collection `Samples: Over Time`, `Time: Dated` (inspection dates), `Entities: Recur` (licences); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] the use case meets later inspections; windows on the inspection date; open: the findings detail only for 2022-2025.
- Siblings and duplicates: `chicago_food_inspections` (`TBD -> Yes`, priority 4): the same task in Chicago with a deployed city model; a sibling (PROV-7), not a `Duplicate`; the curator may keep one. External collections: the DrivenData competition data (Boston inspections 2006-2015 with Yelp text).
- Better data: the City of Boston's own table (Analyze Boston, first publisher, updated) is the source to fetch rather than the OCEL re-encoding; no larger data for the task beyond Chicago.
- Papers and pages: the Zenodo record and its QUALITY_AND_INSIGHTS.md (not read); DrivenData "Keeping it Fresh" repository and results post; Glaeser, Hillis, Kominers and Luca (AER P&P 2016, "Crowdsourcing city government", on the same competition; named, not read).
- Metric: the competition scored predicted counts of three violation levels per inspection (exact formula on the competition page, not read); otherwise the fallback `roc_auc` for a failed or critical-violation inspection (MET-1, MET-4 to confirm).
- Risks for /add-dataset: one flat table, so the merge is self-aggregation only (shape below the run's 3-table expectation); the inspection's own findings and result are the outcome (LEAK-10); re-inspections follow failures (inspection type must be cut or used as known); licence and property attributes are current values. Licence/access: CC BY 4.0 (Zenodo) and PDDL (city), open; 1.6 GB on Zenodo, or the city's CSV.
- Priority: gap + (social science thin), use case + (Boston's inspection targeting, the DrivenData competition), source + (City of Boston and a documented re-encoding), shape - (one source table, objects derived from it), risk - (a sibling of a stronger Chicago record).
