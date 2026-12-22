---
unique_name: entsoe_load_opsd
name: ENTSO-E load with weather (Open Power System Data time series)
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
- 'Features: Revised Later'
original_source: Website
year: '2020'
collection_period: 2015-2020
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.25832/time_series/2020-10-06
- https://data.open-power-system-data.org/time_series/2020-10-06
- https://data.open-power-system-data.org/weather_data/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): fev-bench's ENTSO-E task forecasts 6 national load series of the Open Power System Data time-series package (2020-10-06) at 15, 30 and 60 minutes over a horizon, the series' future values; the same package (same version link) has the sibling record `open_power_system_data_opsd` (`No`); not a `Duplicate` (PROV-4): that record names no task, and this cut joins a second OPSD package (weather_data). Load is demand, so `appliances_energy_prediction` is the nearer precedent.
- Source: Open Power System Data, "Data Package Time series", version 2020-10-06 (doi 10.25832/time_series/2020-10-06): "Load, wind and solar, prices in hourly resolution", "timeseries data relevant for power system modelling", 32 European countries, "only contains data provided by TSOs and power exchanges via ENTSO-E Transparency, covering the period 2015-mid 2020"; 15- and 30-minute files where the TSO reports them. fev-bench (entsoe_15T/30T/1H) takes 6 load series with solar and onshore wind generation and temperature and direct and diffuse radiation (OPSD weather package from Renewables.ninja / MERRA-2) as known covariates.
- Use case: a TSO or trader forecasts the next hours' or day's load; collection: one row per country and timestamp, `Samples: Over Time`, `Time: Dated`, ENTSO-E values revised after first publication (`Features: Revised Later`); type `Panel Data` (countries x timestamps).
- Split: none (reject); the panel leaf would be [PAN.when] → Order and windows step on the shared calendar.
- Why not SEL-11/TP-10: load from the same hour's weather and generation is the plant-output-from-ambient-conditions case of `combined_cycle_power_plant` (`No`); six national series of one continent give no population of entities to generalise across, and the source's purpose is power-system modelling over time.
- Siblings and duplicates: `open_power_system_data_opsd` (`No`, `Wrong Domain / Source Modality`, `Time-series (Classification)`, Lennart; link data.open-power-system-data.org/time_series/2020-10-06, the same version; not marked `Duplicate`, as that record names no task); `energinet_elspot_day_ahead_prices` (`No`), `epf_day_ahead_electricity_price_benchmark` (`No`). External collections: fev-bench (arXiv 2509.26468).
- Better data: not searched (forecasting run).
- Papers and pages: OPSD data package page; Wiese et al. 2019, "Open Power System Data – Frictionless data for electricity system modelling", Applied Energy (not re-read); fev-bench.
- Metric: fev-bench scores SQL and MASE; none needed for a reject.
- Risks: none (reject).
