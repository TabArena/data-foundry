---
unique_name: bullinger_aml_gene_expression_survival
name: AML_Bull
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2004'
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://people.cs.vt.edu/~reddy/
- https://github.com/ErikinBC/SurvSet
- https://dmkd.cs.vt.edu/projects/survival/data/
- https://doi.org/10.1056/NEJMoa031046
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: cDNA microarray profiles of 116 adults with acute myeloid leukaemia of the AML Study Group Ulm with their overall survival, published to find prognostic expression classes; a real cohort, but 116 patients, gene columns without names in the copy SurvSet uses, and a larger AML cohort with expression and survival exists.
- Source: Bullinger, Döhner, Bair et al., "Use of gene-expression profiling to identify prognostic subclasses in adult acute myeloid leukemia", NEJM 350(16):1605-1616 (2004): cDNA microarrays on blood or marrow of 116 adults, clinical and cytogenetic details deposited in GEO GSE425 (abstract and search snippets read, GSE425 not opened). The copy SurvSet loads is `AML_Bull.csv` in Chandan Reddy's survival datasets (https://dmkd.cs.vt.edu/projects/survival/data/, `Gene_expression_data.zip` of 15 Jul 2017, which names no source): preview 116 rows x 6,286 columns (time, event, a constant column `one`, then 6,283 features named `A1` ... with no clone or gene identifiers). Dening et al. count 43% censored (about 66 deaths).
- Use case: at diagnosis the haematologist stratifies the patient's risk from the leukaemia's expression profile (with cytogenetics) to choose consolidation, such as a transplant in first remission; our reading, fit approximate (the paper finds classes and a predictor and names no decision; arrays are not routine care). Collection `Samples: Over Time` (patients diagnosed over the study years), `Time: Lost` (no dates in the copy), `Target: Varying Delay` (death or censoring at follow-up); one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (no dates or order in the copy) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's call; the agent answers no) → FORCED.risk no → FORCED.groups no (one row per patient, no periods) → L-FORCED.random; open: FORCED.reason, and the deaths per test fold at a fixed horizon (TP-5).
- Siblings and duplicates: no other record of Bullinger or GSE425 (grep on bullinger, GSE425, AML_Bull); the other files of Reddy's zip are other cohorts (`dutch_breast_cancer_gene_expression_dbcd` in this batch; NSBCD, DLBCL and vdv in later batches); `golub_all_aml_leukemia_expression` is an ALL/AML diagnosis task, `beataml2_ex_vivo_drug_response` (`TBD -> Yes`, 2) a drug-response task. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), Reddy's survival datasets.
- Better data: Beat AML 2.0 (https://biodev.github.io/BeatAML2/; Bottomly et al., "Integrative analysis of drug response and clinical outcome in acute myeloid leukemia", Cancer Cell 40(8):850-864, 2022): "a cumulative cohort of 805 patients (942 specimens)" with RNA-seq, mutation calls and a clinical summary of four waves, used to model "clinical outcome" and "patient survival" (the survival columns of `beataml_wv1to4_clinical.xlsx` to confirm); the same task (survival of adult AML from the diagnostic sample's expression), about seven times the patients and with gene names. Its record `beataml2_ex_vivo_drug_response` holds the drug-response task of the same release, a distinct task (PROV-7); a survival record would be new.
- Papers and pages: Bullinger et al. 2004; Reddy's page; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (Bullinger et al. report survival by class and a multivariable model, abstract; Reddy's page names none); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback `roc_auc` on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the copy's features carry no gene names, so the definition should rebuild from GSE425 with the clone ids and the clinical table (PROV-8, PROV-13); p >> n with 116 patients (width is no reason to drop features, CLEAN-22; `Too Small` to check, TP-5); missing cDNA ratios and how Reddy imputed them unknown (PROV-2).
- Priority: gap 0 (medical, binary are not thin), use case 0 (our reading), source + (an NEJM paper and a GEO series), shape - (116 patients), risk - (anonymous gene columns; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- AML_Bull: survival (right-censored time-to-event); paper N=115, P=6266 after one-hot/filters, 43% censored; domain Omics; original: Bullinger et al. 2004 NEJM adult AML gene expression (cDNA microarray), via Chandan Reddy's survival datasets; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n gene expression (6,266 genes, 115 patients).
