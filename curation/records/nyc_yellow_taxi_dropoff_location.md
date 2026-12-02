---
unique_name: nyc_yellow_taxi_dropoff_location
name: NYC yellow taxi drop-off location (Jan 2016)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- ScoringBench (multivariate)
collection_period: 2016-01
domain: technology & internet
problem_type: Regression
source_links:
- https://arxiv.org/abs/2206.06584
- https://arxiv.org/abs/2501.10533
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_nyc_taxi_dropoff
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Duplicate`, PROV-6): another cut of the NYC TLC yellow-cab trip records, with the drop-off location as a swapped target.
- Evidence: Wang et al. (arXiv 2206.06584, Sec. 3.3): NYC taxi trip records of January 2016, "use the pickup time and location as covariates X to predict drop-off locations Y"; the collection's file is the first 64,999 rows of the January 2016 yellow-trip file (58,471 of them from 1-2 January), so it is not representative either.
- Precedent: `nyc_taxi_trip_duration` is "Kept as the one NYC-TLC dataset" (CC 2026-09-21, Lennart); `nyc_taxi_fare_dataset` and `nyc_taxi_green_dec_2016` (other targets on TLC trips) are `Duplicate`. A curator could still argue destination prediction is a distinct task (PROV-7).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_nyc_taxi_dropoff`, family `tabular`, source `github:Vekteur/multi-output-conformal-regression/data/wang/taxi.csv`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 61286 rows, 6 features, 2 targets (dropoff_loc_lat, dropoff_loc_lonor); licence: MIT (repository LICENSE of the file's repository); no licence stated for the NYC TLC trip data.
