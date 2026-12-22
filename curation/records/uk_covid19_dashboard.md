---
unique_name: uk_covid19_dashboard
name: GOV.UK COVID-19 Dashboard Data (Kaggle SQLite copy, happyadam73) / UK coronavirus dashboard (UKHSA, decommissioned)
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
original_source: GOV Website
year: '2020'
collection_period: Jan 2020 - Feb 2022
domain: medical & healthcare
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/datasets/happyadam73/uk-covid19-dashboard-data-sqlite-compressed
- https://github.com/happyadam73/c19-notebooks
- '# the original dashboard (coronavirus.data.gov.uk) is decommissioned; UKHSA keeps an archive download'
- https://ukhsa-dashboard.data.gov.uk/covid-19-archive-data-download
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): daily COVID-19 cases, deaths and admissions per UK nation and local authority, an aggregate surveillance series; fev-bench forecasts the next 28 days (nations, UTLAs).
- Source: the UK government coronavirus dashboard (coronavirus.data.gov.uk, PHE then UKHSA, 2020 to its decommissioning in 2023); the Kaggle upload by `happyadam73` (licence CC BY-NC 4.0) is an SQLite database of 9 tables pulled through the dashboard's API, "Currently this data runs up to 25 February 2022" (Kaggle metadata, read 2026-12-22): daily metrics per LTLA, UTLA, region, NHS region and nation (new and cumulative cases by publish and specimen date, rates, deaths, admissions, vaccinations), cases by age and gender. fev-bench: nations (4 series, 3 targets, 5 past covariates) and 214 UTLAs (1 target), 2020-01-30 / 2020-03-04 to 2022-02-24.
- Source's words (Kaggle description): "This Sqlite database contains data publicly available from GOV.UK and can be found here: https://coronavirus.data.gov.uk/ ... this Sqlite database contains a number of tables which includes all the data imported via the API"; "As of 31st January 2022, publish date based cases include all episodes but historic data has not been updated".
- Why SEL-11 / TP-10 do not apply: every table is an area-day count of the epidemic; the covariates (tests, admissions, deaths) are further series of the same areas known only up to the forecast origin; no per-person or per-event rows and no target independent of the series' future.
- Use case: public-health planning of hospital capacity; collection: Samples Over Time, Time Dated, Target Revised Later (specimen-date counts filled in later; the publish-date redefinition of Jan 2022), Entities Recur (areas); type Panel Data.
- Split: moot.
- Siblings and duplicates: no record of the dashboard (`grep` on coronavirus.data.gov, ukhsa, happyadam73); the other COVID records (`curial_covid_ed_triage`, `sirio_libanes_covid_icu`, ...) are patient-level, other tasks. External collections: fev-bench (UK COVID, 6 tasks).
- Better data: not searched (forecasting run); the UKHSA archive is the first publication (PROV-8) if ever needed.
- Papers and pages: the Kaggle page and its notebook repo; the UKHSA archive page; fev-bench (Appendix A.6).
- Metric: none from the source.
- Risks: none for /add-dataset (rejected).

Decisive source fact: the release is area-by-day counts only (Kaggle data dictionary: tables `c19dashboard_uk__{ltla,utla,region,nhsregion,national,summary}_daily_metrics` keyed by area and date, plus national cases by age and gender).
