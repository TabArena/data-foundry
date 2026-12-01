---
unique_name: weatherbench2_era5_global_grid
name: ERA5 reanalysis and baseline forecasts via WeatherBench 2
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.01614
original_source: Other
year: '2023'
collection_period: 1959-2023
domain: environmental science & climate
problem_type: Regression
original_data_state: Other
source_links:
- https://weatherbench2.readthedocs.io
- https://doi.org/10.24381/cds.adbb2d47
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, `Wrong Domain / Source Modality`, SEL-10, SEL-12): WeatherBench 2 is a benchmark for global medium-range weather forecasting on ERA5 reanalysis, gridded fields (0.25 degrees, 721 x 1440 points, 13 pressure levels, 6-hourly, 1959-2023) as Zarr arrays; the task is future values of the atmospheric state over a 1-10 day horizon, scored by CRPS and RMSE, with no table.
- Source: Rasp et al., "WeatherBench 2: A benchmark for the next generation of data-driven global weather models" (arXiv 2308.15560, JAMES 2024); ERA5 by Hersbach et al. (ECMWF/Copernicus, doi 10.24381/cds.adbb2d47).
- Use case: a weather service issues global forecasts; a field-to-field forecasting task.
- Siblings and duplicates: no record of WeatherBench; ERA5 appears only as a predictor source in `carbonfluxbench_flux_tower_upscaling`, `seasfire_cube_burned_area`, `cy_bench_subnational_crop_yield` and others (grep WeatherBench, ERA5); external collections: WeatherBench 2 cloud buckets.
- Papers and pages: https://weatherbench2.readthedocs.io (overview and data guide read); found through arXiv 2611.01614 (Sonny-ENS, CRPS over 570 variable-lead targets).
- Metric: CRPS (probabilistic) and RMSE in WeatherBench 2; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 8: "Sonny-ENS: demystifying machine-learning ensemble weather forecasting" (https://arxiv.org/abs/2611.01614).
- ERA5 reanalysis and baseline forecasts via WeatherBench 2: Global gridded atmospheric fields (19 variables, many pressure levels), 1979-2018 training, 2019 validation, 2020 and 2022 test; probabilistic medium-range forecasting scored with CRPS over 570 variable-lead targets; access: open; the paper's use: Trains a 68.9M-parameter transformer ensemble on ERA5 1979-2018; on 2022 it beats ECMWF ENS CRPS on 96% of 570 targets (8.3% lower mean CRPS, days 1-10); remarks: Gridded spatio-temporal fields, not a table; global weather forecasting. Listed only for completeness; out of scope as a tabular candidate. No record mentions WeatherBench (a few records cite ERA5 only as a predictor source).
