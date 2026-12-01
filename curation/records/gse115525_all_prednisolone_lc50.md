---
unique_name: gse115525_all_prednisolone_lc50
name: 'GSE115525: prednisolone LC50 of B-lineage ALL primary cells'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2020'
collection_period: Unknown
domain: medical & healthcare
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115525
- https://pubmed.ncbi.nlm.nih.gov/32885175/
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of 73 newly diagnosed B-lineage ALL patients (St. Jude Total XVI) with the ex vivo prednisolone LC50 of their leukaemic cells; a real drug-sensitivity question, but tiny, and the target is censored at both ends (21 at the assay floor 0.0075, 7 at 1006).
- Source: Autry, Paugh, ..., Yang and Evans, "Integrative genomic analyses reveal mechanisms of glucocorticoid resistance in acute lymphoblastic leukemia", Nature Cancer 1(3):329-344, 2020 (doi 10.1038/s43018-020-0037-3, PMID 32885175, PMC7467080; St. Jude Children's Research Hospital); GEO GSE115525 (public 2020-01-23, "RNA-seq from RNA isolated from bone marrow or peripheral blood of newly diagnosed acute lymphoblastic leukemia patients on TotalXVI protocol"; "LC50 determination performed with concordant RNA-seq expression analysis"; one file `GSE115525_TotalXVI_Validation_RNA_seq.csv.gz`). As published (series matrix header, read 2026-12-01): 73 samples SJALL..., characteristic "prednisolone lc50" with 21 values at 0.0075, 45 between 0.015 and 152.3, 7 at 1006 (the assay's lower and upper limits, unit not stated on GEO); no age, subtype or date. The file name says this is the paper's validation cohort; the discovery cohorts (Total XV and XVI) are larger, size and accession not confirmed. GeneICL Table 3: "GSE115525 73 reg Prednisolone LC50 drug sensitivity of B-lineage ALL primary cells". GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: at diagnosis, the oncologist anticipates glucocorticoid resistance to adjust therapy or add an agent (the paper's synergy of prednisolone and venetoclax); fit approximate (an ex vivo assay stands for clinical response). Collection: `Samples: Over Time` (patients enrolled over the protocol's years), `Time: Lost`; the target is measured on the same diagnostic sample; type `Clinical Study`.
- Split: leaf [L-FORCED.random] because [CLI.meets] later patients at the same hospital, [CLI.dated] no date, [ORDER.order] no recorded order, [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] for a person, [FORCED.groups] one row per patient; open: an `AssumedStationaryRelation` for a person (an assay on a fixed protocol).
- Siblings and duplicates: `beataml2_ex_vivo_drug_response` (`TBD -> Yes`, 2; ex vivo AML drug response, the closest sibling), `cell_model_passports_creammist_ic50` (this batch; cell lines), `golub_all_aml_leukemia_expression`, `target_pediatric_relapse_transcriptome`; no other record holds GSE115525. External collections: GeneICL.
- Better data: none confirmed: the paper's discovery cohorts (Total XV and XVI, with prednisolone LC50 on more patients) may be larger, but their accession and size were not found on the pages read (PubMed abstract, GEO).
- Papers and pages: Autry et al. 2020; GEO lists a second PubMed id (40929251, not read); GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper tests associations, no prediction metric; GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `rmse`, on log LC50 (MET-5, MET-8); inputs none.
- Risks for /add-dataset: a target censored at both ends (28 of 73 at a limit; regression on log LC50 with the limits as values, or an ordinal or binary resistance task, USE-5); 73 rows against about 20,000 genes (TP-5 for a regression is the spread per fold); the processed file's normalisation over samples (LEAK-30; rebuild from SRA counts if it is); the selection on TabPFN-3's score.
- Priority: gap 0 (medical & healthcare and regression are not thin), use case 0 (approximate fit), source + (Nature Cancer with GEO), shape 0 (73 patients), risk - (a censored target).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE115525: prednisolone LC50 of B-lineage ALL primary cells: prednisolone LC50 of B-lineage ALL primary cells; regression; n=73 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
