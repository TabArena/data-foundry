---
unique_name: mouse_f2_iron_liver_spleen_qtl
name: 'Mouse F2 intercross (Grant et al. 2006): liver and spleen iron levels vs 66 markers, sex, cross direction'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Tiny Data
collections:
- ScoringBench (multivariate)
original_source: Github
year: '2006'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1534/genetics.118.301595
- https://www.ncbi.nlm.nih.gov/pubmed/16799992
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_property/dataset_qtl2_iron_f2_liver_spleen
- https://github.com/kbroman/qtl2/tree/main/inst/extdata
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: 284 F2 intercross mice with liver and spleen iron and 66 microsatellite markers, published for QTL mapping, not prediction; two targets where the format ships one (precedent `nantucket_sound_sea_duck_aerial_survey_counts`), tiny, with coarse markers.
- Source: Grant et al., "Multiple polymorphic loci determine basal hepatic and splenic iron status in mice", Hepatology 44:174-185 (2006) (PubMed 16799992); shipped as the example cross `iron` of R/qtl and R/qtl2 (Broman et al., Genetics 211:495-502, 2019, doi 10.1534/genetics.118.301595; GPL-3 package). As published: `iron_geno.csv` (66 markers, SS/SB/BB codes), `iron_pheno.csv` (liver, spleen), `iron_covar.csv` (sex, cross direction), `iron_phenocovar.csv`, joined by id; 284 mice.
- Use case: the source maps loci (a discovery task, SEL-3); a prediction use case would be genomic prediction of iron status in a new animal of the same cross from its genotype, which no one acts on for these mice; fit approximate. Collection: a closed set of F2 mice phenotyped once, no time (`Samples: No Time Dimension`); type Experimental Results.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new animal of the cross and [EXP.repeated] no (one row per mouse); open: whether the cross direction (two reciprocal crosses) is a kind to hold out ([L-EXP.kind] has only two groups, too few).
- Siblings and duplicates: no record of the iron cross, Grant 2006 or R/qtl data (grep qtl2, R/qtl, iron.zip, intercross, Grant et al); related genomic-prediction records on plants (`genomic_prediction_soy_yield`, `maize_nam_flowering_time`, `Yes`) are other species and tasks. External collections: R/qtl and R/qtl2 example data.
- Better data: none found for liver and spleen iron (quick look: R/qtl2 data repository, GeneNetwork); larger mouse genomic-prediction sets (heterogeneous stock mice, Valdar et al. 2006) have other phenotypes, not the same task.
- Papers and pages: Grant et al. 2006; Broman et al. 2019 (R/qtl2); the R/qtl book (Broman and Sen 2009) uses the cross as an example.
- Metric: none for prediction (the source reports LOD scores of QTL mapping); so the fallback `rmse` per target; inputs none.
- Risks for /add-dataset: no prediction task in the source (SEL-3, `No Good Target / Scientific Discovery` if the curator reads it as discovery); 284 mice (`Tiny Data`, TP-5); 66 markers give a coarse genotype, so a low signal (TP-2); two targets, multi-target format; missing genotypes; X-chromosome codes by sex.
- Priority: gap - (biology and regression not thin), use case - (mapping, not prediction), source + (Hepatology paper, R/qtl2), shape - (284 rows), risk - (discovery task, multi-target).

Candidate from the `multitarget_datasets` collection (folder `dataset_qtl2_iron_f2_liver_spleen`, family `multi_property`, source `github:kbroman/qtl2/inst/extdata/iron.zip`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 284 rows, 68 features, 2 targets (liver, spleen); licence: GPL-3 (R/qtl2 package example data; from R/qtl book data).
