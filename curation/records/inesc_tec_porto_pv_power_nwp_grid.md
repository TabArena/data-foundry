---
unique_name: inesc_tec_porto_pv_power_nwp_grid
name: 'Solar power forecasting: measurements and numerical weather predictions (INESC TEC, Porto 16.32 kWp plant with MeteoGalicia WRF grid)'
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
collections:
- https://arxiv.org/abs/2611.25894v1
original_source: Other
year: '2020'
collection_period: Apr 2013 - Jun 2016
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.25747/edf8-m258
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10): one PV plant's hourly output predicted a day ahead from numerical weather forecasts, the series' future values over a horizon, published by its authors for solar power forecasting.
- Source: Jose Ricardo Andrade and Ricardo Jorge Bessa (INESC TEC), "Solar power forecasting: measurements and numerical weather predictions", INESC TEC Research Data Repository, doi 10.25747/edf8-m258 (deposited 2020-04-14, CC BY-SA 4.0); paper Andrade and Bessa 2017, IEEE Transactions on Sustainable Energy. As published: `pv_observed_power` (hourly power of one 16.32 kWp plant in northern Portugal, 2013-04-28 to 2016-06-28, 3.82% interpolated), MeteoGalicia WRF forecasts for 96 hours on a 13 x 13 grid at 4 km (daily files), grid coordinates.
- Why out: the repository says the data serves "for solar power forecasting with a grid geographically distributed weather forecasts", and the target is one plant's future output over a 25-48 hour horizon; the paper that used it adds day D-1 power lags. A single series with no entities to generalise over gives no fixed task beyond forecasting it (SEL-10; precedent `combined_cycle_power_plant`); its own community has the protocol. Doubt for the checker: the inputs are exogenous weather forecasts, not the series' own lags, as on `unisolar_la_trobe_pv_generation` (kept `TBD -> 2nd Tier`, TP-10 open); here one plant, published as forecasting.
- Siblings: `pasion_horizontal_pv_power_12_sites`, `unisolar_la_trobe_pv_generation`, `solar_power_generation_data` (`No`), `utility_scale_pv_generation_2017_2022_unidentified` (`No`); none is this release (grep edf8-m258, inesc).
- Metric: nRMSE of installed capacity in the Zotero paper (arXiv 2611.25894); the 2017 paper's own was not read.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 46: "Explainable AI for Solar PV Power Forecasting: From Model Selection to Trustworthy, Reproducible Deployment" (https://arxiv.org/abs/2611.25894v1).
- Solar power forecasting: measurements and numerical weather predictions (INESC TEC, Porto 16.32 kWp plant with MeteoGalicia WRF grid): Regression: measured hourly PV power of one 16.32 kWp plant, 28 Apr 2013-28 Jun 2016 (26,701 hours; 3.8% missing), from day-ahead WRF forecasts (00 UTC run, lead 25-48 h) on a 13x13 grid (169 points) of shortwave flux, 2 m temperature and total/low/mid/high cloud fraction; access: open (INESC TEC Research Data Repository; licence not checked); the paper's use: 21 engineered features (NWP at plant, clear-sky index, solar geometry, grid neighbourhood mean/std, day D-1 lags); train May 2013-Jun 2015, test Jul 2015-Jun 2016 daytime hours; nRMSE of installed capacity. Best models (MLP, Extra Trees, XGBoost) reach nRMSE ~11.6% vs 22.7% for smart persistence; shuffled CV ~6% optimistic; remarks: Single plant hourly series, forecasting-like (day-ahead from NWP inputs; NWP-to-power mapping is a regression on exogenous forecasts, but lags of power make it forecasting). Small: ~12k daytime hours. First published with Andrade & Bessa 2017 (IEEE TSTE). Related records only (other PV data): pasion_horizontal_pv_power_12_sites, solar_power_generation_data, unisolar_la_trobe_pv_generation, utility_scale_pv_generation_2017_2022_unidentified. The paper's earlier study [9] (tropical Malaysia rooftop) is cited, not used.
