---
unique_name: ecosis_cabo_herbarium_leaf_spectra
name: 'CABO herbarium project: fresh, ground and pressed leaf spectra with leaf chemistry, 68 species (EcoSIS)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- Multi-target
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2022'
collection_period: 2017-2018
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/fresh-leaf-cabo-spectra-from-herbarium-project-v2
- https://data.ecosis.org/dataset/ground-leaf-cabo-spectra-from-herbarium-project-v2
- https://data.ecosis.org/dataset/pressed-leaf-cabo-spectra-from-herbarium-project-v2
- https://data.ecosis.org/dataset/dessain-project-reflectance-spectra
- https://doi.org/10.1111/2041-210X.13958
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: about 610 leaf samples of 68 species measured fresh, pressed and ground with lab-measured traits; its fresh spectra overlap CABO 2018-2019 (544 of 609 sample ids) and the Dessain project (65), so what it adds is the pressed- and ground-leaf spectra (traits of herbarium specimens).
- Source: Kothari, Beauchamp-Rioux, Laliberté and Cavender-Bares, "Reflectance spectroscopy allows rapid, accurate, and non-destructive estimates of functional traits from pressed leaves", Methods in Ecology and Evolution (2023), doi 10.1111/2041-210X.13958 (not read); data on EcoSIS, three v2 packages of 2023-06-02 (CC BY-SA 4.0): fresh (609 spectra, doi 10.21232/QfzAxZoM), pressed (614), ground (607), each superseding a v1 ("a change in the calculation of equivalent water thickness (EWT) ... improved geolocations; and ... some taxonomic assignments"); code on GitHub (ShanKothari/pressed-leaf-models). The fresh package: "please note partial overlap with CABO 2018-2019 Leaf-Level Spectra (10.21232/44vxHorW) and Dessain project reflectance spectra (10.21232/VYJzNBEy), identifiable using unique sample IDs". As published (metadata of the fresh and pressed exports streamed, spectra discarded): 2,001 bands (400-2400 nm) and 56 metadata columns; `ID` unique per row (bulk leaf samples, not repeat scans); traits LMA, LDMC, EWT, N, C, NDF/ADF/ADL fibre fractions, chlorophyll a and b, carotenoids and 9 elements, on a mass basis and on an area basis (`*_area`), 537-609 rows each; `Measurement Date` 2017 (65) and 2018 (544); projects Beauchamp-Rioux 404, Boucherville 72, Warren 68, Dessain 65.
- Overlap measured: of the 609 fresh-package ids, 544 are `sample_id`s of `ecosis_cabo_2018_2019_leaf_spectra` (all Beauchamp-Rioux, Boucherville and Warren rows) and the 65 Dessain rows are in the Dessain package (200 ids, none in CABO 2018-2019).
- Measured, not predicted: PLS on the fresh spectra gives 5-fold CV R2 0.88 for LMA, 0.33 for N and 0.11 for lignin, far from a model output.
- Use case: a botanist or ecologist estimates leaf traits from pressed herbarium specimens without destroying them, to study traits through collections and time; the paper's aim, actor generic, fit approximate; collection: field sampling 2017-2018 with a date per sample (`Samples: Over Time`, `Time: Dated`); type `Survey`.
- Split: leaf [L-FILL.random] (Random · `RetrospectiveFillIn`) because the model fills in traits for specimens like those sampled [SUR.meets: inside; FILL.scattered] and a sample has one row per tissue state [FILL.units: no]; open: whether the use case aims at other species or collections ([L-PLACE.groups] by species or project), and whether the plant id of CABO 2018-2019 groups some samples.
- Siblings and duplicates: `ecosis_cabo_2018_2019_leaf_spectra` (this batch; holds the same samples' fresh spectra and traits: the fresh package is a subset of it plus Dessain); no record for the Dessain package; other `ecosis_*` records of this run. Not a `Duplicate` as a whole: the pressed and ground spectra are a distinct input for a distinct use (PROV-7), but the fresh view duplicates CABO 2018-2019 (PROV-4, PROV-6), the curator's call.
- Better data: GreenHyperSpectra (https://huggingface.co/datasets/Avatarr05/GreenHyperSpectra , Cherif et al., NeurIPS 2025, CC BY-NC 4.0): about 7,300 labelled leaf and canopy spectra compiled from EcoSIS and other sources, the same trait task for fresh material, not for pressed leaves; no record yet.
- Papers and pages: Kothari et al. 2023 (MEE); Kothari et al. 2023 (New Phytologist, CABO trait models).
- Metric: the paper reports R2, RMSE and %RMSE per trait (not read; the field's habit), one of several; so the fallback `rmse` (MET-1, MET-5); inputs none.
- Risks for /add-dataset: ship the pressed (or ground) spectra with the measured traits, not the fresh view that CABO 2018-2019 covers (PROV-4); the `*_area` traits are the mass traits times LMA (LEAK-1 when one is the target and LMA a feature); `EWT_rehydrated` against `EWT` (v2 changed the definition); `Discoloration` of pressed leaves is a feature to check; licence CC BY-SA 4.0.
- Priority: gap 0, use case 0 (approximate), source + (paper, EcoSIS v2 packages), shape - (about 610 samples), risk - (overlap with CABO 2018-2019 and better data for fresh leaves).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- CABO herbarium project: fresh, ground and pressed leaf spectra with leaf chemistry, 68 species (EcoSIS): targets: LMA, LDMC, EWT, N, C, fibre fractions, pigments, elements (regression), species/growth form (class); ~610 samples each in three tissue states x 2151 bands; Dessain project (200) partly overlaps the fresh set; access: open (EcoSIS CC BY-SA 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Same samples measured fresh, pressed and ground: pick one state per task or treat states as views. Dessain overlap stated by the source.
