---
unique_name: solarpower_openml_42328
name: SolarPower
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Missing source information
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.13001
original_source: OpenML
year: '2020'
collection_period: Unknown
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/42328
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Missing source information`, PROV-1): OpenML 42328 is an anonymous upload (2020, no creator, no original URL, no paper) whose only account of its origin is "taken from various sources such as data gov and various other websites and ... pre processed"; neither the plant, the place, the period nor the time step can be traced, and a search for the column set finds no upstream. 204 rows x 4 weather inputs and PV output, so `Too Small` would follow too.
- Source: OpenML 42328, uploaded 2020, CC0, no creator; as published: 204 rows, rhumidity, temperature, windspeed, solarirradiance, target pvoutput, no time column.
- Use case: a plant operator estimating PV output from the weather; the unknown site and period leave nothing to check it against.
- Siblings and duplicates: `solar_power_generation_data` (Kaggle anikannal, `No`) and the other PV records are different data; external collections: OpenML only (OTBench).
- Better data: `pasion_horizontal_pv_power_12_sites` (Williams and Wagner, AFIT, Mendeley 2019, 12 sites over 14 months, about 21,000 rows of the weather at the sampling time and PV power; `TBD -> Yes`); SOLETE (DTU, Pombo et al. 2022, 15 months June 2018 to September 2019, meteorology with co-located PV and wind power, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8956918/), no record.
- Papers and pages: arXiv 2611.13001 (OTBench, one 80/20 split, pooled ranks).
- Metric: none found (OpenML page, OTBench); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 24: "One Table, Many Queries: Benchmarking Generalist Tabular Models Across Generation, Imputation, and Prediction" (https://arxiv.org/abs/2611.13001).
- SolarPower: power output, regression, 204 x 4; access: open; the paper's use: OTBench OpenML track: one fixed 80/20 split (stratified for classification), shared by generation, imputation and prediction; prediction scored by task-type metrics, generation by fidelity and utility (train-on-synthetic), imputation by recovery under masking; results reported as pooled ranks, not per dataset; remarks: No record found. OpenML 42328 says only 'taken from data gov and various other websites'; source unclear, tiny n=204. Records solar_power_generation_data (Kaggle anikannal, No) etc. are different data.
