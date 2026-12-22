---
unique_name: rohlik_sales_forecasting_v2
name: Rohlik Sales Forecasting Challenge v2 (Kaggle 2025)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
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
year: '2025'
domain: business & marketing
required_split:
- Temporal (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/rohlik-sales-forecasting-challenge-v2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `TBD -> 2nd Tier`, priority 2: daily sales of about 5,400 product-warehouse pairs of the Czech e-grocer Rohlik with a 14-day horizon and discounts and prices known ahead, the Rossmann/Favorita shape; a forecast by framing (SEL-10) whose TP-10 legs are unread.
- Source: Kaggle community competition "Rohlik Sales Forecasting Challenge v2" (Rohlik Group), 2024-25 (fev-bench cites it as 2025). As published (fev-bench's mirror, config `rohlik_sales_1D`): per product and warehouse a daily `sales` target with `total_orders` (the warehouse's orders, past only), `sell_price_main`, `availability`, `type_0..6_discount` (known ahead), and static product_unique_id, name, L1-L4 category names and warehouse; series of different lengths (one series in the preview: 2022-07-18 to 2023-07-28). fev-bench: 5,390 daily series (H=14) with 1 past, 13 known and 7 static covariates; weekly 5,243 (H=8).
- Source's words: the competition page and its Evaluation tab were not readable from this box (Kaggle renders by script; the API asks for a sign-in); task wording from fev-bench (Table 10, Appendix A.5: "Rohlik (Roh, 2025) store sales forecasting competitions").
- TP-10 (SEL-11): leg 2 unread (no top solution found on the web); discounts and prices known ahead are the features that carried `rossmann_store_sales` through TP-10, so leg 1 is plausible.
- Use case: stocking each product per warehouse for the next two weeks with the planned discounts known; fit direct for a forecast; collection: Samples Over Time, Time Dated, Target Fixed Delay, Entities Recur (product-warehouse pairs); type Panel Data.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the type is panel data, the use case predicts later days of the same product-warehouse pairs (PAN.when after, PAN.units same units), the product-warehouse pairs share a calendar (PAN.calendar), and the dated span holds three windows of the 14-day horizon; open: the gap and window size, as on rossmann_store_sales.
- Different in-scope task from the source: none beyond the panel itself.
- Siblings and duplicates: `rohlik_orders_forecasting` (same sponsor, warehouse order counts, a different task, PROV-7); a first "Rohlik Sales Forecasting Challenge" before v2 has no record (whether v2 replaced it with the same data is to check, PROV-6); precedents `rossmann_store_sales` (Yes), `favorita_store_sales`, `m5_forecasting_accuracy` (2nd Tier). External collections: fev-bench (Rohlik Sales, D and W).
- Better data: not searched (forecasting run).
- Papers and pages: the competition page; fev-bench (arXiv 2509.26468, Table 10).
- Metric: weighted MAE with per-product weights from a shipped test-weights file, by secondary accounts (to verify on the Evaluation tab); leaderboard metric (MET-4); input the weights, which ship for the test products only.
- Risks for /add-dataset: the TP-10 run; `total_orders` is known only in the past (LEAK if used at the horizon); `availability` may be read after the day (check); the v1/v2 relation; several million rows need a window cut; access through a Kaggle account and the competition rules.
- Priority: gap 0, use case 0 (decision not read from the sponsor), source + (the sponsor's competition), shape + (thousands of product-warehouse series, prices, discounts, categories), risk - (forecasting doubt, unread top solutions).
