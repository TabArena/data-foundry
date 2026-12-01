---
unique_name: gse116324_myeloma_bortezomib_response
name: 'GSE116324: sustained (>=1 yr) bortezomib-induction response in multiple myeloma'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2018'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE116324
- https://pubmed.ncbi.nlm.nih.gov/30181174/
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of CD138-selected marrow cells of 44 newly diagnosed myeloma patients of the phase II PADIMAC trial, 13 with a very good partial remission sustained for a year on bortezomib induction; a real regimen-choice question, but 13 positives make about 2-3 per test fold.
- Source: Chapman, Sive, ..., Herrero and Yong, "RNA-seq of newly diagnosed patients in the PADIMAC study leads to a bortezomib/lenalidomide decision signature", Blood 132(20):2154-2165, 2018 (doi 10.1182/blood-2018-05-849893, PMID 30181174; UCL Cancer Institute, CRUK and UCL Cancer Trials Centre); GEO GSE116324 (public 2018-06-28; one file `GSE116324_padimacRnaSeq.csv.gz`). As published: "RNA-Seq data from 44 patients enrolled into the PADIMAC study who provided RNA with an RNA Integrity score of 6 or greater. Thirteen out of forty-four patients had at least a very good partial remission sustained for at least a year without progression and were labelled as "bortezomib-good""; characteristics (read 2026-12-01) age, ISS stage (I 12, II 22, III 10), subtype (IgG 30, IgA 10, light chain 4), bortezomib response (good 13, standard 31), cell type. GeneICL Table 3: "GSE116324 44 cls Bortezomib-induction response (response sustained >=1 yr) in multiple myeloma patients". GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: at diagnosis, the haematologist chooses a bortezomib- or lenalidomide-based induction (the paper's "decision signature": "distinguishing which patients would respond better to which regimen"); fit approximate (only bortezomib-treated patients, so the data scores response to one regimen, not the choice). Collection: `Samples: Over Time` (trial enrolment), `Time: Lost`, `Target: Varying Delay` (a response reached during induction and held a year); type `Clinical Study`.
- Split: leaf [L-FORCED.random] because [CLI.meets] later patients of the same treatment setting, [CLI.dated] no date, [ORDER.order] no recorded order (PAD numbers unchecked), [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] for a person, [FORCED.groups] one row per patient; open: the person's calls.
- Siblings and duplicates: `commpass_myeloma_survival` (`TBD -> 2nd Tier`, 1; CoMMpass clinical tier, survival), `target_pediatric_relapse_transcriptome`, `early_sepsis_mortality_transcriptome`; no other record holds GSE116324. External collections: GeneICL.
- Better data: MMRF CoMMpass (GDC project MMRF-COMMPASS; 995 newly diagnosed patients, transcriptome for 787 per the record's GDC count), the cohort the paper itself tested its signature on, with first-line treatment and response in its clinical tables (not checked here); a treatment-response task there would be its own definition; record `commpass_myeloma_survival` (another target).
- Papers and pages: Chapman et al. 2018; GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper trains its signature by empirical Bayes and synthetic annealing and reports survival differences in CoMMpass, no single classification metric read (abstract only); GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `roc_auc` (MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` (13 positives, 2-3 per test fold of five; TP-5): likely the deciding fact at the add stage; the processed count file's normalisation (LEAK-30); ISS stage and subtype as features (known at diagnosis); the selection on TabPFN-3's score.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (approximate fit), source + (Blood with GEO, a phase II trial), shape 0 (44 patients), risk - (13 positives; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE116324: sustained (>=1 yr) bortezomib-induction response in multiple myeloma: sustained (>=1 yr) bortezomib-induction response in multiple myeloma; binary; n=44 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
