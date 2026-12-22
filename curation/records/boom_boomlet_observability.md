---
unique_name: boom_boomlet_observability
name: BOOM / BOOMLET observability metrics (Datadog, 2025)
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
original_source: Company
year: '2025'
collection_period: Unknown
domain: technology & internet
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://huggingface.co/datasets/Datadog/BOOM
- https://arxiv.org/abs/2505.14766
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): BOOM is Datadog's benchmark "designed for evaluating models on forecasting tasks in complex observability environments", about 350 million points of internal telemetry; fev-bench takes 15 multivariate BOOMLET series (ids 1062, 1209, 1225, 1230, 1282, 1487, 1631, 1676, 1855, 1975, 2187, 285, 619, 772, 963; 21 to 100 metric columns each at 1 minute to 1 hour, up to 16,384 steps) and forecasts them.
- Source: Cohen, Khwaja, ... Talwalkar, Abou-Amal (Datadog), "This Time is Different: An Observability Perspective on Time Series Foundation Models", arXiv 2505.14766 (May 2025): "a large-scale benchmark consisting of 350 million observations across 2,807 real-world time series"; "we source observability data exclusively from Datadog's own telemetry and internal observability metrics". HF card (Datadog/BOOM, apache-2.0): "approximately 350 million time-series points across 32,887 variates", "sourced from an internal Datadog deployment monitoring pre-production systems", no customer data. fev_datasets' boomlet configs carry metric columns (Application Usage, Infrastructure, Database, Networking, ...) and 6 static columns per series.
- Use case: an SRE forecasts metrics for capacity planning and anomaly alerting; collection: metric x timestamp, `Samples: Over Time`, `Time: Dated`; type `Panel Data`.
- Split: none (reject).
- Why not SEL-11/TP-10: every column is a metric series; no per-row record whose target exists apart from the series' future.
- Siblings and duplicates: `bizitobs_l2c` (another fev-bench observability set, screened in another batch); no other BOOM record (grep boom, datadog). External collections: fev-bench, GIFT-Eval-style forecasting suites.
- Better data: not searched (forecasting run).
- Papers and pages: Cohen et al. 2025 (Toto and BOOM); fev-bench.
- Metric: BOOM scores MASE and CRPS (paper; not re-read); none needed for a reject.
- Risks: none (reject).
