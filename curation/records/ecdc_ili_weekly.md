---
unique_name: ecdc_ili_weekly
name: ECDC influenza-like illness weekly rates (ERVISS)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Entities: Recur'
- Panel Data
original_source: Github
year: '2023'
collection_period: Unknown
domain: medical & healthcare
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/EU-ECDC/Respiratory_viruses_weekly_data
- https://erviss.org/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): weekly ILI and ARI consultation rates per EU/EEA country, a surveillance series with no covariates; the only task is the next weeks' rate (fev-bench: 25 countries, H=13).
- Source: ECDC, European Respiratory Virus Surveillance Summary (ERVISS), GitHub repository `EU-ECDC/Respiratory_viruses_weekly_data` (EUPL-1.2). As published: `data/ILIARIRates.csv` with columns `survtype, countryname, yearweek, indicator, age, value` (indicator ILIconsultationrate or ARIconsultationrate; age 0-4, 5-14, 15-64, 65+, total), earlier versions as separate dated files in `data/snapshots/` (the main file has no snapshot column); other files on SARI, tests, detections, variants. fev-bench keeps the total ILI rate of 25 countries, 2021-10-10 to 2025-04-13, no covariates (Table 11).
- Source's words (README): "ILI and ARI consultation rates are calculated per 100 000 population, except for Cyprus, Luxembourg, Malta (per 100 consultations) and Finland (per 100 000 consultations)"; "All data are subject to continuous verification and may change based on retrospective updates".
- Why SEL-11 / TP-10 do not apply: there are no features beside country, week and age band; a row is a country-week and its value exists only as the series' next point; no other in-scope task in the release (the other files are further weekly counts of the same surveillance).
- Use case: public-health early warning of the flu season per country; collection: Samples Over Time, Time Dated (ISO week), Target Revised Later (snapshots), Entities Recur (countries); type Panel Data.
- Split: leaf [L-ORDER.windows] by the panel path if it were in scope; moot.
- Siblings and duplicates: none (`grep` on ecdc, erviss, influenza); `ili_external_corrosion_cross_country_pipeline` is unrelated ("ILI" = in-line inspection). External collections: fev-bench (ECDC ILI, W).
- Better data: not searched (forecasting run).
- Papers and pages: the repository and erviss.org; fev-bench (Appendix A.6).
- Metric: none from the source (surveillance release); fev-bench scores SQL/MASE.
- Risks: none for /add-dataset (rejected); the rates differ in unit by country.

Decisive source fact: the file holds only `countryname, yearweek, indicator, age, value`: no feature beyond the series' own key (README note and file header, read 2026-12-22).
