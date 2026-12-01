---
unique_name: refit_appliance_on_off_nilm
name: REFIT Electrical Load Measurements (Murray, Stankovic, Stankovic 2017)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Classification)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.00920
original_source: Other
year: '2017'
domain: industry & manufacturing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- 'https://doi.org/10.15129/9ab14b0e-19ac-4279-938f-27f643078cec (Strathclyde PURE: REFIT Electrical Load Measurements (Cleaned), CC BY 4.0; resolves)'
- https://doi.org/10.1038/sdata.2016.122 (data descriptor)
- https://github.com/IncognitoGK9/non_intrusive_load_management (paper code, channel map, feature scripts)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Classification)`, `Wrong Domain / Source Modality`, SEL-12): REFIT is a raw signal release, the aggregate power of 20 UK houses and nine appliance channels at 8-second intervals over two years (1.19 billion readings); appliance ON/OFF from the aggregate is non-intrusive load monitoring, a signal-disaggregation task for sequence models, and the rows of the Zotero paper are windows it derives itself, as for `uk_domestic_appliance_level_electricity_uk_dale_dataset` (Lennart, `No`, the same markers).
- Source: Murray, Stankovic and Stankovic, Scientific Data 2017 (doi 10.1038/sdata.2016.122); cleaned data on Strathclyde PURE (doi 10.15129/9ab14b0e-19ac-4279-938f-27f643078cec, CC BY 4.0): one time-stamped CSV per house, aggregate plus nine appliance columns.
- Use case: a utility or a home-energy service infers which appliances run from a smart meter's aggregate signal; the decision runs on a stream, not on a row.
- Siblings and duplicates: `uk_domestic_appliance_level_electricity_uk_dale_dataset` (`No`, `Wrong Domain / Source Modality`, `Time-series (Classification)`, Lennart), the same task on another UK release; external collections: NILMTK loaders.
- Papers and pages: PMC5315495 (abstract read); found through arXiv 2611.00920 (pooled stratified CV and leave-house-out, support-weighted F1; the paper's code at github.com/IncognitoGK9/non_intrusive_load_management).
- Metric: support-weighted F1 in the Zotero paper; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 7: "What matters in classical machine learning for non-intrusive load monitoring? A factorial benchmark on REFIT with validation on unseen houses" (https://arxiv.org/abs/2611.00920).
- REFIT Electrical Load Measurements (Murray, Stankovic, Stankovic 2017): binary ON/OFF of one appliance (fridge, washing machine, dishwasher, kettle, microwave; five tasks) from the house's aggregate power at ~8 s; 20 UK houses, 4.4-7.4M samples per house; paper's tables 0.90-1.14M rows per appliance (60k stratified samples per house), 2 (FS-A) or ~12 (FS-B rolling-window) features; access: open (CC BY 4.0, no registration); the paper's use: Pooled nested 5-fold stratified CV and leave-house-out (5 folds, 3-4 test houses); support-weighted F1. Best pooled configs 0.548 fall to 0.447 on unseen houses; same-protocol CNN 0.50; related records: `uk_domestic_appliance_level_electricity_uk_dale_dataset` (No); remarks: Time series: the tabular rows are windows the paper derives from 8 s power signals (rolling features, labels by power thresholds); not released as a table. Grouped by house (leave-house-out is the natural split). Severe imbalance (kettle 0.6%, microwave 0.4% ON). Data issues: houses 11 and 21 solar-affected, channel-map errors in houses 12/13/15/21 (corrected map in the paper's code). Related record UK-DALE (other dataset, same task family) was rejected as 'Time-series (Classification)'.
