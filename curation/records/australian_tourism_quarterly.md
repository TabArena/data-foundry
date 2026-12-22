---
unique_name: australian_tourism_quarterly
name: Australian tourism quarterly (Athanasopoulos et al. 2009) / Australian domestic tourism hierarchy (hier1)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Entities: Recur'
original_source: Website
year: '2009'
collection_period: Jan 1998 - Dec 2006
domain: business & marketing
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1016/j.ijforecast.2008.07.004
- https://robjhyndman.com/publications/hierarchical-tourism/
- https://robjhyndman.com/data/hier1_with_names.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 89 quarterly series of Australian domestic visitor nights (total, by purpose, state and city/non-city), 36 quarters, no other columns; the paper that published it states "In this paper we explore the hierarchical nature of tourism demand time series and produce short-term forecasts" (abstract), and fev-bench forecasts the next 8 quarters.
- Source: Athanasopoulos, Ahmed and Hyndman, "Hierarchical forecasts for Australian domestic tourism", International Journal of Forecasting 25(1), 146-166, 2009; data file `hier1_with_names.csv` on the author's site (from Tourism Australia's National Visitor Survey); as published: 36 rows (quarters 1998Q1-2006Q4; the CSV has no date column, fev-bench dates the first row 1998-03-31) x 89 columns (Total, Hol, VFR, Bus, Oth, state x purpose, state x purpose x city/non-city).
- Use case: a tourism planner forecasts demand per region and purpose; a series forecast, the hierarchy is the paper's point. SEL-11/TP-10 do not apply: no feature exists apart from the series and its aggregation; no in-scope tabular task in the source (no per-row records, no target that exists apart from the series' future). Collection: samples over time (quarters), time inferred from row order, the 89 series recur; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same units, a shared calendar, Order and windows step); open: none for a reject.
- Siblings and duplicates: none among the records (grep "tourism", "Hyndman", "hier1"); `tanzania_tourism_prediction`, `ai4d_lab_tanzania_tourism_classification_challenge` unrelated (per-traveller survey rows); external collections: fev-bench (`australian_tourism`), Monash/forecasting archives carry tourism sets.
- Better data: not searched (forecasting run).
- Papers and pages: the paper above; fev-bench (Shchur, Ansari et al., arXiv 2509.26468) uses it as `australian_tourism` (horizon 8, SQL).
- Metric: the paper compares hierarchical forecasts by MAPE across levels; fev-bench scores SQL with MASE, WAPE, WQL extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
