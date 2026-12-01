---
unique_name: energinet_elspot_day_ahead_prices
name: Elspot Prices (Energinet, Energi Data Service)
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
- https://www.energidataservice.dk/tso-electricity/Elspotprices
original_source: GOV Website
collection_period: Jul 1999 - Sep 2025
domain: industry & manufacturing
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.energidataservice.dk/tso-electricity/Elspotprices
- https://api.energidataservice.dk/dataset/Elspotprices
- https://www.energidataservice.dk/tso-electricity/DayAheadPrices
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10): hourly day-ahead spot prices per Nord Pool price area, a bare price series (time, area, price in DKK and EUR) with no covariates; the only task it holds is forecasting the price.
- Source: Energinet, Energi Data Service, dataset Elspotprices (https://api.energidataservice.dk/dataset/Elspotprices), "Day ahead spotprices in Denmark (DK) and neighbouring countries", hourly from 1999-07-01 to 2025-09-30, discontinued (successor DayAheadPrices at 15-minute resolution); SYSTEM price until 2025-02-07; as published: five columns (HourUTC, HourDK, PriceArea, SpotPriceDKK, SpotPriceEUR).
- Use case: a trader or a flexible consumer forecasts the next day's prices; a series forecast, not a fixed predictive task (SEL-11 does not apply: no inputs other than time and area).
- Siblings and duplicates: `epf_day_ahead_electricity_price_benchmark` (this run, Nord Pool system price 2013-2018 among its five markets, also proposed `No`), `aemo_nem_electricity_price_direction` related only; external collections: none found.
- Papers and pages: the Energi Data Service dataset page and API metadata; no paper.
- Metric: none (a data portal); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 12: "Home" (https://www.energidataservice.dk/tso-electricity/Elspotprices).
- Elspot Prices (Energinet, Energi Data Service): Hourly day-ahead spot prices per price area (DK1, DK2 and neighbours such as DE, NO2, SE3, SE4; SYSTEM until Feb 2025); columns HourUTC, HourDK, PriceArea, SpotPriceDKK, SpotPriceEUR. Regression target: price (forecasting). Start of history not checked (API rate-limited); access: open (public API and CSV download; Energi Data Service terms); the paper's use: No paper; a web page the curator saved; remarks: Pure price time series with no covariates (3 informative columns): forecasting, out of scope unless joined with other Energinet datasets (production, consumption forecasts). Related only: aemo_nem_electricity_price_direction, electricity (Elec2), and item 11 (Nord Pool system price, older).
