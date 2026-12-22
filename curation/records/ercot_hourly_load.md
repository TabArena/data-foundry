---
unique_name: ercot_hourly_load
name: ERCOT hourly load by weather zone
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Website
year: '?'
collection_period: Jan 2004 - Sep 2021
domain: industry & manufacturing
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.ercot.com/gridinfo/load/load_hist
- https://github.com/ourownstory/neuralprophet-data/blob/main/datasets_raw/energy/ERCOT_load_2004_2021Sept.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): ERCOT's hourly native load of its 8 weather zones, 2004 to September 2021, with no other column; fev-bench (ercot_1H/1D/1W/1M) forecasts each zone's next values from its own history, the series' future values over a horizon.
- Source: ERCOT (Electric Reliability Council of Texas), "Hourly Load Data Archives" (ercot.com/gridinfo/load/load_hist; the page returned 403 to our fetch), compiled by the NeuralProphet team into `ERCOT_load_2004_2021Sept.csv` (neuralprophet-data, datasets_raw/energy): columns `ds, COAST, EAST, FAR_WEST, NORTH, NORTH_C, SOUTHERN, SOUTH_C, WEST, y`; the README: "ERCOT data comes from ERCOT http://www.ercot.com/gridinfo/load/load_hist. The y value is the sum of all regions. The data is a hourly series from beginning of 2004 to September of 2021." fev-bench cites it through Chronos (Ansari et al. 2024) and the NeuralProphet repository.
- Use case: the grid operator forecasts zonal load; collection: one row per hour with 8 zone columns, `Samples: Over Time`, `Time: Dated`; type `Panel Data` (zones x hours).
- Split: none (reject).
- Why not SEL-11/TP-10: no feature besides the timestamp and the target series; nothing to predict from but lags.
- Siblings and duplicates: no ERCOT record (grep ercot); `kdd_cup_2022` (`No`), `energinet_elspot_day_ahead_prices` (`No`). External collections: Chronos benchmark, fev-bench, NeuralProphet tutorials.
- Better data: not searched (forecasting run).
- Papers and pages: ERCOT load archives; neuralprophet-data README; Ansari et al. 2024 (Chronos); fev-bench.
- Metric: fev-bench SQL/MASE; none needed for a reject.
- Risks: none (reject).
