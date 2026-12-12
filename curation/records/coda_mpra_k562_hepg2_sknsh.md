---
unique_name: coda_mpra_k562_hepg2_sknsh
name: Malinois / CODA MPRA (Gosai et al., Table S2)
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
original_source: Other
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://storage.googleapis.com/tewhey-public-data/CODA_resources/Table_S2__MPRA_dataset.txt
- https://github.com/sjgosai/boda2
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/gosai_machine_2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the input is one 200-nt DNA sequence per row; the table's other columns are ids, the library and the targets, so a sequence model is the tool.
- Source: Gosai, Castro, ... Tewhey, Reilly and Sabeti, 'Machine-guided design of cell-type-targeting cis-regulatory elements', Nature 2024 (bioRxiv 2023); Table S2 (MPRA dataset): 798,064 sequences x 12 columns (IDs, chr, data_project, OL, class, log2FC and lfcSE in K562, HepG2 and SK-N-SH, sequence); header and rows read from the first 3 kB of the file.
- Why out: the only feature is the sequence (SEL-12, as `instadeep_enzyme_classification_challenge`); the source's model, Malinois (https://github.com/sjgosai/boda2), is a CNN on it, and the task generalises over held-out chromosomes (chr7, chr13).
- Siblings and duplicates: `promoter_fragment_mpra_activity` (another MPRA from the same baselines paper, not screened yet); no duplicate.
- Papers and pages: the Nature paper; reused in https://arxiv.org/abs/2610.40700, task gosai_machine_2024.
- Metric: Pearson correlation per cell line, averaged over the three (the baselines task README).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Malinois / CODA MPRA (Gosai et al., Table S2): Regulatory activity in K562, HepG2, SK-N-SH from a 73-200 nt sequence; multi-output regression; 798,064 sequences; access: open; the paper's use: gosai_machine_2024: chromosome split (chr7/13 test); mean Pearson over 3 cells; DL 0.887; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
