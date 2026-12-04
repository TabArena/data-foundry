---
unique_name: uci_residential_building_price_cost
name: Residential Building (sale prices and construction costs)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Tiny Data
collections:
- ScoringBench (multivariate)
original_source: UCI
collection_period: 1993-2008
problem_type: Regression
original_data_state: One Table
source_links:
- https://archive.ics.uci.edu/dataset/437/residential+building+data+set
- https://doi.org/10.1061/(ASCE)CO.1943-7862.0001047
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_uci_residential_building
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2: a real estimation task (a residential project's actual sale price and construction cost per unit, from its physical and financial variables and economic indices before the start), documented by a peer-reviewed paper, but only 372 projects in Tehran (1993-2008) against 105 inputs, 95 of them five lags of 19 economic indices shared by projects of the same quarter; two targets, the multi-target form 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: M. H. Rafiei and H. Adeli, "A Novel Machine Learning Model for Estimation of Sale Prices of Real Estate Units", J. Construction Engineering and Management 142(2) (2016), doi 10.1061/(ASCE)CO.1943-7862.0001047; UCI 437 (CC BY 4.0). As published: one xlsx, sheet `Data` (372 rows: start and completion year and quarter, V-1..V-8 project variables such as floor area, lot area, preliminary estimated cost, duration and the unit price at the start, then V-11..V-29 economic variables in 5 lags, then the outputs V-9 actual sale price and V-10 actual construction cost) and a `Descriptions` sheet.
- Use case: a developer or lender estimates, at the start of a project, what its units will sell for and cost to build, to decide whether to go ahead (the paper's estimation at the design phase); fit direct, though completion year and quarter are not known at the start. Collection: projects dated by start and completion quarter; the outputs arrive at completion, a varying delay; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the start quarter) because [LOG.meets] later projects; open: whether 372 rows allow the 33 scored test units per window (else the forced step, [L-FORCED.too-small]).
- Siblings and duplicates: no record of UCI 437 or the paper (grep by name, 437, Rafiei, construction cost); `king_county_home_sales_1999_2025` and the house-price records are sale prices of finished homes, another task. External collections: ScoringBench (multivariate).
- Better data: none found (UCI, the records' housing candidates; project-level cost and price data of developers are rarely public).
- Papers and pages: Rafiei and Adeli 2016 (a deep belief network with a genetic algorithm); Rafiei and Adeli 2018 (construction cost estimation with the same data, J. Constr. Eng. Manage. 144(12)).
- Metric: none found as a ranked criterion on the UCI page; the paper reports error percentages (not read in full); fallback `rmse` per target.
- Risks for /add-dataset: `Too Small` for a temporal split (TP-5); completion year and quarter and the duration are known only approximately at the start (LEAK check); V-8 (unit price at the start) may carry most of the signal; the economic lags are shared by all projects of a quarter.
- Priority: gap 0, use case + (estimation at the start named by the paper), source + (journal paper, UCI), shape 0 (372 rows), risk - (too small for its split).

Candidate from the `multitarget_datasets` collection (folder `dataset_uci_residential_building`, family `tabular`, source `uci:437`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 372 rows, 107 features, 2 targets (V-9, V-10); licence: CC BY 4.0 (UCI).
