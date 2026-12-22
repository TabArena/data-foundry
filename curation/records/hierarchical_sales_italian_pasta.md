---
unique_name: hierarchical_sales_italian_pasta
name: Hierarchical sales data of an Italian grocery store (pasta, Mancuso et al. 2021)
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
original_source: Other
year: '2021'
collection_period: Jan 2014 - Dec 2018
domain: business & marketing
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/s8dgbs3rng
- https://archive.ics.uci.edu/dataset/611/hierarchical+sales+data
- https://arxiv.org/abs/2006.00630
- https://huggingface.co/datasets/Salesforce/GiftEval
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10; TP-10 leg 2 fails): daily pasta sales of 118 SKUs in one Italian grocery store, 2014-2018, with a promotion flag, published for hierarchical forecasting; the source's own model reads lagged sales: "As for the number of lagged observations of the aggregate demand, we consider time windows of length w = 30 days", with "a forecasting horizon of one week ahead" scored by MASE (Mancuso et al., Sec. 5).
- Source: Mancuso, Piccialli and Sudoso (University of Rome Tor Vergata), Mendeley Data 2021-03-02 (DOI 10.17632/s8dgbs3rng.1, CC BY-NC 3.0), "118 daily time series representing the quantity of pasta sold from 01/01/2014 to 31/12/2018", "integrated by the information on the presence or the absence of a promotion"; UCI 611 (donated 2021-07-02, DOI 10.17632/njdkntcpc9.1, CC BY 4.0, 1,798 rows x 237 columns: one row per day, a quantity and a promo column per SKU). The hierarchy: store, 4 brands, 42/45/10/21 SKUs. fev-bench: D and W, 118 series, no covariates.
- Use case: the store ordering pasta for next week with planned promotions known; a forecast of each SKU's series. Against the retail-panel precedents: rossmann_store_sales (`Yes`) has 1,115 stores with store attributes, promotions, holidays and competition; this has one store and only the promo flag and calendar beside the series, and the source itself solves it with lag windows (TP-10 leg 2, as m5_forecasting_accuracy's winners); no row-level target independent of the series; collection: Samples over time, Time dated, Entities recur (SKUs); type `Panel Data`.
- Split: leaf [L-ORDER.windows] ([PAN.when] after the panel, [PAN.units] the same SKUs, [PAN.calendar] shared days); not applied (rejected).
- Siblings and duplicates: none (grep mancuso, s8dgbs3rng, 611); m5_forecasting_accuracy (`TBD -> 2nd Tier`), favorita_store_sales (`TBD -> 2nd Tier`), rossmann_store_sales (`Yes`) are the retail precedents; external collections: UCI 611, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Mancuso, Piccialli, Sudoso, "A machine learning approach for forecasting hierarchical time series", Expert Systems with Applications 182:115102 (2021), arXiv 2006.00630.
- Metric: average MASE per level, with SMAPE (Sec. 5); the paper's ranked criterion; inputs: each series' own history (the scaling); not applied (rejected).
- Risks: the two licences differ (Mendeley CC BY-NC 3.0, UCI CC BY 4.0).
