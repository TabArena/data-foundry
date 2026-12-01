---
unique_name: ecosis_boreal_trees_alberta
name: Boreal tree species from the Alberta potted-tree experiment, leaf and canopy spectra (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2023'
collection_period: Jun 2015 - Dec 2016
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ecosis.org/dataset/leaf-spectra-of-boreal-tree-species-from-alberta-potted-tree-experiment
- https://data.ecosis.org/dataset/canopy-spectra-of-boreal-tree-species-from-alberta-potted-tree-experiment
- https://doi.org/10.21232/HbGMYtyz
- https://doi.org/10.21232/aY2V7zCr
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 3,235 leaf spectra of 180 potted trees of six boreal species, each tree scanned on up to 27 dates over a year (plus 2,550 canopy spectra of 45 stands); the only target in the spectra files is the species, which a person holding the leaf already knows, and the source's own question was seasonal photosynthesis.
- Source: Wang, Springer and Gamon (University of Alberta), EcoSIS packages "Leaf spectra" (doi 10.21232/HbGMYtyz) and "Canopy spectra of boreal tree species from Alberta potted tree experiment" (doi 10.21232/aY2V7zCr), published 2023 (CC BY-SA); paper "Parallel Seasonal Patterns of Photosynthesis, Fluorescence, and Reflectance Indices in Boreal Trees", Remote Sensing 9(7):691, 2017. As published (EcoSIS API): leaf, 3,235 spectra x 781 bands (350-1130 nm, Unispec, interpolated to 1 nm, not averaged), keys date (27 dates, Nov 2015 - Dec 2016), species (6), individual (30 per species, so 180 trees, one spectrum per tree and date); canopy, 2,550 spectra x 781 bands of 9 stand types x 5 replicates on 58 dates from Jun 2015; separate metadata files and a `GasExchange_long.csv` in the leaf package (not previewed).
- Use case: the source's is tracking photosynthetic phenology from reflectance indices (the paper); the catalogue's target, species from a leaf spectrum, has no actor at leaf level (canopy species mapping is a remote-sensing task); fit poor for species, approximate for photosynthesis if the gas-exchange file pairs with spectra. Collection: dated rooftop measurements of the same trees, the target (species) fixed; type Panel Data (the tree and the date, rule 1 of SPLIT-34).
- Split: leaf [L-PAN.new-units] (Grouped · `UnseenGroup`, the tree) because [PAN.when] predict for trees the panel does not hold and [PAN.units] only new units; open: the target (species, or photosynthesis from the gas-exchange file), and the season (deciduous species are missing in winter, so the date alone separates classes, SPLIT-30).
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245 (two entries); Ji et al. 2024 cites Wang 2019a,b, 2022 (packages not matched).
- Better data: none searched for species identification (the task has no decision at leaf level); for leaf photosynthesis, Global Spectra-Trait Initiative (Lamour et al. 2026, ESSD 18:245-265; https://doi.org/10.15485/2530733, CC BY 4.0): 7,513 paired leaf reflectance and gas-exchange records, 397 species, 41 sites, Vcmax25 4,865, LMA 4,553, Narea 3,576.
- Papers and pages: Springer, Wang and Gamon 2017 (Remote Sensing).
- Metric: none found for species (the paper reports correlations of indices with photosynthesis); fallback `log_loss` (MET-11); inputs none.
- Risks for /add-dataset: an unclear target (USE-5): species is known to whoever holds the leaf; the season confounds species (leafless deciduous months); 180 trees, 30 per class; leaf and canopy spectra are two packages, one per definition; the VNIR range only (350-1130 nm); a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap + (Multiclass thin), use case 0 (no actor for species), source + (EcoSIS DOIs, paper), shape 0 (180 trees), risk - (unclear target).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Boreal tree species from the Alberta potted-tree experiment, leaf and canopy spectra (EcoSIS): target: species (6 classes); leaf 3,235 + canopy 2,550 spectra x 781 bands; access: open (EcoSIS CC BY-SA 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Species identification only; repeated scans of the same potted individuals over dates: group by individual. Leaf and canopy are two packages of one experiment.
