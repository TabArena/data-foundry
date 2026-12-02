---
unique_name: puma8nh_binarized
name: puma8NH
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.13001
- ScoringBench (univariate)
original_source: Website
collection_period: Not applicable (generated)
domain: Other
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.openml.org/d/816
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): puma8NH is one of the DELVE pumadyn tables "synthetically generated from a realistic simulation of the dynamics of a Unimation Puma 560 robot arm", with its inputs, non-linearity and noise set by design; OpenML 816 further binarizes the simulated acceleration at its mean (SEL-8). The 32-input sibling `puma32h` is `No` (`AHDS`), and `pumadyn32nh` and `kin8nm` are `No` as its variants.
- Source: DELVE (University of Toronto, about 1996), via Torgo's repository; as published: 8,192 cases (4,500 + 3,692), 8 inputs (angular positions, velocities, torques), target the angular acceleration of one link.
- Use case: none; the family was built to span a design cube for method comparison.
- Siblings and duplicates: `puma32h` (`No`, AHDS), `pumadyn32nh` (`No`, Duplicate of puma32h), `kin8nm` (`No`); external collections: DELVE, OpenML 816 and the regression version, PMLB.
- Papers and pages: Torgo's page (above); arXiv 2611.13001 (OTBench, one 80/20 split, pooled ranks).
- Metric: none from the source (DELVE's squared-error comparisons on a regression target); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 24: "One Table, Many Queries: Benchmarking Generalist Tabular Models Across Generation, Imputation, and Prediction" (https://arxiv.org/abs/2611.13001).
- puma8NH: binarized angular acceleration, binary, 8,192 x 8; access: open; the paper's use: OTBench OpenML track: one fixed 80/20 split (stratified for classification), shared by generation, imputation and prediction; prediction scored by task-type metrics, generation by fidelity and utility (train-on-synthetic), imputation by recovery under masking; results reported as pooled ranks, not per dataset; related records: `puma32h`, `pumadyn32nh` (puma32h: No; pumadyn32nh: No (related 32-input variants, not the same)); remarks: No record for the 8-input variant. DELVE pumadyn robot-arm simulation (synthetic), binarized version 816.
