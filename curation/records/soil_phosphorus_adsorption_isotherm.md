---
unique_name: soil_phosphorus_adsorption_isotherm
name: Soil phosphorus adsorption at five equilibrium concentrations
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Tiny Data
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2025'
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.3390/crops5040055
- https://doi.org/10.5281/zenodo.15854383
- https://github.com/Mil-afk/soil_phosphorus_adsorption_data/blob/main/phosphorus_analysis.ipynb
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_property/dataset_soil_p_adsorption_isotherm
- https://zenodo.org/records/15854383
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages, papers and a preview of the files, NOT from a full inspection of the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2: 147 Greek topsoils with their routine soil tests and P sorbed in a lab batch test at five equilibrium concentrations; a real pedotransfer use (estimate P adsorption from routine tests for fertiliser advice), but tiny, and the five targets are points of one isotherm (r up to 0.96), so one target or the multi-target question decides.
- Source: Iatrou and Papadopoulos, "Machine Learning vs. Langmuir: A Multioutput XGBoost Regressor Better Captures Soil Phosphorus Adsorption Dynamics", Crops 5(4):55 (2025, doi 10.3390/crops5040055); data on Zenodo 15854383 (CC BY 4.0), code `phosphorus_analysis.ipynb` on GitHub. As published: 147 surface soils (0-15 cm) from the Soil and Water Resources Institute (Thessaloniki) database, 18 measured soil properties (sand, clay, pH, EC, organic matter, Olsen P, Mg, Mn, Cu, K, Fe, Zn, B, CaCO3, NO3 and more), P sorbed at Ce = 1, 2, 4, 6, 10 mg/L (3 g soil, 30 mL solution, 24 h shaking, ICP; Sec. 2.1-2.2). The notebook uses 9 inputs chosen by RFE. A 10,389-sample "extended" file holds no measured adsorption (predictions only), so it adds no labelled rows.
- Use case: a soil laboratory estimates P adsorption from routine soil tests instead of running the isotherm, for "efficient fertilizer management and environmental protection" (Abstract, Sec. 1, 3.4); fit direct; collection: a closed set of specimens measured once, no sampling dates given (`Samples: No Time Dimension`); type Experimental Results.
- Split: leaf [L-EXP.random] because [EXP.meets] a new soil of the kinds the data holds and [EXP.repeated] one row per soil; open: soils of another region or laboratory would take the Place step, and the file has no region column.
- Siblings and duplicates: no other record of these data (grep 15854383, crops5040055, Iatrou, phosphorus adsorption, Langmuir); soil records (`lucas_topsoil`, `wosis_soil_profiles`, `soil_ksat_pedotransfer`) are other properties. External collections: ScoringBench (multivariate) only.
- Better data: none found (Zenodo and web search for open P sorption datasets; NGEE Tropics P sorption data, doi 10.15486/ngt/1434046, is a small tropical-soil study, not checked for size).
- Papers and pages: the Crops paper and its review report on mdpi.com (a reviewer asks how the 10,389-sample set was made); the GitHub notebook.
- Metric: one random 80/20 split, "an overall MAE of 26.5 mg/kg and an R2 score of 0.493" (Sec. 3.5); Optuna tuned to minimise MAE: `mae` is the source's one tuned criterion, averaged over the five targets (MET-5); inputs none.
- Risks for /add-dataset: `Multi-target` (the benchmark ships one target per dataset; nantucket_sound_sea_duck_aerial_survey_counts was set to 2nd Tier for it, raman_ecoli_fermentation ships one target) and the five targets are one isotherm curve, so CLEAN-18 may say one signal: pick one Ce or a Langmuir parameter, the curator's call; the notebook divides the targets by the sample's own bulk-density-like column (ΦΕΒ) before fitting; 147 rows (`Tiny Data`, TP-5); the excluded `*_applied` design columns must stay out.
- Priority: gap 0 (environmental science 10, regression not thin), use case + (soil labs, fertiliser advice), source + (paper, Zenodo, code), shape 0 (147 rows), risk - (multi-target, one signal).

Candidate from the `multitarget_datasets` collection (folder `dataset_soil_p_adsorption_isotherm`, family `multi_property`, source `zenodo:15854383`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 147 rows, 9 features, 5 targets (1ppm_adsorbed, 2ppm_adsorbed, 4ppm_adsorbed, 6ppm_adsorbed, 10ppm_adsorbed); licence: CC-BY-4.0.
