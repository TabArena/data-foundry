---
unique_name: hydro_dataset_smhi_nordic_snow
name: Hydro-Dataset v1.1 (nordic_tier0_2015_2024.nc / nordic_tier1_2015_2024.nc)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Panel Data
collections:
- https://arxiv.org/abs/2611.10992
original_source: Other
year: '2026'
collection_period: 2015-2024
domain: environmental science & climate
problem_type: Other
original_data_state: Other
source_links:
- https://doi.org/10.5281/zenodo.20287300
- https://github.com/getnetdemil/Hydro-Dataset
- https://opendata.smhi.se
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, SEL-3, SEL-5): an open station-day snow dataset for 582 Swedish stations whose authors define no prediction task and whose only "labels" are formulas of the raw columns.
- Source: Demil, Islam and Oussalah, "Hydro-Dataset: A Multi-Modal Open-Source Pipeline for Nordic Hydrological Research and Foundation Model Benchmarking", arXiv 2611.10992 (Nov 2026); Zenodo 10.5281/zenodo.20287300 (v1.1, CC-BY-4.0, 205.6 MB of NetCDF). As published: about 1.8 million station-days (582 SMHI stations, winters 2015/16-2023/24, 3,135 daily steps); Tier 0 snow depth, air temperature, precipitation, frozen precipitation; Tier 1 adds derived SWE, melt and accumulation rates, rain-on-snow flag, freeze-thaw count and phenology. The abstract calls the derived parameters "benchmark-ready labels for hydrological foundation model training"; the paper trains no model and defines no task (extraction notes: the labels are deterministic functions of the station's own snow depth, temperature and precipitation: a Sturm density model and thresholds).
- Use case: none stated; a model on the raw columns would be a snow-depth forecast (`Time-series (Forecasting)`, SEL-10) or would relearn the derivation formulas (SEL-5, `Trivial`).
- Siblings and duplicates: none (grep SMHI, snow over the records, 2026-12-01); `camels_hydrological_signatures` is a catchment table, other data. Better data: not searched (rejected on the source's own words).
- Metric: none (no task, no model).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 19: "Hydro-Dataset: A Multi-Modal Open-Source Pipeline for Nordic Hydrological Research and Foundation Model Benchmarking" (https://arxiv.org/abs/2611.10992).
- Hydro-Dataset v1.1 (nordic_tier0_2015_2024.nc / nordic_tier1_2015_2024.nc): Station-day panel: 582 SMHI MetObs stations (Sweden), winters 2015/16-2023/24 (1 Oct-30 Apr), 3,135 daily steps, ~1.82M station-days; Tier 0: snow depth, mean air temperature, precipitation, frozen precipitation; Tier 1 adds derived SWE, melt and accumulation rates, degree-day melt factor, rain-on-snow flag, freeze-thaw count, phenology (onset, melt-out, duration, peak day). No target defined by the authors; access: open (CC-BY-4.0 data, MIT code; Zenodo v1.1, 205.6 MB of NetCDF plus two small per-season CSVs); the paper's use: Dataset description only; cross-checks station-derived SWE against ERA5-Land in a Dalarna pilot (2,770 station-days: Pearson r 0.78, bias -262 mm, KGE -0.13). No models trained; remarks: NetCDF time series, not a table; derived parameters are formulas of the raw columns (a model would learn the formula: SEL-trivial risk). The raw SMHI station data are themselves open via the SMHI API. Version 1.2 (AquaNord-SE, +150 FMI stations) is announced. The Dalarna gridded SWE file is a kriged 2.5 km grid (not tabular).
