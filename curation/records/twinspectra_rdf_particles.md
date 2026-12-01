---
unique_name: twinspectra_rdf_particles
name: 'TwinSpectra: refuse-derived fuel particles on ASD FieldSpec and MicroNIR (Zenodo)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2026'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Multiclass Classification
source_links:
- https://zenodo.org/records/18471662
- https://zenodo.org/api/records/18471662/files/measurements_2151.csv/content
- https://zenodo.org/api/records/18471662/files/measurements_125.csv/content
- https://doi.org/10.1016/j.dib.2026.112920
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 360 refuse-derived-fuel particles of six material groups (60 each), each scanned twice, on an ASD FieldSpec 4 (350-2500 nm, 2,151 bands) and a Viavi MicroNIR (908-1676 nm, 125 bands); a real sorting task but small, and the source's folds split a particle's two scans.
- Source: Fischer, Bikhit, Wrześniowski, Niepala, Mielcarek, (Illana-Mahiques), Ruszczak, "TwinSpectra - Spectroscopic scans of refuse-derived fuel particles", Data in Brief 67:112920 (2026), doi 10.1016/j.dib.2026.112920 (ScienceDirect returned 403, not read); data on Zenodo 18471662 (2026-02-03, CC BY 4.0). As published: `measurements_2151.csv` (718 rows) and `measurements_125.csv` (720 rows), columns `id, sample, group, fold` and the reflectance bands; `group` is Foam, Foil, Rubber, Textile, PC (paper or cardboard) or 3D, 120 rows each in the 125-band file. Previewed the 125-band file: 360 `id`s with exactly two rows each, same group, and 293 of the 360 ids have their two rows in different `fold`s.
- Use case: a cement plant (or an RDF supplier) identifies the material of fuel particles on the feed to control the fuel's quality; the Zenodo page says the data "aims to enable the development of remote sensing detection algorithms" for particles "sampled during the cement manufacturing process"; actor not named, fit approximate; collection: particles sampled once and measured in two sessions, no dates (`Samples: No Time Dimension`), two scans per particle (`Entities: Recur`); type `Experimental Results` (a closed set of specimens measured by a protocol).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the particle `id`) because the model meets new particles of the known groups [EXP.meets] and each particle was scanned twice [EXP.repeated]; open: whether the two scans are two sides or repeats, and whether `sample` dates or orders the sessions (it runs 0..719, one per row).
- Siblings and duplicates: none (grep twinspectra, refuse-derived, 18471662); other nirs4all-catalogue records of this run (`perten_cereals_nir`, `illicit_drugs_portable_nir`, `hawaii_avocado_nir`); spectral records `mango_dmc_nir`, `open_soil_spectral_library`; draft PR 134's records are Raman, none of these particles. External collections: the nirs4all catalogue behind arXiv 2611.31245 (`collections`).
- Better data: none found (Zenodo and web search for RDF or waste-plastic NIR particle sets; a light-field image set of RDF particles in a kiln exists, another modality).
- Papers and pages: the Data in Brief paper; the Zenodo record with `baseline_model.ipynb` (RidgeClassifier over the five `fold`s).
- Metric: the baseline notebook reports accuracy and weighted F1 over the source's folds, a baseline's habit, not a deliberate choice (MET-1, MET-5); so the fallback `log_loss`; inputs none.
- Risks for /add-dataset: the shipped `fold` puts the two scans of 293 particles on both sides; group by `id` and do not use `fold` (LEAK-17, SPLIT-23); two instruments are two tables (one task per instrument, or one chosen; the 2,151-band file has 718 rows, two fewer); `sample` is a row number, not a feature; a spectrum declared as such (CLEAN-26, spectra.md); 60 particles per class gives about 12 per class per test fold (TP-5).
- Priority: gap + (multiclass is thin), use case 0 (actor not named), source + (Data in Brief paper and Zenodo record), shape - (360 particles), risk - (the source's folds leak the repeat scans).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- TwinSpectra: refuse-derived fuel particles on ASD FieldSpec and MicroNIR (Zenodo): target: particle material group (class); 718 + ~50 spectra x 2151 / 125 bands, with the source's folds; access: open (CC BY 4.0, Zenodo 18471662); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Cement-plant sorting use case; source ships subset folds.
