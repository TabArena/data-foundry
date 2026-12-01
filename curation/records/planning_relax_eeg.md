---
unique_name: planning_relax_eeg
name: planning-relax
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Classification)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.13001
original_source: UCI
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.openml.org/d/1490
- https://archive.ics.uci.edu/dataset/230/planning+relax
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Classification)`, `Wrong Domain / Source Modality`, SEL-12): each row is twelve wavelet-packet coefficients cut from an EEG recording of one subject ("classification of two mental stages from recorded EEG signals"), a vectorized signal where EEG models are the tool, as the siblings `eeg_eye_state` and `beed_bangalore_eeg_epilepsy_dataset` (both `No` with these markers); 182 epochs of a single person also leave no population to generalise to.
- Source: Rajen Bhatt, IIT Delhi, UCI Machine Learning Repository (Planning Relax, about 2010; papers of 2004 and 2008); as published: 182 rows x 12 wavelet coefficients, class planning or relax (130 and 52).
- Use case: a brain-computer interface that detects motor imagery; the data is one subject's five sessions on various days, order not recorded; type `Experimental Results`.
- Siblings and duplicates: `eeg_eye_state`, `beed_bangalore_eeg_epilepsy_dataset` (`No`); external collections: OpenML 1490, PMLB.
- Papers and pages: Sahu and Bhatt, NSC 2004; Bhatt and Gopal, Pattern Analysis and Applications 11(1), 2008; arXiv 2611.13001 (OTBench, one 80/20 split, pooled ranks).
- Metric: classification accuracy in the source's papers (habit); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 24: "One Table, Many Queries: Benchmarking Generalist Tabular Models Across Generation, Imputation, and Prediction" (https://arxiv.org/abs/2611.13001).
- planning-relax: planning vs relaxed state, binary, 182 x 12; access: open; the paper's use: OTBench OpenML track: one fixed 80/20 split (stratified for classification), shared by generation, imputation and prediction; prediction scored by task-type metrics, generation by fidelity and utility (train-on-synthetic), imputation by recovery under masking; results reported as pooled ranks, not per dataset; remarks: No record. UCI Planning Relax: EEG-derived wavelet features, one subject; tiny n=182 (signal data turned into features).
