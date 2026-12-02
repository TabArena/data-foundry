---
unique_name: nyc_tlc_hvfhv_trip_time_fare
name: 'NYC TLC high-volume for-hire (Uber/Lyft) trips: trip time, fare, driver pay, tips'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
original_source: GOV Website
year: '2019'
collection_period: Feb 2019 - Sep 2026
problem_type: Regression
source_links:
- https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_hvfhs.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2: every Uber, Lyft, Via and Juno trip in New York City since February 2019, with request, pickup and drop-off times, zones, trip time, base fare, tips and driver pay, published monthly by the TLC; a real pricing task, but `nyc_taxi_trip_duration` is "Kept as the one NYC-TLC dataset" and other targets on TLC trips were set `Duplicate`, so whether a second fleet with its own targets is a distinct task (PROV-7) or a version (PROV-6) is the curator's call; the multi-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: NYC Taxi and Limousine Commission, trip record data page: "Since 2019 high volume trip records (HVFHV) are reported in a separate (and more detailed) dataset" (Local Law 149 of 2018, in effect 1 February 2019); monthly Parquet files `fhvhv_tripdata_YYYY-MM`, the newest listed September 2026; data dictionary of 18 March 2025. As published: one row per trip (on the order of 20 million a month, not recounted) with `hvfhs_license_num` (HV0002 Juno, HV0003 Uber, HV0004 Via, HV0005 Lyft), dispatching and originating base, `request_datetime`, `on_scene_datetime` (accessible vehicles only), `pickup_datetime`, `dropoff_datetime`, `PULocationID` and `DOLocationID` (TLC taxi zones), `trip_miles`, `trip_time`, `base_passenger_fare`, `tolls`, `bcf`, `sales_tax`, `congestion_surcharge`, `airport_fee`, `tips`, `driver_pay`, shared, WAV and Access-A-Ride flags, `cbd_congestion_fee` (from January 2025).
- Multi-target set: `trip_time`, `base_passenger_fare`, `driver_pay`, `tips`. Fare and driver pay both scale with time and distance and their difference is the platform's take, so the joint distribution matters for a question about that margin; for an upfront fare or an arrival time alone, per-target prediction suffices. Tips are the rider's choice after the trip, a target of another kind.
- Use case: the platform quotes an upfront fare and a trip time at the request, from the zones, the time and the service flags; neither the TLC page nor the dictionary names it (our reading). Fit approximate: zones are coarse, and the route distance known at the request is not in the data (`trip_miles` is the distance driven). Collection: trips over time, each dated by `request_datetime`; the targets exist at drop-off, after a delay that is the trip itself; no rider or driver id; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] trips after the data, dated by `request_datetime`; open: none from the page (one month holds millions of rows, so a definition subsamples).
- Siblings and duplicates: `nyc_taxi_trip_duration` (`Yes`, Kaggle 2016 yellow-cab trips, "Kept as the one NYC-TLC dataset", CC 2026-09-21, Lennart); `nyc_taxi_fare_dataset` and `nyc_taxi_green_dec_2016` (`No`, `Duplicate`: versions of the TLC cab records with fare or tip targets); `nyc_yellow_taxi_dropoff_location` (`No`, `Duplicate`, PROV-6). This record is another TLC series (high-volume for-hire services, not cabs) with targets the cab files do not have (`driver_pay`, the app's base fare); whether that makes a distinct task is the open question. Other trip-time records: `pkdd_15_taxi_trip_time_prediction_ii`, `delivery_eta`, `maps_router_eta`. External collections: none found for the HVFHV files.
- Better data: none found; this is the publisher's maintained series, newest month September 2026.
- Papers and pages: the TLC page (https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) and the HVFHS data dictionary; no paper defining a prediction task on these files was found in this pass.
- Metric: none found (TLC page, data dictionary); the fallback `rmse` per target.
- Risks for /add-dataset: `trip_miles`, `pickup_datetime` and `dropoff_datetime` (trip time), tolls, taxes, surcharges and `airport_fee` are known only after the trip or are functions of the fare (LEAK); `shared_match_flag` is set during the trip; `on_scene_datetime` exists only for WAV trips; NYC open-data terms of use, no licence named.
- Priority: gap 0 (no transport domain in the snapshot; regression and temporal not thin), use case 0 (our reading, not the source's), source + (TLC page and data dictionary), shape + (millions of dated trips, zones, company and flags), risk - (the one-TLC-dataset precedent).
