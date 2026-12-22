---
unique_name: gvar_global_var_dataset
name: GVAR quarterly global macro dataset (Mohaddes and Raissi 2024) / GVAR Database 1979Q2-2023Q3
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
- 'Features: Revised Later'
original_source: Other
year: '2024'
collection_period: Apr 1979 - Sep 2023
domain: finance
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.mohaddes.org/gvar
- https://data.mendeley.com/datasets/kfp5fhgkvf/1
- https://doi.org/10.17863/CAM.104755
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): quarterly macro series for 33 economies (log real GDP, inflation, short and long rates, log real exchange rate, log real equity prices) plus oil, agricultural and metal prices, compiled as the input of a global VAR "for analyzing the international macroeconomic transmission of shocks"; fev-bench forecasts the 6 country series 8 quarters ahead with the commodity prices as past covariates.
- Source: Mohaddes and Raissi, "Compilation, Revision and Updating of the Global VAR (GVAR) Database, 1979Q2-2023Q3", University of Cambridge Judge Business School, 2024 (Apollo DOI 10.17863/CAM.104755; data on Mendeley Data kfp5fhgkvf); earlier vintages since the GVAR Toolbox (Smith and Galesi); as published: one sheet per variable (country x quarter) plus a trade-weight matrix; 33 countries x 178 quarters.
- Use case: a macro modeller simulates shock transmission or forecasts a country's GDP and inflation; series modelling, not a fixed predictive task. SEL-11/TP-10 do not apply (every input is a lagged macro series or a commodity price series); no different in-scope task in the source (no per-row records, no target apart from the series). Collection: samples over time, dated by quarter, 33 countries recur, revised vintage by vintage; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same units, a shared calendar); open: none for a reject.
- Siblings and duplicates: none among the records (grep "gvar", "mohaddes"); `fred_qd_quarterly_macro` related (US series overlap in kind); external collections: fev-bench (`gvar`).
- Better data: not searched (forecasting run).
- Papers and pages: the compilation report above; Pesaran, Schuermann and Weiner (2004) GVAR framework; fev-bench (arXiv 2509.26468).
- Metric: none in the source (a database); fev-bench SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
