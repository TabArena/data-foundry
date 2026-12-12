---
unique_name: delta_ailerons_binarized
name: delta ailerons
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Robotics (RL)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.13001
original_source: Website
collection_period: Unknown
domain: Other
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.openml.org/d/803
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Robotics (RL)`, `Wrong Domain / Source Modality`, SEL-12): the data comes "from the task of controlling the ailerons of a F16 aircraft" (Torgo; Rui Camacho's experiments), a control task solved today with control or reinforcement learning, as the siblings `ailerons` (`No`, `Robotics (RL)`) and `elevators` (`No`, `Wrong Domain / Source Modality`, `Robotics (RL)`) were decided; OpenML 803 further turns the regression target into a class at its mean, a label the source never had (SEL-8).
- Source: Rui Camacho's F16 control experiments, published in Luis Torgo's regression repository (late 1990s; year not stated on the page); as published: 7,129 cases, 5 inputs and the change of the aileron control action; OpenML 803 (uploaded 2014) is the binarized version.
- Use case: none as a prediction; the target is the pilot's control action (a policy to learn).
- Siblings and duplicates: `ailerons` (`No`, the same experiments with absolute targets, 40 inputs), `elevators` (`No`); external collections: OpenML (803 and the regression version), KEEL.
- Papers and pages: Torgo's repository page (above); arXiv 2611.13001 (OTBench OpenML track, one 80/20 split, pooled ranks).
- Metric: none from the source (a regression table without a scored task); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 24: "One Table, Many Queries: Benchmarking Generalist Tabular Models Across Generation, Imputation, and Prediction" (https://arxiv.org/abs/2611.13001).
- delta ailerons: binarized aileron delta, binary, 7,129 x 5; access: open; the paper's use: OTBench OpenML track: one fixed 80/20 split (stratified for classification), shared by generation, imputation and prediction; prediction scored by task-type metrics, generation by fidelity and utility (train-on-synthetic), imputation by recovery under masking; results reported as pooled ranks, not per dataset; related records: `ailerons`, `elevators` (ailerons: No; elevators: No (related Torgo flight-control sets, not the same file)); remarks: No record for delta_ailerons. Simulated F-16 aileron control (Torgo regression collection), binarized version 803.
