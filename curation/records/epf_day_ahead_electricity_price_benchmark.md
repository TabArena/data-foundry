---
unique_name: epf_day_ahead_electricity_price_benchmark
name: 'Day-ahead electricity price benchmark: Nord Pool (NP.csv) / Day-ahead electricity price benchmark: PJM COMED zone (PJM.csv) / Day-ahead electricity price benchmark: EPEX France (FR.csv)'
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
collections:
- https://zenodo.org/records/4624805
original_source: Other
year: '2021'
collection_period: 2011-2018
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5281/zenodo.4624805
- https://github.com/jeslago/epftoolbox
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10): the epftoolbox benchmark, hourly day-ahead price series of five markets with two exogenous day-ahead forecasts each, published for forecasting the next day's 24 prices.
- Source: Zenodo 10.5281/zenodo.4624805 (2021-03-20, "Open-access benchmark dataset for day-ahead electricity prices"), the data of Lago, Marcjasz, De Schutter and Weron, Applied Energy 293:116983 (2021), doi 10.1016/j.apenergy.2021.116983, and the epftoolbox library; as published: BE.csv, DE.csv, FR.csv, NP.csv, PJM.csv (11 MB), each about six years of hourly prices (Nord Pool and PJM 2013-2018, EPEX FR and BE 2011-2016, EPEX DE 2012-2017) with two exogenous forecasts (load, wind or solar generation); the authors do not own the data (Nord Pool, PJM, ENTSO-E, RTE, Elia).
- Use case: a market participant forecasts tomorrow's hourly prices from past prices and day-ahead forecasts of load and generation; a series forecast over a horizon, not a fixed predictive task on independent rows (SEL-11 does not apply: the inputs are the series' own lags plus two exogenous series).
- Siblings and duplicates: `energinet_elspot_day_ahead_prices` (this run, Danish areas, also proposed `No`), `aemo_nem_electricity_price_direction` and `electricity` (Elec2) related only; external collections: the epftoolbox benchmark itself.
- Papers and pages: Lago et al. 2021 (above); https://github.com/jeslago/epftoolbox.
- Metric: MAE and rMAE on the last two years with Diebold-Mariano tests in the source; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 11: "Open-access benchmark dataset for day-ahead electricity prices" (https://zenodo.org/records/4624805).
- Day-ahead electricity price benchmark: Nord Pool (NP.csv): Hourly day-ahead price series, 6 years (2013-01-01 to 2018-12-24), with two exogenous day-ahead forecasts (system load, wind generation); ~52,416 hourly rows x 3 value columns (price, exogenous 1, exogenous 2) per market. Target: next-day 24 hourly prices (regression, forecasting); access: open; the paper's use: Item is the dataset itself; in the epftoolbox paper the last 2 years are the test period, scored by MAE/rMAE with Diebold-Mariano tests (LEAR and DNN baselines); remarks: Price time series forecasting (SEL-10): any table is lags + day-ahead exogenous forecasts. Five markets in one Zenodo deposit (BE.csv, DE.csv, FR.csv, NP.csv, PJM.csv; 11 MB). DST handled by interpolation/averaging. Related only: aemo_nem_electricity_price_direction, electricity (Elec2).
- Day-ahead electricity price benchmark: PJM COMED zone (PJM.csv): Hourly day-ahead price series, 6 years (2013-01-01 to 2018-12-24), with two exogenous day-ahead forecasts (system load, COMED zonal load); ~52,416 hourly rows x 3 value columns (price, exogenous 1, exogenous 2) per market. Target: next-day 24 hourly prices (regression, forecasting); access: open; the paper's use: Item is the dataset itself; in the epftoolbox paper the last 2 years are the test period, scored by MAE/rMAE with Diebold-Mariano tests (LEAR and DNN baselines); remarks: Price time series forecasting (SEL-10): any table is lags + day-ahead exogenous forecasts. Five markets in one Zenodo deposit (BE.csv, DE.csv, FR.csv, NP.csv, PJM.csv; 11 MB). DST handled by interpolation/averaging. Related only: aemo_nem_electricity_price_direction, electricity (Elec2).
- Day-ahead electricity price benchmark: EPEX France (FR.csv): Hourly day-ahead price series, 6 years (2011-01-09 to 2016-12-31), with two exogenous day-ahead forecasts (system load, French generation); ~52,416 hourly rows x 3 value columns (price, exogenous 1, exogenous 2) per market. Target: next-day 24 hourly prices (regression, forecasting); access: open; the paper's use: Item is the dataset itself; in the epftoolbox paper the last 2 years are the test period, scored by MAE/rMAE with Diebold-Mariano tests (LEAR and DNN baselines); remarks: Price time series forecasting (SEL-10): any table is lags + day-ahead exogenous forecasts. Five markets in one Zenodo deposit (BE.csv, DE.csv, FR.csv, NP.csv, PJM.csv; 11 MB). DST handled by interpolation/averaging. Related only: aemo_nem_electricity_price_direction, electricity (Elec2).
- Day-ahead electricity price benchmark: EPEX Belgium (BE.csv): Hourly day-ahead price series, 6 years (2011-01-09 to 2016-12-31), with two exogenous day-ahead forecasts (French system load, French generation); ~52,416 hourly rows x 3 value columns (price, exogenous 1, exogenous 2) per market. Target: next-day 24 hourly prices (regression, forecasting); access: open; the paper's use: Item is the dataset itself; in the epftoolbox paper the last 2 years are the test period, scored by MAE/rMAE with Diebold-Mariano tests (LEAR and DNN baselines); remarks: Price time series forecasting (SEL-10): any table is lags + day-ahead exogenous forecasts. Five markets in one Zenodo deposit (BE.csv, DE.csv, FR.csv, NP.csv, PJM.csv; 11 MB). DST handled by interpolation/averaging. Related only: aemo_nem_electricity_price_direction, electricity (Elec2).
- Day-ahead electricity price benchmark: EPEX Germany (DE.csv): Hourly day-ahead price series, 6 years (2012-01-09 to 2017-12-31), with two exogenous day-ahead forecasts (Amprion zonal load, aggregated wind+solar generation); ~52,416 hourly rows x 3 value columns (price, exogenous 1, exogenous 2) per market. Target: next-day 24 hourly prices (regression, forecasting); access: open; the paper's use: Item is the dataset itself; in the epftoolbox paper the last 2 years are the test period, scored by MAE/rMAE with Diebold-Mariano tests (LEAR and DNN baselines); remarks: Price time series forecasting (SEL-10): any table is lags + day-ahead exogenous forecasts. Five markets in one Zenodo deposit (BE.csv, DE.csv, FR.csv, NP.csv, PJM.csv; 11 MB). DST handled by interpolation/averaging. Related only: aemo_nem_electricity_price_direction, electricity (Elec2).
