---
unique_name: ptmatlas_phosphorylation_sites
name: DeepMVP PTMAtlas phosphorylation (S/T)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Website
year: '2025'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- http://deepmvp.ptmax.org
- https://github.com/bzhanglab/DeepMVP
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/wen_deepmvp_2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the input is a 59-residue peptide window around a serine or threonine, a protein-sequence task for CNN/GRU or language models, with no feature table.
- Source: Wen et al., "DeepMVP: deep learning models trained on high-quality data accurately predict PTM sites and variant-induced alterations", Nature Methods 2025 (doi 10.1038/s41592-025-02797-x); data from the portal deepmvp.ptmax.org, code github.com/bzhanglab/DeepMVP. As published: per-PTM train and test TSVs; for phosphorylation[ST] 606,554 training and 36,154 test peptide windows with a binary label, drawn from PTMAtlas (reprocessed public mass-spectrometry data).
- Why out: the README: one peptide string per row; features come from a sequence encoder (SEL-12). The negatives are non-modified S/T residues of observed proteins, so labels also depend on what was detected.
- Use case: a proteomics researcher decides which S/T sites to follow up as phosphorylated, or which variants disrupt a site; fit approximate; collection: public MS datasets reprocessed once, no row date; type Expanding Science Catalogue.
- Siblings and duplicates: `cptac_protein_phosphosite_from_rna` (CPTAC phospho-levels from RNA, a different task and input); no PTM site record (grep phospho, ptm). External collections: none.
- Better data: not searched (the modality, not the size, is the issue).
- Papers and pages: Wen et al. 2025; the benchmark task `wen_deepmvp_2025` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: AUROC on the author test split (the DeepMVP phosphorylation model 0.95).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- DeepMVP PTMAtlas phosphorylation (S/T): Phosphorylation site from a peptide window; binary; 606,554 train / 36,154 test; access: open; the paper's use: wen_deepmvp_2025: author split; AUROC; DL 0.95; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
