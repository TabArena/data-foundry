---
unique_name: recruit_restaurant_visitor_forecasting
name: Recruit Restaurant Visitor Forecasting (Kaggle 2018)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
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
year: '2017'
collection_period: Jan 2016 - Apr 2017
domain: business & marketing
required_split:
- Temporal (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/recruit-restaurant-visitor-forecasting
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `TBD -> 2nd Tier`, priority 3: daily visitors of 821 Japanese restaurants over a 1-39 day horizon, a forecast by framing (SEL-10), but the winners were GBDT models on rolling statistics and lagged reservations, which TP-10 leg 2 may allow; to test like `rossmann_store_sales` and `favorita_store_sales`.
- Source: Kaggle featured competition "Recruit Restaurant Visitor Forecasting" (Recruit Holdings; AirREGI / Restaurant Board and Hot Pepper Gourmet), Nov 2017 to Feb 2018. As published (Bojer & Meldgaard 2021, arXiv 2009.07701, Sec. 6.6 and Table 1): daily visits by restaurant, 478 days, 821 restaurants, horizon 1-39 days (test over Golden Week 2017); tables of visits, reservations from both systems (visit and reserve datetimes, reserved visitors), store info (genre, area, latitude, longitude), a store-id map between the two systems, and a holiday calendar. fev-bench keeps 817 series from 2016-07-01 to 2017-04-22 with 4 static covariates (genre, area, latitude, longitude) and drops the reservations.
- Source's words (Bojer & Meldgaard, Sec. 6.6): "The competition tasked contestants to forecast Daily Restaurant Visits by restaurant for a horizon of 1 to 39 days"; the winning ensemble of LightGBM, XGBoost and neural nets: "All of the models used features based on rolling statistics as well as lagged values of restaurant reservations".
- TP-10 (SEL-11): leg 2 may hold: rolling statistics of the visitors up to the forecast origin count as summaries TP-10 allows, and lagged reservations are a feature, not the target; whether any top model used a plain lag of the visitor count is unread (the Kaggle write-ups were not readable from this box). Leg 1 unmeasured.
- Use case: a restaurant planning staff and ingredient purchases from expected visitors, with reservations made so far known; fit direct for the forecast; collection: Samples Over Time, Time Dated (visit date; reservations carry reserve and visit datetimes), Target Fixed Delay (a day's visitors counted that evening), Entities Recur (restaurants); type Panel Data.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the type is panel data, the use case predicts later days of the same restaurants (PAN.when after, PAN.units same units), the restaurants share a calendar (PAN.calendar), and the dated span holds three windows of the 39-day horizon; open: the gap and window size, as on rossmann_store_sales.
- Different in-scope task from the source: a per-day task "visitors given the reservations held at the prediction point, genre and area" is the same panel with a fixed horizon; it stands or falls with TP-10, no separate task.
- Siblings and duplicates: none for this source (`grep` on recruit, restaurant, hot pepper); precedents `rossmann_store_sales` (Yes), `favorita_store_sales` and `m5_forecasting_accuracy` (2nd Tier). External collections: fev-bench (Restaurant, D, H=28), Bojer & Meldgaard's review.
- Better data: not searched (forecasting run).
- Papers and pages: the competition page; Bojer & Meldgaard 2021 (IJF 37(2):587-603); fev-bench (arXiv 2509.26468, Table 10).
- Metric: RMSLE over restaurant-days (Bojer & Meldgaard Table 1; the Kaggle Evaluation tab not readable from this box, to verify); the leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: TP-10 run needed; reservations must be cut at each window's origin (reserve_datetime before the prediction point, LEAK); only part of the restaurants map to Hot Pepper Gourmet ids (join); days with no row are closed days or missing (USE-7); Golden Week in test only once in training; access through a Kaggle account and the competition rules.
- Priority: gap 0, use case + (staffing and purchasing named by the sponsor), source + (Recruit's competition with documented tables), shape + (about 250,000 restaurant-days, reservations, categories), risk - (the forecasting doubt, reservation joins).
