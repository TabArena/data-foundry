---
unique_name: gse156902_platelet_brain_tumour
name: 'GSE156902: GBM / brain metastasis / MS / control from tumour-educated platelets'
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
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2020'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156902
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156902/suppl/GSE156902_TEP_Count_Matrix.RData.gz
- https://pubmed.ncbi.nlm.nih.gov/33103128/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: platelet RNA-seq of 804 blood samples (glioblastoma, brain metastasis, multiple sclerosis, asymptomatic controls) from at least eight hospitals, a published liquid-biopsy diagnostic; the largest cohort of this batch and a thin problem type, but class may be confounded with hospital and sequencer, and the glioblastoma patients have repeat samples.
- Source: Sol, In 't Veld, ..., Wurdinger and Best (Amsterdam UMC, VU University Medical Center), "Tumor-Educated Platelet RNA for the Detection and (Pseudo)progression Monitoring of Glioblastoma", Cell Reports Medicine 2020 (PMID 33103128, PMC7576690); GEO GSE156902, public 2020-10-22. As published: "RNA-sequencing data of 805 blood platelet samples, including 240 tumor-educated platelet (TEP) samples collected from patients with glioblastoma and 126 TEP samples collected from patients with brain metastases ... 353 asymptomatic controls and 86 individuals with multiple sclerosis" (GEO summary); 804 samples on GEO in two sub-series (HiSeq 2500, GPL16791: 600; HiSeq 4000, GPL20301: 204), one characteristic `group` (GBM 239, brainMeta 126, multipleSclerose 86, asymptomaticControls 353); one count matrix (`.RData`). Sample titles carry the hospital (mostly VUmc; also NKI, MGH, UMCU, Maastricht, AMC, Vienna, Radboud, and an `HC` prefix) and, for 83 GBM samples, a time point (`VU584 T1`, `T3`).
- Use case: the neuro-oncologist who sees a brain lesion on MRI and decides on biopsy or surgery, or who reads a scan after treatment as progression or pseudoprogression; the paper names "blood-based diagnostics" and monitoring (abstract: GBM against MS and brain metastasis, AUC 0.81; against controls, AUC 0.97); fit approximate (the asymptomatic controls are not the patients such a test meets; a 3-class task among patients is closer). Collection: patients sampled over years, no date per row (Time: Lost); the diagnosis exists with the sample; GBM patients sampled again during follow-up (Entities: Recur); type Clinical Study.
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, groups) because a diagnostic test meets other hospitals ([CLI.meets] another site) and the titles name several ([PLACE.several] yes); open: the enough-groups check (hospitals that hold one class only would leave folds without classes; then patients grouped, keeping each GBM patient's samples together, SPLIT-24).
- Siblings and duplicates: `gse68086_platelet_pancancer` (`TBD -> 2nd Tier`, 2; Best et al. 2015, the same lab and protocol, its record flags possible overlap with GSE156902 and GSE183635); GSE183635 (In 't Veld 2022, 2,351 platelet samples, pan-cancer) lists 86 multiple-sclerosis samples (67 + 19), exactly this series' count, so its MS and some glioma samples are likely the same samples (PROV-4, LEAK-19 across records). No other record holds GSE156902 (grep). External collections: GeneICL (task GSE156902, n = 796, 4-class).
- Better data: none found (GSE183635 is larger but a pan-cancer detection task with 132 glioma samples, and likely shares samples with this one; it is the better data named on `gse68086_platelet_pancancer`).
- Papers and pages: Sol et al. 2020; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `log_loss` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: class split unevenly over hospitals and sequencers (brain metastases 125 of 126 in the HiSeq 2500 sub-series; the hospital per class not counted yet; LEAK-15, a hidden group; measure a hospital-only and a batch-only baseline, TP-4); repeat samples of GBM patients (group by patient; the patient key is in the title, to parse); the asymptomatic controls (`Selection Bias`; consider the 3-class task among patients, USE-9); sample overlap with GSE68086 and GSE183635 (PROV-4); per-sample normalisation only (LEAK-30); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap + (multiclass classification is thin), use case 0 (approximate fit), source + (peer-reviewed paper, GEO), shape 0 (804 samples, below about 1,000), risk - (likely hospital and batch confounding, overlap).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE156902: GBM / brain metastasis / MS / control from tumour-educated platelets: GBM / brain metastasis / MS / control from tumour-educated platelets; multiclass (4); n=796 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
