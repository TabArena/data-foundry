---
unique_name: ship_d_hull_drag
name: 'Ship-D: Ship Hull Dataset'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.14804
original_source: Github
year: '2023'
collection_period: Not applicable (generated)
domain: industry & manufacturing
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/noahbagz/ShipD
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): Ship-D's 30,000 hulls are sampled from a parametric design scheme and their drag is computed by the Michell integral, a closed-form thin-ship wave-resistance formula: generated rows with deterministic targets, no hull built or tested.
- Source: Bagazinski and Ahmed, "Ship-D: Ship Hull Dataset for Design Optimization Using Machine Learning", ASME IDETC-CIE 2023 (https://github.com/noahbagz/ShipD). As published: 30,000 hulls x 45 design parameters, 49 constraint values, geometric measures and "32 Wave drag coefficients across 8 speeds and 4 draft marks using Michell integral"; "All calculations performed for dataset generation are found in the 'Compute_Dataset_Entirety.ipynb' notebook" (README, read 2026-12-01).
- Use case: a naval architect screening hull designs replaces a solver call by a surrogate; the rows are the design generator's samples and the target is the formula's output (PROV-3, "Is the data generated?"); type Experimental Results (designed runs, `Samples: No Time Dimension`).
- Siblings and duplicates: no record of Ship-D or another hull-drag set (grep over curation/records/ for ShipD, hull, Michell); external collections: GenPFN (arXiv 2611.14804) uses 10,000 + 10,000 of the hulls for augmentation.
- Papers and pages: the ASME 2023 paper; GenPFN (https://arxiv.org/abs/2611.14804).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 28: "GenPFN: An In-Context Tabular Foundation Model Approach for Augmenting Small Datasets in Engineering" (https://arxiv.org/abs/2611.14804).
- Ship-D: Ship Hull Dataset: Hull feasibility / drag from 44 hull parameters; classification and regression; 30,000 hulls (paper uses 10,000 + 10,000 class libraries); access: open; the paper's use: Hull problem: TabPFN-guided candidate generation; feasibility, realism/coverage distances, AutoGluon regression MSE on augmented data; remarks: Simulated: hull geometries are sampled from a parametric model and drag computed by a solver (Michell integral); not a real measured dataset.
