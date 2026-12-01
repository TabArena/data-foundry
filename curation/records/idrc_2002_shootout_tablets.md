---
unique_name: idrc_2002_shootout_tablets
name: IDRC 2002 Shootout pharmaceutical tablets
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
original_source: Website
year: '2002'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://eigenvector.com/resources/data-sets/
- https://eigenvector.com/wp-content/uploads/2019/06/nir_shootout_2002.mat_.zip
- '# the original IDRC page (live site answers 403; Web Archive copy of 2011-09-03)'
- http://www.idrc-chambersburg.org/shootout_2002.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: the IDRC 2002 Shoot-out: NIR transmittance spectra of 654 pharmaceutical tablets, each measured on two FOSS Multitab instruments, with the assay of the active ingredient (152-239 mg against a nominal 200 mg), tablet weight and hardness; a classic chemometrics benchmark for tablet content and calibration transfer, small and from 2002.
- Source: International Diffuse Reflectance Conference (IDRC), Shoot-out 2002 (coordinator Fred McClure; tablets from Gary E. Ritchie, Purdue Pharma), page idrc-chambersburg.org/shootout_2002.htm (read in the Web Archive copy of 2011-09-03; the live site answers 403): "Spectra of 654 pharmaceutical tablets from two Multitab spectrometers ... All tablets were measured in the transmittance mode. Each individual tablet was subsequently analyzed for ASSAY value, tablet weight, and tablet hardness. All log (1/T) spectra cover the region from 600 to 1898 nm in 2 nm increments"; per instrument a calibration file (155 spectra), a file of 460 and one of 40 (the text calls them validation and test, the file list the other way round); "Spectra from Inst#1 and Inst#2 appear in the same order"; "The name of the active ingredient in these tablets can not be disclosed for proprietary reasons." Eigenvector Research's copy (`nir_shootout_2002.mat`, 5.4 MB, downloadable, not opened) is today's usual source; neither page states a licence.
- Use case: a pharmaceutical manufacturer checks the active content of intact tablets without destroying them and moves the calibration to a second instrument (the shoot-out: "develop the best possible calibration for the ASSAY value on one instrument, and to provide the best means of transferring the calibration to the other instrument"); fit approximate (the actor implied); collection: one set of tablets, no dates (`Samples: No Time Dimension`), each tablet scanned on both instruments (`Entities: Recur`); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the tablet) because [EXP.meets] new tablets of the kind held and [EXP.repeated] each tablet has a spectrum per instrument (one row with both spectra leads to [L-EXP.random]); open: the transfer use ([EXP.meets] another instrument, the Place step) has two instruments only, too few groups, so a fixed train-on-one, test-on-the-other design would be the curator's call.
- Siblings and duplicates: `ucph_tablets_nir` (`TBD -> 2nd Tier`, 310 tablets of another study), `raman_pharmaceutical_ingredients` (draft PR 134, another dataset); no duplicate (grep IDRC, shootout, tablet). External collections: Eigenvector's data sets page; widely used in calibration-transfer papers.
- Better data: found as better data for `ucph_tablets_nir`; the quick look found nothing larger.
- Papers and pages: the IDRC page; Eigenvector's page; calibration-transfer papers that use it (not read).
- Metric: the shoot-out's scoring is not on the archived page (looked: the IDRC page and Eigenvector's), so the fallback `rmse` on the assay in mg (RMSEP is the field's habit) (MET-8); inputs none.
- Risks for /add-dataset: weight and hardness were measured with the assay after the scan (weight tracks the assay in mg: whether either is a feature is a LEAK-1 question, and the assay per weight is a second framing); the assay range may come from designed batches (no batch id named); the .mat file needs a reader; no licence stated (a note); `Spectral Data`: spectra.md is the guide (NIR transmittance as log(1/T), CLEAN-26).
- Priority: gap 0, use case 0 (the actor implied), source + (the conference's documented shoot-out), shape 0 (654 tablets), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `ucph_tablets_nir`: 654 tablets on two NIR spectrometers with calibration, validation and test sets; no stated licence.
