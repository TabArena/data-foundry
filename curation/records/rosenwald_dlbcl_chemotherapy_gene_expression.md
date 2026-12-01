---
unique_name: rosenwald_dlbcl_chemotherapy_gene_expression
name: DLBCL
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Outdated
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Website
year: '2002'
domain: medical & healthcare
source_links:
- https://people.cs.vt.edu/~reddy/
- https://github.com/ErikinBC/SurvSet
- https://llmpp.nih.gov/
- https://doi.org/10.1056/NEJMoa012914
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: Lymphochip expression of 240 DLBCL biopsies with survival after CHOP-era chemotherapy (Rosenwald et al., NEJM 2002); p >> n, pre-rituximab treatment, and the same task already has a larger, newer record (`lenz_rchop_dlbcl_gene_expression`, 414 patients, CHOP and R-CHOP).
- Source: Rosenwald et al., "The use of molecular profiling to predict survival after chemotherapy for diffuse large-B-cell lymphoma", NEJM 346:1937-1947 (2002), Lymphoma/Leukemia Molecular Profiling Project (LLMPP, NCI): "Tumor-biopsy specimens and clinical data were obtained retrospectively from 240 patients with untreated diffuse large-B-cell lymphoma"; a 17-gene Cox predictor was built on 160 patients and validated on 80. As published in SurvSet (via C. Reddy's page): 240 rows, about 7,399 Lymphochip features (7,343 after the paper's filters), overall survival time and status, 43% censored. The companion site (wye.nci.nih.gov/DLBCL) did not resolve today, so the raw files and any clinical columns (IPI) were not read.
- Use case: at diagnosis the haematologist estimates the patient's survival under standard chemotherapy, to weigh a trial or a more intensive regimen; the paper names prognosis independent of the IPI, not a decision, so the fit is approximate. Target as in `rotterdam_breast_cancer`: death within a fixed horizon (for example 5 years) from the follow-up, patients censored earlier dropped (USE-5). Collection: patients diagnosed over years at several LLMPP institutions, no date per row in SurvSet (`Samples: Over Time`, `Time: Lost`); the outcome after a follow-up of varying length (`Target: Varying Delay`); type `Clinical Study` (patient data without dates, SPLIT-34 rule 5).
- Split: leaf [L-FORCED.random] (Random, `ForcedIIDFromTemporal`) because [CLI.meets] later patients, [CLI.dated] no date, [ORDER.order] no order survives, nothing measurable at [FORCED.test], one row per patient; open: whether the LLMPP clinical file keeps the institution (then [CLI.meets] another site leads to the Place step, [L-PLACE.groups]) and a diagnosis year; the paper's 160/80 split is a random assignment, no temporal hold-out (SPLIT-5).
- Siblings and duplicates: `lenz_rchop_dlbcl_gene_expression` (unscreened; Lenz et al. NEJM 2008, GEO GSE10846, 414 patients; whether its CHOP cohort re-profiles any of the 240 not checked), `mantle_cell_lymphoma_gene_expression` (Rosenwald 2003, another disease, unscreened); no duplicate. External collections: the SurvSet R-package collection (Drysdale 2022, arXiv 2203.03094, GitHub ErikinBC/SurvSet; not in the `collections` vocabulary, so named here only) and the survival benchmark of arXiv 2611.24837 (item 42).
- Better data: `lenz_rchop_dlbcl_gene_expression` (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE10846; 414 DLBCL patients, 2008, 181 CHOP and 233 R-CHOP, Affymetrix arrays): the same target (survival after first-line chemotherapy) with more patients and today's rituximab treatment.
- Papers and pages: Rosenwald 2002 (NEJM, doi 10.1056/NEJMoa012914); Shipp et al. 2002 (Nature Medicine, another DLBCL cohort); SurvSet; arXiv 2611.24837.
- Metric: Rosenwald 2002 reports Kaplan-Meier separation of predictor quartiles and Cox significance, no prediction metric; the benchmark paper (arXiv 2611.24837) scores Antolini's time-dependent C-index, the integrated Brier score, MAE-PO and X-CAL side by side and selects by each in turn: several survival measures, none for a fixed horizon; so the fallback `roc_auc` on the fixed-horizon binary target (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: about 7,400 features on 240 patients (p >> n; width no reason to drop, CLEAN-22, EV-4); CHOP without rituximab is no longer standard (`Outdated` as a note, SEL-18); the horizon label leaves fewer patients after dropping early censoring; the raw LLMPP download to be found, as the companion host was unreachable; Too Small to be counted on the folds (TP-5).
- Priority: gap 0 (medical, binary, IID not thin), use case 0 (prognosis named, no decision), source + (NEJM, NCI project), shape 0 (240 patients), risk - (better data in `lenz_rchop_dlbcl_gene_expression`).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- DLBCL: survival (right-censored time-to-event); paper N=240, P=7343 after one-hot/filters, 43% censored; domain Omics; original: Rosenwald et al. 2002 NEJM diffuse large-B-cell lymphoma after chemotherapy (Lymphochip), via C. Reddy; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n gene expression; related to chop (both DLBCL, different cohorts).
