---
unique_name: units_lib_transition_states
name: UniTS-Lib transition states
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
domain: chemistry & material science
problem_type: Other
original_data_state: Other
source_links:
- https://doi.org/10.6084/m9.figshare.31338676
- https://github.com/licheng-xu-echo/UniTS
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/xu_automated_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, `Wrong Domain / Source Modality`, SEL-16, SEL-12): UniTS-Lib holds 4,391 transition-state geometries from DFT optimisation, and the task is to generate the 3D coordinates of a transition state from a 2D reactant graph: computed labels, and a structure out rather than a tabular target.
- Source: Xu et al., "A unified framework for automated transition state generation ...", ChemRxiv 2026 (doi 10.26434/chemrxiv.10001667/v1), published in Nature Communications; data on figshare (10.6084/m9.figshare.31338676: UniTS_Lib.npy, a [3+2] Diels-Alder TS set, Transition1x, model weights).
- Use case: a chemist gets a starting TS geometry for a quantum-chemistry search; the target is a geometry a simulation defines.
- Siblings and duplicates: none (grep UniTS, Transition1x, transition state); external collections: the automatic-baselines suite of arXiv 2610.40700.
- Papers and pages: https://github.com/licheng-xu-echo/UniTS (README read), the figshare record (file list read); found through arXiv 2610.40700 (random 8:1:1, RMSD).
- Metric: RMSD of generated geometries in the source; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- UniTS-Lib transition states: 3D transition-state geometry from a reactant graph; structured output; 4,391 structures; access: open; the paper's use: xu_automated_2026: random 8:1:1; RMSD; DL 1.07; remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data. Output is coordinates, not a scalar.
