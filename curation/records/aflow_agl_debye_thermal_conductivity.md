---
unique_name: aflow_agl_debye_thermal_conductivity
name: 'Transition-metal compounds (AFLOW-AGL): Debye temperature and lattice thermal conductivity'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- Multi-target
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
collections:
- ScoringBench (multivariate)
collection_period: Not applicable (computed)
domain: chemistry & material science
problem_type: Regression
source_links:
- https://zenodo.org/records/24439966
- https://doi.org/10.5281/zenodo.24439966
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_property/dataset_aflow_agl_debye_thermal_conductivity
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): every column is an AFLOW-AGL value, a quasi-harmonic Debye model computed from DFT; the targets are near-formula functions of the shipped features (Debye temperature from bulk modulus and density, the Slack conductivity from Debye temperature, Grüneisen parameter, mass and volume), so SEL-5 points the same way.
- Evidence: the Zenodo page (https://zenodo.org/records/24439966) names no database, but its file has an `ENTRY` column of AFLOW ids. One id, `AgAlO2 [1cfcc183e65d14c9]`, queried in AFLUX (https://aflow.org/API/aflux/), returns agl_debye 397.0, agl_thermal_conductivity_300K 2.401, agl_bulk_modulus_static_300K 120.0, agl_gruneisen 2.026: the row's values exactly.
- Siblings: no AFLOW, AGL or Debye record; `systematically_verified_thermoelectric_zt` is measured thermal transport, another task. Computed-property precedents: `jarvis_dft_3d_properties`, `qm9`, `oqmd` (`No`, AHDS).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_aflow_agl_debye_thermal_conductivity`, family `multi_property`, source `zenodo:24439966`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 981 rows, 5 features, 2 targets (AGL Debye temperature (K), AGL thermal conductivity (300 K) (W m-1 K-1)); licence: CC BY 4.0.
