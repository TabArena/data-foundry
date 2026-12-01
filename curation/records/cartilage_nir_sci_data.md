---
unique_name: cartilage_nir_sci_data
name: Articular cartilage NIR spectra with biomechanical and thickness references (Sci Data 2019)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2019'
collection_period: Unknown
domain: medical & healthcare
problem_type: Regression
original_data_state: Other
source_links:
- https://static-content.springer.com/esm/art%3A10.1038%2Fs41597-019-0170-y/MediaObjects/41597_2019_170_MOESM1_ESM.zip
- https://doi.org/10.6084/m9.figshare.7803845
- https://doi.org/10.1038/s41597-019-0170-y
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: raw NIR spectra (700-1050 nm) at 869 points of five equine fetlock joints, with cartilage thickness and indentation moduli as references; a real calibration task for arthroscopy, but only five joints hold the points, so a grouped split has five groups.
- Source: Sarin, Torniainen, Prakash, Rieppo, Afara and Töyräs (University of Eastern Finland), "Dataset on equine cartilage near infrared spectra, composition, and functional properties", Scientific Data 6:164, 2019 (doi 10.1038/s41597-019-0170-y); data on figshare 10.6084/m9.figshare.7803845 (v2 2019-08-29, CC0, one MATLAB file `nirs_and_references_revised.mat`, 26.7 MB; the record's start link is the article's supplementary ISA-Tab zip). As published (article): "NIRS measurements from 869 different locations across the articular surfaces of five equine fetlock joints"; 44 areas of interest of 5 x 5 grid points (231 points left out: eroded cartilage or preservation limits); each spectrum the mean of three consecutive readings; "The NIR spectra included in this dataset has not been preprocessed in any way"; references: thickness (OCT), instantaneous, equilibrium and dynamic moduli (indentation; protocol 2 on 202 points), and on a subset proteoglycan, collagen and fibre orientation (densitometry, FTIR, PLM). The shortlist's "bovine" is wrong: the joints are equine. Previewed: nothing (the article and the figshare listing only).
- Use case: an orthopaedic surgeon reads a NIR probe during arthroscopy to grade cartilage instead of the "subjective and unreliable" visual grading (abstract); the authors offer the data "as a model of human cartilage or to advance equine veterinary research"; fit approximate (ex vivo horse joints from a slaughterhouse); collection `Samples: No Time Dimension` (designed measurements on five specimens, no dates), `Entities: Recur` (many points per joint and per area of interest); type `Experimental Results`.
- Split: leaf [L-EXP.item] because [EXP.meets] a new joint (a new item of the kind the data holds) and [EXP.repeated] yes (points within joints and areas); open: whether the .mat keeps the joint and area ids, and the enough-groups check with five joints (the area of interest, 44 groups, is the fallback group).
- Siblings and duplicates: none of this data among `curation/records/` (searched cartilage, the DOIs); the nirs4all records of this run (item 51) are other spectra; Spectral Data siblings `open_soil_spectral_library`, `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition` and the Raman records of draft PR 134 are other tasks. External collections: the nirs4all catalogue (`cartilage_spectroscopy_scientificdata_nir`) behind arXiv 2611.31245.
- Better data: none found (quick look: web search for open human, bovine or equine cartilage NIR datasets with biomechanical references found only this one).
- Papers and pages: the Sci Data article; the measurements were first reported in Sarin et al. 2016 and 2017 (not read); arXiv 2611.31245 uses the catalogue without per-dataset scores.
- Metric: none found in the data article (it reports no model scores; the earlier PLS papers not read), so the fallback `rmse` on the chosen reference (MET-1); inputs none.
- Risks for /add-dataset: which target (thickness on all 869 points; the moduli on fewer, one task per target or a choice); the grouping key must come from the .mat (SPLIT-23, LEAK-17); neighbouring grid points of one area are near-copies; MATLAB container (`Other`); the spectral range kept by the authors is 700-1050 nm of a 200-1160 nm instrument (keep what ships, spectra.md).
- Priority: gap 0, use case 0 (approximate: ex vivo equine model of a clinical use), source + (Sci Data article and figshare), shape 0 (869 points of five joints), risk - (five groups only).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Articular cartilage NIR spectra with biomechanical and thickness references (Sci Data 2019): targets: cartilage thickness, instantaneous/equilibrium/dynamic moduli (regression), joint/bone type (class); 869 spectra x 812 NIR bands; access: open (CC BY 4.0, Scientific Data supplement); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Bovine knee cartilage measured ex vivo; references from indentation tests and thickness. Several spectra per joint location: group by joint/animal.
