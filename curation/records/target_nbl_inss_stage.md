---
unique_name: target_nbl_inss_stage
name: 'TARGET neuroblastoma: INSS stage'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: GOV Website
collection_period: 1986-2011
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://portal.gdc.cancer.gov/projects/TARGET-NBL
- https://github.com/BoevaLab/GeneICL
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the INSS stage of TARGET neuroblastomas from tumour RNA-seq (GeneICL's `TARGET::inss_stage`, n = 159); of the 155 TARGET-NBL cases with expression files, 127 are stage 4, 21 stage 4S, 6 stage 3 and 1 stage 2b, and the stage is set by the clinical work-up at the same diagnosis (imaging, marrow, surgery), so no decision waits on predicting it; better data with every stage exists (SEQC, 498 tumours).
- Source: NCI's TARGET program, served by the GDC (project TARGET-NBL, 1,132 cases; GDC API 2026-12-01: INSS stage 4 820, stage 3 92, stage 1 90, 4S 55, 2b 36, 2a 25). Cases with a Gene Expression Quantification file: 155 (GDC API facet, stages above). Clinical file `TARGET_NBL_ClinicalData_Discovery_20230523.xlsx` (open; previewed): 343 patients x 31 columns, among them `Age at Diagnosis in Days`, `Year of Diagnosis` (1986-2011), `Protocol`, `INSS Stage`, `MYCN status`, `Ploidy`, `Histology`, `Grade`, `MKI`, `COG Risk Group`, event-free and overall survival. The task: GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694), whose index lists `TARGET::inss_stage`, classification, n = 159 (samples, so some patients have two); how it codes the classes is not documented (its label code is not public, as `target_pediatric_relapse_transcriptome` notes).
- Use case: none clear. The stage is assigned at diagnosis from imaging, bone marrow and surgery, the same work-up during which the biopsy is taken, so a predicted stage replaces nothing (USE-2 doubt, SEL-7 does not apply as written: the source does not say the stage precedes the RNA); stage 4S against 4 is defined partly by age under one year, a column the clinical file holds. Collection: `Samples: Over Time` and `Time: Dated` (`Year of Diagnosis` in the clinical file), stage known at diagnosis (no target delay), `Entities: Recur` (159 samples over about 155 patients); type `Dated Event Log` (a clinical set whose rows record a date, SPLIT-34 rule 3).
- Split: leaf `L-ORDER.windows` on the year of diagnosis (`LOG.meets` cases after the data, `ORDER.order` yes), patients' samples kept together; open: whether 155 cases with 21 of the minority stage hold three windows (`ORDER.windows`), else `ORDER.exception` or the forced step.
- Siblings and duplicates: `target_pediatric_relapse_transcriptome` (`TBD -> Yes`, 2; same TARGET RNA-seq, relapse target: a distinct task, PROV-7) and `target_pediatric_mrd` (screened today, MRD); `treehouse_pediatric_tumor_type` (TARGET samples in Treehouse, tumour type). External collections: GeneICL.
- Better data: SEQC neuroblastoma, GEO GSE49711 / GSE62564 (RNA-seq) and GSE49710 (microarray) of the same samples, Zhang et al., Genome Biology 16:133, 2015 (PMID 25150839; public 2014-10-21): "Gene expression of 498 neuroblastoma samples was quantified by RNA sequencing as well as by microarray analyses", with "INSS stage ... (1, 2, 3, 4 and 4S)", MYCN status, high risk, progression and death from disease per sample, against 155 TARGET cases nearly all stage 4; the same kind of task (the tumour's stage or risk from its expression) with all stages and outcomes; no record yet (grep for GSE49710, GSE62564, SEQC). Its outcome labels would also suit a neuroblastoma prognosis task, a better target than stage.
- Papers and pages: the GDC project page and API; the TARGET NBL clinical file; GeneICL; Pugh et al., Nat Genet 2013 (TARGET NBL genomics, not read).
- Metric: none found from a source that set the task (TARGET publishes no stage-prediction task; GeneICL reports AUROC, AUPRC and balanced accuracy together); so the fallback (`roc_auc` for two classes, `log_loss` for several; MET-1, MET-8); inputs none.
- Risks for /add-dataset: no decision fits the stage as a target (USE-2); a stage-4S-against-4 task is partly age (a rule from a shipped column, SEL-5); 21 minority cases, about 4 per test fold (`Too Small`, TP-5); `COG Risk Group` is assigned from stage, age and MYCN and must not be an input; TARGET-NBL selected mostly high-risk tumours (`Selection Bias` against a population of neuroblastomas); samples per patient (SPLIT-24).
- Priority: gap 0, use case 0 (no decision), source + (NCI TARGET, documented clinical files), shape 0 (155 cases), risk - (better data found, tiny minority classes).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- TARGET neuroblastoma: INSS stage: INSS stage; classification; n=159; access: open (GDC); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; related records: `target_pediatric_relapse_transcriptome` (TBD -> Yes); remarks: Mentioned in the TARGET relapse record as another GeneICL task (TARGET::inss_stage); no own record. Stage is a diagnostic label, check whether it is a meaningful prediction target.
