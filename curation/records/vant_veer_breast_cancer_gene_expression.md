---
unique_name: vant_veer_breast_cancer_gene_expression
name: vdv
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Selection Bias
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2002'
domain: medical & healthcare
source_links:
- https://cran.r-project.org/package=randomForestSRC
- https://github.com/ErikinBC/SurvSet
- https://doi.org/10.1038/415530a
- https://rdrr.io/cran/randomForestSRC/man/vdv.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the 78-patient training set of the MammaPrint study (van 't Veer et al., Nature 2002), 4,707 expression values with time to distant metastasis; patients chosen by outcome, overlapping the NKI 295 cohort of `dutch_breast_cancer_gene_expression_dbcd`, and larger breast cancer expression cohorts exist.
- Source: van 't Veer et al., "Gene expression profiling predicts clinical outcome of breast cancer", Nature 415:530-536 (2002), Netherlands Cancer Institute and Rosetta Inpharmatics; as published in randomForestSRC `vdv`: "Microarray breast cancer data set of 4707 expression values on 78 patients with survival information" (SurvSet: 78 rows, 4,672 features after filters, 56% censored). The paper's 78 are sporadic lymph-node-negative patients under 55, picked as 34 with distant metastases within 5 years and 44 free of disease for at least 5 years (per the paper's design as widely cited; not re-read today), with 19 more as a test set; the 70-gene signature was trained on them.
- Use case: after surgery for node-negative breast cancer, the oncologist decides on adjuvant chemotherapy from the risk of distant metastasis (the decision MammaPrint serves; the paper frames the signature as a way to select patients for adjuvant therapy, wording not re-read today); fit approximate, because the cohort was selected by outcome. Target: distant metastasis within 5 years, the paper's own binary split (USE-5). Collection: patients treated over years at NKI, no dates (`Samples: Over Time`, `Time: Lost`); the outcome after follow-up (`Target: Varying Delay`); type `Clinical Study`.
- Split: leaf [L-FORCED.random] (Random, `ForcedIIDFromTemporal`) because [CLI.meets] later patients, [CLI.dated] no date in the package, [ORDER.order] none, nothing measurable at [FORCED.test]; open: whether the Rosetta release keeps the 19-patient test set (a source split, SPLIT-5).
- Siblings and duplicates: `dutch_breast_cancer_gene_expression_dbcd` (unscreened; van Houwelingen 2006 version of the NKI 295 cohort of van de Vijver 2002, which re-includes part of these 78 patients) and `nki_70_gene_breast_cancer` (unscreened; 144 node-positive NKI patients, the 70 genes only); a partial overlap of patients with DBCD, not the same rows: no duplicate by PROV-6 unless the curator ships DBCD, then this one adds no distinct task. External collections: the SurvSet R-package collection (Drysdale 2022, arXiv 2203.03094, GitHub ErikinBC/SurvSet; not in the `collections` vocabulary, so named here only) and the survival benchmark of arXiv 2611.24837 (item 42).
- Better data: `dutch_breast_cancer_gene_expression_dbcd` (existing record; 295 consecutive NKI patients, van de Vijver et al. NEJM 2002, not selected by outcome) and `metabric_breast_cancer_clinical` (existing record, `TBD -> Yes`; METABRIC, about 2,000 patients with expression and survival, 2012): the same target (metastasis or death after breast cancer surgery from expression) with more and unselected patients.
- Papers and pages: van 't Veer 2002 (doi 10.1038/415530a); van de Vijver 2002 (NEJM 347:1999); van Houwelingen 2006 (DBCD); SurvSet; arXiv 2611.24837.
- Metric: van 't Veer 2002 classifies good against poor prognosis by correlation with the mean profiles at a threshold chosen for few false negatives, and reports errors and an odds ratio; a threshold the source fixed for its own classifier on 78 patients, not a scoring rule for others (MET-6); the benchmark paper (arXiv 2611.24837) scores Antolini's time-dependent C-index, the integrated Brier score, MAE-PO and X-CAL side by side and selects by each in turn: several survival measures, none for a fixed horizon; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: outcome-selected cohort (`Selection Bias`): the class balance and the separation are those of the design, not of node-negative patients at large; 78 patients with 4,707 genes (p >> n), Too Small to be counted (TP-5); the patient overlap with DBCD (PROV-6) to settle if both ship; the 70 genes were selected on these same 78 patients, so a signature column shipped from the paper would leak (LEAK-27).
- Priority: gap 0, use case 0 (named, but the fit is approximate), source + (Nature), shape 0 (78 patients), risk - (better data in `dutch_breast_cancer_gene_expression_dbcd` and `metabric_breast_cancer_clinical`; selected by outcome).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- vdv: survival (right-censored time-to-event); paper N=78, P=4672 after one-hot/filters, 56% censored; domain Omics; original: randomForestSRC::vdv, van 't Veer et al. 2002 Nature breast cancer microarray, 78 patients; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n; overlaps DBCD/nki70.
