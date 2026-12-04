---
unique_name: kaesbach_catchment_subsurface_flow
name: Kaesbach catchment HydroGeoSphere subsurface-flow ensemble (Erdal & Cirpka 2019)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- Multi-target
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- ScoringBench (multivariate)
original_source: Other
collection_period: Not applicable (generated)
domain: environmental science & climate
problem_type: Regression
source_links:
- https://hess.copernicus.org/articles/23/3787/2019/ (article and supplement title page)
- https://doi.org/10.5194/hess-23-3787-2019
- https://github.com/paulcon/as-data-sets/tree/a463bb39f4b7602c697a0cb2d3465259a8ef8a50/hydrology_subsurface_geoscience/Kaesbach_Catchment_Subsurface_Flow
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_asds_kaesbach_catchment_flow
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 10,000 runs of a HydroGeoSphere flow model of a virtual test catchment; the flows are model outputs; no measured row.
- Source's words: Erdal and Cirpka, HESS 23:3787-3805, 2019 (https://doi.org/10.5194/hess-23-3787-2019), Sect. 3.1: "a steady-state flow model setup and run in HydroGeoSphere"; Sect. 2.4: "we require 10 000 runs of the flow model"; Sect. 3 is titled "Application to a virtual test case".
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_asds_kaesbach_catchment_flow`, family `multi_output_sim`, source `github:paulcon/as-data-sets@a463bb3/hydrology_subsurface_geoscience/Kaesbach_Catchment_Subsurface_Flow`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 10050 rows, 32 features, 9 targets (flooding, discharge_gauge_C, flow_stream_A, flow_stream_B, ratio_stream_to_recharge, net_boundary_outflow, residence_time_ku, residence_time_km1 ...); licence: CC BY 4.0.
