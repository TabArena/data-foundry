---
unique_name: af2bind_binding_residues
name: AF2BIND ligand-binding residues
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2023'
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://github.com/sokrypton/AF2BIND
- https://doi.org/10.5281/zenodo.17646944
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/gazizov_af2bind_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): per-residue ligand-binding labels of about 1,900 PDB proteins whose inputs are the protein's sequence and 3-D backbone; the source solves it with AlphaFold2's pair representation and compares only learned structure and sequence representations, so structure models are the tool and a row has no meaning outside its protein's fold.
- Source: Gazizov, Lian, Goverde, Ovchinnikov and Polizzi, "AF2BIND: Predicting ligand-binding sites using the pair representation of AlphaFold2" (bioRxiv 2023, doi 10.1101/2023.10.15.562410; Nature Methods 2026, doi 10.1038/s41592-026-03011-2); data deposit Zenodo 10.5281/zenodo.17646944 (labels, ten fold assignments, TM weights, AF2 training histories); labels: residues within 5 A of a ligand in PDB complexes.
- As built by automatic-baselines (gazizov_af2bind_2026): one row per residue (about 170,000 training residues per fold) with the amino acid and twelve backbone coordinates; folds hold out proteins by structural similarity (TM score, ECOD/CATH/SCOP/PFAM); metric TM-weighted precision at k (recovery), DL 0.69.
- Siblings and duplicates: none in `curation/records/`.
- Better data: not searched (out of scope by modality).
- Papers and pages: Gazizov et al. 2023/2026; arXiv 2610.40700 (automatic-baselines).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- AF2BIND ligand-binding residues: Per-residue ligand-binding label from sequence and backbone coordinates; binary; ~1,900 labelled proteins; access: open; the paper's use: gazizov_af2bind_2026: author assignments (10 folds); precision@k; DL 0.69; remarks: Protein structure inputs; residue rows grouped by protein.
