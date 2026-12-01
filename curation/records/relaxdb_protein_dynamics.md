---
unique_name: relaxdb_protein_dynamics
name: RelaxDB and mBMRB (Dyna-1)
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
original_source: Other
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://huggingface.co/datasets/gelnesr/RelaxDB
- https://github.com/WaymentSteeleLab/Dyna-1
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/wayment_steele_learning_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): each row is a protein (amino-acid sequence and a PDB structure) with a label per residue, a structure-and-language-model task with no table of features.
- Source: Wayment-Steele et al., "Learning millisecond protein dynamics from what is missing in NMR spectra" (Dyna-1), Nature 2026 (doi 10.1038/s41586-026-10989-4); data on Hugging Face gelnesr/RelaxDB (257 MB of structures) and github.com/WaymentSteeleLab/Dyna-1. As published: 2,726 training mBMRB entries (labels: missing backbone NMR assignments) and 133 curated RelaxDB proteins (independently measured microsecond-to-millisecond exchange), per-residue binary labels.
- Why out: the README: sequences with per-residue labels and 3D structures; the model is an ESM-3 sequence-plus-structure network. A per-residue table would be our own construction from sequence neighbours (SEL-12); the training label is a proxy (missing assignments) for the scored one.
- Use case: a structural biologist flags residues likely to move on the microsecond-to-millisecond scale before measuring relaxation dispersion; fit approximate (training proxy differs from the evaluation target); collection: curated NMR entries, no row date; type Expanding Science Catalogue (BMRB grows).
- Siblings and duplicates: no NMR or protein-dynamics record in curation/records/ (grep nmr, relax, dynamics; `planning_relax_eeg` is unrelated). External collections: none.
- Better data: not searched (the modality, not the size, is the issue).
- Papers and pages: Wayment-Steele et al. 2026; the benchmark task `wayment_steele_learning_2026` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: AUROC per protein on RelaxDB (Figures 4a-iii and 4b), Dyna-1 0.66; defined with evaluation masks in the authors' code.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- RelaxDB and mBMRB (Dyna-1): Per-residue conformational exchange from sequence and structure; binary per residue; 2,726 train, 133 test proteins; access: open; the paper's use: wayment_steele_learning_2026: author split; AUROC; DL 0.66; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
