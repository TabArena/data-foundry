---
unique_name: genomic_prediction_white_spruce
name: White spruce genomic prediction (Beaulieu et al. 2014; Azodi et al. 2019 cut)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Many features
original_source: Other
year: '2019'
collection_period: '2012'
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://zenodo.org/records/4980429
- https://doi.org/10.1534/g3.119.400498
- https://doi.org/10.5061/dryad.xksn02vb9
- https://doi.org/10.1186/1471-2164-15-1048
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: stem diameter, height and wood density of 1,722 white spruce progeny-test trees from 6,930 SNPs, genomic selection as a plain regression; the only public form is the Azodi cut with standardised traits and no family, site or breeding-group columns, so secondary like its Azodi siblings.
- Source: the trees are the progeny test of Beaulieu, Doerksen, MacKay, Rainville and Bousquet, "Genomic selection accuracies within and between environments and small breeding groups in white spruce", BMC Genomics 15:1048 (2014; PMC4265403, read 2026-12-01): 39 parents in two breeding groups crossed into 59 full-sib families, "1,748 offspring" on two Quebec sites (S1 Asselin, 851 trees; S2 St. Casimir, 897), planted 1997, "Growth traits were measured at age 17" and "Wood cores were collected in 2012"; traits ADEN (wood density), AMFA, HT17, DBH17; 6,932 SNPs on the PgLM3 Infinium array. The paper's supplements hold figures only (Europe PMC supplementary files, checked 2026-12-01) and name no data deposit. First public release: Azodi CB et al., "Benchmarking Parametric and Machine Learning Models for Genomic Prediction of Complex Traits", G3 9(11):3691-3702, 2019 (Dryad doi 10.5061/dryad.xksn02vb9, Zenodo 4980429, CC0); its README: "The white spruce data were obtained from the SmartForests project team ... (Beaulieu et al. 2014)", "Phenotype values were normalized". As published (`spruce_pheno.csv` read 2026-12-01): 1,722 trees x ID, DBH, HT, DE as z-scores; `spruce_geno.csv` 31.9 MB (6,930 markers coded -1/0/1 per the parent record); `spruce_CVFs.csv` fold assignments.
- Use case: a tree breeder ranks unphenotyped seedlings of the breeding population by genomic estimated breeding value to select parents years before the trees can be measured; Beaulieu et al. "recommend to build GS models for prediction within the same breeding population only"; fit approximate (z-scored traits, not the EBVs the paper scored against); collection: one progeny test measured at one age, `Samples: No Time Dimension`; type Experimental Results.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new tree of the families and breeding groups the test holds, and [EXP.repeated] no (one row per tree); open: the source also scored a family-wise CV (CV2) and transfers between sites and breeding groups ([EXP.meets] another site → Place step), which need family, site and breeding-group ids the Azodi release does not ship.
- Siblings and duplicates: `genomic_prediction_sorghum` (split out of it; 2nd Tier, 2), `genomic_prediction_maize_flowering_time` (2nd Tier, 2), `genomic_prediction_soy_yield` (curator `Yes`, 3) and the rice and switchgrass cuts: other species of the same Azodi release, distinct tasks (PROV-7); no other spruce record (grep spruce, 4980429, dryad.6rd6f). External collections: none of our vocabulary.
- Better data: split out of `genomic_prediction_sorghum` (no further search round). A quick look found a sibling release of the same group, not larger: https://doi.org/10.5061/dryad.6rd6f (Beaulieu, Doerksen, Clement, MacKay and Bousquet, Heredity 2014, Dryad 2014-03-24): 1,694 trees of 214 open-pollinated families from 43 natural populations, 11 wood traits and height (S1.txt, with two population-structure coefficients) and 6,385 SNPs (S2.txt); a different population, published by the origin authors, with more traits; no record.
- Papers and pages: Beaulieu et al. 2014 (BMC Genomics, the origin); Azodi et al. 2019 (the release); code github.com/ShiuLab/Manuscript_Code (2019_GP_Comparison).
- Metric: Pearson's correlation over the test trees, Azodi's ranked criterion for every species ("the standard metric for GP performance", per the sibling record) and the origin's ("Prediction accuracies were calculated as the correlation" between GEBVs and EBVs); a deliberate choice of the field (MET-5); inputs none.
- Risks for /add-dataset: z-scored traits, the natural units and the EBVs are not public (PROV-13, MET-3); three traits, one to pick or a multi-target choice; full-sib relatives on both sides of a random split without a family id (USE-10, the source's CV1 does the same); 6,930 markers against 1,722 rows.
- Priority: gap 0 (biology, regression not thin), use case + (the paper names the breeder's selection), source + (paper and CC0 release), shape 0 (1,722 trees, standardised traits, no structure columns), risk - (the origin's data and units not public).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Split out of `genomic_prediction_sorghum`: the sorghum record's name also bundled the Azodi white spruce cut (1,722 trees x 6,930 markers; DBH, height, wood density; SmartForests).
