---
unique_name: gefcom2014_load
name: GEFCom2014 load forecasting track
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
original_source: Other
year: '2014'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1016/j.ijforecast.2016.02.001
- https://github.com/Leo-VK/EnFoAV
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): the load track of GEFCom2014 (CrowdANALYTIX, August-December 2014) asks for probabilistic forecasts of one utility's hourly load a month ahead from its history and weather stations' temperatures; one series' future values over a horizon.
- Source: Hong, Pinson, Fan, Zareipour, Troccoli and Hyndman, "Probabilistic energy forecasting: Global Energy Forecasting Competition 2014 and beyond", International Journal of Forecasting 32(3), 2016 (data published with the paper; not re-read). fev-bench uses ProEnFo's cut (proenfo_gfc14): 1 aggregated load series, hourly 2013-01-01 to 2015-01-01 per ProEnFo (read), with air temperature as known covariate.
- Use case: the utility forecasts load quantiles for operations; collection: hours of one system, `Samples: Over Time`, `Time: Dated`; type `Panel Data` (one unit's hours, as `solete_dtu_pv_wind`).
- Split: none (reject).
- Why not SEL-11/TP-10: a single series, no entities; the task is a month-ahead quantile forecast (precedent `combined_cycle_power_plant`, `inesc_tec_porto_pv_power_nwp_grid`).
- Siblings and duplicates: `gefcom2012_load`, `gefcom2017_load` (other competitions, PROV-7). External collections: ProEnFo, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Hong et al. 2016; ProEnFo; fev-bench.
- Metric: pinball loss over 99 quantiles (GEFCom2014; not re-read); none needed for a reject.
- Risks: none (reject).
