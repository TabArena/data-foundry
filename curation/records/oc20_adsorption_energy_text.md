---
unique_name: oc20_adsorption_energy_text
name: OC20 / OC20-Dense with AdsorbML DFT test labels
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2021'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://doi.org/10.6084/m9.figshare.27208356.v2
- https://github.com/Open-Catalyst-Project/AdsorbML
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/ock_multimodal_2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): every label is a density-functional-theory (DFT) energy computed for a relaxed adsorbate-catalyst configuration, not a measured adsorption energy, and the inputs are text strings generated from the configuration, so the rows are simulation output (and text, SEL-12).
- Source: Open Catalyst 2020 (OC20; Chanussot et al., ACS Catalysis 11, 6059, 2021) and OC20-Dense / AdsorbML (Lan et al., npj Computational Materials 9, 2023), used with CatBERTa-style text descriptions by Ock et al., "Multimodal language and graph learning of adsorption configuration in catalysis", Nature Machine Intelligence 2024 (doi 10.1038/s42256-024-00930-7); Figshare deposit doi 10.6084/m9.figshare.27208356.v2. As published (the packaged task, not downloaded): 484,784 training and validation rows (460,328 OC20 train, 15,450 OC20-Dense train, 9,006 OC20-Dense validation), 2,760 test rows (919 GemNet-OC, 922 SCN, 919 eSCN relaxations), a text description per configuration plus 3,200-dimensional EquiformerV2 graph embeddings; target the DFT adsorption energy in eV.
- Why out: the task README: "Predict DFT adsorption energy in eV"; test labels are "DFT single-point energy release" of AdsorbML. A computed quantity is not a measured outcome of the world (SEL-16, PROV-3), and the dataset has its own benchmark (the Open Catalyst leaderboard); the text/graph input is a modality task a tabular model does not fit (SEL-12), a second, weaker ground.
- Use case: a catalysis researcher screens adsorbate-surface pairs by adsorption energy instead of running DFT (the AdsorbML aim: replace expensive relaxations); fit approximate at best, because the target is the computation being replaced; collection: no time dimension, the configurations are enumerated by the dataset's builders; type Experimental Results (a designed set of computations).
- Siblings and duplicates: no OC20 or AdsorbML record in curation/records/ (grep oc20, adsorb, catalyst); `qmof_gcmc` is the same kind of simulated target (`No`), `swisscat_co2_hydrogenation_catalysts` holds measured catalysis. External collections: the Open Catalyst Project.
- Better data: not searched (computed labels are the ground, not the size).
- Papers and pages: Chanussot et al. 2021 (OC20); Lan et al. 2023 (AdsorbML); Ock et al. 2024 (the multimodal paper this task is taken from); the packaging task `ock_multimodal_2024` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: MAE in eV on DFT-valid test configurations, one of the paper's Table 1 results (the DL model 0.346); not scored by us.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- OC20 / OC20-Dense with AdsorbML DFT test labels: Adsorption energy from a text description of the adsorbate-catalyst system; regression; 484,784 train/val rows, 2,760 test; access: open; the paper's use: ock_multimodal_2024: AdsorbML test populations; MAE eV; DL 0.346; related records: `qmof_gcmc` ('No'); remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data. Text/graph inputs.
