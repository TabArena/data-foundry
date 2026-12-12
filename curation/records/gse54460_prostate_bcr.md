---
unique_name: gse54460_prostate_bcr
name: 'GSE54460: biochemical recurrence after radical prostatectomy'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- Tiny Data
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2014'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE54460
- https://doi.org/10.1158/0008-5472.CAN-13-2699
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of FFPE prostatectomy tumours of 100 men from three US and Canadian centres with biochemical recurrence, months to BCR and follow-up; a real post-surgery question with clinical covariates, but small, and TCGA-PRAD holds the same task with four times the patients.
- Source: Long, Xu, ..., Moreno, "Global transcriptome analysis of formalin-fixed prostate cancer specimens identifies biomarkers of disease recurrence", Cancer Res 2014 (doi 10.1158/0008-5472.CAN-13-2699, PMID 24713434, PMC4058362); GEO GSE54460, public 2014-04-11, one FPKM file (TopHat2/Cufflinks). As published (series matrix): 106 samples of 100 patients ("Six samples were sequenced from two independent RNA preps and libraries"); `collection site` (Atlanta VA 61, Sunnybrook 35, Moffitt 10), `months to bcr`, `months total f/u`, `bcr` (1: 55, 0: 51 samples), pre-operative PSA, race, pathological stage, Gleason pattern and score, surgical margin (`sms`), read counts. GeneICL n = 99.
- Use case: after prostatectomy, the urologist decides on adjuvant radiotherapy or the follow-up schedule from the recurrence risk; the paper sought "biomarkers of biochemical recurrence" and validated a 24-gene panel; fit approximate (follow-up varies). Collection: patients from three centres, no date per sample (`Samples: Over Time`, `Time: Lost`); BCR after a varying delay with the time to it (`Target: Varying Delay`); six patients sequenced twice (`Entities: Recur`). Type Clinical Study.
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, the centre) when [CLI.meets] reads another hospital (a recurrence panel is applied at other centres; the paper validated on an outside cohort) and [PLACE.several] passes the enough-groups check; else L-FORCED.groups (patient); open: three centres, one with 10 samples, are likely too few groups.
- Siblings and duplicates: `gse316750_prostate_bcr` (the same task, the Turku cohort; PROV-4, no duplicate); no other GSE54460 record. External collections: GeneICL (n = 99).
- Better data: TCGA-PRAD (TCGA Research Network, Cell 2015; GDC open expression; cBioPortal `prad_tcga`: BCR indicator for 431 patients, 58 recurrences), against 100 patients and 55 recurrences here; no record yet.
- Papers and pages: Long et al. 2014 (abstract and GEO read); GeneICL 2026.
- Metric: not found in the abstract ("outperformed markers published previously in terms of predicting biochemical recurrence", the measure not named; the full text not read); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs: the patient id ships (`external id`).
- Risks for /add-dataset: censoring (BCR 0 with short follow-up; fix a horizon, USE-5); `months to bcr` and `months total f/u` carry the label (LEAK-10); the six technical duplicates group by patient (SPLIT-24, LEAK-19); read depth varies from 10 to 250 million reads, and sites may differ by processing (LEAK-15); FPKM is per sample (no LEAK-30); GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case 0 (approximate), source + (Cancer Res paper, GEO, SRA), shape 0 (100 patients), risk - (better data found, censoring).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE54460: biochemical recurrence after radical prostatectomy: biochemical recurrence after radical prostatectomy; binary; n=99 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
