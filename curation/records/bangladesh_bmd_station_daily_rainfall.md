---
unique_name: bangladesh_bmd_station_daily_rainfall
name: Historical Rainfall Data in Bangladesh (Bangladesh Meteorological Department station records, Kaggle upload by 'redikod')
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
collections:
- https://arxiv.org/abs/2610.38211
original_source: Kaggle
collection_period: 1948-2014
domain: environmental science & climate
original_data_state: Other
source_links:
- https://www.kaggle.com/datasets/redikod/historical-rainfall-data-in-bangladesh
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10): one daily rainfall series per Bangladesh Meteorological Department station and nothing else; every task on it (next-day rain, next-month total) is a future value of the series from its own lags and the calendar, which the source and the paper that uses it frame as forecasting.
- Source: Kaggle upload by redikod (Yousuf Zaman, a United International University thesis; files dated 2019-09-25, CC0), "Historical Rainfall data of Bangladesh (1970-2016)", data "collected from Bangladesh Meteorological Department"; four files: rainfall_data_bangladesh_1948_to_2014.csv, a modified copy, customized_daily_rainfall_data.csv and data_monthly_rainfall.csv; columns Station, Year, Month, Day and rainfall (the raw file one row per station-month, one column per day; missing days marked `*`, per the run's note).
- Use case: the description's: "predict the rainfall in different season"; the thesis's predictors "were Station, Year, Month and Day"; the paper in `collections` (arXiv 2610.38211, "RainCheck") forecasts next-day wet-day occurrence, next-day amount and next-month totals from rain on the preceding days and calendar features, and finds a station-month climatology that no learner beats by more than 0.8 points under a temporal split.
- Siblings and duplicates: `rain_in_australia` (`Yes`, many weather variables per station-day, a different design); `localised_precipitation_forecasting_in_brazzaville_in_republic_of_congo_using_ai`.
- Better data: not searched (out of scope by task).
- Papers and pages: the Kaggle page and the UIU thesis it links (dspace.uiu.ac.bd/handle/52243/178); arXiv 2610.38211.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 3: "RainCheck: Harnessing Historical Weather Data with Machine Learning for Rainfall Forecasting in Bangladesh" (https://arxiv.org/abs/2610.38211).
- Historical Rainfall Data in Bangladesh (Bangladesh Meteorological Department station records, Kaggle upload by 'redikod'): Station-day rainfall series, 35 BMD stations, 1948-2014; raw file one row per station-month with one column per day. Paper's tasks: next-day rain occurrence (>=1 mm, binary, 31% wet), next-day amount (regression, mm), next-day heavy rain (>=44 mm, binary, 4%), next-month total (regression) and high/low month (binary). 618,650 station-days with a known next-day value; 19,829 station-months; access: open (Kaggle; licence not seen); the paper's use: Features built by the authors (rain on days t-6..t, 3/7/30-day sums, dry spell, day-of-year, training climatology). Random 80/20 vs temporal (train <=1999, test 2005-2014, 5-year gap) vs spatio-temporal (held-out station groups and years). Scored AUC, Brier skill score vs climatology, MAE/RMSE/R2. Headline: under the temporal split gradient boosting reaches BSS 0.074 over climatology for next-day occurrence (AUC ~0.88 vs climatology 0.859); no learner beats climatology on monthly totals; remarks: A univariate time series per station (rainfall only, no other weather variables); any table is a lag-feature construction, i.e. forecasting (SEL-10/11 territory), and the paper shows a seasonal climatology explains most of the skill. Missing days in the raw file are '*' marks that derived copies turn into zeros. Related records only: rain_in_australia (multi-variable station weather, Yes), localised_precipitation_forecasting_in_brazzaville_in_republic_of_congo_using_ai.
