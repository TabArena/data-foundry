---
unique_name: gse107995_tb_progression
name: 'GSE107995: future tuberculosis status from whole blood'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2018'
collection_period: Sep 2015 - Apr 2017 (Leicester); Berry cohorts undated
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE107995
- https://pubmed.ncbi.nlm.nih.gov/29921861/
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE107994
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE107993
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: whole-blood RNA-seq of 414 samples from four TB cohorts with a four-class group (active TB, latent TB, latent TB that progressed, control); a real triage question, but GeneICL's "future TB status" mixes a diagnosis already made with progression (23 progressor samples), the classes differ by cohort, and two larger progression cohorts exist.
- Source: Singhania, Verma, ..., Haldar and O'Garra, "A modular transcriptional signature identifies phenotypic heterogeneity of human tuberculosis infection", Nat Commun 9:2308, 2018 (doi 10.1038/s41467-018-04579-w, PMID 29921861; Francis Crick Institute and University of Leicester); GEO SuperSeries GSE107995 (public 2018-04-19, Illumina HiSeq 4000) of four SubSeries, read 2026-12-01 from their series matrices: GSE107991 Berry London (54: Active_TB 21, LTBI 21, Control 12; re-sequenced samples of GSE19444), GSE107992 Berry South Africa (47: LTBI 31, Active_TB 16; of GSE19442), GSE107993 Leicester non-progressors (138 samples of 31 contacts, longitudinal: Control 69, LTBI 69), GSE107994 Leicester with progressors (175 samples of 161 people: Active_TB 53, LTBI_Progressor 23, Control 50, LTBI 49). Characteristics: group, outlier flag, patient_id; Leicester rows add disease type, smear, ethnicity, birth place, UK arrival year, sex, age, `visit_date` (2015-09 to 2017-04) and `timepoint_months` (some progressor samples "Active_TB_diagnosed"). Counts and raw and edgeR-normalised tables as xlsx. 54 + 47 + 138 + 175 = 414, GeneICL's n ("GSE107995 414 cls Future tuberculosis status (4 classes) from whole blood"). GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: a TB clinic triages a symptomatic person or a recent contact from a blood test, deciding on sputum work-up or preventive therapy (abstract: "diagnostic biomarkers"); fit approximate: active TB was diagnosed before sampling (culture), so that class is a case-control diagnosis (SEL-7 asks for an independent measurement, which culture is), and only the 23 progressor samples are a future outcome. Collection: `Samples: Over Time`, `Time: Dated` (Leicester `visit_date`; the 101 Berry rows undated), `Target: Varying Delay` (progression months after the visit), `Entities: Recur` (Leicester contacts sampled up to about 12 months); type `Dated Event Log` (most rows record their visit date; not panel data, as most people have one sample).
- Split: leaf [L-PLACE.groups] because [LOG.meets] a cohort the data does not contain (the source built its signature in London and validated it in South Africa and Leicester) and [PLACE.several] three cohorts; open: the enough-groups check (three cohorts with different classes: no controls in South Africa, progressors only in Leicester), else [LOG.meets] cases after the data on the Leicester `visit_date` ([ORDER.windows], 2015-2017 holds few windows); patients grouped in any case (SPLIT-24).
- Siblings and duplicates: `gse157657_tb_treatment_response` (this run, GeneICL; TB treatment response, another task), `mycobacterium_tuberculosis_drug_data` (bacterial resistance, another task); no record holds GSE107995 or its SubSeries, GSE19444, GSE19442, GSE94438 or GSE79362. External collections: GeneICL.
- Better data: two prospective progression cohorts of the same task (progression to active TB from the blood of infected people): GSE94438 (GC6-74 household contacts, Suliman et al., Am J Respir Crit Care Med 2018, PMID 29624071, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE94438; 434 samples, "Samples are collected every 6 months upto, 18 months. Some people go on to develop TB (cases) where as some others do not (controls)") and GSE79362 (Adolescent Cohort Study, Zak et al., Lancet 2016, PMID 27017310, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79362; 355 samples, 46 progressors and 107 matched controls, enrolled 2005-2007), against 23 progressor samples here. No records.
- Papers and pages: Singhania et al. 2018; Berry et al., Nature 2010 (the London and South Africa cohorts); GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper reports sensitivity, specificity and AUC of signatures for pairwise contrasts; GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `log_loss` for four classes (MET-5, MET-8); inputs the patient id for grouping (ships).
- Risks for /add-dataset: the four-class label mixes diagnosis and prognosis (USE-5; a progression-only task or a diagnosis-only task are cleaner); class and cohort confounded (TP-4: a cohort-only baseline); progressor samples taken at or after diagnosis ("Active_TB_diagnosed") must go (LEAK-10, SEL-7); repeated samples per contact (SPLIT-24); the source's `outlier` flag (50 samples) to keep or drop; normalisation per SubSeries, so rebuild from raw counts (LEAK-30); the selection on TabPFN-3's score.
- Priority: gap + (multiclass classification is thin), use case 0 (approximate fit), source + (Nat Commun with GEO), shape 0 (414 samples, about 290 people), risk - (the mixed label and better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE107995: future tuberculosis status from whole blood: future tuberculosis status from whole blood; multiclass (4); n=414 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
