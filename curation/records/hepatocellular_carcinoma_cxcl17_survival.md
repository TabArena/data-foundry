---
unique_name: hepatocellular_carcinoma_cxcl17_survival
name: hepatoCellular
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Too Small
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
year: '2014'
collection_period: 2007 - 2010
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=asaur
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/asaur/man/hepatoCellular.html
- https://doi.org/10.1371/journal.pone.0110064
- https://doi.org/10.5061/dryad.13h2q
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 227 patients with curative resection of hepatocellular carcinoma at Sun Yat-sen University Cancer Center (2007-2010) with 14 clinical variables, CXCL17 and immune-cell densities from tissue microarrays, and overall and recurrence-free survival; a documented biomarker cohort, but small, and the immune panel was stained on a random 101 of the 227 only.
- Source: Li, Yan, Xu et al., "Cxcl17 expression predicts poor prognosis and correlates with adverse immune infiltration in hepatocellular carcinoma", PLoS ONE 9(10):e110064 (2014), data on Dryad (doi 10.5061/dryad.13h2q); shipped as `hepatoCellular` in the R package asaur (Moore, Applied Survival Analysis Using R, 2016): "A data frame with 227 observations on 48 clinical and biomarker variables": Number (id), Age, Gender, HBsAg, Cirrhosis, ALT, AST, AFP, Tumorsize, Tumordifferentiation, Vascularinvasion, Tumormultiplicity, Capsulation, TNM, BCLC, OS, Death, RFS, Recurrence, CXCL17T/P/N, CD4/CD8/CD20/CD57/CD15/CD68 densities in tumour and non-tumour tissue and their ratios, Ki67, CD34. One table. The paper: surgery "2007-2010", follow-up completed 8 January 2014 (median 36 months), 97 deaths and 143 recurrences; the CD markers were stained "on 101 randomly selected specimens" (so the 101 rows Dening et al. keep after listwise deletion).
- Use case: after resection the hepatologist or surgeon estimates the risk of recurrence or death, to set the surveillance and adjuvant plan; our reading (the paper studies a biomarker's prognostic value), fit approximate. Collection `Samples: Over Time` (resections 2007-2010), `Time: Lost` (no dates ship), `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per patient ships) → Order and windows step: ORDER.order no (the order is lost) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's reason, open) → otherwise FORCED.groups no key → L-FORCED.random; open: FORCED.reason, and the events per test fold (97 deaths; 3-year death about 30%).
- Siblings and duplicates: no other record of this cohort (grep on hepatoCellular, CXCL17, asaur, Sun Yat-sen); `seer_hepatocellular_carcinoma_lung_metastasis` is another HCC task (metastasis at diagnosis). External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), asaur, Dryad.
- Better data: none found (a quick look: TCGA-LIHC holds about 370 resected HCC with omics and other clinical columns, not the immune panel; no larger open resection cohort with these markers found).
- Papers and pages: https://rdrr.io/cran/asaur/man/hepatoCellular.html; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0110064; Moore 2016; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (the paper reports Kaplan-Meier curves and Cox hazard ratios for a biomarker; the asaur help names none); Dening et al. score several measures (MET-5); so the fallback `roc_auc` on death (or recurrence) within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the CD panel missing by design on 126 of 227 rows (random, per the paper; a missingness pattern, not a label leak, to confirm); OS, Death, RFS, Recurrence are the outcomes (LEAK-10); TNM and BCLC are staging summaries of other columns; 227 patients (`Too Small` to check, TP-5); which endpoint (death or recurrence).
- Priority: gap 0, use case 0 (our reading), source + (PLoS ONE paper and Dryad), shape - (227 patients), risk - (a panel on 101 only; small).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- hepatoCellular: survival (right-censored time-to-event); paper N=101, P=42 after one-hot/filters, 55% censored; domain Clinical; original: asaur::hepatoCellular, Li et al. 2014 CXCL17 hepatocellular carcinoma cohort (227 patients); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Paper N=101 after listwise deletion. Has immune marker columns; tiny.
