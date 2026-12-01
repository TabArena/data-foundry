---
unique_name: dyna_cardiomyopathy_variants
name: DYNA cardiomyopathy variants
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
- Too Small
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://github.com/zhanglab-aim/DYNA
- https://zenodo.org/records/12116074
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/zhan_disease_2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): pathogenic or benign for 658 ClinVar cardiomyopathy missense variants, from the wild-type and mutant protein windows alone; a protein language model task.
- Source: Zhan, Moore and Zhang, 'A disease-specific language model for variant pathogenicity in cardiac and regulatory genomics', Nature Machine Intelligence 2025 (arXiv May 2024); data https://zenodo.org/records/12116074 and https://github.com/zhanglab-aim/DYNA; as used: `cm_train_data_1024.csv` (440 rows) and `cm_test_data_1024.csv` (218 rows), columns wt_seq, mut_seq, label; the labels from ClinVar.
- Why out: the only inputs are two amino-acid windows (SEL-12, as `instadeep_enzyme_classification_challenge`); the source answers it with a fine-tuned language model (its title: "a disease-specific language model"). Also small: 658 variants in all (`Too Small` is a note, the modality decides).
- Siblings and duplicates: `wild_type_attr_cardiac_amyloidosis` (`No`, a clinical table, another task); `brca1_variant_effect_evo2` (`No`, Wrong Domain), a variant-effect task of the same kind.
- Papers and pages: the DYNA paper; reused in https://arxiv.org/abs/2610.40700, task zhan_disease_2025 (compute-comparison cohort).
- Metric: average precision (AUROC secondary), the task README.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- DYNA cardiomyopathy variants: Pathogenic vs benign from wild-type and mutant protein windows; binary; 440 train / 218 test; access: open; the paper's use: zhan_disease_2025 (compute-comparison cohort only): author split; average precision; related records: `wild_type_attr_cardiac_amyloidosis` ('No'); remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder. Tiny.
