---
unique_name: us_consumption_wilms_croux
name: US consumption categories (Wilms and Croux 2016) / BEA personal consumption expenditures by type of product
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
- 'Target: Revised Later'
- 'Features: Revised Later'
original_source: GOV Website
year: '? (2016)'
collection_period: Jan 1959 - Dec 2024
domain: finance
problem_type: Regression
original_data_state: One Table
source_links:
- https://apps.bea.gov/iTable/?reqid=19&step=3&isuri=1&nipa_table_list=2017&categories=underlying
- https://doi.org/10.1016/j.ijforecast.2016.04.005
- https://arxiv.org/abs/1501.01250
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 31 series of US personal consumption expenditures by product category (clothing and footwear, food, ...) from the BEA's NIPA underlying-detail tables, at monthly, quarterly and yearly frequency; Wilms and Croux used them to forecast consumption growth, and fev-bench forecasts them 12 months / 8 quarters / 5 years ahead.
- Source: U.S. Bureau of Economic Analysis, NIPA underlying detail (iTable, table list 2017, personal consumption expenditures by type of product), continuously revised; the task framing from Wilms and Croux, "Forecasting using sparse cointegration", International Journal of Forecasting 32(4), 1256-1267, 2016 (its abstract names "consumption growth forecasting"; preprint arXiv 1501.01250, titled "Sparse cointegration"); as fev-bench ships it: 31 series x 792 months (1959-01 to 2024-12), 262 quarters, 64 years; no other columns.
- Use case: a forecaster predicts consumption growth per category; the paper's application is "consumption growth forecasting" with sparse cointegration. SEL-11/TP-10 do not apply (no features apart from the series); no different in-scope task in the source (national aggregates, no per-row records). Collection: samples over time, dated, 31 categories recur, revised by BEA's annual and comprehensive updates; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same units, a shared calendar); open: none for a reject.
- Siblings and duplicates: none among the records (grep "wilms", "consumption", "BEA"); `fred_md_monthly_macro` related (contains aggregate real PCE); external collections: fev-bench (`us_consumption_1M`, `_1Q`, `_1Y`).
- Better data: not searched (forecasting run).
- Papers and pages: Wilms and Croux (2016) above; fev-bench (arXiv 2509.26468).
- Metric: the paper reports forecast accuracy (MSFE) against the Johansen method; fev-bench SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected). The record's start link pointed to the fev-bench paper; replaced by the BEA table and the Wilms-Croux DOI.
