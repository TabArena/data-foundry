---
unique_name: bng_stock
name: BNG(stock)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- ScoringBench (univariate)
original_source: OpenML
year: '2014'
collection_period: Not applicable (generated)
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/1200
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16, PROV-3): OpenML 1200 is tagged `artificial` and `BNG` by its uploaders (Holmes, Pfahringer, van Rijn, Vanschoren, 2014-11-12): rows sampled from a Bayesian network fitted to `stock` (950 days of ten aerospace stock prices, `No`, `Time-series (Forecasting)`). Precedents: `bng_pwlinear`, `bng_breasttumor`, `bng_echomonths`, `lowbwt` (all BNG copies, `No`, AHDS).
- Source: OpenML 1200, `BNG(stock)`, 59,049 rows x 10 columns (target `company10`), empty description, tags `artificial`, `BNG`; made for the data-stream experiments of van Rijn et al. (2014).
- Use case: none; the sampling also destroys the time order the parent's (rejected) task had.
- Siblings and duplicates: `stock` (`No`, forecasting), `bng_mv` (screened today, `No`), the BNG precedents above; external collections: OpenML BNG suite; ScoringBench (univariate) v4 Table 1.
- Metric: none from the source (not applied; rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as OpenML 1200; a Bayesian-network-generated copy of `stock` (`No`).
