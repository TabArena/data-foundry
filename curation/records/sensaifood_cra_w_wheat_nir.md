---
unique_name: sensaifood_cra_w_wheat_nir
name: sensAIfood CRA-W grain NIR (set 3)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
original_source: Other
year: '2025'
collection_period: 1992-2018
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5281/zenodo.16108496
- https://zenodo.org/records/16108496
- https://zenodo.org/api/records/16108496/files/sensAIfood_CRAW.zip/content
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: the CRA-W (Belgium) part of the sensAIfood grain NIR collection: wheat protein on 5,046 spectra (FOSS NIRSystem 5000, 1100-2498 nm) over the harvests 1992-2018, with smaller barley, maize, spelt and durum sets for protein and moisture; a real grain-analysis task with a harvest year per row.
- Source: sensAIfood (COST Action CA19145), "3) sensAIfood cereal NIR data (wheat, maze, barley, spelt) and reference protein and moisture (CRA-W set)", Zenodo doi 10.5281/zenodo.16108496, 2025-07-18, CC BY 4.0, contributed by CRA-W (Centre wallon de Recherches agronomiques, Vincent Baeten). As published (the zip's listing and two files previewed by range requests): 19 CSVs in `Protein/`, `Moisture/` and `Moisture_and_Protein/`, each with a metadata xlsx; `Wheat_sensAIfood_Protein_5046_NIRS5000_CRAW.csv` (metadata: FOSS NIRSYSTEM-5000, 1100-2500 nm at 2 nm, Belgium, years 1992, 1993 and 1997-2018, protein by Kjeldahl with factor 5.7 on dry matter, the moisture column "filled with zero values"), `Barley_..._Protein_2096_NIRS5000`, `Wheat_..._Moist_3305_NIRS5000`, and FOSS XDS sets of 45-636 rows (400-2500 nm); columns `ID, Spectrometer, Cereal, Variety, Country, Year, Moisture, Protein`, then the spectrum (maize protein file: 549 rows x 708 columns). The deposit warns that the protein references differ between files ("DM=6.25, DM=5.7, as-is, etc.").
- Use case: a grain buyer, mill or breeder measures the protein of each lot with an NIR analyser instead of Kjeldahl, calibrated on past harvests; the deposit names no actor; fit approximate; collection: harvest samples over 1992-2018 with the year per row (`Samples: Over Time`, `Time: Dated`), the reference by lab analysis of the same sample (with the features); type `Experimental Results` (a research centre's samples measured by protocol, as `perten_cereals_nir`).
- Split: leaf [L-ORDER.windows] (Temporal · windows on the harvest year) because [EXP.meets] later samples, harvest after harvest, and [ORDER.windows] 24 harvests hold three windows; the harvest-year study on this file finds a spectrum's nearest neighbour in the same harvest year 67% of the time against 6% by chance (Zenodo 24101518); open: one task per file (wheat protein as the main one) or several.
- Siblings and duplicates: `perten_cereals_nir` (`TBD -> 2nd Tier`, the Perten set of the same series, another contributor); no record of the Grainit (Zenodo 15838272) or Cordoba (Zenodo 16759587) sets; no duplicate (grep sensAIfood, 16108496, CRA-W). External collections: the nirs4all catalogue (arXiv 2611.31245) holds the Perten set; this one not checked.
- Better data: found as better data for `perten_cereals_nir`; the quick look found nothing larger (the series' other sets are smaller).
- Papers and pages: the Zenodo deposit; "Harvest-Year-Blocked Validation of a Near-Infrared Wheat Protein Calibration and Its Transfer to Other Laboratories and Instruments" (Food Analytical Methods, 2026; code and description at Zenodo 24101518, read): leave-year-out on 1992-2015, the harvests 2016-2018 a locked test set, transfer to Cordoba and to the XDS instrument.
- Metric: none defined by the deposit; the 2026 study reports RMSE on year-blocked splits, the field's habit, so the fallback `rmse` (MET-5, MET-8); inputs none.
- Risks for /add-dataset: mixing files mixes protein bases (one file per task, or harmonise from the metadata); moisture zero-filled where absent (a sentinel, CLEAN); spectrometers differ between files (a place key); `Variety` mostly unknown; `Spectral Data`: spectra.md is the guide (NIR spectra, the state to read from the metadata, CLEAN-26).
- Priority: gap 0, use case 0 (no actor named), source + (Zenodo deposit with per-file metadata, and a study on it), shape + (5,046 wheat samples over 24 harvests), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `perten_cereals_nir`: wheat protein 5,046 spectra (FOSS NIRSystem 5000), harvests 1992-2018, plus barley, maize and moisture sets; CC BY 4.0.
