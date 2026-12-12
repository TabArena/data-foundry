---
unique_name: gse156699_hgsoc_platinum_response
name: 'GSE156699: platinum response (PFS >= 6 mo) in high-grade serous ovarian cancer'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156699
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156699/suppl/GSE156699_UI_mRNA.txt.gz
- https://pubmed.ncbi.nlm.nih.gov/33499129/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: tumour RNA-seq at surgery of 88 women with high-grade serous ovarian cancer from one institution, labelled responder (progression-free 6 months or more after treatment) or not; a real pre-treatment question, but a tiny retrospective case-control set, and TCGA-OV holds the same task with several times more tumours.
- Source: Gonzalez-Bosquet, Devor et al. (University of Iowa), GEO GSE156699 "Creation and validation of models to predict response to chemotherapy before treatment in serous ovarian cancer", public 2021-02-10 (first paper PMID 33499129, six later PubMed ids on the series). As published: "a retrospective case-control study that integrates comprehensive clinical and genomic data from 88 patients with HGSC from a single institution. Responders were those patients with a progression-free survival of at least 6 months after treatment. Only patients with complete clinical information and frozen specimen at surgery were included" (GEO summary). One supplementary table `GSE156699_UI_mRNA.txt.gz` (Illumina, GPL20301), one sample per patient; GEO characteristics: subject id, stage (3: 62, 4: 17; missing for 9, whose fields shift), response (responders 50, non-responders 38 once the shifted fields are read).
- Use case: the gynaecologic oncologist after primary surgery, before platinum chemotherapy, who would offer a non-responder another regimen or a trial ("predict response to chemotherapy before treatment", GEO title); fit approximate (research RNA-seq on frozen tissue, one centre, a case-control selection on complete records); collection: patients treated over years, no date per row (Time: Lost), label after a fixed 6-month window; type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`, one place) because the test is meant for patients at other hospitals ([CLI.meets] another site) and the data holds one institution and one sample per patient ([PLACE.several] no, [PLACE.units] no); open: whether the use case is later patients at the same clinic (then [CLI.dated] no, the order lost, the Forced step, L-FORCED.random).
- Siblings and duplicates: no other record holds GSE156699 (grep for the accession, "platinum", "ovarian"); `ov_ovarian_cancer` (`No`, an expression-subtype label) is TCGA-OV with another target; the GeneICL GEO siblings of this run (`gse107422_crc_recurrence`, `gse120622_nsclc_relapse`, ...) and of item 300 (`early_sepsis_mortality_transcriptome`, `target_pediatric_relapse_transcriptome`). External collections: GeneICL (task GSE156699, n = 88, binary).
- Better data: https://portal.gdc.cancer.gov/projects/TCGA-OV (TCGA Research Network, Nature 2011; GDC API 2026-12-01: 608 cases, 434 open RNA-seq gene expression files; platinum status in the clinical files, count not checked) against 88 here; no record yet (grep TCGA-OV; `ov_ovarian_cancer` uses another target).
- Papers and pages: the GEO series and its first paper (PMID 33499129, not read); GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` borderline (38 non-responders, about 8 per test fold of five; TP-5); case-control selection on complete records (`Selection Bias`); PFS of 6 months is the platinum-resistance convention only when counted from the end of chemotherapy, to check in the paper (USE-5); stage and other clinical columns are on GEO only for some samples; per-sample normalisation only (LEAK-30); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical & healthcare and binary classification are not thin), use case 0 (approximate fit), source + (GEO with a peer-reviewed paper), shape 0 (88 patients), risk - (better data found, tiny).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE156699: platinum response (PFS >= 6 mo) in high-grade serous ovarian cancer: platinum response (PFS >= 6 mo) in high-grade serous ovarian cancer; binary; n=88 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
