---
unique_name: gse213346_oral_lichen_planus_course
name: 'GSE213346: recalcitrant vs stable oral lichen planus at 1 year'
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
year: '2023'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213346
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE213nnn/GSE213346/suppl/GSE213346_count.txt.gz
- https://pubmed.ncbi.nlm.nih.gov/37555396/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: bulk RNA-seq of 40 oral lichen planus biopsies with the clinical type at one year (recalcitrant erosive 10, stable 30); a real prognostic question, but 10 positives in total, about 2 per test fold.
- Source: Qing, ..., Chen (Sichuan University), "CD8+ tissue-resident memory T cells induce oral lichen planus erosion via cytokine network", eLife 2023 (PMID 37555396, PMC10465124); GEO GSE213346 (bulk RNA-seq sub-series), public 2023-08-01. As published: "this study established a clinical cohort of OLP with 1-year follow-up and obtained the clinical information and bulk RNA-seq files" (GEO summary); 40 samples, one count table; characteristics: clinical type at biopsy (non-erosive 27, erosive 13) and at one-year follow-up (stable 30, recalcitrant erosive 10).
- Use case: the oral medicine specialist at biopsy who decides how closely to follow and how hard to treat a patient (ours to state; the paper studies mechanisms); fit approximate. Collection: patients biopsied over time, no date per row (Time: Lost); label at a fixed one-year follow-up (Target: Fixed Delay); type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`, one place) because a model meets other clinics ([CLI.meets] another site) and the data holds one hospital, one biopsy per patient ([PLACE.several] no, [PLACE.units] no); open: none.
- Siblings and duplicates: none (grep for the accession and lichen planus); external collections: GeneICL (task GSE213346, n = 40).
- Better data: none found (no search beyond the paper's own cohort: a niche disease).
- Papers and pages: Qing et al. 2023; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` likely (10 recalcitrant cases, 2 per test fold of five; TP-5, as parkinsons); the clinical type at biopsy is known then and may carry most of the signal (fit it alone, TP-4); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (ours), source + (peer-reviewed paper, GEO), shape 0 (40 patients), risk - (TP-5).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE213346: recalcitrant vs stable oral lichen planus at 1 year: recalcitrant vs stable oral lichen planus at 1 year; binary; n=40 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
