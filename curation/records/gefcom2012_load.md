---
unique_name: gefcom2012_load
name: GEFCom2012 load forecasting track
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
original_source: Kaggle
year: '2012'
collection_period: Jan 2004 - Jun 2008
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/global-energy-forecasting-competition-2012-load-forecasting
- https://doi.org/10.1016/j.ijforecast.2013.07.001
- https://github.com/Leo-VK/EnFoAV
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): the load track of the Global Energy Forecasting Competition 2012 ("hierarchical load forecasting", Hong, Pinson and Fan 2014) asks for one US utility's hourly load of 20 zones over held-out weeks and the week after the history, from the load history and 11 weather stations' temperatures; future (and gap) values of a few series.
- Source: GEFCom2012 on Kaggle (August-October 2012); Hong, Pinson and Fan, "Global Energy Forecasting Competition 2012", International Journal of Forecasting 30(2):357-363, 2014, which "introduces both tracks of GEFCom2012, hierarchical load forecasting and wind power forecasting" and publishes "the complete data set, including the solution data". As ProEnFo (Wang et al., arXiv 2307.07191, read) describes it: 20 aggregated load series, hourly from 2004-01-01 to 2008-06-30, with 11 temperature series whose "one-to-one correspondence ... with load data has not been clearly defined". fev-bench uses ProEnFo's cut (proenfo_gfc12, 11 series, temperature as known covariate).
- Use case: the utility forecasts zonal and system load for operations and planning; collection: zone x hour, `Samples: Over Time`, `Time: Dated`; type `Panel Data`.
- Split: none (reject).
- Why not SEL-11/TP-10: the forecast week needs a temperature forecast (the organisers held temperatures back: `temperature_solution` covers 2008/6/30 7:00 to 2008/7/7 24:00, blog.drhongtao.com/2016/07/gefcom2012-load-forecasting-data.html); top solutions read past demand (Ben Taieb and Hyndman, IJF 30(2):382-394: "current and past temperatures, and past demand"), so TP-10's second leg fails, though the organisers' vanilla benchmark uses no lagged load. The only same-hour load-from-temperature regression is the backcast of gap weeks, an imputation with no actor at a prediction point. 20 zones of one utility with 11 unmapped weather stations, no population of entities: the `appliances_energy_prediction`, `combined_cycle_power_plant`, `solete_dtu_pv_wind` precedent (`No`), unlike `pasion_horizontal_pv_power_12_sites` (12 sites, estimating output where no irradiance is measured). Zone 21 in the competition is the sum of the 20 zones.
- Siblings and duplicates: no GEFCom record besides this batch's `gefcom2014_load`, `gefcom2017_load` (different utilities and years, PROV-7). External collections: ProEnFo, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Hong, Pinson, Fan 2014; ProEnFo (Wang et al., IJF); fev-bench.
- Metric: WRMSE over zones and the system total (Hong et al. 2014; not re-read); none needed for a reject.
- Risks: none (reject).
