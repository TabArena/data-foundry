---
unique_name: cll_sub_111_expression
name: CLL_SUB_111
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Too Small
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.15329
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '? (2004)'
collection_period: Unknown
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Multiclass Classification
source_links:
- https://jundongl.github.io/scikit-feature/datasets.html
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE2466
- https://doi.org/10.1200/JCO.2004.12.133
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 100 B-CLL patients and 11 healthy controls on HG-U95 arrays; the three classes are the IgVH mutation status (mutated 51, unmutated 49, measured by sequencing) plus the controls, a real prognostic label but tiny, and the control class sits on one array version only.
- Source: Haslinger et al., "Microarray gene expression profiling of B-cell chronic lymphocytic leukemia subgroups defined by genomic aberrations and VH mutation status", J Clin Oncol 22:3937-3949 (2004); GEO GSE2466 (submitted 2005-03-31): "One hundred genetically well-characterized B-CLL samples, together with 11 healthy control samples" (abstract). As published: 111 arrays, 28 on HG-U95A (GPL91, all CLL) and 83 on HG-U95Av2 (GPL8300: 72 CLL, 11 controls); per-sample "IgV mutation status" (mutated 12 + 39, unmutated 16 + 33, n.a. for the controls), "Chromosomal aberrations" (13q, 11q, 17p, 12q, 6q, none) and gender, read from the series matrices on 2026-12-01. scikit-feature's CLL_SUB_111 (111 x 11,340, 3 classes of 11, 49 and 51) is this series on the probes common to both arrays; its class sizes match control / unmutated / mutated, an inference from the counts (the page names no label).
- Use case: a haematologist sets the CLL prognosis and therapy by the IGHV status, measured today by sequencing; predicting it from an expression profile is a surrogate test, a use case the curation wrote, fit approximate. The aberrations (FISH) are a second label set in the same series. Collection: banked blood samples measured once, no dates (`Samples: No Time Dimension`); type Experimental Results (SPLIT-34 rule 5).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] is a new patient and [EXP.repeated] is no (one array per sample); open: whether the array version (U95A vs U95Av2) follows the class (the controls are all on U95Av2).
- Siblings and duplicates: no other record of GSE2466 (grep over curation/records/ by GSE2466, Haslinger, CLL_SUB). Small-microarray precedents: `srbct_prediction` (`No`, `Trivial`, `Too Small`), `gcm_multiclass_cancer` (`TBD -> 2nd Tier`, priority 2). External collections: scikit-feature; TabOmics (arXiv 2611.15329); TabBioMed (arXiv 2611.23779, task #16, log loss).
- Better data: none confirmed (a quick search of GEO for larger CLL expression cohorts with IGHV status; GSE39671 and the multi-cohort sets around GSE68878 were named in search results but not checked). The CLL map of Knisbacher et al. (Nat Genet 2022) holds RNA-seq with IGHV status under controlled access.
- Papers and pages: the JCO paper; Li et al., "Feature Selection: A Data Perspective" (ACM CSUR 2017, scikit-feature); TabBioMed and TabOmics (2026).
- Metric: Haslinger et al. report misclassification rates of class predictors ("zero or low misclassification rates", abstract), a habit with no threshold or cost fixed (MET-6), so the fallback `log_loss` for three classes (MET-8); TabBioMed also ranks by log loss. Inputs: none.
- Risks for /add-dataset: `Too Small` (11 controls, about 2 per test fold, TP-5); the control-vs-CLL distinction is likely trivial and the array version may confound it (LEAK-30); the scikit-feature cut has no gene names or preprocessing note, so rebuild from GEO (PROV-2); whether to keep the controls or ship the binary IGHV task (USE-8); `Outdated` 2004 arrays (SEL-18, a note); the source notes the IGHV signature "could only be detected in male patients".
- Priority: gap + (multiclass thin), use case 0 (written by the curation, fit approximate), source + (JCO paper, GEO), shape 0 (111 rows), risk - (`Too Small`, the control class on one array version).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329); item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- CLL_SUB_111: CLL subtype; multiclass (3); 111 x 11,340; access: open; the paper's use: HDLSS (TabPFN-Wide selection of scikit-feature): stratified 3-fold CV x10, AUROC; TabOmics v2.5 x8 mean AUROC 0.943 over all 46 tasks (HDLSS: 6 wins / 5 losses vs TabPFN-3.5 x8); remarks: Tiny microarray.
- CLL_SUB_111: multiclass (3 classes); 111 x 11340; domain transcriptomics. Gene expression dataset from scikit-feature (source: CLL_SUB_111.mat); access: open; the paper's use: TabBioMed task #16: 5-fold outer CV (paper default for n <= 500); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Haslinger et al. 2004 CLL subtypes (GSE2466), 111 x 11,340, 3 classes; tiny n.
