---
unique_name: gse163882_breast_nact_pcr
name: 'GSE163882: pCR to neoadjuvant chemotherapy from breast pre-treatment biopsy'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE163882
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE163nnn/GSE163882/suppl/GSE163882_all.data.tpms_222Samples.csv.gz
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: RNA-seq of 222 pre-treatment FFPE breast cancer biopsies from three institution groups with pathological complete response (pCR 80, residual disease 142) to neoadjuvant chemotherapy, plus receptor status, grade, stage and age; a direct clinical question with a mixed table, but I-SPY2 holds the same task with 987 patients.
- Source: GEO GSE163882 "Multi-center retrospective evaluation of a RNA expression classifier to predict pathological complete response to neoadjuvant chemotherapy in breast cancer biopsies", public 2021-03-01, deposited by Certis Oncology Solutions with clinicians of Hartford Hospital, UConn Health, the University of Pittsburgh and Brazilian centres (contributors). As published: "A retrospective collection of formalin-fixed, paraffin-embedded (FFPE) pretreatment biopsies from 222 multi-institutional breast cancer patients treated with NAC, including 90 TNBC patients" (summary); one TPM table; characteristics: response to NAC (pCR 80, RD 142), age, ER, PR, HER2, tumour grade, stage; source name Hartford Hospital 31, UConn Health 38, "MT group" 153. The PubMed id on the series (35935976) is Chen et al., Front Immunol 2022, which built models on this dataset; the depositors' own paper not found.
- Use case: the breast oncologist at diagnosis who chooses neoadjuvant chemotherapy or surgery first: "We developed a test to predict which patients will achieve pCR to NAC, and which will have residual disease" (GEO summary); fit direct for the pre-treatment biopsy, approximate in the regimens (not stated per patient). Collection: patients treated over years, no date per row (Time: Lost); pCR read at surgery after a course of varying length (Target: Varying Delay); type Clinical Study.
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, groups) because a test meets other institutions ([CLI.meets] another site) and the release names three source groups ([PLACE.several] yes); open: the enough-groups check (three groups, one holding 153 of 222), else L-PLACE.random.
- Siblings and duplicates: `gse243375_her2_breast_pcr` (GeneICL, HER2+ breast pCR to T-DM1 and pertuzumab, another series); no other record holds GSE163882 (grep). External collections: GeneICL (task GSE163882, n = 217).
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040 (I-SPY2-990 mRNA/RPPA Data Resource, Wolf et al., Cancer Cell 2022, PMID 35623341; public 2022-05-25: 987 patients from 10 arms of the neoadjuvant I-SPY2 trial, pre-treatment Agilent expression, pCR) against 217 here; no record yet (grep GSE194040, I-SPY). Older and also larger: GSE25066 (Hatzis et al., JAMA 2011, 508 samples, taxane-anthracycline).
- Papers and pages: the GEO series; Chen et al. 2022 (a reuse); GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: GeneICL keeps 217 of 222 (which five dropped, to check); the regimen is not a column, and TNBC and HER2+ patients get different drugs (state the population, USE-5); stage `NA` for 14; per-sample normalisation only (TPM, LEAK-30); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case + (the source states the decision, direct fit), source + (GEO, multi-centre), shape 0 (222 patients), risk - (better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE163882: pCR to neoadjuvant chemotherapy from breast pre-treatment biopsy: pCR to neoadjuvant chemotherapy from breast pre-treatment biopsy; binary; n=217 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
