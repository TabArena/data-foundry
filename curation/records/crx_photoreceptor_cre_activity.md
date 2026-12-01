---
unique_name: crx_photoreceptor_cre_activity
name: CRX MPRA active-learning library
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2023'
collection_period: Unknown
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/barakcohenlab/CRX-Active-Learning
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/friedman_active_2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): each row is one 164-bp DNA sequence and its MPRA activity class; the source's models take the one-hot sequence ("a batch of one-hot encoded 164-bp DNA").
- Source: Friedman, Ramu, Lichtarge, ... White and Cohen, Cell Systems 2025 (doi 10.1016/j.cels.2024.12.004; bioRxiv 2023.08.21.554146); data and code in https://github.com/barakcohenlab/CRX-Active-Learning (`Data/`: activity scores per sequence, round assignments, barcode counts, FASTA); about 95,000 training sequences over active-learning rounds and 1,723 genomic test sequences (baselines task README).
- Why out: the sequence is the only input (SEL-12, as `instadeep_enzyme_classification_challenge`); the source's classifiers are CNNs on it.
- Siblings and duplicates: `coda_mpra_k562_hepg2_sknsh`, `promoter_fragment_mpra_activity` (MPRAs from the same baselines paper); no duplicate.
- Papers and pages: the Cell Systems paper; Friedman et al., eLife 2021 (doi 10.7554/eLife.67403), the earlier library; reused in https://arxiv.org/abs/2610.40700, task friedman_active_2025.
- Metric: weighted F1 over the four classes (the baselines task README).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- CRX MPRA active-learning library: Activity class (silencer / inactive / weak / strong enhancer) of a 164-bp sequence; multiclass; 94,986 training rows, 1,723 genomic test rows; access: open; the paper's use: friedman_active_2025: round-wise CV, genomic test; weighted F1; DL 0.455; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
