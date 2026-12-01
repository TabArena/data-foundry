---
unique_name: tian2026_lsdr10_ps1_photometric_redshift
name: Tian, Wen and Xia 2026 photo-z catalogue (DESI DR1 + SDSS DR19 trained, LS DR10 / PS1 DR2 imaging)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.26310
original_source: Other
year: '2026'
collection_period: Not applicable (model output)
domain: physics & astronomy
problem_type: Regression
source_links:
- https://doi.org/10.5281/zenodo.18410731 (cited with the reference; not confirmed to be the catalogue)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, SEL-3): a catalogue of a neural network's photometric-redshift predictions for 552 million galaxies; its only redshift column is the model's own output, so it has no observed target to learn.
- Source: Da-Chuan Tian, Zhong-Lue Wen, Jun-Qing Xia, "Photometric Redshift PDFs via Neural Network Classification for DESI Legacy Imaging Surveys and Pan-STARRS", arXiv 2602.01548 (2026), ApJS (doi 10.3847/1538-4365/ae6641); catalogue on Zenodo (doi 10.5281/zenodo.18410731, v1 2026-04-15, CC BY 4.0, 45.8 GB in 24 files by RA slice; a v2.0 on LS DR11 exists). As published: RA, Dec, photo-z mean, mode and uncertainty, priority, LSDR10 / PS1DR2 flags, a 40-bin PDF.
- Why out: the paper's catalogue description lists "source coordinates (RA, Dec), photometric redshift estimates" and the PDF; no spectroscopic redshift and no training set are released (read in the arXiv HTML, 2026-12-01). A model's prediction is no observed outcome or expert annotation (SEL-3); the label a benchmark would learn is the authors' network.
- The real task behind it: photo-z from Legacy Surveys or Pan-STARRS photometry against DESI DR1 and SDSS DR19 spectroscopic redshifts (11.4M spectra, 3.96M matched for LS DR10 six bands, 6.76M for PS1 DR2; paper Sec. 2). That table can be built from public DESI DR1 and Legacy Surveys data, which `desi_dr1_star_galaxy_quasar` already covers (DESI DR1 with Legacy Surveys photometry); photo-z siblings `happy_teddy_sdss_photo_z`, `desi_bgs_photometric_redshift`, `lsst_desc_dc1_photometric_redshift`.
- Metric: sigma_NMAD and the outlier fraction (|dz|/(1+z) > 0.15), with bias and sigma; CRPS is the training loss (paper, evaluation section).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 45: "[2611.26310] Feature redundancy, redshift, and class-prior effects in SDSS--WISE photometric classification" (https://arxiv.org/abs/2611.26310).
- Tian, Wen and Xia 2026 photo-z catalogue (DESI DR1 + SDSS DR19 trained, LS DR10 / PS1 DR2 imaging): photometric redshift catalogue used as an external feature (0.001 < z < 2, galaxy-optimised); access: open (Zenodo, unverified); the paper's use: External photo-z feature: +0.006 to +0.009 macro-F1; remarks: A model output catalogue, not a labelled dataset; a scout could check whether it ships the spectroscopic training set (a real photo-z regression table).
