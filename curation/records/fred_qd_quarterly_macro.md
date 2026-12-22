---
unique_name: fred_qd_quarterly_macro
name: FRED-QD quarterly macroeconomic database (McCracken and Ng 2020)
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
year: '2020'
collection_period: Jan 1959 - Jun 2025
domain: finance
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.stlouisfed.org/research/economists/mccracken/fred-databases
- https://doi.org/10.20955/wp.2020.005
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): one row per quarter of about 245 US macroeconomic series, the quarterly counterpart of FRED-MD; published for "big data" macro research and factor forecasting, and fev-bench forecasts the next 8 quarters (3 CEE targets with 4 past covariates; 51 targets in the macro task).
- Source: McCracken and Ng, "FRED-QD: A Quarterly Database for Macroeconomic Research", St. Louis Fed working paper 2020-005; vintages from 2018-05 on the St. Louis Fed page; as published: one CSV per vintage, about 245 columns plus factor and transformation-code rows, quarters from 1959Q1; fev-bench used the 2025-08 vintage (266 quarters, 1959Q1 to 2025Q2).
- Use case: as FRED-MD, a forecaster predicts GDP, inflation or rates by quarter; SEL-11/TP-10 do not apply (one entity, inputs are lagged series); no different in-scope task in the source (no per-row records; a recession label would come from outside). Collection: samples over time, dated by quarter, revised across vintages; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same unit, a shared calendar); open: none for a reject.
- Siblings and duplicates: `fred_md_monthly_macro` (this run, monthly twin; overlapping series at another frequency, not a row duplicate); external collections: fev-bench (`fred_qd_2025/cee`, `fred_qd_2025/macro`).
- Better data: not searched (forecasting run).
- Papers and pages: the working paper above; fev-bench (arXiv 2509.26468).
- Metric: none in the source (a database); fev-bench SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
