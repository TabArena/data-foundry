---
unique_name: solete_dtu_pv_wind
name: 'SOLETE: solar and wind with meteorology (DTU)'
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
year: '2022'
collection_period: Jun 2018 - Sep 2019
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8956918/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10): SOLETE is one site's 15-month series of meteorology and wind and PV power (1 Hz, averaged to 5-minute and hourly files) that its authors published for forecasting: "The aim of the SOLETE dataset is to support researchers in the meteorological, solar and wind power forecasting fields", "originally developed for one to three days-ahead forecasting of solar and wind power", and the subject area "suitable for time-series forecasting"; future values of a series over a horizon, as `combined_cycle_power_plant` and `appliances_energy_prediction`.
- Source: Pombo, Gehrke and Bindner (DTU), "SOLETE, a 15-month long holistic dataset including: Meteorology, co-located wind and solar PV power from Denmark with various resolutions", Data in Brief 42:108046 (2022, doi 10.1016/j.dib.2022.108046; PMC8956918, read 2026-12-01); data on DTU Data (doi 10.11583/DTU.17040767), code doi 10.11583/DTU.17040626. As published: 1 June 2018 to 1 September 2019 at SYSLAB, Risø (Roskilde, Denmark), an 11 kW Gaia wind turbine and a 10 kW PV array; 10 columns (UTC timestamp, air temperature, relative humidity, wind speed and direction, global horizontal and plane-of-array irradiance, pressure, wind and PV active power); 131,617 five-minute and 10,969 hourly rows.
- Use case: the source's is day-ahead forecasting of PV and wind power ("a self contained example of how to build a physics informed solar power forecaster"); estimating the PV output from the same moment's measured irradiance would be a near-deterministic conversion of one plant, not a task the source states; collection: one site's sensor series, `Samples: Over Time`, `Time: Dated`; type Panel Data (one site's hours).
- Siblings and duplicates: `solarpower_openml_42328` (`No`, PROV-1; the record this was found for); `pasion_horizontal_pv_power_12_sites` (`TBD -> Yes`, 12 sites, the other hit for it). No other SOLETE record (grep SOLETE, PMC8956918, 17040767).
- Better data: found as better data for `solarpower_openml_42328` (no further search round).
- Papers and pages: Pombo et al. 2022 (Data in Brief); the authors' forecasting papers cited there ("Increasing the Accuracy of Hourly Multi-Output Solar Power Forecast with Physics-Informed Machine Learning"; "Benchmarking Physics-Informed Machine Learning-based Short Term PV-Power Forecasting Tools"; "Multi-Horizon Data-Driven Wind Power Forecast: From Nowcast to 2 Days-Ahead").
- Metric: RMSE in the companion forecasting script (per the article); not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `solarpower_openml_42328`: Pombo et al., Data in Brief 2022; June 2018 - September 2019, meteorology with co-located PV and wind power.
