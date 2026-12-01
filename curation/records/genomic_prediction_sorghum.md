---
unique_name: genomic_prediction_sorghum
name: 'Azodi et al. 2019 genomic prediction release: sorghum / Azodi et al. 2019 genomic prediction release: spruce'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- Tiny Data
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- https://www.biorxiv.org/content/10.64898/2026.11.03.764067v1
original_source: Github
year: '2017'
collection_period: 2012-2014
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5061/dryad.xksn02vb9
- https://zenodo.org/records/4980429
- https://github.com/ShiuLab/Manuscript_Code
- https://doi.org/10.1007/s00122-017-3033-y
- https://github.com/samuelbfernandes/Trait-assisted-GS
- https://doi.org/10.1534/g3.119.400498
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: biomass yield (or moisture, height) of about 451 diverse photoperiod-sensitive sorghum lines from about 56,000 GBS markers, genomic selection as a plain regression from a documented release whose origin keeps the plots in natural units; secondary for the same reasons as its Azodi siblings: a few hundred lines against tens of thousands of markers.
- Source: the origin is Fernandes SB, Dias KOG, Ferreira DF, Brown PJ, "Efficiency of multi-trait, indirect, and trait-assisted genomic selection for improvement of biomass sorghum", Theor Appl Genet 131:747-755 (online December 2017; doi 10.1007/s00122-017-3033-y; PMC5814553): "453 diverse photoperiod-sensitive sorghum lines" from the US National Plant Germplasm System, "evaluated in Urbana, IL from 2012 to 2014", biomass yield in dry t/ha, moisture, heights at 30-120 days; "The final genotypic dataset consisted of 59264 SNPs" (GBS). The authors' files are at github.com/samuelbfernandes/Trait-assisted-GS (created 2017-05-09, no licence file): `pheno.csv` 1,343 plots (384 in 2012, 480 in 2013, 480 in 2014; LOC, GENO, TAXA, range, row, BLOCK, Y, M, h1-h4; 485 genotype ids with the check), `means.csv` and `snps.csv` (72 MB; counted 2026-12-01). The Azodi et al. 2019 cut (G3 9(11):3691-3702, doi 10.1534/g3.119.400498; Dryad doi 10.5061/dryad.xksn02vb9, Zenodo 4980429, CC0): `sorghum_pheno.csv` 451 lines x 3 traits (YLD, MO, HT), standardized (values such as -1.09, 1.52), `sorghum_geno.csv` 451 x 56,299 markers coded -1/0/1, `sorghum_CVFs.csv` with the fold assignments (header and rows read 2026-12-01). The README: the lines were "grown in Urbana, IL (Fernandes et al. 2017) and trait values were averaged over two blocks for this study".
- Use case: a bioenergy-sorghum breeder decides which lines to advance or cross from the genotype before (or instead of) a season of field trials: Fernandes et al. weigh genomic selection against phenotyping for biomass, and Azodi et al. recommend that "breeders test the performance of multiple algorithms on their training population"; fit direct within the panel; collection `Samples: No Time Dimension` for the line value (the genotype is fixed before the trial, the trait read at harvest; the trial years 2012-2014 are environments, not an arrival order), `Entities: Recur` at the origin (about three plots per line, one per year); type `Experimental Results` (a closed panel measured by one field protocol, SPLIT-34).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] a new line of the kinds the panel holds (the breeder predicts the panel's unphenotyped lines) and [EXP.repeated] no once a line value is computed (one row per line); open: plot rows instead of line values would reach L-EXP.item (whole lines held out); whether the use case meets a race or origin the panel lacks ([EXP.kind-key]: no race column in either release, the TAXA column holds PI accessions that GRIN could map to a race); duplicate marker profiles to check (LEAK-19). Azodi's random 80/20 holdout and Fernandes's 5-fold CV repeated 30 times are habits of the field, not a choice for the use case (SPLIT-5).
- Siblings and duplicates: `genomic_prediction_maize_flowering_time`, `genomic_prediction_rice_flowering_time`, `genomic_prediction_switchgrass_height` (`TBD -> 2nd Tier`, priority 2) and `genomic_prediction_soy_yield` (`Yes`) are the other cuts of the same Azodi release: other species, panels and first publications, so distinct tasks (PROV-7); the other two sorghum traits are framings of this one (PROV-6). No other sorghum record (grep "sorghum", "Fernandes", "Trait-assisted" over the records and the draft-PR records, 2026-12-01). This record's `name` also lists the release's white spruce cut (1,722 trees x 6,930 markers, DBH, HT and wood density DE; from the SmartForests project, Beaulieu et al. 2014): another species and population, so a distinct dataset that needs its own record, not part of this one. External collections: none beyond the Azodi release found.
- Better data: none found in a quick look (web search for public sorghum genomic-prediction panels with more lines, 2026-12-01: hybrid panels of 204 and about 600 hybrids from Frontiers 2023 and G3 2022 without a clear download, a 2026 CSHL preprint genotyping 2,726 accessions without confirmed public phenotypes); the origin itself (above) is the version to build from (PROV-8, PROV-13), not another record.
- Papers and pages: Fernandes et al. 2017/2018 (above); Azodi et al. 2019 and its code at github.com/ShiuLab/Manuscript_Code/tree/master/2019_GP_Comparison; the bioRxiv preprint that brought it here, "Is the Bitter Lesson coming to genomic prediction?" (doi 10.64898/2026.11.03.764067), 10 replicate 80/20 holdouts and Pearson r, TabPFN ahead on 12 of 18 Azodi traits.
- Metric: Pearson's correlation between predicted and observed line values, the ranked criterion of both Fernandes et al. ("prediction accuracy" as the correlation of GEBVs with adjusted means, 5-fold CV repeated 30 times) and Azodi et al. ("the standard metric for GP performance"); a deliberate choice of the field (MET-5) that matches a breeder ranking lines; the metric library carries correlations (MET-13). Inputs: none.
- Risks for /add-dataset: build from the origin, not from Azodi's standardized traits (README: "normalized between 0 and 1", observed mean 0 and sd 1; PROV-13, MET-3); the line value is ours to compute (Fernandes's first-stage mixed model with spatial terms, or a mean over plots), and no line's plots may enter another line's value (LEAK-10); the origin repository has no licence file (a note, EV-4); Azodi kept "two blocks" while the origin has three years: which plots the line value uses is a choice to record; 56,299 markers for 451 lines is p >> n (no filter fit outside the training side, LEAK-27; width is no reason to drop markers, CLEAN-22); moisture and heights are read at or before harvest with the yield and do not ship as inputs for a yield task (LEAK-10).
- Priority: gap 0 (biology & life sciences has 13 accepted datasets, not thin; regression and IID not thin), use case + (the breeder and the selection decision are named), source + (a peer-reviewed paper with the authors' files and a CC0 cut), shape 0 (451 lines), risk - (the cut's target is standardized; the line value and the plots to use are to be built).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 34: "Is the Bitter Lesson coming to genomic prediction? An untuned tabular foundation model matches or beats specialized methods | bioRxiv" (https://www.biorxiv.org/content/10.64898/2026.11.03.764067v1).
- Azodi et al. 2019 genomic prediction release: sorghum: trait value from marker genotypes (coded -1/0/1); regression; traits 3 traits (GM grain moisture named); lines 262-412 range; access: open (CC0); the paper's use: 10 replicate 80/20 holdouts (fold 1 of Azodi partitions cv_1..cv_10), Pearson r; TabPFN-3.5 untuned ahead on 12/18 traits vs best of GBLUP/RKHS/ENet, significant on soybean HT/R8/YLD and rice FT, behind on spruce wood density; related records: `genomic_prediction_maize_flowering_time` (TBD -> 2nd Tier); remarks: No own record; the Azodi records mention sorghum only as part of the release. Azodi phenotypes are standardized; build from the origin panels (as done for soy).
- Azodi et al. 2019 genomic prediction release: spruce: trait value from marker genotypes (coded -1/0/1); regression; traits 3 traits (wood density named); 6,930 markers; lines not given; access: open (CC0); the paper's use: 10 replicate 80/20 holdouts (fold 1 of Azodi partitions cv_1..cv_10), Pearson r; TabPFN-3.5 untuned ahead on 12/18 traits vs best of GBLUP/RKHS/ENet, significant on soybean HT/R8/YLD and rice FT, behind on spruce wood density; related records: `genomic_prediction_maize_flowering_time` (TBD -> 2nd Tier); remarks: No own record; TabPFN significantly behind on wood density. Azodi phenotypes are standardized; build from the origin panels (as done for soy).
