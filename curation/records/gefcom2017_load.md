---
unique_name: gefcom2017_load
name: GEFCom2017 hierarchical load forecasting (ISO New England)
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
original_source: Other
year: '2017'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1016/j.ijforecast.2019.02.006
- https://github.com/Leo-VK/EnFoAV
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): GEFCom2017, "Hierarchical Probabilistic Load Forecasting" (177 teams), asks for month-ahead probabilistic forecasts of ISO New England's zonal and total hourly load from load and temperature histories; 8 zones' future values over a horizon.
- Source: Hong, Xie and Black, "Global energy forecasting competition 2017: Hierarchical probabilistic load forecasting", International Journal of Forecasting 35(4), 2019 (not re-read); the qualifying match uses ISO New England's public zonal load and weather data. fev-bench uses ProEnFo's cut (proenfo_gfc17): 8 zone series, hourly 2016-2017, each with its paired temperature series (ProEnFo, read).
- Use case: the ISO and utilities forecast zonal load for operations and planning; collection: zone x hour, `Samples: Over Time`, `Time: Dated`; type `Panel Data`.
- Split: none (reject).
- Why not SEL-11/TP-10: 8 zones of one ISO under shared weather, a month-ahead quantile forecast; no population of entities (precedent `combined_cycle_power_plant`).
- Siblings and duplicates: `gefcom2012_load`, `gefcom2014_load` (PROV-7); no ISO-NE record (grep iso new england, iso-ne). External collections: ProEnFo, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Hong, Xie, Black 2019; ProEnFo; fev-bench.
- Metric: pinball loss over quantiles (GEFCom2017; not re-read); none needed for a reject.
- Risks: none (reject).
