---
unique_name: scm1d_supply_chain_prices
name: 'TAC supply chain management: 16 product prices, next day (Mulan scm1d, OpenML copy)'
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
- https://www.openml.org/d/41485
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_mulan_scm1d
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Time-series (Forecasting)`, `AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-10, SEL-16): next-day mean product prices in the TAC SCM 2010 trading-agent game, a simulated market, predicted from lagged prices.
- Evidence: OpenML 41485 (https://www.openml.org/d/41485): "derived from the Trading Agent Competition in Supply Chain Management (TAC SCM) tournament from 2010"; "Each row corresponds to an observation day in the tournament"; "4 time-delayed observations ... (1, 2, 4 and 8 days delayed)"; the target is "the next day mean price".
- Siblings: `scm20d_supply_chain_prices` is the same game logs 20 days ahead (one source, two framings).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_mulan_scm1d`, family `tabular`, source `openml:41485`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 9803 rows, 280 features, 16 targets (LBL, MTLp2, MTLp3, MTLp4, MTLp5, MTLp6, MTLp7, MTLp8 ...); licence: Public (OpenML 'licence' field).
