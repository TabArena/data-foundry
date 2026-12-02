---
unique_name: htgr_microreactor_quadrant_flux
name: HOLOS-Quad HTGR microreactor control drums -> quadrant neutron flux (Serpent)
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
original_source: Github
collection_period: Not applicable (generated)
domain: physics & astronomy
problem_type: Regression
source_links:
- https://github.com/deanrp2/MicroControl/blob/main/LICENSE
- https://doi.org/10.1016/j.nucengdes.2022.111776
- https://doi.org/10.5281/zenodo.20140559
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_htgr_microreactor_quadrant_flux
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 751 Monte Carlo transport runs of the HOLOS-Quad microreactor; the quadrant fluxes are computed from 8 control-drum angles; no measured row.
- Source's words: pyMAISE benchmark page: "The data set was built using MCNP simulations of the HOLOS-Quad reactor design" (https://pymaise.readthedocs.io/en/latest/benchmarks/HTGR_microreactor.html); the collection names Serpent; either way a transport simulation.
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_htgr_microreactor_quadrant_flux`, family `multi_output_sim`, source `github:deanrp2/MicroControl/pmdata/qpower_full.csv (lossless copy in paulcon/as-data-sets)`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 751 rows, 8 features, 4 targets (fluxQ1, fluxQ2, fluxQ3, fluxQ4); licence: MIT repository licence (MicroControl), data hosted with credit; pyMAISE copy CC BY 4.0.
