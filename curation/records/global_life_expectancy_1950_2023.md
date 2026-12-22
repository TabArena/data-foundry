---
unique_name: global_life_expectancy_1950_2023
name: Global life expectancy 1950-2023 (Kaggle) / Global Life Expectancy Data (1950-2023)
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
original_source: Kaggle
year: '2025'
collection_period: 1543-2023
domain: social science
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/nafayunnoor/global-life-expectancy-data-1950-2023
- https://ourworldindata.org/life-expectancy
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): a re-upload of Our World in Data's period life expectancy at birth, four columns (Entity, Code, Year, life expectancy), one value per country or region and year; nothing to predict it from but the series, and fev-bench forecasts each country's next 5 years.
- Source: Our World in Data, Dattani, Rodés-Guirao, Ritchie, Ortiz-Ospina and Roser (2023), "Life Expectancy" (OWID's chart combines UN World Population Prospects from 1950 with historical estimates before); re-uploaded to Kaggle by nafayunnoor on 2025-01-28 (CC0), which cites OWID (PROV-8: OWID / UN WPP is the first publisher); as published: `Life Expectancy.csv` 21,565 rows (265 entities incl. continents and regions, years 1543-2023, early years only for a few countries) and `Preprocessed_Life_Expectancy.csv` 17,538 rows (237 entities, 1950-2023, the file fev-bench used).
- Use case: a demographer or ministry projects life expectancy; a series forecast. SEL-11/TP-10 do not apply (no features apart from entity and year); no different in-scope task in the source. Collection: samples over time, dated by year, entities recur; values revised with each WPP release; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same units, a shared calendar); open: none for a reject.
- Siblings and duplicates: none among the records (grep "life expectancy"; `county_health_rankings_premature_mortality` is a different, per-county cross-section); external collections: fev-bench (`world_life_expectancy`).
- Better data: not searched (forecasting run).
- Papers and pages: the OWID page; fev-bench (arXiv 2509.26468).
- Metric: none in the source; fev-bench SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
