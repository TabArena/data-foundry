---
unique_name: gse175718_kidney_rejection_type
name: 'GSE175718: kidney transplant rejection type from blood'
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
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2022'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE175718
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE175nnn/GSE175718/suppl/GSE175718_counts.csv.gz
- https://pubmed.ncbi.nlm.nih.gov/35526671/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: blood RNA-seq of 384 kidney transplant recipients from four European centres, taken at the time of a biopsy and labelled by the biopsy (antibody-mediated or T-cell-mediated rejection, polyomavirus nephropathy, no rejection); a real non-invasive diagnosis and a thin problem type, but the samples were selected by phenotype and GeneICL's 4-class label is not documented.
- Source: Van Loon, Lamarthée, ..., Naesens (KU Leuven; the contributors also from Hannover, Paris Necker and Limoges), "Biological pathways and comparison with biopsy signals and cellular origin of peripheral blood transcriptomic profiles during kidney allograft pathology", Kidney International 2022 (PMID 35526671, PMC9231008); GEO GSE175718, public 2022-05-06. As published: "384 peripheral blood samples from four European transplant centers, taken at the time of a kidney allograft biopsy, selected for their phenotype"; "136 rejection and 248 no rejection samples" (abstract). One count table; GEO characteristics: `ar` (136), `abmrh` (86), `tcmr` (68), polyoma (none 267, viraemia 39, PVAN 21, unknown 57), `dsa` (100). No centre, patient or date column on GEO (titles are plate wells).
- Use case: the transplant nephrologist who decides whether to biopsy or to treat a suspected rejection; the paper studies the biology, and the blood test as a biopsy substitute is ours to state; fit approximate (selected phenotypes, not consecutive biopsies). Collection: biopsies over years, no date per row (Time: Lost); the label (the biopsy's Banff reading) exists with the sample; type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`, one place) because a test meets other centres ([CLI.meets] another site) but the release does not carry the centre ([PLACE.several] no key) and one sample per biopsy is all the page shows; open: the centre and the patient (several biopsies of one recipient are possible), from the authors; with the centre, L-PLACE.groups.
- Siblings and duplicates: `gse112927_kidney_allograft_loss` (GeneICL, graft loss from pre-transplant blood, another series), `divat_kidney_transplant_1` (clinical graft outcome). No other record holds GSE175718 (grep). External collections: GeneICL (task GSE175718, n = 234, 4-class).
- Better data: none found (a quick look; the paper's 224 biopsy transcriptomes are tissue, another input).
- Papers and pages: Van Loon et al. 2022; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `log_loss` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: GeneICL's 4 classes from overlapping flags (mixed rejection, PVAN with rejection, polyoma unknown 57) are not documented: rebuild them and drop the mixed cases or keep a stated hierarchy (USE-5); `dsa` (donor-specific antibodies) is a criterion of the ABMR diagnosis (SEL-5 in part; drop or state it as a known input, LEAK-10); selection by phenotype (`Selection Bias`); centre and batch unknown (LEAK-15); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap + (multiclass classification is thin), use case 0 (ours), source + (peer-reviewed paper, GEO), shape 0 (234 to 384 samples), risk - (undocumented label, the DSA criterion).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE175718: kidney transplant rejection type from blood: kidney transplant rejection type from blood; multiclass (4); n=234 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
