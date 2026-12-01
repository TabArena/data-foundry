---
unique_name: gse68086_platelet_pancancer
name: 'GSE68086: pan-cancer type vs healthy from tumour-educated platelets'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Over Time'
- 'Time: Lost'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2015'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE68086
- https://doi.org/10.1016/j.ccell.2015.09.018
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: platelet RNA-seq of 228 patients with six tumour types and 55 healthy donors, the first "tumour-educated platelet" liquid-biopsy set (Best et al. 2015), a multiclass diagnosis the source poses; a case-control design, and the same group's 2022 release holds 2,351 samples of 18 tumour types.
- Source: Best, Wurdinger et al., "RNA-Seq of Tumor-Educated Platelets Enables Blood-Based Pan-Cancer, Multiclass, and Molecular Pathway Cancer Diagnostics", Cancer Cell 2015 (doi 10.1016/j.ccell.2015.09.018, PMID 26525104, PMC4644263); GEO GSE68086, public 2015-10-30, one count matrix (285 samples x 57,736 Ensembl genes). As published (series matrix): `cancer type` HC 55, Lung 40, GBM 40, CRC 38, Pancreas 35, Breast 24, Hepatobiliary 13; `batch` 01-06; `mutational subclass` (KRAS, EGFR, HER2+, PIK3CA, MET, wt); two samples flagged as excluded for low read counts, five merged from two files. GeneICL n = 246 (seven classes).
- Use case: a clinician orders a blood test that says whether a cancer is present and where, before imaging or biopsy: "the ability for pan-cancer, multiclass cancer and companion diagnostics" (GEO summary); fit approximate (diagnosed patients, mostly advanced, against healthy donors; no screening population). Collection: patients and donors collected over time at several hospitals, no date per sample (`Samples: Over Time`, `Time: Lost`); the diagnosis exists with the blood draw and comes from a separate work-up (no target tag, USE-1). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no, [ORDER.order] open, [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] answered no, and [FORCED.groups] has no repeated unit; open: whether `batch` 01-06 is a collection order (a rebuilt order, SPLIT-22) and whether the hospital of each sample can be recovered (a [CLI.meets] at another site).
- Siblings and duplicates: `gse156902_platelet_brain_tumour` (the same lab's TEP set for glioblastoma, metastasis and MS, Sol et al. 2020; not screened yet; samples may overlap with the GBM and HC here, to check, PROV-4); no other GSE68086 record. External collections: GeneICL (n = 246).
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE183635 (In 't Veld et al., Cancer Cell 2022, PMID 36055228): 2,351 platelet samples, 18 tumour types and non-malignant controls (first series matrix: 1,646 samples, 25 patient groups), against 283 here; no record yet (grep GSE183635).
- Papers and pages: Best et al. 2015 (abstract and GEO read: "We distinguished 228 patients with localized and metastasized tumors from 55 healthy individuals with 96% accuracy. Across six different tumor types, the location of the primary tumor was correctly identified with 71% accuracy"); GeneICL 2026.
- Metric: accuracy in Best 2015's abstract, a threshold metric with no decision fixed (MET-6); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `log_loss` for seven classes (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: batch against class (HC mostly in batches 02-04, LEAK-15); the healthy donors were younger (to check, `Selection Bias`); `mutational subclass` is a tumour assay result (drop); possible overlap of samples with GSE156902 and GSE183635 (PROV-4, LEAK-19); GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap + (multiclass is thin), use case 0 (named by the source, fit approximate), source + (Cancer Cell, GEO, SRA), shape 0 (283 samples), risk - (better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE68086: pan-cancer type vs healthy from tumour-educated platelets: pan-cancer type vs healthy from tumour-educated platelets; multiclass (7); n=246 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
