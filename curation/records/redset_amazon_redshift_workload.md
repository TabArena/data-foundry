---
unique_name: redset_amazon_redshift_workload
name: 'Redset: Amazon Redshift fleet query workload (van Renen et al. 2024)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
original_source: Company
year: '2024'
collection_period: Mar 2024 - May 2024
domain: technology & internet
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/amazon-science/redset
- https://s3.amazonaws.com/redshift-downloads/redset/provisioned/full.parquet
- https://s3.amazonaws.com/redshift-downloads/redset/serverless/full.parquet
- https://www.amazon.science/publications/why-tpc-is-not-enough-an-analysis-of-the-amazon-redshift-fleet
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers (and the parquet files' footers: row counts, columns, timestamp range), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `TBD -> 2nd Tier`, priority 2: fev-bench forecasts Redset's per-cluster query counts (SEL-10), but Redset itself is a per-query log of 441 million Redshift queries with each query's execution time and plan counts, so a per-query execution-time regression at arrival is an in-scope tabular task on the same source (the problem Amazon's Stage predictor solves inside Redshift); the shipped features are coarse and several are read after execution.
- Source: van Renen, Horn, Pfeil, Vaidya, Dong, Narayanaswamy, Liu, Saxena, Kipf and Kraska, "Why TPC is not enough: An analysis of the Amazon Redshift fleet", VLDB 2024 (PVLDB 17); data on GitHub amazon-science/redset with files on S3 (s3://redshift-downloads/redset), CC BY-NC 4.0. As published: one row per query, 24 columns (instance_id, cluster_size (provisioned only), user_id, database_id, query_id, arrival_timestamp, compile/queue/execution_duration_ms, feature_fingerprint, was_aborted, was_cached, cache_source_query_id, query_type, counts of permanent/external/system tables accessed, read_table_ids, write_table_ids, mbytes_scanned, mbytes_spilled, num_joins, num_scans, num_aggregations); provisioned 433,107,811 rows (200 clusters), serverless 8,244,382 rows (200 instances), from the parquet footers; arrivals 2024-03-01 to 2024-05-30. The README: "Redset is a non-representative biased random sample" chosen by a busy-ness score, released "to aid the development or augmentation of future benchmarks, as well as enabling exploration of ML based techniques, e.g., for workload forecasting."
- Why not SEL-10: fev-bench (redset_5T/15T/1H, 118-138 series) aggregates the log into query counts per cluster and forecasts them, which is out (SEL-10, `Time-series (Forecasting)`); the per-query rows carry a target that exists independent of any series' future (how long this query runs), so the source supports a different task (SEL-8 judges the source, not fev-bench's framing).
- Use case: a warehouse's workload manager predicts a query's execution time when it arrives, to route short queries, admit or queue them (Wu, Marcus, Liu, Kraska et al., "Stage: Query Execution Time Prediction in Amazon Redshift", SIGMOD-Companion 2024, the publisher's own predictor); fit approximate: Redset ships plan counts and table ids, not the plans and cost estimates Stage reads. Collection: `Samples: Over Time`, `Time: Dated` (arrival_timestamp), `Target: Varying Delay` (known when the query ends), `Entities: Recur` (clusters, users, databases, repeated fingerprints); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because a dated event log whose model meets queries arriving after the data ([LOG.meets] → Order and windows step) orders on arrival_timestamp, and three months hold many windows; open: whether the use case is new clusters ([LOG.meets] → Place step, Stage's global model for clusters without history) and how a row cut keeps whole clusters.
- Siblings and duplicates: no other Redset record (grep redset, redshift); `alibaba_pai_2020_job_duration` (`TBD -> Yes`, job duration at submission), `azure_vm_2019_lifetime`, `google_borg_2019_job_outcome` are other cloud traces with other targets (PROV-7). External collections: fev-bench (the forecasting re-cut); Redbench (Krid, Stoian, Kipf 2025) samples workloads from it.
- Better data: none found in a quick look (Snowset, Snowflake 2020, has per-query times too but is a different source and older; not checked further).
- Papers and pages: van Renen et al. VLDB 2024; Wu et al. SIGMOD-Companion 2024 (Stage, arXiv 2403.02286; whether it evaluates on Redset was not checked); Redbench arXiv 2506.12488 and 2511.13059; fev-bench arXiv 2509.26468.
- Metric: none found for execution time on Redset (README, paper abstract); Stage reports absolute and relative errors of predicted execution time (not re-read), so the fallback rmse on a log-scaled target to settle at /add-dataset (MET-5, MET-8); inputs none.
- Risks for /add-dataset: mbytes_scanned, mbytes_spilled, queue_duration_ms, was_aborted and was_cached (with cache_source_query_id) are read during or after execution (LEAK-10); a cached query has near-zero execution time, so cached and aborted queries need a rule (USE-7); feature_fingerprint "will overestimate repetition" (README) and makes a lookup of earlier runs of the same fingerprint the strong baseline (legitimate as an as-of history, TP-11); 441M rows call for a cut by whole clusters and windows; the sample is deliberately biased to busy clusters (Selection bias, noted); licence non-commercial (noted, not a verdict reason). Data fetch: open HTTPS/S3 download, no sign-in (17.7 GB provisioned parquet, 0.3 GB serverless, per-cluster parts).
- Priority: gap 0 (technology & internet, regression and temporal are not thin), use case 0 (actor named by the publisher's Stage paper, fit approximate), source + (VLDB paper, Amazon), shape + (8M to 433M queries, mixed types, temporal and grouped structure), risk - (post-execution columns to drop, cached and aborted queries).
