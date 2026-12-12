---
unique_name: gse243375_her2_breast_pcr
name: 'GSE243375: pCR to neoadjuvant T-DM1 + pertuzumab in HER2+ breast cancer'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2024'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243375
- https://doi.org/10.1172/JCI176454
- https://clinicaltrials.gov/study/NCT02326974
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: pre-treatment RNA-seq of HER2-positive early breast cancers in a phase II trial of neoadjuvant T-DM1 plus pertuzumab (NCT02326974), labelled by pathological complete response; a real decision, but about 129 patients with several biopsy cores each, and I-SPY2 holds the same question with more patients.
- Source: Li, Metzger Filho, Polyak et al., "HER2 heterogeneity and treatment response-associated profiles in HER2-positive breast cancer in the NCT02326974 clinical trial", J Clin Invest 2024 (doi 10.1172/JCI176454, PMID 38300710); GEO GSE243375, public 2024-02-29, raw counts and TMM log2-CPM files. As published (series matrix, read 2026-12-01): 287 biopsies of 129 patients ("transcriptomic profiling of 287 biopsies from 129 patients in a phase II neoadjuvant clinical trial"), 244 pre-treatment and 43 on or after treatment; per sample `patient id`, `treatment` (Pre-treatment or T-DM1+Pertuzumab), `her2 heterogeneity`, `pcr`; pre-treatment samples pCR Yes 120, No 122, NA 2 (GeneICL n = 242). Titles name the core (`100_site1_core2`).
- Use case: the oncologist at diagnosis decides whether a chemotherapy-free regimen (T-DM1 plus pertuzumab) is enough or chemotherapy is added, from the pCR the pre-treatment biopsy predicts; the trial studies predictors of response, so the decision is ours to state; fit approximate (one trial regimen, a research profile). Collection: trial patients enrolled over time with no date per sample (`Samples: Over Time`, `Time: Lost`); pCR read at surgery after the planned neoadjuvant course (`Target: Fixed Delay`); several cores per patient (`Entities: Recur`). Type Clinical Study.
- Split: leaf L-FORCED.groups (Grouped · `ForcedGroupedFromTemporal`, the patient) because [CLI.meets] is later patients, [CLI.dated] no, [ORDER.order] finds no recorded order, [FORCED.test] can measure nothing, [FORCED.reason] and [FORCED.risk] are a person's (answered no), and [FORCED.groups] yes (a patient's cores stay together); open: whether the numeric patient ids (100 upward) follow enrolment, which would give a rebuilt order (SPLIT-22).
- Siblings and duplicates: no other GSE243375 record (grep accession, T-DM1); GeneICL siblings `target_pediatric_relapse_transcriptome` (`TBD -> Yes`, 2) and `early_sepsis_mortality_transcriptome` (`TBD -> 2nd Tier`, 1); `gse163882_breast_nact_pcr` (another neoadjuvant pCR cohort, not screened yet). External collections: GeneICL (task n = 242).
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040 (I-SPY2-990 mRNA resource, Wolf et al. 2022, PMID 35623341): 988 pre-treatment biopsies with pCR across the I-SPY2 arms, one of them T-DM1 + pertuzumab (52 patients in the first series matrix), against about 129 patients here; its matrix is ComBat-adjusted.
- Papers and pages: the JCI paper (GEO summary read, not the full text); the trial's clinical report (Metzger Filho et al., HER2 heterogeneity as a predictor of response, not read); GeneICL 2026.
- Metric: none deliberate: the JCI paper reports associations; GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; one of several, so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none (the patient id for grouping ships).
- Risks for /add-dataset: keep only pre-treatment samples (the 43 on-treatment and residual-disease samples are after the decision, LEAK-10); group by patient (SPLIT-24); `her2 heterogeneity` is a pre-treatment FISH reading, fine as a feature; the TMM file is normalised over all samples (LEAK-30), so rebuild per sample from the raw counts; GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical, binary not thin), use case 0 (ours, approximate), source + (JCI paper, trial, raw counts), shape 0 (about 129 patients), risk - (better data found: I-SPY2).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE243375: pCR to neoadjuvant T-DM1 + pertuzumab in HER2+ breast cancer: pCR to neoadjuvant T-DM1 + pertuzumab in HER2+ breast cancer; binary; n=242 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
