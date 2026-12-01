---
unique_name: ecosis_lopex93
name: LOPEX93 leaf optical properties with biochemistry (JRC Ispra 1993, EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Tiny Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '1994'
collection_period: '1993'
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/leaf-optical-properties-experiment-database--lopex93-
- https://ecosis.org/package/leaf-optical-properties-experiment-database--lopex93-
- http://opticleaf.ipgp.fr/index.php?page=database
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the classic LOPEX93 reference set, 330 fresh leaves of 46 species with reflectance and transmittance and measured LMA, EWT, pigments and biochemistry; built to develop leaf optical models, small, and pooled in a larger compilation.
- Source: Hosgood, Jacquemoud, Andreoli, Verdebout, Pedrini and Schmuck, "Leaf Optical Properties EXperiment 93 (LOPEX93)", European Commission JRC Ispra report (1994), distributed by the OPTICLEAF database (http://opticleaf.ipgp.fr) and on EcoSIS since 2016 (licence "Other (Open)"). As published (EcoSIS API): 660 spectra = 330 leaves x reflectance and transmittance (Perkin Elmer Lambda-19, 400-2500 nm, 2,101 bands, laboratory); per leaf: fresh and dry weight, area, thickness, LMA, EWT; per pooled sample (about 65 distinct values, so several leaves share one analysis): chlorophyll a/b, carotenoids, C, H, O, N, lignin, cellulose, protein, starch (two replicate methods each); -999 marks missing (N on 25 leaves; anthocyanin all -999). Separate xlsx files for metadata, reflectance and transmittance.
- Use case: the source states none beyond building a "data set associating visible / infrared spectra of vegetation elements with physical measurements and biochemical analyses" (EcoSIS); the field uses it to calibrate and test leaf radiative transfer models (PROSPECT); a trait-from-spectrum use (an ecologist scanning a leaf) is ours; fit approximate. Collection: summer 1993, one lab campaign, no per-row date; type Experimental Results.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the biochemical sample) because [EXP.meets] a new leaf and [EXP.repeated] each leaf has two spectra and several leaves share one biochemical analysis; open: the pooled-sample key (the `Sample_#` series and the shared values), and species held out ([L-EXP.kind]).
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245; pooled into Ji et al. 2024 (cited there as Hosgood et al. 1994).
- Better data: Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra; for the biochemistry, `ecosis_cabo_2018_2019_leaf_spectra` (existing record, 7,821 spectra with pigments, fibre and elements).
- Papers and pages: the JRC report (on EcoSIS as a PDF), OPTICLEAF; widely used for PROSPECT (Jacquemoud and Baret's line of work).
- Metric: none found (the report publishes data, no task; EcoSIS page, OPTICLEAF), so the fallback `rmse` (MET-11); inputs none.
- Risks for /add-dataset: about 65 units for the biochemical targets (TP-5, `Too Small` likely) and 330 leaves for LMA/EWT; -999 codes (CLEAN); reflectance and transmittance of one leaf are two views (one per task, or both as one row); `Outdated` is a note only (SEL-18); a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md), though Lambda-19 spectra are not averaged.
- Priority: gap 0, use case 0 (no actor in the source), source + (JRC report, OPTICLEAF, EcoSIS), shape 0 (330 leaves), risk - (better data: Ji et al. pools it).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- LOPEX93 leaf optical properties with biochemistry (JRC Ispra 1993, EcoSIS): targets: EWT, LMA, N, C, H, O, lignin, cellulose, chlorophyll a/b, carotenoids; regression; 660 spectra (reflectance and transmittance) x 2151 bands; access: open (EcoSIS 'Other (Open)'; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Classic reference set; ~5 replicate spectra per leaf sample: group by sample.
