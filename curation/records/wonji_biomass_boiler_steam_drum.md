---
unique_name: wonji_biomass_boiler_steam_drum
name: Wonji sugar factory 31.5 MW biomass boiler steam drum (MIMO)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Too Small
- Time-series (Regression)
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Inferred'
collections:
- ScoringBench (multivariate)
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://data.mendeley.com/datasets/g5t4yxymy7/1
- https://doi.org/10.17632/g5t4yxymy7.1
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_wonji_biomass_boiler_mimo
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Too Small`, TP-5; `Time-series (Regression)`): 200 consecutive time steps of one biomass boiler, published to identify a plant model for control.
- Evidence: Mendeley Data g5t4yxymy7 (https://data.mendeley.com/datasets/g5t4yxymy7/1): "The training data to Model a MIMO Biomass Boiler using a Radial Basis Function Neural Network. The Biomass Boiler has Four inputs and Three outputs." Inputs are two air flows, feed-water flow and stoker speed; outputs steam temperature, pressure and drum level; the collection keeps the rows "in original (time order)".
- Predicting the boiler's outputs from its inputs is a prediction (a plant model), not a control task, so SEL-12 does not apply; the reject rests on size: 200 dependent steps of one plant, a single unit for any grouped or temporal split.
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_wonji_biomass_boiler_mimo`, family `tabular`, source `mendeley:g5t4yxymy7.1`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 200 rows, 4 features, 3 targets (Temperature (degc), Pressure (PSI), Drum level (%)); licence: CC BY 4.0.
