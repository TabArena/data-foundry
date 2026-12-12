---
unique_name: walnut_kernel_moisture_nir
name: Walnut kernel moisture content, NIR diffuse reflectance (Dryad)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2021'
collection_period: Unknown
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.5061/dryad.xksn02vfp
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 136 ground walnut-kernel samples whose moisture was raised by humidifying them in a closed container, each with a NIR diffuse-reflectance spectrum (780-2,500 nm); tiny, and the moisture range is made by the design.
- Source: Peng et al., "Spectra of walnut kernel for moisture content measurement", Dryad 10.5061/dryad.xksn02vfp (2021-03-16, CC0, one file `Measured_value+Raw_spectral_data.xlsx`, 2.3 MB; no related article linked, though the abstract speaks of "this paper"). Methods: kernels from Aksu, Xinjiang, crushed and sieved; "the method of moisture absorption in a closed container was adopted" at 20 C; DS2500 spectrometer, "All data were obtained in triplicate and the mean value was used"; "the spectra of 136 walnut kernel samples with different moisture contents were collected". The catalogue counts 136 x 860 bands. Previewed: nothing.
- Use case: a walnut processor checks kernel moisture before storage or oil extraction ("of great significance to the quality evaluation and oil extraction process", abstract); actor implied; fit approximate (moisture set by conditioning, one origin); collection `Samples: No Time Dimension` (designed conditioning, no dates); type `Experimental Results`.
- Split: leaf [L-EXP.random] because [EXP.meets] new samples and [EXP.repeated] no (triplicates averaged); open: whether samples share a conditioning batch or time (a hidden group, SPLIT-30).
- Siblings and duplicates: no record of this data (searched walnut, the DOI). External collections: nirs4all (`dryad_walnut_moisture_nir_manual`).
- Better data: none found (quick look limited to the Dryad page).
- Papers and pages: the Dryad deposit; the paper it names is not linked (not found).
- Metric: R2 and RMSEP of the selected PLS model, one of several (MET-1), so the fallback `rmse` on moisture; inputs none.
- Risks for /add-dataset: 136 samples (`Tiny Data`, TP-5, close to `Too Small` for a regression of this kind); the reference method for moisture is not stated on the page; the conditioning design may make moisture an easy, nearly one-band task (TP-2, a probe).
- Priority: gap 0, use case 0 (actor implied, design-made range), source 0 (a Dryad deposit without a linked paper), shape 0 (136 samples), no further risk point.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Walnut kernel moisture content, NIR diffuse reflectance (Dryad): target: moisture content %; regression; 136 samples x 860 bands; access: open (CC0, Dryad 10.5061/dryad.xksn02vfp); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Small (136) but a clean lab reference; moisture may be set by a drying design (check).
