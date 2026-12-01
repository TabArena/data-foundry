---
unique_name: gse234297_als_blood_diagnosis
name: 'GSE234297: ALS vs healthy from whole blood'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2023'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234297
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE234nnn/GSE234297/suppl/GSE234297_gene_raw_counts.txt.gz
- https://pubmed.ncbi.nlm.nih.gov/37818590/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: whole-blood RNA-seq of 96 sporadic ALS patients and 48 healthy controls from Australia; a case-control diagnosis against healthy people rather than the ALS mimics a neurologist meets, and the Dutch whole-blood study with mimics holds 1,117 samples.
- Source: Grima, Liu, ..., Blair and Williams (Macquarie University), "RNA sequencing of peripheral blood in amyotrophic lateral sclerosis reveals distinct molecular subtypes: Considerations for biomarker discovery", Neuropathology and Applied Neurobiology 2023 (PMID 37818590, PMC10946588); GEO GSE234297, public 2023-10-12. As published: "Whole blood RNA-seq data were generated for 96 Australian sporadic ALS (sALS) cases and 48 healthy controls" (abstract); 144 samples, raw counts and an offset matrix; characteristics: tissue and disease state only.
- Use case: the neurologist who weighs an ALS diagnosis; the paper sought "biomarkers for diagnosis, prognosis or cohort stratification"; fit approximate (healthy controls instead of mimics, `Selection Bias`). Collection: cases and controls collected over time, no date per row (Time: Lost); the diagnosis exists with the sample; type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`, one place) because a test meets other clinics ([CLI.meets] another site), the data holds one cohort with one sample per person ([PLACE.several] no, [PLACE.units] no); open: none.
- Siblings and duplicates: `pro_act_als_progression` (ALS progression from trial data, another task); no other record holds GSE234297 (grep). External collections: GeneICL (task GSE234297, n = 144).
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112681 (van Rheenen et al., "Whole blood transcriptome analysis in amyotrophic lateral sclerosis: a biomarker study", PLoS ONE 2018, PMID 29939990; public 2018-04-05: 1,117 whole-blood samples on Illumina HT-12 v3 and v4 arrays of "ALS patients, gender- and age-matched controls and patients diagnosed with diseases mimicking ALS at a tertiary referral center") against 144 here, older and on arrays, with mimics; no record yet (grep GSE112681). Also Zhao et al., Nature Communications 2025 (422 ALS, 272 controls, whole-blood RNA-seq, EGA EGAS50000001019, controlled).
- Papers and pages: Grima et al. 2023; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: healthy controls only (`Selection Bias`, an easier task than the clinic's); no age, sex or batch column on GEO, so a batch or age confound cannot be checked (LEAK-15); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (approximate), source + (peer-reviewed paper, GEO), shape 0 (144 people), risk - (better data found, healthy controls).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE234297: ALS vs healthy from whole blood: ALS vs healthy from whole blood; binary; n=144 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
