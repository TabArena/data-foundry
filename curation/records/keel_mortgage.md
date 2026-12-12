---
unique_name: keel_mortgage
name: Mortgage (KEEL regression; Bilkent weekly US economic data, 30-year mortgage rate)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
collections:
- ScoringBench (univariate)
original_source: Other
year: '2000'
collection_period: 1980-01 to 2000-02
domain: finance
problem_type: Regression
original_data_state: One Table
source_links:
- https://sci2s.ugr.es/keel/dataset.php?cod=43
- https://sci2s.ugr.es/keel/dataset/data/regression/mortgage.zip
- http://funapp.cs.bilkent.edu.tr/DataSets/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Duplicate`, PROV-6): the same weekly US economic file as `treasury` (`TBD -> 2nd Tier`, Lennart), with the 30-year mortgage rate as the target instead of the 1-month CD rate: a swapped target on the same rows.
- Source's words: KEEL (https://sci2s.ugr.es/keel/dataset.php?cod=43), from the Bilkent Function Approximation Repository (http://funapp.cs.bilkent.edu.tr/DataSets/): weekly economic data of the USA "from 01/04/1980 to 02/04/2000", 1,049 rows and 15 features, predicting the "30 Year-Conventional Mortgage Rate"; `treasury` holds the same file and period with the "1 Month CD Rate" as target.
- Precedent: PROV-6 names a swapped target as a version; `nyc_taxi_fare_dataset` and `nyc_taxi_green_dec_2016` were set `Duplicate` the same way. If the curator keeps the series as a task, `treasury` is the one record, and its open issue applies here too: the date column is gone, and the rows are a weekly series that needs a temporal split.
- Not the same data as `mortgage` (`Yes`), which is a loan-level credit panel.

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as KEEL `Mortgage` (mortgage.zip).
