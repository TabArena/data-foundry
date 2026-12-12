---
unique_name: seattle_building_energy_benchmarking
name: 'Seattle building energy benchmarking 2015-2024: electricity, natural gas and steam use per building-year'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 2015-2025
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.seattle.gov/resource/teqw-tu6e.json
- https://catalog.data.gov/dataset/building-energy-benchmarking-data-2015-present
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 3: 38,309 annual energy reports of 3,871 Seattle buildings over 20,000 sq ft (2015-2025) with building characteristics and metered electricity, gas and steam; the benchmarking task (expected energy from a building's attributes) that EnergyStar++ ran on Seattle's data; the NYC sibling was rejected without a stated reason (consistency check below).
- Source: City of Seattle Office of Sustainability and Environment, "Building Energy Benchmarking Data, 2015-Present" (data.seattle.gov teqw-tu6e, created 2024-12-13, public domain), under the Building Energy Benchmarking Program (SMC 22.920): owners of non-residential and multifamily buildings over 20,000 sq ft "track energy performance and annually report". As published (API read 2026-12-02): 3,175-3,712 rows per data year 2015-2025, 38,309 in all, 3,871 buildings; fields: `osebuildingid`, `datayear`, building type, address, coordinates, neighbourhood, council district, `yearbuilt`, floors, number of buildings, gross floor areas (property, buildings, parking, self-reported), EPA property type, largest three use types with areas, `electricity_kwh`/`_kbtu`, `naturalgas_therms`/`_kbtu`, steam use (non-zero in 1,293 rows), and in part of the rows ENERGY STAR score, site and source EUI (with weather-normalised forms), total site energy, GHG emissions and intensity, compliance status and issue, `demolished`.
- Multi-target set: annual electricity, natural gas and steam use of a building-year. The joint distribution matters through fuel substitution (an all-electric building has no gas; steam replaces gas downtown), so the fuel split is constrained; for a benchmark of total energy, per-target prediction (or the sum) suffices.
- Use case: the city, an owner or a programme like ENERGY STAR predicts the energy a building of these attributes should use and compares it with the metered use (Arjunan, Poolla, Miller, "EnergyStar++", Applied Energy 276, 2020, arXiv 1910.14563: models on CBECS 2012, NYC (11,131 buildings) and Seattle (2,073 buildings) disclosure data); fit direct for total energy, approximate for the fuel split. Collection: one report per building and year, dated by `datayear`; buildings recur every year; type `Panel Data`.
- Split: walk [PAN.when] fill in (buildings not reported or new buildings) or predict after (next year's report of the same buildings); open, a use-case question: fill-in by whole buildings gives [L-FILL.whole] (Grouped · `RetrospectiveFillIn`, the building), next year's reports give [PAN.calendar] shared calendar → [L-ORDER.windows] on `datayear`.
- Siblings and duplicates: `nyc_building_energy_and_water_data_disclosure_for_local_law_84_2022_present` (`No`, Lennart, markers `Wrong Domain / Source Modality` and `Time-series (Classification)`, no comment), another city's disclosure data, the same task type (PROV-7, not a duplicate); `cbecs_2018_building_energy_use` (`TBD -> Yes`, EIA's national survey, the ENERGY STAR reference data, the same task on a probability sample); `ashrae_great_energy_predictor_iii` (`Yes`, hourly meters, another task). External collections: none found (re-uploads of single years on Kaggle not checked).
- Better data: none found beyond the siblings (the NYC table is larger, about 11,000 buildings, but rejected; CBECS is a national sample of 6,436 buildings, one year).
- Papers and pages: Arjunan et al. 2020; Seattle's benchmarking analysis reports (seattle.gov, 2016, not read).
- Metric: none found as one criterion (EnergyStar++ reports adjusted R2 and NRMSE side by side); fallback `rmse` on a log scale (zero-inflated fuels, MET-3).
- Risks for /add-dataset: EUI, total site and source energy, GHG emissions and intensity, ENERGY STAR score restate the targets (LEAK-10, drop); weather-normalised forms likewise; gas and steam are zero for many buildings (`Two-Regime Zeros` to check); self-reported areas and use types may be revised across years (`Features: Revised Later` unknown); compliance and error flags (the city's companion set excludes "likely or known errors").
- Priority: gap 0 (environmental 10), use case + (benchmarking, Seattle's data used by EnergyStar++), source + (city open data under an ordinance), shape + (38,309 building-years, mixed features, panel), risk - (target-restating columns and the open NYC precedent).

**Consistency check (AI, 2026-12-02):** the NYC Local Law 84 disclosure data (`nyc_building_energy_and_water_data_disclosure_for_local_law_84_2022_present`) were rejected with `Wrong Domain / Source Modality` and `Time-series (Classification)`, while this record proposes `TBD -> Yes` for the same kind of table from Seattle, and `cbecs_2018_building_energy_use` stands at `TBD -> Yes`. Which way? (a) the NYC reject rested on something this table does not share (no reason is written; both are annual building-year reports with metered fuel use, not series), so this record stays and NYC is reopened; (b) treat Seattle like NYC (`No`); (c) the curator names the fact that sets them apart. Recommended: (a), since the NYC markers do not describe an annual attribute table.
