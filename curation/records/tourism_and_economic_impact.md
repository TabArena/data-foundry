---
unique_name: tourism_and_economic_impact
name: Tourism and economic impact (Kaggle) / Tourism and Economic Impact Dataset (Global Tourism and Economic Indicators 1999-2023)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Target: Revised Later'
original_source: Kaggle
year: '2024'
collection_period: 1999-2023
domain: business & marketing
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/bushraqurban/tourism-and-economic-impact
- https://data.worldbank.org/indicator/ST.INT.ARVL
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, `No Good Target / Scientific Discovery`; SEL-10, SEL-3): a country-year compilation of World Bank indicators (tourism receipts, arrivals, exports share, departures, expenditures share, GDP, inflation, unemployment) published "to explore the relationship between tourism and economic growth"; its predictive uses are forecasts, and fev-bench forecasts arrivals 5 years ahead.
- Source: Kaggle upload by bushraqurban, 2024-12-22 (`world_tourism_economy_data.csv`, World Bank licence), "sourced from the World Bank's economic and tourism databases" (WDI: ST.INT.ARVL, ST.INT.RCPT.CD, ST.INT.RCPT.XP.ZS, ST.INT.DPRT, ST.INT.TVLX.ZS, NY.GDP.MKTP.CD, FP.CPI.TOTL.ZG, SL.UEM.TOTL.ZS; PROV-8: the World Bank is the first publisher); as published: 6,650 rows (266 countries and aggregates x 1999-2023) x 11 columns; non-missing shares: arrivals 74%, receipts 64%, departures 39%, unemployment 55%.
- Use case: none with an actor and a decision; the card lists "Tourism & Economic Impact Analysis", "Cross-Country Comparison", "Predictive Modeling ... predict the future impact of tourism" and "Economic Forecasting". Check (a): SEL-11/TP-10 do not apply, every covariate is a same-year national aggregate, and forecasting arrivals from them is a macro series forecast. Check (b): a contemporaneous regression (receipts from arrivals and GDP) has no actor and partly reads identities (tourism_exports is receipts as a share of exports; tourism_expenditures appears twice, in USD and as a share of imports), the same reading as the `global_data_on_sustainable_energy_2000_2020` precedent (No, SEL-3 + SEL-10). Collection: samples over time, dated by year, countries recur, WDI values revised across vintages; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same units, a shared calendar); open: none for a reject.
- Siblings and duplicates: `global_data_on_sustainable_energy_2000_2020` (same kind of WDI country-year compilation, rejected); `tanzania_tourism_prediction` unrelated (per-traveller survey rows); external collections: fev-bench (`world_tourism`, target = tourism_arrivals by its first row: AFE 1999 15,309,378).
- Better data: not searched (forecasting run).
- Papers and pages: the Kaggle card; fev-bench (arXiv 2509.26468).
- Metric: none in the source; fev-bench SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
