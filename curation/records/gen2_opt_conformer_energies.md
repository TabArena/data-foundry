---
unique_name: gen2_opt_conformer_energies
name: Gen2-Opt conformer energies
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://zenodo.org/records/20305751
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/jiang_deep_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): conformer energies computed by quantum chemistry ("Predict quantum-mechanical energies for conformers"), from 3D coordinates; computed labels of a force-field training set.
- Source: Jiang et al., 'Deep residual learning for molecular force fields' (ResFF), Nature Communications 2026 (doi 10.1038/s41467-026-74983-0); Zenodo 10.5281/zenodo.20305751 (May 2026), Gen2-Opt.zip (xyz/hdf5 and DGL graphs); about 247,000 conformers of about 1,017 molecules. The name points to the Open Force Field 'Gen2 Optimization' QCArchive set, computed at B3LYP-D3BJ/DZVP; the deposit does not state the level of theory.
- Why out: the target is a deterministic quantum-chemistry calculation, not a measurement (SEL-16, PROV-3), and the inputs are atomic coordinates (SEL-12).
- Siblings and duplicates: none in curation/records/ (grep conformer, Gen2, ResFF).
- Papers and pages: the ResFF paper; reused in https://arxiv.org/abs/2610.40700, task jiang_deep_2026.
- Metric: MAE in kcal/mol after centring each molecule's predictions and labels (the task README).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Gen2-Opt conformer energies: Conformer energy (kcal/mol) from coordinates and atom-mapped SMILES; regression; ~247,000 conformers of ~1,017 molecules; access: open; the paper's use: jiang_deep_2026: author graph split (102 test molecules); per-molecule centred MAE; DL 1.16; remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data.
