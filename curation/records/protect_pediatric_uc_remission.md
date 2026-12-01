---
unique_name: protect_pediatric_uc_remission
name: 'GSE109142: week-4 remission in paediatric ulcerative colitis (PROTECT)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2018'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109142
- https://doi.org/10.1038/s41467-018-07841-3
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: rectal-biopsy RNA-seq at diagnosis of 206 treatment-naive children with ulcerative colitis in the PROTECT inception cohort, with week-4 remission (100 yes, 98 no), initial treatment and baseline severity scores; a prospective design with the outcome after the sample and a balanced label, but under 200 labelled patients.
- Source: Haberman, Karns, ..., Denson, "Ulcerative colitis mucosal transcriptomes reveal mitochondriopathy and personalized mechanisms underlying disease severity and treatment response", Nat Commun 2019 (doi 10.1038/s41467-018-07841-3, PMID 30604764, PMC6318335); the PROTECT study (Hyams et al., Lancet 2019, the GeneICL citation); GEO GSE109142, public 2018-11-27, per-sample kallisto TPM files. As published (series matrix): 226 samples, 206 UC and 20 controls; sex, age at diagnosis, PUCAI, total Mayo score, eosinophil grade, histology severity score, initial treatment (oral steroids 79, IV steroids 69, 5-ASA 50), baseline calprotectin, `week 4 remission` (Yes 100, No 98, plus a few in a shifted column), week-4 calprotectin. "Biopsies were obtained from 206 new-onset patients during diagnostic colonoscopy" (GEO design). GeneICL n = 198.
- Use case: the paediatric gastroenterologist at diagnosis chooses the first treatment and how soon to escalate, from the predicted early remission; the source links the transcriptome to "treatment response" and PROTECT was built to predict outcomes of standardised therapy; fit approximate (the initial treatment was chosen by severity, so the label mixes treatment and disease). Collection: an inception cohort enrolled over time at many centres, no date per sample (`Samples: Over Time`, `Time: Lost`); remission read at week 4 (`Target: Fixed Delay`); one biopsy per patient. Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no, [ORDER.order] no recorded order, [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] answered no, [FORCED.groups] no repeated unit; open: the PROTECT centre per patient (not in GEO; with it, [CLI.meets] at another centre would reach the Place step).
- Siblings and duplicates: `prism_stool_metabolomics_cd_vs_uc` (another IBD source and task); no other GSE109142 or PROTECT record. External collections: GeneICL (n = 198).
- Better data: none found (quick look: PROTECT is the largest open UC inception cohort with pre-treatment mucosal RNA-seq; its RISK sibling is Crohn's disease).
- Papers and pages: Haberman et al. 2019 (abstract and GEO read: "A subset of severity genes improves prediction of corticosteroid-induced remission in the discovery cohort"); Hyams et al., Lancet 2019 (PROTECT outcomes, not read); GeneICL 2026.
- Metric: not found (the abstract names no measure for the remission prediction; the full text not read); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: drop the 20 controls; week-4 calprotectin is measured with the label (LEAK-10); the series matrix shifts some characteristics by one column for a few samples (parse by key, not position); initial treatment, PUCAI and Mayo are known at diagnosis and are features, and a clinical-only baseline may carry most of the signal (TP-4); TPM per sample (no LEAK-30); GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case 0 (approximate), source + (Nat Commun, NIDDK PROTECT, GEO with SRA), shape 0 (198 labelled patients, under the guide of about 1,000), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE109142: week-4 remission in paediatric ulcerative colitis (PROTECT): week-4 remission in paediatric ulcerative colitis (PROTECT); binary; n=198 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
