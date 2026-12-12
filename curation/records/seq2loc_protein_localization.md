---
unique_name: seq2loc_protein_localization
name: seq2loc HPA/UniProt training set and HOU test
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
domain: biology & life sciences
problem_type: Other
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/CellProfiling/seq2loc_benchmark
- https://zenodo.org/records/18435290
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/wefers_comprehensive_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): human protein subcellular localization (21 compartments, multilabel, a three-level hierarchy) from the amino-acid sequence alone; the released files hold identifiers, the labels and the `sequence` column, nothing else, and the source benchmarks protein language models; as `protein_location_prediction_challenge` and `deeploc2_fungi_membrane_esm2`, both `No` on the same ground.
- Source: Wefers et al. (CellProfiling, HPA), "A comprehensive benchmark of sequence-based subcellular localization predictors for human proteins", 2026; data on Zenodo 18435290 (2026-01-30): HPA, UniProt and combined training sets (26,436 proteins in the combined set per the Zotero paper) and the HOU test set (3,814 proteins with annotations supported by at least two databases); columns uniprot_id, ensembl_id, level1-level3, sequence.
- Use case: annotate where an uncharacterised human protein localizes from its sequence; the input is a sequence, not a table.
- Siblings and duplicates: `protein_location_prediction_challenge` (`No`, SEL-12), `deeploc2_fungi_membrane_esm2` (`No`, SEL-12); external collections: the automatic-baselines suite of arXiv 2610.40700.
- Papers and pages: https://github.com/CellProfiling/seq2loc_benchmark (README read), https://zenodo.org/records/18435290; found through arXiv 2610.40700 (fixed HOU test, macro AP).
- Metric: macro average precision in the Zotero paper; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- seq2loc HPA/UniProt training set and HOU test: 21 subcellular compartments from protein sequence; multilabel; 26,436 train, 3,814 HOU test; access: open; the paper's use: wefers_comprehensive_2026: fixed HOU test; macro AP; DL 0.428; related records: `protein_location_prediction_challenge`, `deeploc2_fungi_membrane_esm2` ('No'); remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
