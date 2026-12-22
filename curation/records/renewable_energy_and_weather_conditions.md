---
unique_name: renewable_energy_and_weather_conditions
name: Renewable energy and weather conditions, solar PV (Kaggle)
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
original_source: Kaggle
year: '2023'
collection_period: Unknown
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/samanemami/renewable-energy-and-weather-conditions
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): one PV installation's 15-minute energy series (about 198,600 steps, roughly 5.7 years) with weather, uploaded to Kaggle in March 2023 with "Poland" as its only source; fev-bench (solar_with_weather_15T/1H) forecasts the energy series with GHI, temperature, pressure, humidity, wind, rain, snow, clouds and day length as covariates.
- Source: Kaggle samanemami/renewable-energy-and-weather-conditions (one file `solar_weather.csv`, 14.9 MB, created 2023-03-21, CC0, usability 1, `userSpecifiedSources: Poland`); description: "The 'Energy delta[Wh]' column represents the change in energy consumption over a certain time period, while the 'GHI' column measures the Global Horizontal Irradiance ... The dataset is organized by hour and month, making it ideal for studying the relationship between renewable energy generation and weather patterns over time." No installation, operator, period or weather provider is named (the weather columns `rain_1h`, `snow_1h`, `clouds_all` look like an OpenWeatherMap feed, a guess).
- Use case: an installation owner or grid operator forecasts PV energy; estimating the same interval's energy from its measured GHI would be a near-deterministic conversion of one plant (as on `solete_dtu_pv_wind`); collection: one installation's intervals, `Samples: Over Time`, `Time: Dated`; type `Panel Data` (one unit).
- Split: none (reject).
- Why not SEL-11/TP-10: a single installation, no entities; precedent `combined_cycle_power_plant`, `solete_dtu_pv_wind`, `inesc_tec_porto_pv_power_nwp_grid` (all `No`). Note (not a ground): the origin is not traced beyond "Poland" (a named Kaggle account, CC0; search not exhaustive), and the description calls the target "energy consumption".
- Siblings and duplicates: no record of this upload (grep samanemami, solar_weather); `pasion_horizontal_pv_power_12_sites` (`TBD -> Yes`, 12 documented sites) is the in-scope PV-from-weather candidate. External collections: fev-bench.
- Better data: not searched (forecasting run); `pasion_horizontal_pv_power_12_sites` already holds the documented multi-site version of PV-from-weather.
- Papers and pages: Kaggle page only; fev-bench.
- Metric: fev-bench SQL/MASE; none needed for a reject.
- Risks: none (reject).
