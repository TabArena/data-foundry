---
unique_name: blueberry_phenomic_nir
name: 'Blueberry breeding: leaf and fruit NIR to predict fruit quality (Plant Phenome J. 2025 supplement)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2024'
domain: biology & life sciences
problem_type: Regression
source_links:
- https://acsess.onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1002%2Fppj2.70010&file=ppj270010-sup-0001-SuppMat.zip
- https://doi.org/10.1002/ppj2.70010
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: a breeding programme's 372 blueberry genotypes over two years with leaf and fruit NIR spectra and fruit-quality traits, a real early-selection use case, but small and the supplement could not be previewed.
- Source: Adunola, Tavares Flores, Azevedo, Casorzo, Ghimire, Ferrão and Munoz (University of Florida blueberry breeding), "Phenomic-assisted selection: Assessment of the potential of near-infrared spectroscopy for blueberry breeding", The Plant Phenome Journal 7:e70010 (published 2024-11-27, CC BY-NC-ND 4.0), doi 10.1002/ppj2.70010; data in the supplement `ppj270010-sup-0001-SuppMat.zip` (Wiley returned 403 to a scripted client, not previewed). As published (abstract and the run's catalogue note): "we compared phenomic and GS in 372 genotypes, which were phenotyped for multiple fruit quality traits across 2 years"; NIR of leaves, fruit and juice; 123 bands; traits such as bloom and firmness (also sweetness and acidity in the summary).
- Use case: the breeder selects seedlings for fruit quality early: "the use of phenomic selection could enable selection in the early stages, where thousands of seedlings are visually selected, and the use of genomic selection (GS) is cost-prohibitive" (abstract); fit direct for leaf spectra (seedling stage), approximate for fruit spectra; collection: two seasons of the same genotypes (`Samples: Over Time`, `Time: Dated` by year, `Entities: Recur`); type `Experimental Results` (a breeding trial's genotypes).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the genotype) because the breeder meets new seedlings of the population [EXP.meets] and genotypes repeat across years [EXP.repeated]; open: the paper also asks for prediction "across environments" (one year to the next), which reads as the Order and windows step on the year; whether the supplement holds per-plant rows or genotype means (BLUEs).
- Siblings and duplicates: none (grep blueberry, ppj2.70010); other plant NIR records of this run (`grapevine_leaf_traits_nir_wvapol`, `intact_mango_quality_nir`), `mango_dmc_nir`. External collections: the nirs4all catalogue.
- Better data: none found in a quick look (search for blueberry or fruit-crop phenomic NIR data).
- Papers and pages: the paper (abstract and Crossref metadata read); the CSA News item of March 2025.
- Metric: the paper's measure not read; phenomic and genomic selection papers usually report predictive ability (Pearson's r between predicted and observed), one of several; so the fallback `rmse` per trait until the paper is read (MET-1, MET-5).
- Risks for /add-dataset: the supplement's contents are unverified (spectra per tissue, traits as means or BLUEs, pairing by genotype and year); multi-trait, one target to choose (USE-5); licence CC BY-NC-ND 4.0 (EV-4, a practical point for the curator); 372 genotypes (TP-5).
- Priority: gap 0, use case + (stated by the source), source + (a paper), shape - (372 genotypes, 123 bands), risk - (supplement unchecked).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Blueberry breeding: leaf and fruit NIR to predict fruit quality (Plant Phenome J. 2025 supplement): targets: fruit bloom, firmness (and other fruit traits); regression; 372 genotypes over 2 years x 123 bands; access: open download (journal supplement); article licence CC BY-NC-ND 4.0, non-commercial clause noted only (EV-4); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Phenomic selection: genotype-level traits; split by genotype or year.
