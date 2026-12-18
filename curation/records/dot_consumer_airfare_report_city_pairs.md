---
unique_name: dot_consumer_airfare_report_city_pairs
name: 'US DOT Consumer Airfare Report Table 1: average fare per city pair and quarter, 1996-2026'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 1996-2026
domain: business & marketing
problem_type: Regression
source_links:
- https://data.transportation.gov/d/4f3n-jbg2
- https://www.transportation.gov/policy/aviation-policy/competition-data-analysis/research-reports
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> Yes`, priority 2: US DOT's quarterly average fare for the 1,000 largest contiguous-state city-pair markets, 1996-2026 (122,035 rows), with distance, passengers and the largest and lowest-fare carriers; a public-domain panel for pricing a market, with two same-quarter fare columns to drop.
- Source: US DOT Office of the Secretary, Consumer Airfare Report Table 1, on data.transportation.gov (Socrata 4f3n-jbg2), public domain (U.S. Government Works). Built from the DB1B 10% ticket sample. As published (Socrata API, 2026-12-18): 122,035 rows, years 1996-2026; columns year, quarter, citymarketid_1/2, city1, city2, nsmiles, passengers, fare, carrier_lg, large_ms, fare_lg, carrier_low, lf_ms, fare_low, table_1_flag, location fields. Description: "the average market fare ... Average fares are average prices paid by all fare paying passengers."
- Use case: an airport authority or DOT's competition analysts estimate the expected average fare of a city-pair market from distance, traffic and carrier structure (dominant carrier, low-fare share), to spot markets priced above peers; fit approximate (the figures are of the same quarter). Collection: city pair x quarter, dated by year and quarter; pairs recur. Type `Panel Data`.
- Split: walk [PAN.when] predict after it → [PAN.units] the same pairs and new ones → [PAN.calendar] a shared calendar (year, quarter) → Order and windows step → Temporal on the quarter; open: whether the use case is filling in peer markets of the same quarter (then Fill-in, grouped by pair).
- Siblings and duplicates: `atp7d_airline_ticket_prices`, `atp1d_airline_ticket_prices` (forecasting, other task); `bts_t100_domestic_segment` (BTS traffic, `TBD -> Yes`, priority 2; passengers per segment, not fares); `expedia_us_flight_prices_2022` (quotes, other unit). External collections: none found.
- Better data: found as better data for `atp7d_airline_ticket_prices`.
- Papers and pages: the DOT research-reports page; the Domestic Airline Consumer Airfare Report.
- Metric: none found (a statistical release), so the fallback (`rmse` on log fare).
- Risks for /add-dataset: fare_lg and fare_low are fares of the same quarter and market (a same-period leak of the target, LEAK-10: drop); large_ms and lf_ms are same-quarter market shares (inputs only if the use case knows them, USE-3); the panel's lag of the fare is a forecasting reading (SEL-10) to avoid; location columns duplicate the city ids. Fetched by the Socrata API.
- Priority: gap 0, use case 0 (approximate), source + (DOT, public domain), shape + (122k rows, 30 years), risk - (same-quarter fare columns, forecasting drift).
