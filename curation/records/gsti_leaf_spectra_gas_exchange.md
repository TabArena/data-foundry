---
unique_name: gsti_leaf_spectra_gas_exchange
name: Global Spectra-Trait Initiative (GSTI)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Spectral Data
- Expanding Science Catalogue
- 'Samples: Over Time'
- 'Time: Lost'
original_source: Other
year: '2025'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
source_links:
- https://doi.org/10.15485/2530733
- https://github.com/plantphys/gsti
- https://doi.org/10.5194/essd-18-245-2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: the Global Spectra-Trait Initiative database: 7,513 leaf reflectance spectra paired with gas exchange from 36 datasets (397 species, 41 sites), with Vcmax25 and Jmax25 refitted from the raw gas-exchange data by one procedure (4,865 leaves), Rdark (5,067), LMA (4,553) and Narea (3,576); a documented CC BY 4.0 community database built to predict photosynthetic capacity from spectra.
- Source: Lamour, Serbin, Rogers, Ely and about 80 co-authors, "The Global Spectra-Trait Initiative: A database of paired leaf spectroscopy and functional traits associated with leaf photosynthetic capacity", Earth System Science Data 18:245-265 (2026), doi 10.5194/essd-18-245-2026 (read in part); database v1.0.0 on ESS-DIVE, doi 10.15485/2530733 (2025, CC BY 4.0), developed at github.com/plantphys/gsti (CC BY 4.0; v1.0.1 since 2026-02-06 with more contributors). As published (the header and first row previewed): `Database/Database_p1.csv` to `_p3.csv` (about 186 MB): `Site_name`, `SampleID`, `Dataset_name`, `Species`, `Sun_Shade`, `Phenological_stage`, `Plant_type`, `Photosynthetic_pathway`, `Soil`, `LMA`, `Narea`, `Nmass`, `Parea`, `Pmass`, `LWC`, `Vcmax25`, `Jmax25`, `TPU25`, `Rday25`, their standard errors, the fit's `Tleaf`, `Qin`, `Patm`, `RHs`, `sigma`, `AIC`, `Model`, `Fitting_method`, `Rdark`, `Tleaf_Rdark`, `Spectrometer`, `Probe_type`, `Probe_model`, `Spectra_trait_pairing`, `Latitude`, `Longitude`, `Elevation`, `Biome_number`, author and DOI fields, then reflectance `Wave_350` to `Wave_2500` at 1 nm.
- Measured, not predicted: Vcmax25 and the other photosynthetic parameters are fitted with the FvCB model from the contributors' raw gas-exchange data (78% A-Ci curves, 22% the one-point method), LMA and N from lab work; the paper's PLSR predictions are examples, not database columns (per the paper).
- Use case: ecophysiologists and Earth system modellers estimate leaf photosynthetic capacity from a reflectance scan instead of slow gas-exchange measurements (the repository: "the development of generalized spectra-trait models for the prediction of leaf photosynthetic capacity"); fit direct; collection: 36 studies of different years, no date column (`Samples: Over Time`, `Time: Lost`); type `Expanding Science Catalogue` (a community database that keeps taking datasets: "a living set of algorithms", new contributors in v1.0.1).
- Split: leaf [L-FAMILY.key] (Grouped · `UnseenGroup`, the dataset or site) because [CAT.next-items] the use case predicts for leaves of other sites and studies (the Family-key step) and [FAMILY.key] `Dataset_name` and `Site_name` ship; open: species (397) as the family instead, and the paper's own split (80/20 stratified by dataset, an in-distribution check).
- Siblings and duplicates: `ecosis_ngee_tropics_panama_leaf_spectra` and `ecosis_hyspiri_leaf_canopy_traits` (their data are the GSTI folders `Wu_et_al_2019` and `Serbin_et_al_2015`); other `ecosis_*` records may be contributors; `ji2024_paired_leaf_traits_spectra` (LMA and pigments, no gas exchange). Not a `Duplicate` (another source with refitted targets, PROV-4).
- Better data: found as better data for `ecosis_ngee_tropics_panama_leaf_spectra` and `ecosis_hyspiri_leaf_canopy_traits`; the quick look found nothing larger for Vcmax.
- Papers and pages: Lamour et al. 2026 (ESSD); Burnett et al. 2021 (PLSR best practice); the repository's dataset-creation guide.
- Metric: R2, RMSE and %RMSE on an 80/20 validation split stratified by dataset, none ranked (MET-5), so the fallback `rmse` on the chosen trait (MET-8); inputs none.
- Risks for /add-dataset: one target per task (Vcmax25 the paper's focus); the co-fitted `Jmax25`, `TPU25`, `Rday25` (r = 0.94 and 0.85 with Vcmax25), their standard errors, `sigma`, `AIC` and the fit's conditions describe the target's own fit (LEAK-1: no features); `Spectra_trait_pairing` (spectrum on the same leaf or not) and the two fitting methods mix target quality; 885 rows from shorter-range spectrometers (missing bands); `Spectral Data`: spectra.md is the guide (reflectance interpolated to 1 nm, `processed`, CLEAN-26).
- Priority: gap 0, use case + (named by the source), source + (ESSD data paper, DOI, CC BY 4.0), shape + (7,513 leaves, 36 datasets, 397 species), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `ecosis_ngee_tropics_panama_leaf_spectra, ecosis_hyspiri_leaf_canopy_traits`: 7,513 paired leaf reflectance and gas-exchange records, 397 species, 41 sites; Vcmax25, Rdark, LMA, Narea; CC BY 4.0 (Lamour et al. 2026).
