---
unique_name: cf_t700_composite_yield_strength
name: ORDER CF-T700 composite dataset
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
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2026'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/xinyao326/ORDER
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/cft700_learning_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the 436 CF-T700 yield strengths are RVE simulations in Ansys Material Designer over a designed grid of descriptors, not measurements.
- Source: Li, Qian, Li and Tsang (A*STAR CFAR), arXiv 2602.02513 (Jan 2026), Nature Communications 2026 (doi 10.1038/s41467-026-75615-3); data in https://github.com/xinyao326/ORDER (`datasets_composite/processed.zip`); as published: 436 rows x 9 descriptors (NumFibers, MMA, Vf, orientation tensor A11-A33) plus a microstructure image, targets yield strength and elongation.
- Why out: Section II-A, "we simulate the corresponding microstructures and target properties (tensile yield strength, elongation) of the input descriptors" (RVE, Ansys Material Designer); "We modeled 436 different descriptor combinations"; Section IV-A keeps only "descriptors successfully modeled by the Ansys Material Designer". A deterministic simulator's output on a designed grid (SEL-16, PROV-3).
- Siblings and duplicates: none in curation/records/ (grep T700, ORDER, composite yield); the repo's second set (nanofiber, 200 rows, from Wu et al., npj Comput Mater 2025) is not this record.
- Papers and pages: the ORDER paper; reused in 'Automatic Construction of Strong Simple Baselines' (https://arxiv.org/abs/2610.40700), task cft700_learning_2026 (author split, 65 test rows).
- Metric: RMSE in MPa on yield strength (the baselines paper's task README; MAE, MAPE, R2 secondary).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- ORDER CF-T700 composite dataset: Yield strength (MPa) from 9 microstructure descriptors (fibre count, MMA, fibre volume fraction, orientation tensor A11-A33) plus an image; regression; 436 rows; access: open; the paper's use: cft700_learning_2026: author split (65 test); RMSE; DL 212 vs trivial 667; remarks: Small, tabular descriptors plus microstructure images; whether the strengths are measured or simulated (micromechanical FE) is not stated in the task notes: check.
