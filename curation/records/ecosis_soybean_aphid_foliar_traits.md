---
unique_name: ecosis_soybean_aphid_foliar_traits
name: Soybean foliar traits under aphid pressure, leaf spectra (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Time: Within Entity'
- 'Entities: Recur'
- Multi-target
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2016'
collection_period: Jul 2013 - Aug 2013
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.ecosis.org/dataset/productivity-and-characterization-of-soybean-foliar-traits-under-aphid-pressure
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16, PROV-3): the package's "leaf biochemical traits" are estimates computed from the same spectra, not lab measurements: a linear model of the shipped spectra reproduces LMA exactly, and LMA is negative on 14 leaves.
- Source: Aditya Singh (UW-Madison EnSpec), "Productivity and Characterization of Soybean Foliar Traits Under Aphid Pressure", EcoSIS (package of 2016-02-02, year 2013, CC BY): "Leaf-level spectra obtained from soybeans grown in the UW-Madison greenhouse in July-August 2013 ... Leaf biochemical traits characterized included contents of carbon, cellulose, nitrogen, fiber, lignin, chlorophyll A, chlorophyll B, and carotenoids, and leaf mass per area (LMA)"; the study's abstract (Singh, Serbin, Kucharik and Townsend, AGU Fall Meeting 2014): they "employed full-range (400-2500 nm) field and laboratory spectroscopy to rapidly characterize" foliar traits, giving "a much larger dataset of key model parameters ... than would be possible through traditional measurements". As published (metadata of the export streamed, spectra discarded): 1,131 rows x 2,151 bands, 26 metadata columns; every one of the nine traits is filled on all 1,131 rows with 8-9 decimals; 42 plants, 6 reps, 5 aphid treatments, 22 dates.
- Measured on the data: `gmm2_LMA` ranges from -9.17 to 74.1 with 14 negative values (a leaf cannot have a negative mass per area), and chlorophyll b exceeds chlorophyll a at the low end; PLS regression on the shipped 400-2400 nm spectra of the first 400 rows reaches 5-fold CV R2 1.0000 for LMA (30 components; 0.9999 with 20), 0.996 for N and 0.986 for chlorophyll a. A lab reference gives 0.6-0.9 (the NASA FFT and CABO packages measured the same way: 0.62-0.88). The traits are a fitted model's output of the spectra, so the task would score how well a model recovers that model.
- Use case: estimating soybean foliar traits under aphid stress from spectra is a real task, but these rows hold no measured target for it.
- Siblings and duplicates: `ecosis_nasa_fft_leaf_spectra_traits` (same lab, measured traits, `TBD -> Yes`), other `ecosis_*` records of this run; no duplicate.
- Papers and pages: the EcoSIS package; the AGU 2014 abstract (Paper 31342). No paper with the lab references found.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Soybean foliar traits under aphid pressure, leaf spectra (EcoSIS): targets: N %, C %, fibre, lignin, cellulose, LMA, chlorophyll, carotenoids (regression), treatment; 1,131 spectra x 2151 bands; access: open (EcoSIS CC BY 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Greenhouse; check that traits are lab-measured (description says 'leaf biochemical traits characterized').
