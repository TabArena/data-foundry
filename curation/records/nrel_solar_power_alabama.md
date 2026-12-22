---
unique_name: nrel_solar_power_alabama
name: Solar power, NREL simulated PV plants in Alabama 2006 (LSTNet, Monash, GIFT-Eval)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: Not applicable (generated; simulates the year 2006)
domain: environmental science & climate
problem_type: Regression
original_data_state: Other
source_links:
- https://www.nlr.gov/grid/solar-power-data
- https://zenodo.org/records/4656144
- https://github.com/laiguokun/multivariate-time-series-data
- https://arxiv.org/abs/1703.07015
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10; `AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the PV output of 137 Alabama plants in 2006, a subset of NREL's Solar Power Data for Integration Studies, which Monash describes as "approximately 6000 simulated time series representing 5-minute solar power and hourly day-ahead forecasts"; NREL's own page (now nlr.gov) calls them "synthetic solar photovoltaic (PV) power plant data points for the United States representing the year 2006", "approximately 6,000 simulated PV plants", the 5-minute data "generated ... using the Sub-Hour Irradiance Algorithm"; LSTNet's "production records" is the reuser's wording. Used only to forecast the series (LSTNet).
- Source: NREL, Solar Power Data for Integration Studies (simulated plants, the year 2006); the Alabama 10-minute cut from Lai et al., LSTNet (SIGIR 2018, arXiv 1703.07015; "solar power production records in the year of 2006, which is sampled every 10 minutes from 137 PV plants in Alabama State"); Monash Zenodo 4656144 (CC BY 4.0). fev-bench: D/W, 137 series.
- Use case: a grid operator forecasting PV output; a series forecast of simulated plants; collection: Samples over time, Time dated, Entities recur (plants); type `Panel Data`.
- Split: leaf [L-ORDER.windows]; not applied (rejected).
- Siblings and duplicates: none of this source (grep nrel.gov, solar power); other PV records (pasion_horizontal_pv_power_12_sites, solete_dtu_pv_wind, inesc_tec_porto_pv_power_nwp_grid, unisolar_la_trobe_pv_generation) hold measured plants with weather; external collections: LSTNet repository, Monash archive, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run); measured PV with weather inputs already has records (above).
- Papers and pages: LSTNet (2018); Godahewa et al., Monash archive (2021).
- Metric: RSE and correlation (LSTNet); habit; not applied (rejected).
- Risks: none (rejected).
