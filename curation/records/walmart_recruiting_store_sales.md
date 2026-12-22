---
unique_name: walmart_recruiting_store_sales
name: Walmart Recruiting - Store Sales Forecasting (Kaggle 2014)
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
year: '2014'
collection_period: Feb 2010 - Oct 2012
domain: business & marketing
required_split:
- Temporal (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/walmart-recruiting-store-sales-forecasting
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `TBD -> 2nd Tier`, priority 2: weekly sales of 45 Walmart stores by department with a 39-week horizon, a forecast by the source's framing (SEL-10); held at 2nd Tier only for consistency with the curator's call on `m5_forecasting_accuracy`, since TP-10 leg 2 fails on the source's own account of the winners.
- Source: Kaggle recruiting competition "Walmart Recruiting - Store Sales Forecasting", 2014 (Walmart). As published (Bojer & Meldgaard 2021, IJF, arXiv 2009.07701, Sec. 6.1 and Table 1): weekly $ sales by department and store, 45 stores and 81 departments, 143 training weeks (2010-02-05 to 2012-10-26 in fev-bench's mirror), 3,331 series, horizon 1-39 weeks; train (Store, Dept, Date, Weekly_Sales, IsHoliday), stores (Type, Size) and features (Temperature, Fuel_Price, MarkDown1-5, CPI, Unemployment, IsHoliday) tables. fev-bench keeps 2,936 complete series with 10 known and 4 static covariates.
- Source's words (Bojer & Meldgaard, Sec. 6.1): "The competition tasked contestants to provide forecasts of Weekly Sales in $ by department and store for a horizon of 1 to 39 weeks"; "top-performing solutions mainly used conventional time series forecasting methods with minor tweaks"; "The exogenous variables available in the competition, including temperature, fuel prices, consumer price index, unemployment, and information on markdowns, did not prove to be useful in creating accurate forecasts ... the top two and the fourth place did not [use them]".
- Why TP-10 (SEL-11) does not rescue it: leg 2 fails as on M5: the winner denoised the store-by-week sales matrix with a truncated SVD and forecast it with STL plus exponential smoothing and ARIMA, i.e. from the series' own past (Sec. 6.1); the third place was a weighted average of last year's two closest weeks. Leg 1 is unmeasured.
- Use case: store planning of department sales around markdown events; fit approximate (a recruiting competition, the actor's decision not named by Walmart); collection: Samples Over Time, Time Dated (weekly), Target Fixed Delay (a week's sales are counted at its end), Entities Recur (store-departments); type Panel Data.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the type is panel data, the use case predicts later weeks of the same store-departments (PAN.when after, PAN.units same units), the store-departments share a calendar (PAN.calendar), and the dated span holds three windows of the 39-week horizon; open: the gap and window size, as on rossmann_store_sales.
- Different in-scope task from the source: none found; every row is a store-department-week and the target exists only as the series' next values.
- Siblings and duplicates: `m5_forecasting_accuracy` (Walmart item-store sales 2011-2016, `TBD -> 2nd Tier`, Andrej, overruling an AI `No`), `rossmann_store_sales` (Yes), `favorita_store_sales` (2nd Tier); "Walmart Recruiting II: Sales in Stormy Weather" (2015, other stores and items, units around weather events) has no record here. External collections: fev-bench (Walmart, W, H=39), Bojer & Meldgaard's review of six Kaggle forecasting competitions.
- Better data: not searched (forecasting run); `m5_forecasting_accuracy` is a larger, newer Walmart sales panel already on record.
- Papers and pages: the competition page; Bojer & Meldgaard 2021 (IJF 37(2):587-603, arXiv 2009.07701); fev-bench (Shchur et al., arXiv 2509.26468, Table 10).
- Metric: WMAE, the mean absolute error with weight 5 on holiday weeks and 1 otherwise (competition Evaluation tab, cited by Bojer & Meldgaard Table 1; Kaggle page not readable from this box, to verify); the leaderboard metric (MET-4); input `IsHoliday`, which ships.
- Risks for /add-dataset: SEL-10 vs SEL-11/TP-10 (leg 2 fails from the source; leg 1 would need the run); MarkDown1-5 exist only from Nov 2011 and are mostly missing before (USE-7, a recording change over time); CPI and Unemployment are published with a delay and revised (Features: Revised Later to check); negative weekly sales (returns); data access through a Kaggle account and the competition rules.
- Priority: gap 0 (business, regression, temporal not thin), use case 0 (recruiting competition, decision not named), source + (Walmart's competition, documented tables, a review paper), shape + (421,570 store-dept-weeks per the review's 143 weeks x 3,331 series, mixed features), risk - (TP-10 leg 2 fails on the source's account).
