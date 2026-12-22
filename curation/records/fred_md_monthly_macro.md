---
unique_name: fred_md_monthly_macro
name: FRED-MD monthly macroeconomic database (McCracken and Ng 2016)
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
year: '2015'
collection_period: Jan 1959 - Jun 2025
domain: finance
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.stlouisfed.org/research/economists/mccracken/fred-databases
- https://doi.org/10.20955/wp.2015.012
- https://doi.org/10.1080/07350015.2015.1086655
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): one row per month of about 126 US macroeconomic series (output, labour, housing, money, rates, prices, stock market); the publisher's stated use is factor-model forecasting of macro series, and fev-bench forecasts the next 12 months (3 CEE targets with 4 past covariates; 51 targets in the macro task).
- Source: McCracken and Ng, "FRED-MD: A Monthly Database for Macroeconomic Research", St. Louis Fed working paper 2015-012 (JBES 34(4), 2016); maintained by the St. Louis Fed with monthly vintages (1999-08 onward); as published: one CSV per vintage, about 126 columns plus a transformation-code row, months from 1959-01; fev-bench used the 2025-08 vintage (798 months, 1959-01 to 2025-06).
- Use case: a central bank or forecaster predicts inflation, payrolls or the policy rate; the page: "FRED-MD and FRED-QD are large macroeconomic databases designed for the empirical analysis of 'big data'", factors "useful for forecasting a wide range of macroeconomic series". SEL-11/TP-10 do not apply: one entity (the US), every input is a lagged macro series, no fixed predictive task on point-in-time features. A different in-scope task (b): a recession classifier on these indicators would take its label from NBER dating, outside the source, and is still a forecast/nowcast of one country's series (about 800 rows, one unit): not proposed. Collection: samples over time, dated by month, series revised across vintages (target and features revised later); type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same unit, a shared calendar); open: none for a reject.
- Siblings and duplicates: `fred_qd_quarterly_macro` (this run, the quarterly twin, about 245 series, not the same rows); `us_consumption_wilms_croux` related (PCE also enters FRED-MD); external collections: fev-bench (`fred_md_2025/cee`, `fred_md_2025/macro`).
- Better data: not searched (forecasting run).
- Papers and pages: the working paper above; Stock-Watson-style factor forecasting literature; fev-bench (arXiv 2509.26468).
- Metric: none in the source (a database); fev-bench scores SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
