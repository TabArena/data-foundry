---
unique_name: breast_cancer_cathepsin_d_survival
name: breast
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
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2001'
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=coxphf
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/coxphf/man/breast.html
- https://doi.org/10.1038/bjc.1998.465
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 100 Viennese breast cancer patients with tumour stage, nodal status, grade and cathepsin D expression and their survival, republished to illustrate monotone likelihood in Cox regression; a real cohort, but about 26 deaths and four ordinal inputs, and larger data for the same task already has records.
- Source: the data of Heinze and Schemper, "A solution to the problem of monotone likelihood in Cox regression", Biometrics 57(1):114-119 (2001), shipped as `breast` in the R package coxphf: "100 breast cancer patients", with survival time and status, tumor stage (T), nodal status (N), grading (G) and Cathepsin-D tumor expression (CD); 100 rows x 6 numeric columns (T, N, G, CD, TIME, CENS), one table. The clinical study behind it: Lösch et al., "Prognostic value of cathepsin D expression and association with histomorphological subtypes in breast cancer", Br J Cancer 78:205-209 (1998), doi 10.1038/bjc.1998.465 (103 tumour specimens, University of Vienna; not read in full, so the match of the 100 to the 103 is to check). Dening et al. count 74% censored (about 26 deaths).
- Use case: at surgery the oncologist estimates the patient's prognosis from stage, nodes, grade and a cathepsin D stain, to inform adjuvant therapy; fit approximate; the copy was published for a statistical problem (near-separation of a Cox model), not a prediction. Collection `Samples: Over Time` (patients over the study years), `Time: Lost` (no dates ship), `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (the order is lost) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's reason, open) → otherwise FORCED.groups no key → L-FORCED.random; open: FORCED.reason, and the deaths per test fold under a fixed horizon (TP-5).
- Siblings and duplicates: no other record of this data (grep on cathepsin, coxphf, Heinze); `rotterdam_breast_cancer` (`TBD -> Yes`, priority 2), `metabric_breast_cancer_clinical` (`TBD -> Yes`, priority 2) and `seer_breast_cancer_survival` (`TBD -> 2nd Tier`) are other cohorts of the same task; `haberman_survival` (`No`, `Trivial`, `Outdated`: 306 patients, three features) is the nearest precedent. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), coxphf.
- Better data: `rotterdam_breast_cancer` (existing record): 2,982 primary breast cancer patients of the Rotterdam tumour bank with tumour size, grade, nodes, receptors, treatments and follow-up to relapse and death (Royston and Altman 2013, R survival `rotterdam`), and `metabric_breast_cancer_clinical` (existing record): the same task, survival after primary breast cancer from the tumour's stage, nodes and grade at surgery, with about 30 times the patients; cathepsin D is the one input they lack.
- Papers and pages: https://rdrr.io/cran/coxphf/man/breast.html; Heinze and Schemper 2001; Lösch et al. 1998; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none (Heinze and Schemper study an estimator; the coxphf help page names none); Dening et al. score Antolini's C-index, IBS, MAE-PO and X-CAL, several measures (MET-5); so the fallback `roc_auc` on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: about 26 deaths, fewer once the rows censored before the horizon go: a handful per test fold, on the line between `parkinsons_biomedical_voice_measurements` (retired) and `lung_adenocarcinoma_metastasis` (kept with 5 per fold) (`Too Small`, TP-5); four ordinal inputs, so one of them may match the methods (`Trivial`, TP-4); a 1990s staining marker (`Outdated`, SEL-18); TIME and CENS are the outcome (LEAK-10).
- Priority: gap 0 (medical, binary are not thin), use case 0 (approximate; published for a statistical illustration), source + (a paper and the documented package copy), shape - (100 patients, four inputs), risk - (Too Small likely; better data found for the task).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- breast: survival (right-censored time-to-event); paper N=100, P=4 after one-hot/filters, 74% censored; domain Clinical; original: coxphf::breast, Lösch et al. 1998 cathepsin D breast cancer cohort; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny (100 rows, 4 features).
