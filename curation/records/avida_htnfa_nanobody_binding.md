---
unique_name: avida_htnfa_nanobody_binding
name: avida_htnfa_onehot / avida_htnfa_3mer / avida_htnfa_esm2
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
- NLP (Text)
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://huggingface.co/datasets/COGNANO/AVIDa-hTNFa
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, `NLP (Text)`, SEL-12): whether a nanobody binds human TNF-alpha is predicted from its amino-acid sequence alone, a sequence-language task, the same pattern as the sibling `antigen_avida_hil6`, which the curators rejected; the three TabBioMed tables are the benchmark's own encodings of that one string (one-hot token IDs, 3-mer TF-IDF, ESM-2 embeddings), which cannot be our features (CLEAN-6).
- Source: COGNANO, AVIDa-hTNFa on HuggingFace (CC BY-NC 4.0; the card names no paper or year): "an antigen-antibody interaction dataset produced from two alpacas immunized with human tumor necrosis factor"; labelled subset 5.58k rows (`VHH_sequence`, `Ag_label`, `label`, `subject_species`, `subject_name`, `subject_sex`), plus `antigen_sequences.csv` and a corpus of 216k unlabelled VHH sequences (221,805 rows in all); how the labels were made is not on the card.
- Why out: the card's one input is the VHH amino-acid string (a single antigen, so `Ag_label` carries nothing); a nanobody-binding classifier from a sequence is a protein language-model task, and the record's three variants are one source (PROV-7: one candidate). The sibling decision `antigen_avida_hil6`: `No`, "NLP task / data". The "modality-specific models are clearly better" part of SEL-12 was not measured on this data; the precedent rests on the curators' call.
- Siblings and duplicates: `antigen_avida_hil6` (`No`), `avida_sarscov2_nanobody_binding` (this batch, same family, proposed `No`). External collections: TabBioMed (tasks #2, #3, #7, ROC-AUC); the TabSTAR suite carries the hIL6 one.
- Better data: none sought (rejected on modality).
- Metric: none found on the card; TabBioMed uses ROC-AUC.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- avida_htnfa_onehot: binary; 5580 x 150; domain Proteomics. Binary classification: predict VHH nanobody binding to hTNFa. Single antigen — antigen features omitted. Features: padded integer AA token IDs of VHH sequence (vocab size 21, 0=PAD); padded/truncated to the maximum training VHH length. Split: CD-HIT families (identity 0.8, coverage 0.8, on the VHH core without the constant leader and His-tag) assigned to train/val/test 70/15/15 by a label-balanced; access: open (CC-BY-NC-4.0); the paper's use: TabBioMed task #2: CD-HIT families (identity 0.8, coverage 0.8, on the VHH core without the constant leader and His-tag) assigned to train/val/test 70/15/15 by a label-balanced local search (partition sizes and val/test positive rates matc; primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `antigen_avida_hil6` ('No'); remarks: Sequence data turned into a table (token IDs). Three TabBioMed tasks share this source with different featurizations (onehot, 3-mer TF-IDF, ESM-2): one candidate.
- avida_htnfa_3mer: binary; 5580 x 5000; domain Proteomics. Binary classification: predict VHH nanobody binding to hTNFa. Single antigen — antigen features omitted. Features: TF-IDF of amino-acid 3-mers on VHH sequence only (vocabulary and IDF fitted on training rows). Split: CD-HIT families (identity 0.8, coverage 0.8, on the VHH core without the constant leader and His-tag) assigned to train/val/test 70/15/15 by a label-balanced local search (partition s; access: open (CC-BY-NC-4.0); the paper's use: TabBioMed task #3: CD-HIT families (identity 0.8, coverage 0.8, on the VHH core without the constant leader and His-tag) assigned to train/val/test 70/15/15 by a label-balanced local search (partition sizes and val/test positive rates matc; primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `antigen_avida_hil6` ('No'); remarks: Same source and rows as avida_htnfa_onehot; features are 3-mer TF-IDF of the VHH sequence (built by the benchmark).
- avida_htnfa_esm2: binary; 5580 x 480; domain Proteomics. Binary classification: predict VHH nanobody binding to hTNFa. Single antigen — antigen features omitted. Features: mean-pooled ESM-2 (esm2_t12_35M_UR50D) embeddings of VHH sequence. Split: CD-HIT families (identity 0.8, coverage 0.8, on the VHH core without the constant leader and His-tag) assigned to train/val/test 70/15/15 by a label-balanced local search (partition sizes and val/test positive r; access: open (CC-BY-NC-4.0); the paper's use: TabBioMed task #7: CD-HIT families (identity 0.8, coverage 0.8, on the VHH core without the constant leader and His-tag) assigned to train/val/test 70/15/15 by a label-balanced local search (partition sizes and val/test positive rates matc; primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `antigen_avida_hil6` ('No'); remarks: Same source and rows as avida_htnfa_onehot; features are ESM-2 (35M) mean-pooled embeddings, model-derived.
