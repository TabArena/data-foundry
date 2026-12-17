---
unique_name: pudl_eia861_utility_saidi_up
name: 'Catalyst PUDL: EIA-861 utility reliability, sales, net metering, demand response, AMI, service territory'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://docs.catalyst.coop/pudl/en/latest/data_dictionaries/pudl_db.html
- https://www.eia.gov/electricity/data/eia861/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: Catalyst Cooperative's PUDL cleans EIA Form 861 into about 30 utility-year tables (reliability, sales, service territory, distribution systems, metering, demand response, distributed generation), so a utility's next-year reliability can be modelled from its profile; but "SAIDI rises next year" is a future value of the utility's own series and weather-driven, and no actor is named.
- Source: EIA Form 861, Annual Electric Power Industry Report (first publication, public domain); PUDL data dictionary (read 2026-12-17): 376 PUDL tables, 30 `core_eia861__*` tables (e.g. `yearly_reliability`, `yearly_sales`, `yearly_service_territory`, `yearly_distribution_systems`, `yearly_advanced_metering_infrastructure`, `yearly_demand_response`, `yearly_net_metering_*`, `yearly_distributed_generation_*`, `yearly_operational_data_*`, `yearly_utility_data_*`, `yearly_mergers`, `yearly_short_form`). `core_eia861__yearly_reliability`: Schedules 3B/3C, primary key utility_id_eia + state + report_date + standard, SAIDI/SAIFI/CAIDI with and without major event days, IEEE 1366 or other standard; 26,310 rows x 22 columns (nightly parquet footer read 2026-12-17); `yearly_sales` 413,260 rows; `yearly_service_territory` 294,396 rows. Tables the task needs: about 7 of 30 EIA-861 tables (reliability as target and lag, sales, service territory, distribution systems, AMI, operational data, utility data), each one-to-many per utility-year by state, customer class or county (pivots, not event histories); the history is the utility's earlier years. Entity: the utility-state-year with a reliability report (26,310 rows incl. both standards).
- Use case: state public utility commissions set reliability standards and performance-based rates on SAIDI/SAIFI; the scout's "regulators monitoring reliability" is not named by EIA or PUDL for a prediction. Fit approximate. Collection: annual reports per utility since 2013 for reliability (EIA); type `Panel Data`.
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, same units, shared calendar: windows on the report year); open: few years (2013-2025) for windows after lags; storm years shared by all utilities.
- Siblings and duplicates: `eia860_923_generator_retirement` (`TBD -> 2nd Tier`) is plants and generators (EIA-860/923), another entity and target; `hifld_electric_retail_service_territories` (`TBD -> 2nd Tier`) holds one EIA-861-derived row per territory with retail sales; no EIA-861 reliability record (grep saidi, eia861). External collections: PUDL itself (a processed copy of the EIA data).
- Papers and pages: PUDL data dictionary; EIA-861 page. No ML paper on this target read.
- Metric: none found; fallback `roc_auc` for a binary rise, `rmse` on log SAIDI for a regression (MET-1, MET-8).
- Risks for /add-dataset: a next-year SAIDI (or its rise) is a series value (SEL-10; must pass TP-10 against each utility's naive profile), and with-MED SAIDI is weather-driven (No Signal risk); self-reported with two standards (IEEE vs other), so rows of one utility can change standard; PUDL nightly builds change, so pin a versioned release (Zenodo DOI). Licence/access: EIA data public domain; PUDL CC-BY 4.0; open parquet/SQLite on S3 and Zenodo, no sign-in.
- Priority: gap 0 (industry not thin), use case 0 (none named), source + (EIA and PUDL documentation per table), shape + (7 of 30 tables, thousands of utility-years), risk - (series-like, weather-driven target).
