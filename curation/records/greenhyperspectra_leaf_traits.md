---
unique_name: greenhyperspectra_leaf_traits
name: GreenHyperSpectra leaf and canopy reflectance traits
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Lost'
original_source: Other
year: '2025'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
source_links:
- https://huggingface.co/datasets/Avatarr05/GreenHyperSpectra
- https://arxiv.org/abs/2507.06806
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: GreenHyperSpectra's labelled set: 7,897 canopy reflectance spectra (400-2500 nm) from 50 source datasets with up to eight field-measured vegetation traits (LMA 4,062 rows, N 3,031, water 2,782, chlorophyll 2,593, LAI 1,656, carotenoids 1,873, anthocyanins 644); a multi-source trait-retrieval set with a leave-datasets-out protocol, sparse per trait, CC BY-NC 4.0.
- Source: Cherif, Ouaknine, Brown, Dao, Kovach, Lu, Mederer, Feilhauer, Kattenborn and Rolnick, "GreenHyperSpectra: A multi-source hyperspectral dataset for global vegetation trait prediction", arXiv 2507.06806 (2025; read in part); data on Hugging Face `Avatarr05/GreenHyperSpectra` (created 2025-05-14, card licence CC BY-NC 4.0); the labelled data are the compilation of Cherif et al. 2023 (Remote Sensing of Environment 292:113580). As published (the labelled file streamed for its id and trait columns, spectra discarded): `labeled_all/all.csv`, 7,897 rows: an index, `dataset` (ids 1-50; the largest 1,825 rows, the smallest 14), reflectance at each nm from 400 to 2500, then `cab`, `cm`, `cw`, `LAI`, `cp`, `cbc`, `car`, `anth` in area units, mostly empty per row; `labeled_splits/` a stratified 80/20 of it; `unlabeled/` 36 files of about 138,000 proximal, airborne and spaceborne spectra.
- Measured, not predicted: the paper takes trait values from "direct field measurements" or "community-weighted means" from ground-measured species composition; no source of spectrum-predicted traits is named in the parts read; `cbc` is derived (`cm` minus `cp`), and mass-based traits were converted to area units.
- Use case: a remote-sensing team maps vegetation traits from hyperspectral reflectance across ecosystems and sensors; the paper's aim, actor generic; fit approximate; collection: field campaigns of 50 studies, no date per row in the release (`Samples: Over Time`, `Time: Lost`); type `Survey` (field sampling, compiled, as the `ecosis_*` records).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the source dataset) because [SUR.meets] campaigns and places outside those sampled (the paper's out-of-distribution protocol leaves five datasets out) and [PLACE.several] 50 datasets; open: the in-distribution use ([SUR.meets] inside, the Fill-in step), and whether a dataset id stands for a site, a sensor or a study.
- Siblings and duplicates: the 15 `ecosis_*` records of this run, among them `ecosis_nasa_fft_leaf_spectra_traits` and `ecosis_cabo_herbarium_leaf_spectra`: leaf-level spectra, while this set is canopy-level per the paper, so few shared rows are expected (to check against the paper's source table); `ji2024_paired_leaf_traits_spectra` and `gsti_leaf_spectra_gas_exchange` (this batch, leaf-level compilations). Not a `Duplicate` (another source, PROV-4).
- Better data: found as better data for `ecosis_nasa_fft_leaf_spectra_traits` and `ecosis_cabo_herbarium_leaf_spectra`; the quick look found no larger labelled canopy set.
- Papers and pages: Cherif et al. 2025 (arXiv 2507.06806); Cherif et al. 2023 (RSE).
- Metric: R2 and nRMSE (RMSE over the 1-99% quantile range) per trait, R2 the one the text leans on, no single ranked criterion (MET-5), so the fallback `rmse` on the chosen trait (MET-8); inputs none.
- Risks for /add-dataset: one trait per task (sparse columns, USE-5); `cbc` is `cm` minus `cp` (LEAK-1 if co-traits ship as features); which labelled spectra are airborne or spaceborne pixels (remote-sensing spectra are image-derived, SEL-13; proximal canopy spectra are measurements, SEL-15), to read in the paper's source table; dataset ids without names in the file; community-weighted means are plot values built from species traits (a weaker target); CC BY-NC 4.0 (a note); `Spectral Data`: spectra.md is the guide.
- Priority: gap 0, use case 0 (approximate), source + (paper and dataset card), shape + (7,897 rows, 50 groups), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `ecosis_nasa_fft_leaf_spectra_traits, ecosis_cabo_herbarium_leaf_spectra`: re-compilation of EcoSIS and other leaf spectra with 8 traits, about 7,300 labelled rows (estimated), CC BY-NC 4.0.
