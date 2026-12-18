---
unique_name: expedia_us_flight_prices_2022
name: US one-way flight fare quotes from Expedia, Apr-Oct 2022 (Kaggle dilwong/flightprices)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Kaggle
year: '2022'
collection_period: '2022'
domain: business & marketing
problem_type: Regression
source_links:
- https://www.kaggle.com/datasets/dilwong/flightprices
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> Yes`, priority 2: about 82 million one-way fare quotes scraped from Expedia for 16 large US airports, April to October 2022, with search date, flight date, itinerary and fare; a large dated set for pricing a quote, kept despite the scrape since the uploader documents the collection.
- Source: Kaggle dataset dilwong/flightprices, one file `itineraries.csv` (31.1 GB, created 2022-10-18, from the Kaggle API file list). Description (from the data card as recalled, the page needs JavaScript and was not re-read): each row is a purchasable ticket found on Expedia between 2022-04-16 and 2022-10-05 for a set of 16 major airports; columns include legId, searchDate, flightDate, starting and destination airport, fareBasisCode, travelDuration, elapsedDays, isBasicEconomy, isRefundable, isNonStop, baseFare, totalFare, seatsRemaining, totalTravelDistance and per-segment strings. Licence stated by the main session as CC BY 4.0, not confirmed here.
- PROV-1: passes. The first uploader is identifiable and describes the collection (site, dates, airports); a scrape is a known source, not an anonymous re-upload. Expedia's terms on scraping are a licence risk, not a provenance failure.
- Use case: a traveller's tool or a fare-alert service prices a quote (or decides buy-now versus wait) from route, days to departure, carrier and fare class at search time; fit direct for pricing a quote. Collection: dated by searchDate; the same itinerary (legId) recurs across search dates. Type `Dated Event Log` (each quote a dated observation).
- Split: walk [LOG.meets] cases after the data → Order and windows step (time key searchDate) → Temporal; open: whether one route's quotes on the same day group (Family-key step) and the 1M row budget.
- Siblings and duplicates: `atp1d_airline_ticket_prices`, `atp7d_airline_ticket_prices` (Mulan, forecasting minimum prices, other task); `dot_consumer_airfare_report_city_pairs` (aggregate fares by quarter, other source). No other record of this upload.
- Better data: found as better data for `atp7d_airline_ticket_prices`.
- Papers and pages: Kaggle page; notebooks not read.
- Metric: none found (no competition; Kaggle notebooks report RMSE/MAE as habit), so the fallback (`rmse`, on log fare).
- Risks for /add-dataset: baseFare and totalFare are the same price with and without taxes (LEAK: keep one); seatsRemaining is known at search time (fine); segment fields are pipe-joined strings to parse; 31 GB requires a streamed subsample to the row budget; the Kaggle download needs an API token; licence and Expedia's terms to check.
- Priority: gap 0 (business well covered), use case + (pricing a quote), source 0 (a user's scrape), shape + (82M dated rows), risk - (licence and terms of the scrape, size).
