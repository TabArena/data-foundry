---
unique_name: australian_aids_survival
name: Aids2
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=MASS
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/MASS/man/Aids2.html
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 2,843 people diagnosed with AIDS in Australia from September 1982 to June 1991, with state, sex, transmission category, age and the diagnosis date, followed to death or 1 July 1991; a real national cohort with dated rows, but four inputs, values jittered on release, and a cohort from before effective antiretroviral therapy whose prognosis no clinician uses today.
- Source: Dr P. J. Solomon and the Australian National Centre in HIV Epidemiology and Clinical Research, released as `Aids2` in the R package MASS (the help page cites Venables and Ripley, Modern Applied Statistics with S, 4th ed., 2002): "Data on patients diagnosed with AIDS in Australia before 1 July 1991", and "This data set has been slightly jittered as a condition of its release, to ensure patient confidentiality". As published: 2,843 rows x 7 columns (state, sex, diag, death, status, T.categ, age), one table. Preview (the Rdatasets CSV of MASS::Aids2): diagnoses 24 Sep 1982 to 30 Jun 1991 (1 in 1982, 48 in 1984, 528 in 1988, 630 in 1990, 327 in the half year 1991); 1,761 died and 1,082 were alive at the end; transmission `hs` for 2,465 of 2,843.
- Use case: at an AIDS diagnosis the clinician or a health planner estimates the patient's survival (prognosis, care planning); our reading, the source names no decision; fit approximate and dated, since the cohort predates effective therapy and the relation does not hold for today's patients (`Outdated`, SEL-18: a note, the curator's call). Collection `Samples: Over Time`, `Time: Dated` (the diagnosis date per row, days since 1960), `Target: Varying Delay` (death, or the common end of observation on 1 July 1991: administrative censoring); one row per patient; type `Dated Event Log` (each row a diagnosis with its date, a registry extract).
- Split: LOG.meets "cases after the data" → Order and windows step on the diagnosis date → ORDER.windows: with death within one year as the target, diagnoses up to mid-1990 have a full year (preview: 1,021 deaths within a year among the 2,297 who died or were followed a year), and 1988-1990 hold 528-630 diagnoses each, so three windows look possible → L-ORDER.windows; open: the horizon and the window size (the last windows' follow-up is short, SPLIT-9, LEAK-24).
- Siblings and duplicates: no other record of Aids2 (grep on aids2, Australia, Solomon); `aids_clinical_trials_group_175` (`TBD -> 2nd Tier`, a US treatment trial) and `analcatdata_aids` (`No`) are other data and tasks; the SurvSet siblings of this run (`brazil_hemodialysis_survival`, `breast_cancer_cathepsin_d_survival` and others) are other cohorts. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), Rdatasets, the Wolfram Data Repository.
- Better data: none found (a quick look: the national HIV/AIDS registry, NCHECR, now the Kirby Institute, publishes surveillance reports, not unit records; Luo et al. 1995, AIDS, analysed 3,204 cases of the same registry to 1 November 1991, not released).
- Papers and pages: https://rdrr.io/cran/MASS/man/Aids2.html; Venables and Ripley 2002; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none from the source (the MASS help page names none; Venables and Ripley use the data to illustrate survival models); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `death` (the end date) and `status` are the outcome and go except as the target's inputs (LEAK-10); the jitter moves dates and ages by an undocumented amount (to weigh, PROV-3); four inputs, transmission mostly one category, age may carry the signal (TP-2, TP-4); administrative censoring in the last year (LEAK-24, SPLIT-9); `Outdated` (SEL-18).
- Priority: gap 0 (medical, binary, temporal are not thin), use case - (a pre-therapy prognosis no decision uses today), source + (the registry's release documented in MASS), shape - (four inputs, jittered), risk - (Outdated, administrative censoring).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- Aids2: survival (right-censored time-to-event); paper N=2810, P=11 after one-hot/filters, 38% censored; domain Clinical; original: MASS::Aids2, Australian AIDS survival (Ripley & Solomon 1994), 2,843 patients; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN).
