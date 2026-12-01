---
unique_name: prostate_cancer_seer_medicare_simulated
name: prostateSurvival
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
collection_period: Not applicable (generated)
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=asaur
- https://rdrr.io/cran/asaur/man/prostateSurvival.html
- https://github.com/ErikinBC/SurvSet
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16, PROV-3): the 14,294 rows of `prostateSurvival` are simulated from published competing-risk survival curves of the SEER-Medicare localized prostate cancer cohort, not patients; the real data are restricted.
- Source: the R package asaur (Moore, Applied Survival Analysis Using R, 2016), `prostateSurvival`: "The data in this data set are simulated from detailed competing risk survival curves presented in the above reference, along with counts of numbers of patients per group"; the reference is Lu-Yao et al., "Outcomes of localized prostate cancer following conservative management", JAMA 302:1202-1209 (2009). As published: 14,294 rows x 5 columns (grade, stage, ageGroup, survTime, status with two competing causes).
- Use case: prognosis of localized prostate cancer under conservative management (real), but the rows only reproduce the published curves per grade, stage and age group, so a model can learn no more than the generator's 24 cells.
- Siblings and duplicates: no other record of prostateSurvival or Lu-Yao 2009; `prostate_cancer_detection` and the SEER records (`seer_breast_cancer_survival` and others) are other data. External collections: SurvSet (arXiv 2203.03094).
- Better data: the real SEER-Medicare linked data (NCI, a data-use agreement) or SEER Research Data hold the same task on real patients; not screened here.
- Papers and pages: https://rdrr.io/cran/asaur/man/prostateSurvival.html; Lu-Yao et al. 2009; SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Rule: SEL-16 with PROV-3: simulated rows; precedents in this run `ibm_aml_hi_small`, `bnlearn_bayesian_network_samples` (SEL-16).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- prostateSurvival: survival (right-censored time-to-event); paper N=14065, P=6 after one-hot/filters, 94% censored; domain Clinical; original: asaur::prostateSurvival, SIMULATED from competing-risk curves of SEER-Medicare localized prostate cancer (Lu-Yao et al. 2009); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Simulated data (asaur docs: 'simulated from detailed competing risk survival curves'), not real rows; the real SEER-Medicare data is restricted. Reject as synthetic.
