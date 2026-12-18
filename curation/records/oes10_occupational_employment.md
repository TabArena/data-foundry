---
unique_name: oes10_occupational_employment
name: Occupational Employment Survey 2010, employment by occupation per city (Mulan oes10)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: One Moment'
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2016'
collection_period: '2010'
domain: social science
problem_type: Regression
original_data_state: One Table
source_links:
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1211.6581
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_mulan_oes10
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1 (proposed `No`, `No Good Target / Scientific Discovery`, SEL-3/USE-2, refuted by the reject check): the BLS Occupational Employment Survey 2010 as a table of metropolitan areas, the employment of 16 randomly chosen occupations predicted from the employment of the other occupations in the same area and year; the counts are published together, the targets are a random pick, and no decision fits.
- Evidence: Spyromitros-Xioufis, Tsoumakas, Groves and Vlahavas, "Multi-target regression via input space expansion: treating targets as inputs", Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z (arXiv 1211.6581, Appendix A), Appendix A: "The Occupational Employment Survey datasets were obtained from years 1997 (OES97) and 2010 (OES10) of the annual Occupational Employment Survey compiled by the US Bureau of Labor Statistics. Each row provides the estimated number of full-time equivalent employees across many employment types for a specific metropolitan area."; "The input variables in these datasets are a randomly sequenced subset of employment types ... observed in at least 50% of the cities"; "The targets for both years are randomly selected from the entire set of categories above the 50% threshold." Mulan lists oes10: 403 examples, 298 features, 16 targets.
- Use case: none. Each row is a published BLS estimate for one metropolitan area, and BLS publishes the estimates of every occupation together, so the 16 targets are never unknown when the other occupations' counts are; the paper picks the targets at random to make a benchmark, and no actor decides anything on such a prediction (USE-1, USE-2; precedent `hrsa_ahrf_workforce_demographics`, a tabulation predicting one published share from the others of the same cell, `No`, SEL-3, USE-2). Collection: one survey year's area estimates (`Samples: One Moment`); type Survey.
- Siblings and duplicates: `oes97_occupational_employment` (same source, 1997, proposed `No` in this run); no other record of the Mulan oes sets (grep oes97, oes10, Occupational Employment); `dol_lca_h1b_offered_wages` cites the BLS OES survey for prevailing wages, another task. External collections: Mulan multi-target regression (http://mulan.sourceforge.net/datasets-mtr.html); ScoringBench multivariate (`dataset_mulan_oes10`, source the Mulan arff via `lefman/mulan-extended`, 403 x 298 inputs, 16 targets such as `151131_Computer_Programmers` and `291051_Pharmacists`).
- Better data: `bls_oews_metro_occupational_employment_2025` (BLS OEWS May 2025, about 530 areas x 830 occupations), a newer release of the same source (PROV-6, a version; the curator decides which enters) (data scout, 2026-12-18); the same objection to the task applies to it.
- Reject check (AI, 2026-12-18): refuted, so no fast reject. The source's words (random targets, mean-imputed missing values) are right, but "no decision fits" is a reading: BLS withholds cells for quality or confidentiality (https://www.bls.gov/oes/oes_ques.htm), and a model of a cell from the published occupations of the same area is an imputer of those cells. Open for /add-dataset: the targets were mean-imputed where missing (Data Quality Issue if not recoverable); the 16 targets are a random pick, not the withheld cells (Not Representative, USE-8); an input that sums or contains a target (trivial); the raw BLS tables may give a better build.
- Priority: gap 0, use case - (imputing withheld cells, ours and approximate), source + (BLS), shape 0 (multi-target, mean-imputed), risk - (better data found: a newer release); floor 1.
- Metric: Mulan aRRMSE by k-fold cross-validation (Appendix A and the evaluation section, habit).
- Also: "Missing values in both the input and the target variables were replaced by sample means" (Appendix A), so part of each target is the column mean (`Data Quality Issue` if it were kept).
