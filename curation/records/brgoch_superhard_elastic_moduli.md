---
unique_name: brgoch_superhard_elastic_moduli
name: Brgoch superhard training set (DFT bulk and shear modulus)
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
- https://figshare.com/articles/dataset/Brgoch_Superhard_Materials_Training_Data/7427879
- https://doi.org/10.1021/jacs.8b02717
- https://doi.org/10.1016/j.commatsci.2018.05.018
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_property/dataset_brgoch_superhard_moduli
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the bulk and shear moduli are Materials Project DFT values, the training set of Mansouri Tehrani et al. (JACS 140:9844, 2018, https://doi.org/10.1021/jacs.8b02717).
- Evidence: matminer `brgoch_superhard_training` metadata (https://github.com/hackingmaterials/matminer/blob/master/matminer/datasets/dataset_metadata.json): `material_id` "materials project id"; `suspect_value` "True if bulk or shear value did not closely match (within 5%/1GPa of MP) materials project value at time of cross reference". The paper states the training moduli were extracted from the Materials Project database (taken from a summary of the PDF; quote it from the paper at the add stage).
- Siblings: `jarvis_dft_3d_properties` and `materials_project_properties` hold other DFT data, both `No` (AHDS); no other record carries the Brgoch set.
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_brgoch_superhard_moduli`, family `multi_property`, source `figshare:13858931`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 2574 rows, 150 features, 2 targets (bulk_modulus, shear_modulus); licence: CC BY 4.0 (matminer figshare dataset).
