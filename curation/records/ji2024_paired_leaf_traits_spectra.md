---
unique_name: ji2024_paired_leaf_traits_spectra
name: Paired leaf traits and leaf spectra compilation (Ji et al. 2024)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Github
year: '2024'
collection_period: 1993-2019
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/UW-GCRL/PLSR_trait_models_evaluation
- https://doi.org/10.1111/nph.19807
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 47,393 leaf reflectance spectra (450-2400 nm at 10 nm) compiled from 37 datasets with LMA (45,417), chlorophyll (6,840), carotenoids (4,233) and EWT (3,581); large, but 55% of its rows come from one Madison package of repeated scans on three spectrometers, 831 rows carry traits predicted from spectra, and it repackages EcoSIS data with no licence file.
- Source: Ji, Li, Hao, Shiklomanov, Yang, Townsend, Dashti, Nakaji, Kovach, Liu, Luo and Chen (UW-Madison and others), "Unveiling the transferability of PLSR models for leaf trait estimation: lessons from a comprehensive analysis with a novel global dataset", New Phytologist (2024), doi 10.1111/nph.19807 (not read; the repository README read); data at github.com/UW-GCRL/PLSR_trait_models_evaluation (`datasets/Paired leaf traits and leaf spectra dataset.csv`, Git LFS, 200 MB; no licence file; repository created 2024-03-05). As published (streamed for the metadata columns, spectra discarded): 47,393 rows x 214 columns: reflectance 450-2400 nm at 10 nm (196 bands), then `Dataset ID`, `Dataset Name`, `Site ID`, `Sample date`, `English Name`, `Latin Name`, `PFT`, `Latitude`, `Longitude`, `Chla+b`, `Ccar`, `EWT`, `LMA`, `Foreoptic type`, `Instruments`, `Reference`, `Link to original dataset`, `DOI`; `Description of compiled dataset.docx` links each source (mostly EcoSIS packages; LOPEX93, ANGERS, Yang et al. 2016, a figshare set).
- Measured or predicted: one source is "2014 Cedar Creek ESR Grassland Biodiversity Experiment: Leaf-level Contact Data: Trait Predictions", whose EcoSIS page says "Leaf traits were predicted from spectral data": 831 rows (807 with LMA) whose target is a model output and must go; the two largest sources describe lab measurements (Madison: LI-3100 leaf area and dry mass; NEON: scanned area and oven-dry mass).
- Rows by source (counted from the stream): "Leaf level spectra and LMA for a set of trees, forbs, vines and grasses collected in Madison, WI" 25,968 (its EcoSIS package holds 43,054 spectra from an ASD FieldSpec 3, a PSR 3500+ and an SVC HR-1024i on leaves of summer 2016: several spectra per leaf), "Fresh Leaf Spectra to Estimate LMA over NEON domains in eastern United States" 6,312, NASA FFT dried leaves 1,986, maize under nitrogen stress 1,210, East Asian forest trees 1,106, NASA FFT fresh leaves 1,068, Cedar Creek ESR 831, and 30 sources of 48-779 rows; sample years 1993-2019 where given (empty for Madison, NEON LMA and three others).
- Use case: an ecologist or remote-sensing team estimates leaf traits from a leaf spectrum and needs a model that transfers to new sites, seasons and plant functional types (the paper's question); actor generic; fit approximate; collection: compiled campaigns of 1993-2019 with a sample date for most sources (`Samples: Over Time`, `Time: Dated`), repeated scans of one leaf in the largest source (`Entities: Recur`); type `Survey` (field and garden sampling, compiled, as the `ecosis_*` records).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the site) because [SUR.meets] places outside those sampled (the paper's leave-one-site-out and spatial CV) and [PLACE.several] 101 locations; open: PFT or season as the group (the paper tests all three), and the leaf key for Madison's repeated scans (no sample id in the file; the EcoSIS package has one).
- Siblings and duplicates: most of its sources are `ecosis_*` records of this run (`ecosis_lopex93`, `ecosis_nasa_fft_leaf_spectra_traits`, `ecosis_ngee_tropics_panama_leaf_spectra`, `ecosis_ngee_tropics_puerto_rico_leaf_spectra`, `ecosis_cedar_creek_pressed_leaves`, `ecosis_floating_emergent_macrophytes`, `ecosis_belgian_dune_leaf_spectra`, `ecosis_cabo_herbarium_leaf_spectra`, ...); `gsti_leaf_spectra_gas_exchange` and `greenhyperspectra_leaf_traits` (this batch). Not a `Duplicate` as a whole (a compilation with its own harmonisation, PROV-4), but its rows repeat those records' rows (PROV-6; which to ship is the curator's call).
- Better data: found as better data for several `ecosis_*` records (`ecosis_ngee_tropics_panama_leaf_spectra`, `ecosis_hyspiri_leaf_canopy_traits` and others); the quick look found no larger leaf-level set.
- Papers and pages: Ji et al. 2024 (New Phytologist); the repository README and source list.
- Metric: R2 and NRMSE side by side for PLSR under several validation schemes, none ranked (MET-5), so the fallback `rmse` on the chosen trait (MET-8); inputs none.
- Risks for /add-dataset: drop the Cedar Creek ESR "Trait Predictions" rows (a target predicted from the spectrum, PROV-3, SEL-5); group Madison's repeated scans by leaf (from the EcoSIS package) or the split leaks (SPLIT-23); three instruments and several foreoptics inside sources (SPLIT-30); traits sparse except LMA (one task per trait); spectra resampled to 10 nm by the compilers (`processed`, CLEAN-26); no licence file (the sources' licences apply, a note); `Spectral Data`: spectra.md is the guide.
- Priority: gap 0, use case 0 (approximate), source + (paper, repository, source list), shape + (47,393 rows, 101 locations), risk - (predicted targets in one source, a dominant source of repeated scans, rows shared with the `ecosis_*` records).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `several ecosis_* records`: 47,393 records from 37 datasets, LMA 45,417, EWT 3,581, pigments; resampled spectra; no licence file; may include predicted traits.
