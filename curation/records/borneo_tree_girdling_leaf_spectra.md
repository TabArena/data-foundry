---
unique_name: borneo_tree_girdling_leaf_spectra
name: Borneo tropical trees, leaf reflectance before death after girdling (Dryad, 'Predicting tropical tree mortality with leaf spectroscopy')
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Target: Varying Delay'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2020'
collection_period: Jan 2016 - Jun 2016
domain: environmental science & climate
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5061/dryad.d51c5b01n
- https://doi.org/10.1111/btp.12901
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: leaf reflectance spectra (325-2,500 nm) of trees in a girdled and a control plot in Sabah over five campaigns of 2016, with mortality, leaf mass per area, photosynthesis and respiration; the mortality label comes mostly from the girdling treatment and the plot, on a few dozen trees.
- Source: Doughty, Cheesman, Riutta, Nottingham et al., "Predicting tropical tree mortality with leaf spectroscopy", Biotropica, 2021 (doi 10.1111/btp.12901); data on Dryad 10.5061/dryad.d51c5b01n (2020-11-12, CC0): spectra per campaign and plot (`Cam01_con_spectra.xlsx` ... `Cam05_grd_spectra.xlsx`), LI-COR physiology per campaign (`C1-licordata.xlsx` ...), the authors' merged `girdle_data1.mat`/`girdle_data2.mat` and MATLAB script, two README .docx. Dryad methods: "All the trees on one side of the stream were girdled in late January 2016"; five campaigns 21 Jan to 8 Jun 2016, the first before girdling; "In each plot, 20-25 trees were chosen during each campaign", five leaves per branch, 25 readings averaged per spectrum; "Tree death was determined visually ... with regular (average 18-day period) visits". The catalogue counts 2,722 spectra x 2,151 bands. Previewed: nothing (Dryad downloads need a token).
- Use case: the abstract looks to "upcoming hyperspectral satellites ... to predict regions close to experiencing extensive tree mortality"; leaf spectra in hand are a step removed from that actor; fit approximate (and the abstract: "most tree death in our study was due to girdling, which is not a natural form of death"); collection `Samples: Over Time`, `Time: Dated` (campaign in the file names), `Entities: Recur` (trees across campaigns, five leaves per tree), `Target: Varying Delay` (death seen on later visits); type `Experimental Results` (a field experiment).
- Split: leaf [L-EXP.item] because [EXP.meets] new trees and [EXP.repeated] yes (leaves and campaigns of one tree); open: the tree id in the spectra files, how the mortality label is defined per spectrum (the paper's "within 50 days of mortality"), and the enough-groups check on about 40-50 trees.
- Siblings and duplicates: no record of this data (searched girdl, the DOI). Spectral siblings: the EcoSIS leaf-spectra records of item 51 (`ecosis_ngee_tropics_panama_leaf_spectra`, `ecosis_ngee_tropics_puerto_rico_leaf_spectra`, `ecosis_nasa_fft_leaf_spectra_traits` and others), whose targets are leaf traits; `tree_tissue_nsc_nir` (this batch). External collections: nirs4all (`dryad_tree_leaf_girdling_visnir_manual`).
- Better data: none found (quick look limited to the Dryad page and the abstract).
- Papers and pages: the Biotropica paper (abstract read).
- Metric: PLSR r2 0.65 and RMSE/mean 0.58 for mortality, LMA and others, one of several, so the fallback (MET-1); inputs none.
- Risks for /add-dataset: the mortality label rides on the girdled plot (treatment and place coincide: a probe on plot alone, SPLIT-30, USE-5); the leaf-trait targets (LMA, Asat, Rdark, water) are measured on a subset joined from the LI-COR files (a join); few trees; the first campaign is pre-treatment.
- Priority: gap 0, use case 0 (approximate), source + (paper and Dryad), shape 0 (a few dozen trees), risk - (label confounded with the treatment plot).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Borneo tropical trees, leaf reflectance before death after girdling (Dryad, 'Predicting tropical tree mortality with leaf spectroscopy'): target: treatment (girdled = dying vs control), possibly leaf traits; 2,722 spectra x 2151 bands; access: open (CC0, Dryad 10.5061/dryad.d51c5b01n); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Target is an assigned treatment that causes mortality; use case is spotting trees close to death. Repeat measurements per tree over time: group by tree.
