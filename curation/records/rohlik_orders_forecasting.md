---
unique_name: rohlik_orders_forecasting
name: Rohlik Orders Forecasting Challenge (Kaggle 2024)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Panel Data
original_source: Kaggle
year: '2024'
collection_period: Dec 2020 - Mar 2024
domain: business & marketing
required_split:
- Temporal (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/rohlik-orders-forecasting-challenge
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `TBD -> 2nd Tier`, priority 1: daily order counts of 7 Rohlik warehouses with a 61-day horizon, a series forecast with calendar covariates; kept off a fast `No` only for consistency with the retail precedent (`m5_forecasting_accuracy`, `favorita_store_sales`), and the weakest of the retail sets: 7 units, most covariates known only in the past.
- Source: Kaggle community competition "Rohlik Orders Forecasting Challenge" (Rohlik Group, Czech e-grocer), 2024. As published (fev-bench's mirror, HF `autogluon/fev_datasets`, config `rohlik_orders_1D`): 7 warehouses (Brno_1, Budapest_1, Frankfurt_1, Munich_1, Prague_1-3), daily `orders` from 2020-12-05 to 2024-03-15, with holiday_name, holiday, shutdown, mini_shutdown, shops_closed, winter_school_holidays, school_holidays (known ahead) and blackout, mov_change, frankfurt_shutdown, precipitation, snow, user_activity_1/2 (in train only; fev-bench counts 9 past and 4 known covariates). About 7,300 warehouse-days.
- Source's words: the competition page and its Evaluation tab were not readable from this box (Kaggle renders by script; the API asks for a sign-in), so the task wording is fev-bench's: "Rohlik Orders retail D, H 61" (arXiv 2509.26468, Table 10).
- TP-10 (SEL-11): top solutions not read; with 7 units and weather and user activity known only in training, a model on point-in-time features has little but the calendar; leg 1 doubtful.
- Use case: warehouse staffing and logistics from expected order counts; fit direct for a forecast; collection: Samples Over Time, Time Dated, Target Fixed Delay, Entities Recur (warehouses); type Panel Data.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the type is panel data, the use case predicts later days of the same warehouses (PAN.when after, PAN.units same units), the warehouses share a calendar (PAN.calendar), and the dated span holds three windows of the 61-day horizon; open: the gap and window size, as on rossmann_store_sales.
- Different in-scope task from the source: none; the rows are warehouse-days and the target is the series' next values.
- Siblings and duplicates: `rohlik_sales_forecasting_v2` (same company, product-level sales, its own task, PROV-7); precedents as above. External collections: fev-bench (Rohlik Orders, D and W).
- Better data: not searched (forecasting run).
- Papers and pages: the competition page; fev-bench (Table 10, Appendix A.5).
- Metric: MAPE by secondary accounts (to verify on the Evaluation tab); leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: SEL-10 likely holds (7 series, past-only covariates; `Too Small` in units, TP-9); access through a Kaggle account and the competition rules.
- Priority: gap 0, use case 0 (decision not read from the sponsor), source + (the sponsor's competition), shape 0 (7 units), risk - (forecasting doubt).
