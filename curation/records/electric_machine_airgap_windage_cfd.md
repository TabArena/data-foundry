---
unique_name: electric_machine_airgap_windage_cfd
name: 'Electric machine air-gap CFD: skin friction, windage loss and Nusselt number (1200 sims)'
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
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://data.mendeley.com/datasets/wsvff8x53b/1
- https://doi.org/10.17632/wsvff8x53b.1
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_airgap_windage_heat_transfer_cfd
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 1,200 CFD runs of an electric machine's air gap; skin friction, windage loss and Nusselt number are solver outputs for designed inputs; no measured row.
- Source's words: Mendeley Data wsvff8x53b (v1): "The dataset comprises results from 1,200 computational fluid dynamics (CFD) simulations." (https://data.mendeley.com/datasets/wsvff8x53b/1)
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_airgap_windage_heat_transfer_cfd`, family `multi_output_sim`, source `mendeley:wsvff8x53b.1`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 1200 rows, 5 features, 3 targets (Skin friction Cf, Windage, Nu); licence: CC BY 4.0.
