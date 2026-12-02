---
unique_name: scm20d_supply_chain_prices
name: 'TAC supply chain management: 16 product prices, 20 days ahead (Mulan scm20d, OpenML copy)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
collections:
- ScoringBench (multivariate)
collection_period: Not applicable (simulated)
domain: business & marketing
problem_type: Regression
source_links:
- https://www.openml.org/d/41486
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_mulan_scm20d
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Time-series (Forecasting)`, `AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-10, SEL-16): the same TAC SCM 2010 game logs as `scm1d_supply_chain_prices`, mean prices 20 days ahead.
- Evidence: OpenML 41486 (https://www.openml.org/d/41486): the same description, with the target "mean price for 20-days in the future (SCM20D)".
- Siblings: `scm1d_supply_chain_prices` (same logs, 1 day ahead).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_mulan_scm20d`, family `tabular`, source `openml:41486`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 8966 rows, 61 features, 16 targets (LBL, MTLp2A, MTLp3A, MTLp4A, MTLp5A, MTLp6A, MTLp7A, MTLp8A ...); licence: Public (OpenML 'licence' field).
