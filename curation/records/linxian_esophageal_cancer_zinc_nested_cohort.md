---
unique_name: linxian_esophageal_cancer_zinc_nested_cohort
name: zinc
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Class-dependent Recording
- Selection Bias
tags:
- AI-Filled (Verify)
- 'Samples: One Moment'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2005'
collection_period: 1985 - 2001
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=NestedCohort
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/NestedCohort/man/zinc.html
- https://rdrr.io/cran/NestedCohort/man/nested.coxph.html
- https://doi.org/10.1093/jnci/dji042
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 431 Linxian (China) subjects of a 1985 biopsy cohort followed to 2001 for oesophageal squamous cell cancer, with risk factors and baseline histology on almost all and biopsy zinc on 123 sampled by case status; a real cohort, but a nested case-cohort design whose zinc measurement depends on the outcome.
- Source: Abnet, Lai, Qiao et al., "Zinc concentration in esophageal biopsy specimens measured by X-ray fluorescence and esophageal cancer risk", JNCI 97(4):301-306 (2005): zinc measured in "60 subjects who developed esophageal squamous cell carcinoma during the 16 year follow-up and from 72 histology-matched subjects" (NCI press release); shipped as `zinc` in the R package NestedCohort (Mark and Katki, NCI; source "Steven D. Mark"): "zinc is a data frame, with some variables observed on all subjects, and some variables not. The outcome variable is ec01, indicating esophageal cancer or not at time futime01"; the `nested.coxph` help: "We sampled zinc (variable zncent) on a fraction of the subjects with sampling fractions depending on cancer status and baseline histology", its example drops 308 of 431 rows for missing zinc (123 kept, 56 events). Columns (from the example): sex, agepill, smoke, drink, anyhist (family history), mild/moderate/severe dysplasia, basehist, zncent, znqt, znquartiles, futime01, ec01, and others not documented. One table.
- Use case: at an endoscopic screening the clinician estimates a person's risk of oesophageal cancer from risk factors, histology and biopsy zinc, to set the surveillance; our reading (the source is an aetiology study of zinc, the package a methods example), fit approximate. Collection `Samples: One Moment` (biopsies of 1985, every subject scored at that baseline), `Time: Lost`, `Target: Varying Delay` (cancer within the 16-year follow-up); one row per subject; type `Clinical Study`.
- Split: CLI.meets "later people of the same region" → CLI.dated no → ORDER.order no (one baseline moment) → Forced step → FORCED.reason open → L-FORCED.random; open: FORCED.reason; the case-cohort sampling (sampling weights from `ec01*basehist`) decides whether a random split stays representative.
- Siblings and duplicates: no other record of this cohort (grep on Linxian, Linzhou, zinc, NestedCohort); `esophageal_cancer_sponge_cytology` is another oesophageal task, other data. External collections: SurvSet, NestedCohort.
- Better data: none found (a quick look: the Linxian Nutrition Intervention Trial cohorts are documented by NCI, unit records not open as far as found).
- Papers and pages: https://rdrr.io/cran/NestedCohort/man/zinc.html, https://rdrr.io/cran/NestedCohort/man/nested.coxph.html; Abnet et al. 2005; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none (hazard ratios of an aetiology study; the package estimates a nested Cox model); Dening et al. several (MET-5); so the fallback `roc_auc` on cancer within a fixed horizon (MET-1, MET-8); inputs: the case-cohort sampling weights, if the scorer weights rows (to decide, MET-16).
- Risks for /add-dataset: zinc is recorded for a sample drawn by cancer status, so its presence carries the label (`Class-dependent Recording`, LEAK checks; drop the missingness indicator, or keep only the 123 with zinc and weight them); the 431 are themselves a selected subset of the cohort (`Selection Bias`); about 82 cancers (81% censored); the undocumented columns (ses, dysp); futime01 and ec01 are the outcome (LEAK-10).
- Priority: gap 0, use case - (an aetiology study, our reading), source + (a JNCI paper and the NCI authors' package), shape - (431 subjects, zinc on 123), risk - (outcome-dependent sampling).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- zinc: survival (right-censored time-to-event); paper N=431, P=15 after one-hot/filters, 81% censored; domain Clinical; original: NestedCohort::zinc, Abnet et al. 2004 esophageal biopsy zinc and cancer risk (Linxian, China); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Case-cohort sample (nested design weights in source); unrelated to the esophageal_cancer_sponge_cytology record.
