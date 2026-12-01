---
unique_name: idp_radius_of_gyration_saxs
name: ALBATROSS Rg data with experimental SAXS test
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
year: '2023'
collection_period: Not applicable (generated)
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://zenodo.org/records/10198621
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/lotthammer_direct_2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the radii of gyration are ensemble averages of coarse-grained simulations ("Sequence/simulation data"), half of the sequences designed with GOOSE, and the input is the sequence alone; only 137 SAXS values are measured.
- Source: Lotthammer, Ginell, Griffith, Emenecker and Holehouse, 'Direct prediction of intrinsically disordered protein conformational properties from sequence', Nature Methods 2024 (ALBATROSS); Zenodo 10.5281/zenodo.10198621 (Nov 2023): training 23,127 synthetic and 19,075 natural IDRs, test 6,037, each with seven simulated ensemble properties (Rg, Re, asphericity, scaling exponent, ...).
- Why out: the labels are simulated (coarse-grained simulations in the paper; the deposit says "designed and simulated"; SEL-16) and the input is a 10-750-residue sequence (SEL-12). The 137 experimental SAXS values the baselines task scores on are far too few for a task of their own.
- Siblings and duplicates: none in curation/records/ (grep radius of gyration, ALBATROSS, SAXS).
- Papers and pages: the ALBATROSS paper; reused in https://arxiv.org/abs/2610.40700, task lotthammer_direct_2024 (train on simulation, test on SAXS).
- Metric: squared Pearson correlation against SAXS Rg (the task README).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- ALBATROSS Rg data with experimental SAXS test: Radius of gyration (A) of intrinsically disordered proteins from sequence; regression; 41,202 simulated training sequences, 137 experimental SAXS test rows; access: open; the paper's use: lotthammer_direct_2024: train on simulation labels, test on SAXS; squared Pearson; DL 0.92; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder. Training labels are simulated; only the 137-row test is measured.
