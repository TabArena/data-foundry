---
unique_name: enzgfm_enzyme_kcat
name: EnzGFM kcat dataset
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://zenodo.org/records/19412283
- https://github.com/DeepBxM/EnzGFM
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/wang_enzyme_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: log10 kcat from a substrate SMILES and an enzyme sequence; same input kind as `psichic_pdbbind2020_affinity`, which is kept as `TBD -> 2nd Tier`.
- Split: leaf L-EXP.item (catalogue of measured enzyme-substrate pairs, folds by 40% sequence-identity clusters); open: grouping key and the date of the source databases.
- Source: Wang et al., 'An enzyme-specific protein language model for catalytic property prediction', Nature Communications 2026; Zenodo 10.5281/zenodo.19412283 (Apr 2026, CC BY 4.0, a 3.4 GB archive of weights and data); code https://github.com/DeepBxM/EnzGFM; as used: 27,658 enzyme-substrate pairs, 13,211 sequences, ten folds by 40% sequence identity. The kcat values are most likely compiled from BRENDA and SABIO-RK through the DLKcat/UniKP lineage; the pages read do not say.
- Siblings and duplicates: none in curation/records/ (grep kcat, turnover, BRENDA, SABIO).
- Papers and pages: the EnzGFM paper; reused in https://arxiv.org/abs/2610.40700, task wang_enzyme_2026.
- Metric: R2 on log10 kcat (RMSE, MAE, Pearson, Spearman secondary), the task README.
- Fast reject refuted: a fast reject was proposed under `Wrong Domain / Source Modality`, SEL-12 and refuted by the reject check, because: Inputs are `sequence` and `smiles` (wang_enzyme_2026 README), 27,658 pairs, label log10 kcat: the same input kind as psichic_pdbbind2020_affinity (sequence + SMILES), kept as TBD -> 2nd Tier. SMILES gives tabular descriptors; enzyme sequence can be embedded or featurised. Rejecting it would be inconsistent.
- Risks for /add-dataset: that the sequence cannot be dropped to leave a trivial task (substrate-only baseline against both); the folds by 40% sequence-identity clusters; duplicates and pooled labels with other kcat sets (BRENDA, SABIO-RK, DLKcat); label noise on the log scale; licence (CC BY 4.0).
- Priority: gap +, use case 0, source 0, shape - (sequence input), risk - (SEL-12 open).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- EnzGFM kcat dataset: log10 kcat from enzyme sequence and substrate SMILES; regression; 27,658 pairs, 13,211 sequences; access: open; the paper's use: wang_enzyme_2026: author 10-fold CV; R2; DL 0.207; remarks: Sequence + SMILES inputs; kcat values likely compiled from BRENDA/SABIO-RK (check).
