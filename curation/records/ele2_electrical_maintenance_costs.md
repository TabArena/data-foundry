---
unique_name: ele2_electrical_maintenance_costs
name: 'Ele2 (KEEL regression: electrical-network maintenance costs)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- ScoringBench (univariate)
original_source: Website
year: '1998'
collection_period: Not applicable (generated)
domain: industry & manufacturing
problem_type: Regression
original_data_state: One Table
source_links:
- https://sci2s.ugr.es/keel/dataset.php?cod=40
- https://sci2s.ugr.es/keel/dataset/data/regression/ele-2.zip
- https://ccia.ugr.es/~casillas/fmlib/ele2-4-1056.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16, PROV-3): the rows are simulated towns and the target is computed by a model, not observed. The Fuzzy Modeling Library of the authors' group (ccia.ugr.es/~casillas/fmlib/ele2-4-1056.html) says the costs are "based on a model of the optimal electrical network for Spanish towns", from "a sample of 1,056 simulated towns", and "These values are somewhat lower than the real ones, but companies are interested in an estimation of the minimum costs". KEEL (dataset.php?cod=40; the record's cod=97 is the breast-cancer page) calls it "Real world" without a source. Precedent: `bank8fm` (`No`, AHDS; a DELVE table whose target comes from a simulator).
- Source: Cordón, Herrera and Sánchez, "Solving electrical distribution problems using hybrid evolutionary data analysis techniques", Applied Intelligence 10 (1999) 5-24 (first named in Cordón, Herrera and Sánchez, LNCS 1415, 1998); KEEL `ele-2`; 1,056 rows x 4 inputs (street length, town area, built-up area, energy supply), target `Y` the minimum maintenance cost of the medium-voltage line.
- Use case: an electricity company estimating line maintenance costs per town; but the target is the optimal-network model's output for simulated towns, so the task is to emulate that model.
- Siblings and duplicates: no other ele record (searched ele1, ele-1, ele2, electrical network, KEEL); KEEL `ele-1` (cod=39), the group's companion electrical problem, has no record (not checked); external collections: KEEL, FMLib; ScoringBench (univariate) v4 Table 1.
- Metric: none from the source as a ranked criterion (the fuzzy-modelling papers report mean squared error); not applied (rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as KEEL `Ele2` (ele-2.zip).
