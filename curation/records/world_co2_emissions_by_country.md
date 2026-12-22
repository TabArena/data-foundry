---
unique_name: world_co2_emissions_by_country
name: CO2 emissions by country (Kaggle) / CO2 Emissions (ulrikthygepedersen)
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
year: '2023'
collection_period: 1960-2019
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/ulrikthygepedersen/co2-emissions-by-country
- https://data.worldbank.org/indicator/EN.ATM.CO2E.KT
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): one CSV of country_code, country_name, year, value (CO2 emissions in kt), 1960-2019, 255 countries and aggregates; the card's subtitle is "Can you forecast CO2 Emissions?" and fev-bench forecasts each country's next 5 years.
- Source: Kaggle upload by Ulrik Thyge Pedersen, 2023-02-28 (`co2_emissions_kt_by_country.csv`, CC BY 4.0); the card says "compiled from various sources, including the UNFCCC and the IEA" without a link; the file name, the ISO3 codes with World Bank aggregates and the 1960-2019 span match the World Bank WDI indicator EN.ATM.CO2E.KT "CO2 emissions (kt)" (pre-2023 vintage, CDIAC-based; since replaced by Climate Watch / EDGAR series) (PROV-8: the upstream is the World Bank, to be confirmed against a WDI vintage); as published: 13,953 rows x 4 columns.
- Use case: a policy analyst projects a country's emissions; a series forecast. SEL-11/TP-10 do not apply (no features apart from country and year); no different in-scope task in the source (one value per country-year, nothing to predict it from). Collection: samples over time, dated by year, countries recur; values revised across WDI vintages; type Panel Data.
- Split: leaf L-ORDER.windows (Panel data, predict after it, the same units, a shared calendar); open: none for a reject.
- Siblings and duplicates: `global_data_on_sustainable_energy_2000_2020` (No, SEL-3 + SEL-10; holds CO2 per capita among 21 indicators), not a duplicate; external collections: fev-bench (`world_co2_emissions`).
- Better data: not searched (forecasting run).
- Papers and pages: the Kaggle card; fev-bench (arXiv 2509.26468).
- Metric: none in the source; fev-bench SQL, MASE extra; not applied (rejected).
- Risks for /add-dataset: none (rejected).
