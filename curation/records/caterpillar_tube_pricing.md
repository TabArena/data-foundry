---
unique_name: caterpillar_tube_pricing
name: Caterpillar Tube Pricing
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
- 'Entities: Recur'
original_source: Kaggle
year: '2015'
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/caterpillar-tube-pricing
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: real supplier price quotes for Caterpillar tube
assemblies, priced from the assembly's specs and its bill of materials (one-to-many components, each with a
type-specific spec table); 8 of the files carry the task, the merge aggregates up to 8 components per assembly.
- Source: Caterpillar Inc. on Kaggle, "Caterpillar Tube Pricing" (2015, 1,323 teams per a top-50 solution's README).
  As published (21 files; read 2026-12-17 from a GitHub mirror of the competition files, rbdixon/tubepricing, same
  sizes as a second mirror): `train_set.csv` 30,213 quotes x 8 (tube_assembly_id, supplier, quote_date, annual_usage,
  min_order_quantity, bracket_pricing, quantity, cost), `test_set.csv` 30,235 quotes without cost. Tables the task
  needs and how they join: quote N:1 `tube.csv` (one row per assembly: material, diameter, wall, length, bends, end
  forms) on tube_assembly_id; assembly 1:N components through `bill_of_materials.csv` (wide, component_id_1..8 with
  quantities); component N:1 `components.csv` and the 11 `comp_<type>.csv` spec tables (adaptor, boss, elbow, float,
  hfl, nut, other, sleeve, straight, tee, threaded) on component_id; assembly 1:N `specs.csv`; lookups
  `tube_end_form.csv`, `type_*.csv`. At least 5 tables for a usable feature set, 16+ in all. Entity: the quote (one
  assembly at one quantity bracket from one supplier); 8,855 assemblies in train, 8,856 in test, none shared (measured).
  Merge non-trivial: the components of an assembly are a child list to aggregate (counts, weights, types), the rest are
  lookups.
- Use case: Caterpillar's procurement predicts the price a supplier will quote for a tube assembly (a new design or a
  new quantity) to benchmark quotes and plan purchases; fit direct (the competition's framing). Collection: each quote
  is dated (quote_date 1982-09-22 to 2017-01-01, 67% of quotes in 2013, measured); the cost arrives with the quote;
  assemblies recur over quantity brackets (bracket_pricing Yes: one quote, several quantity tiers). Type Dated Event
  Log.
- Split: leaf L-ORDER.windows (Temporal · windows on the time key) if the use case is the next quotes, via LOG.meets
  "cases after the data"; the source's own split holds whole assemblies out (test assemblies disjoint from train),
  which is the Place/new-unit reading (L-PLACE.units, Grouped by tube_assembly_id). Open: whether 2013's mass gives
  three windows, and which the curator takes: the source split first (new assemblies), a temporal cut must keep an
  assembly's brackets together.
- Siblings and duplicates: no record of this competition (grep caterpillar, tube_assembly); no external tabular
  collection found carrying it.
- Papers and pages: Kaggle competition page; solution repos (marknagelberg/caterpillar-tube-pricing, 50th of 1,323,
  RMSLE 0.2136 private); no paper.
- Metric: RMSLE (the repos and the README of a top-50 solution; the Kaggle evaluation tab not read: the Kaggle
  command line refused the stored credentials on 2026-12-17); a leaderboard metric, deliberate (MET-4); inputs none.
- Risks for /add-dataset: test labels are hidden, so only the 30,213 training quotes are usable; bracket rows of one
  quote are near copies at different quantities (group them, LEAK-17); `annual_usage` and `min_order_quantity` are
  quote terms known at quoting; component spec tables have many sparse columns; supplier ids are anonymised codes.
  Licence and access: Kaggle competition rules (registration and accepting the rules; data use beyond the competition
  not checked); fetched with the Kaggle command line after accepting the rules; public GitHub mirrors exist but are no
  licensed source.
- Priority: gap 0 (industry, regression, Kaggle not thin), use case +, source + (the company's competition page
  documents every file), shape + (30k quotes, 8.9k assemblies, numeric and categorical specs, a grouped structure),
  risk - (heavy joins across 16 tables, bracket near-copies).
