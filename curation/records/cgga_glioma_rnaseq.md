---
unique_name: cgga_glioma_rnaseq
name: Chinese Glioma Genome Atlas RNA-seq (CGGA)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- http://www.cgga.org.cn/
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8498921/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 1,018 glioma RNA-seq profiles with WHO grade, histology, IDH and 1p/19q status and survival from one atlas, about 12 times the 85 samples of `gli_85`; the task (grade, IDH or survival) is still to be chosen.
- Source: Zhao, Zhang, ..., Chen and Jiang, "Chinese Glioma Genome Atlas (CGGA): A Comprehensive Resource with Functional Genomic Data from Chinese Glioma Patients", Genomics, Proteomics & Bioinformatics 2021 (doi 10.1016/j.gpb.2020.10.005, PMC8498921; the 2017 Scientific Data paper, PMC5349247, described 325 samples); portal http://www.cgga.org.cn/. As published (search result and the paper's abstract): mRNA sequencing of 1,018 samples in two batches (693 and 325), with clinical data (age, gender, chemoradiotherapy status, WHO grade, histological type, molecular markers, survival). The 325 batch: 109 grade II, 72 grade III, 144 grade IV, from several Chinese hospitals, 2004-2016.
- Use case: a neuropathologist or neurosurgeon grades and molecularly classifies a glioma (IDH, 1p/19q, grade) from its expression profile, or a clinician estimates survival; fit approximate (the labels are pathologic diagnoses made at the same time as the profile). Collection: surgical specimens of several hospitals over about 2004-2017 in two batches; no date per sample is known (`Samples: Over Time`, `Time: Lost`; the batch gives a coarse order); survival with a varying delay (`Target: Varying Delay`). Type Clinical Study.
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, the batch or the hospital) if the use case is another hospital and the portal names the hospital or batch ([CLI.meets], [PLACE.several]); else L-FORCED.random; open: whether the batch column or a hospital ships (the two batches are the natural two groups), the enough-groups check.
- Siblings and duplicates: `gli_85_glioma_expression` and `glioma_histology_expression` (small glioma expression sets, found for them), `glioma_grading_clinical_and_mutation_features`, `lgg_low_grade_glioma` (TCGA clinical); no CGGA record before this one. External collections: CGGA is widely used as a validation set for TCGA glioma models (not checked).
- Better data: found as better data for `gli_85_glioma_expression` and `glioma_histology_expression`.
- Papers and pages: Zhao et al. 2021, Zhao et al. Scientific Data 2017; the portal's download terms were not read (registration or terms of use unchecked).
- Metric: none found in the search results (the paper is a data resource), so the fallback `log_loss` for grade or `roc_auc` for IDH (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the download page and terms (unchecked); the batch effect between the two sequencing batches (LEAK-15); the target choice (WHO grade is defined partly by IDH and histology columns that ship, a leak for grade, LEAK-10); the survival columns carry the label of a survival task; replicates of one patient (primary and recurrent glioma) may recur.
- Priority: gap + (multiclass), use case 0 (approximate), source + (GPB paper, atlas), shape + (1,018), risk - (target open, terms unchecked).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gli_85_glioma_expression, glioma_histology_expression`: 1,018 glioma RNA-seq profiles with WHO grade, histology, IDH, 1p/19q and survival (Zhao et al. 2021).
