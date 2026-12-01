---
unique_name: ires_mrna_classification
name: IRES-LM IRES identification dataset
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://github.com/a96123155/IRES_Prediction_Design
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/chu_programmable_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: IRES or not from an mRNA sequence read by a language model; the task README says the CSV also carries structural and motif features the paper's models do not use, a fixed-rule descriptor route kept in for `huesken_sirna_efficacy`.
- Split: leaf L-FAMILY.key (a sequence catalogue; the folds are the paper's ten stratified folds, sequence homology to check); open: homologous sequences across folds.
- Source: Chu et al., "Programmable RNA translation through deep learning-driven IRES discovery and de novo generation", Nature Machine Intelligence 2026 (doi 10.1038/s42256-026-01213-z); data and code https://github.com/a96123155/IRES_Prediction_Design (GPL-3.0, `Data/v2_dataset_with_unified_stratified_shuffle_train_test_split.csv`). As published: 46,774 sequences (9,172 IRES, 37,602 non-IRES; the README counts 46,674 in the file, the abstract 46,774), label `IRES_class_600`, ten stratified train/test folds, one row per sequence and fold (467,740 rows). The sources of the non-IRES sequences are not named on the repository page (open).
- Siblings and duplicates: no IRES or RNA-sequence record in `curation/records/` or the draft PR records; `fusionai_gene_fusion_ntv2` (`No`, `Wrong Domain / Source Modality`) is the sibling decision for DNA sequence input.
- Better data: none sought (a sequence task has no tabular better data).
- Metric: AUROC (the task README, "Primary Metric: AUROC") and F1 (abstract: "15% improvement in AUC and F1 score"); not needed for the verdict.
- Fast reject refuted: a fast reject was proposed under `Wrong Domain / Source Modality`, SEL-12, a likely No and refuted by the reject check, because: The task README says the CSV 'also carries structural and motif features the paper's models do not use': a fixed-rule descriptor route, which the precedent line (huesken_sirna_efficacy) keeps in; no measured gap between IRES-LM and tabular models is cited (https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/chu_programmable_2026).
- Risks for /add-dataset: which structure and motif columns ship and that they are computed from the sequence; the paper's baselines against IRES-LM; homologous sequences across folds (LEAK-17, LEAK-19); the sources of the non-IRES sequences; move to `No` (SEL-12) if a clear gap to tabular models is shown.
- Priority: gap +, use case +, source 0, shape 0 (46,774 sequences), risk - (SEL-12).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- IRES-LM IRES identification dataset: IRES vs non-IRES from an mRNA sequence; binary; 46,774 sequences (9,172 IRES); access: open; the paper's use: chu_programmable_2026 (compute-comparison cohort only): author stratified 10 folds; AUROC/F1; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder. The CSV also carries structure/motif features the paper's model does not use.
