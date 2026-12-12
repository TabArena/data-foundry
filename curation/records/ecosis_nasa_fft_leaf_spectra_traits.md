---
unique_name: ecosis_nasa_fft_leaf_spectra_traits
name: NASA FFT project leaf reflectance/transmittance with morphology and chemistry, northern temperate forests (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Multi-target
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2014'
collection_period: 2008-2010
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/nasa-fft-project-leaf-reflectance-morphology-and-biochemistry-for-northern-temperate-forests
- https://doi.org/10.6084/m9.figshare.745311.v1
- https://data.ecosis.org/dataset/nasa-fft-project-leaf-transmittance-morphology-and-biochemistry-for-northern-temperate-forests
- https://data.ecosis.org/dataset/fresh-leaf-spectra-to-estimate-leaf-morphology-and-biochemistry-for-northern-temperate-forests
- https://doi.org/10.1890/13-2110.1
- https://doi.org/10.21232/C2WC75
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: 1,382 fresh canopy-leaf samples of 66 northern temperate and boreal tree species at 142 plots (2008-2010) with ASD reflectance and lab-measured LMA (980), N and C (543) and fibre (266); a clean, documented leaf-trait spectroscopy set, the traits measured, not predicted.
- Source: Serbin, Singh, McNeil, Kingdon and Townsend, "Spectroscopic determination of leaf morphological and biochemical traits for northern temperate and boreal tree species", Ecological Applications 24(7) (2014), doi 10.1890/13-2110.1 (not read), and Serbin's dissertation (figshare 10.6084/m9.figshare.745311.v1); data on EcoSIS: "NASA FFT Project Leaf Reflectance Morphology and Biochemistry for Northern Temperate Forests" (Serbin and Townsend, Brookhaven National Laboratory, uploaded 2021-04-19, CC BY), its transmittance sibling (765 spectra, ODC-By) and the 2014 package "Fresh Leaf Spectra to Estimate ..." (doi 10.21232/C2WC75, an earlier version of the same campaign). EcoSIS: "Measurements were taken on the fresh leaves within 8 hours of collection using the ASD FieldSpec3 with leaf clip assembly. Leaf material was returned to the lab, dried and ground and measured for morphological and biochemical traits". As published (metadata of the reflectance export streamed, spectra discarded): 1,382 rows x 2,151 bands (350-2500 nm) and 50 metadata columns; `SampleID` unique per row (plot, species, crown height T/M/B, age, year), spectra averaged per sample ("Processing Averaged: Yes"), so rows are leaf samples, not repeat scans; traits filled for LMA 980, `Nmass_perc` and `Cmass_perc` 543, fibre/lignin/cellulose 266, d15N 177; QC flag columns per trait; years 2008 (749), 2009 (497), 2010 (136); 14 sites in five states.
- Measured, not predicted: PLS on the spectra of the first 600 rows reaches 5-fold CV R2 0.83 for LMA (254 rows with LMA) and 0.62-0.76 for N (208 rows), the range of a lab reference, not of a model output.
- Use case: an ecologist or a remote-sensing project estimates leaf traits of sampled canopies from a spectrum instead of wet chemistry, to scale traits to forests; the source's aim, actor generic, fit approximate; collection: campaigns 2008-2010 with the year per row (`Samples: Over Time`, `Time: Dated`), several crown positions and species per plot (`Entities: Recur`); type `Survey` (field sampling by plot, measured in the lab).
- Split: leaf [L-FILL.unit] (Grouped · `RetrospectiveFillIn`, the plot) because the model estimates traits for leaves like those sampled, scattered among sampled sites [SUR.meets: inside what it covered; FILL.scattered], and plots hold several samples [FILL.units]; open: whether the use case is new sites or species ([SUR.meets] outside → [L-PLACE.groups] by site), as in transfer studies.
- Siblings and duplicates: the three EcoSIS packages are one campaign (this record); `ecosis_hyspiri_leaf_canopy_traits` (same lab, another campaign), `ecosis_purdue_leaf_traits`, `ecosis_lopex93`, `ecosis_cabo_2018_2019_leaf_spectra` and other `ecosis_*` records of this run (other campaigns, not screened yet); `ecosis_soybean_aphid_foliar_traits` (same UW EnSpec lab, proposed reject); draft PR 134 holds only Raman records. No duplicate (grep ecosis, FFT project, 745311).
- Better data: GreenHyperSpectra (Cherif et al., NeurIPS 2025 Datasets and Benchmarks, arXiv 2507.06806; https://huggingface.co/datasets/Avatarr05/GreenHyperSpectra , CC BY-NC 4.0): a compilation of leaf and canopy reflectance from EcoSIS and other sources with eight traits (N, LMA, water, LAI, chlorophyll, carotenoids, anthocyanins, carbon constituents) in area units, about 7,300 labelled rows by the file's size (183 MB); larger and multi-source, the same task, but a re-compilation that likely includes this campaign, so its own record (PROV-4); no record yet.
- Papers and pages: Serbin et al. 2014; Serbin et al. 2019 (New Phytologist, LMA across biomes, linked from EcoSIS); Cherif et al. 2023 (Remote Sensing of Environment 292:113580, multi-trait CNNs on EcoSIS data).
- Metric: Serbin et al. 2014 report PLSR's R2, RMSE and %RMSE per trait (not read; the field's habit), one of several; so the fallback `rmse` on the chosen trait (MET-1, MET-5); inputs none.
- Risks for /add-dataset: multi-target with uneven coverage (LMA 980 rows, N 543): choose one trait per task (USE-5); QC flags (`*_QC` = 2, `COMMENTS` "BAD OBS") to read before keeping rows; `SLA_*` and `LMA_*` are the same quantity in four units and `CNRatio` derives from C and N (LEAK-1 if one is the target); reflectance and transmittance packages join by sample name; the 2014 package is an older version (PROV-6).
- Priority: gap 0, use case 0 (approximate), source + (paper, dissertation, EcoSIS metadata), shape + (1,382 samples, 66 species, three years), risk - (better data: GreenHyperSpectra).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- NASA FFT project leaf reflectance/transmittance with morphology and chemistry, northern temperate forests (EcoSIS): targets: LMA, leaf water, N %, C %, C:N (regression), species (class); 1,382 reflectance + 765 transmittance spectra x 2151 bands; the species-only 'Fresh Leaf Spectra to Estimate...' package (2,379) appears to be the same campaign; access: open (EcoSIS: CC BY 4.0 reflectance, ODC-By transmittance, Other (Open) for the species package); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Three EcoSIS packages from one project. Lab-measured traits. Group by tree/plot.
