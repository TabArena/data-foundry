---
unique_name: ecosis_bnl_crop_drought_leaf_spectra
name: 'Brookhaven droughted and watered crops: leaf reflectance, biochemistry and physiology (EcoSIS), with the Cucurbita pepo field study'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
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
year: '2020'
collection_period: 2018-2019
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/hyperspectral-leaf-reflectance--biochemistry--and-physiology-of-droughted-and-watered-crops
- https://ecosis.org/package/hyperspectral-leaf-reflectance--biochemistry--and-physiology-of-droughted-and-watered-crops
- https://data.ecosis.org/dataset/leaf-and-canopy-spectroscopy-and-biochemical-data-of-field-grown-cucurbita-pepo-under-two-stresses
- https://doi.org/10.21232/UTK8zaW4
- https://doi.org/10.1093/jxb/erab255
- https://doi.org/10.21232/RLmYbmE3
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: drought experiments on seven crops at Brookhaven (glasshouse 2018, field 2019): 2,462 leaf (and 118 canopy) spectra, of which 727 have lab-measured LMA, RWC, starch, sugars, protein, proline or ABA; a real stress-metabolite task, but labels on 30% of the rows and plants measured up to 26 times.
- Source: Burnett, Serbin, Davidson, Ely and Rogers, "Detection of the metabolic response to drought stress using hyperspectral reflectance", Journal of Experimental Botany (2021), doi 10.1093/jxb/erab255 (not read); data on EcoSIS, "Hyperspectral leaf reflectance, biochemistry, and physiology of droughted and watered crops" (Brookhaven National Laboratory, 2020-06-23, CC BY), doi 10.21232/UTK8zaW4: "Spectral data were collected on a range of crop plants in drought experiments using a PSR+ spectrometer with SVC leaf clip. Biochemical data were collected using standard laboratory techniques." The companion package "Leaf and canopy spectroscopy and biochemical data of field-grown Cucurbita pepo under two stresses" (715 spectra, doi 10.21232/RLmYbmE3; Burnett et al., Plant Cell & Environment, doi 10.1111/pce.14056) says its drought and control rows "are also included" here; it adds only the sink-limited plots. As published (metadata of the export streamed, spectra discarded): 2,462 rows x 2,151 bands (350-2500 nm), 43 metadata columns; `uniquefield` unique per row; species field pumpkin 920, cayenne pepper 498, Carolina poplar 411, radish 214, sunflower, sorghum and one more; glasshouse 2,009 rows (128 plants), field 453 (12 plots, 3 reps); `Treatment` watered 1,254, droughted 1,208; `Days_Into_Treatment` 0-37; lab traits on 727 rows (LMA 726, RWC 725, protein and proline 718, starch 714, sugars about 712, ABA 650, elemental C and N 495); gas exchange on 294.
- Measured, not predicted: PLS on all rows' spectra fits LMA, starch and protein in-sample at R2 0.47-0.88 and fails in ordered 5-fold CV, the behaviour of a lab reference with grouped rows, not of a model output.
- Use case: a plant physiologist or breeder detects the drought response (metabolites, water status) of crops from leaf spectra instead of destructive assays; the paper's aim, actor generic, fit approximate; collection: designed watering treatments, plants measured repeatedly over the treatment (`Samples: No Time Dimension`, `Time: Within Entity` by `Days_Into_Treatment` and date), several rows per plant (`Entities: Recur`); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the plant or field plot) because the model meets new plants of these crops [EXP.meets] and each plant has several dated samples [EXP.repeated]; open: whether the use case is a new crop species ([L-EXP.kind] by species), and the glasshouse-to-field transfer (Place step).
- Siblings and duplicates: the Cucurbita pepo package (overlaps, one candidate, this record); `ecosis_nasa_fft_leaf_spectra_traits` (same group, Serbin), `ecosis_hyspiri_leaf_canopy_traits` and other `ecosis_*` records of this run (other campaigns); draft PR 134 holds Raman records only. No duplicate (grep droughted, UTK8zaW4, cucurbita).
- Better data: none found for drought metabolites (EcoSIS search for drought, crop and metabolite packages; GreenHyperSpectra's traits do not include starch, sugars or proline).
- Papers and pages: Burnett et al. 2021 (JXB); Burnett et al. 2021 (PCE, C. pepo).
- Metric: the papers' measures not read (PLSR R2 and RMSE are the field's habit), so the fallback `rmse` on the chosen trait (MET-1, MET-5); inputs none.
- Risks for /add-dataset: only 727 rows carry a lab trait, and each trait is a separate task (USE-5); `Treatment`, `Days_Into_Treatment` and `Pre_or_Post_Treatment` are design factors (features or not, by the use case; LEAK-1 for a treatment target); canopy-paired rows (118) are another view (drop or separate); plants recur up to 26 times (SPLIT-23).
- Priority: gap 0, use case 0 (approximate), source + (paper, EcoSIS package with DOI), shape 0 (727 labelled rows, seven species), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Brookhaven droughted and watered crops: leaf reflectance, biochemistry and physiology (EcoSIS), with the Cucurbita pepo field study: targets: LMA, starch, protein, glucose, proline, RWC (regression), treatment (class); 2,462 spectra (crops 2018-2019) + 715 (C. pepo 2019) x 2151 bands; access: open (EcoSIS CC BY 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Two catalogue entries are one package; the C. pepo package is the same lab and the 2019 BNL field season, likely overlapping: one candidate.
