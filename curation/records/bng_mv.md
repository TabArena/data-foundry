---
unique_name: bng_mv
name: BNG(mv)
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
- https://www.openml.org/d/1213
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16, PROV-3): OpenML 1213 is tagged `artificial` and `BNG` by its uploaders (Holmes, Pfahringer, van Rijn, Vanschoren, 2014-11-12): rows sampled from a Bayesian network fitted to `mv`, which is itself a rule-generated table (`No`, AHDS). Precedents: `bng_pwlinear`, `bng_breasttumor`, `bng_echomonths`, `lowbwt` (all BNG copies, `No`, AHDS).
- Source: OpenML 1213, `BNG(mv)`, 78,732 rows x 11 columns (target `y`), empty description, tags `artificial`, `BNG`; made for the data-stream experiments of van Rijn et al. (2014). The parent `mv` (OpenML 344, Torgo's repository) is defined by an IF-THEN rule set (quoted in the `mv` record).
- Use case: none; generated twice over.
- Siblings and duplicates: `mv` (`No`, AHDS), `bng_stock` (screened today, `No`), the BNG precedents above; external collections: OpenML BNG suite; ScoringBench (univariate) v4 Table 1.
- Metric: none from the source (not applied; rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as OpenML 1213; a Bayesian-network-generated copy of `mv` (`No`, AHDS). ScoringBench's current code drops it as a synthetic resampling of mv, but the v4 results include it.
