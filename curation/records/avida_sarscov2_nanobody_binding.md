---
unique_name: avida_sarscov2_nanobody_binding
name: avida_sarscov2_3mer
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
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://huggingface.co/datasets/COGNANO/AVIDa-SARS-CoV-2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, `NLP (Text)`, SEL-12): binding of an alpaca nanobody to 17 spike-antigen labels is predicted from the VHH amino-acid string (plus the antigen's own sequence, concatenated as 3-mer TF-IDF by TabBioMed); the source frames it as data "for Antibody Language Models", the sibling `antigen_avida_hil6` was rejected as NLP data, and the 7,072 columns are the benchmark's own 3-mer encoding of two strings (CLEAN-6).
- Source: Tsuruta et al., "A SARS-CoV-2 Interaction Dataset and VHH Sequence Corpus for Antibody Language Models", NeurIPS 2024 Datasets and Benchmarks (arXiv 2405.18749, 2024-05-29); HuggingFace COGNANO/AVIDa-SARS-CoV-2 (CC BY-NC 4.0): 77,003 labelled VHH-antigen pairs from two alpacas immunised with SARS-CoV-2 spike proteins, 12 spike mutants plus an HCoV-OC43 control (the record counts 13 antigens under 17 labels: bead and cell panning of the same variants), columns `VHH_sequence`, `Ag_label`, `label`, `subject_species`, `subject_name`, `subject_sex`, and `antigen_sequences.csv` (a second table); the official train/test is by alpaca (stated by the record's extraction from the paper, the card does not say). TabBioMed's cut: 26,979 x 7,072 after removing exact train/test pairs and subsampling.
- Why out: the features are two amino-acid strings, a sequence-language task (SEL-12), as the card's and the paper's own title say; the one non-sequence column of the table is the antigen label. As for hTNFa and hIL6, the "clearly better" part of SEL-12 was not measured here; the precedent is the curators' call on `antigen_avida_hil6`.
- Siblings and duplicates: `antigen_avida_hil6` (`No`), `avida_htnfa_nanobody_binding` (this batch, proposed `No`). External collections: TabBioMed (task #9, ROC-AUC).
- Better data: none sought (rejected on modality).
- Metric: the NeurIPS paper's benchmark metric was not read; TabBioMed uses ROC-AUC.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- avida_sarscov2_3mer: binary; 26979 x 7072; domain Proteomics. Binary classification: predict VHH nanobody binding to 13 antigens (12 SARS-CoV-2 spike constructs plus HCoV-OC43 as a control) under 17 antigen labels: Alpha, Beta, Delta and Omicron were screened by both bead panning (purified ectodomain, '_bead') and cell panning (full-length membrane spike, '_cell'), and bead/cell constructs have different antigen sequences. Features: [TF-IDF(VHH 3-mers) | TF-; access: open (CC-BY-NC-4.0); the paper's use: TabBioMed task #9: COGNANO official train/test, which splits by alpaca (Alpaca P train, Alpaca C test); validation (up to 7k samples) is carved from the Alpaca P training set as whole VHH families (CD-HIT identity 0.8 on the VHH core), so ; primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `antigen_avida_hil6` ('No'); remarks: Sequence pairs turned into 3-mer TF-IDF features; split by alpaca (official COGNANO train/test).
