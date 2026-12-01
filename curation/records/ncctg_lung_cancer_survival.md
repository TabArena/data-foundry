---
unique_name: ncctg_lung_cancer_survival
name: cancer
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
collection_period: Unknown
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=survival
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survival/man/lung.html
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 228 patients with advanced lung cancer of the North Central Cancer Treatment Group, with institution, age, sex, physician- and patient-rated performance scores, calories at meals and weight loss, followed to death; a documented classic cohort, but small, with seven inputs and patients treated decades ago.
- Source: Loprinzi et al., "Prospective evaluation of prognostic variables from patient-completed questionnaires", J Clin Oncol 12(3):601-7 (1994), released by Terry Therneau as `lung` (alias `cancer`) in the R package survival; help page: "Survival in patients with advanced lung cancer from the North Central Cancer Treatment Group". As published: one table, 10 columns (inst, time, status, age, sex, ph.ecog, ph.karno, pat.karno, meal.cal, wt.loss); 228 rows (SurvSet's df_ds.csv; the help page gives no count, the paper's own cohort size was not read, abstract only).
- Use case: when a patient with advanced lung cancer starts treatment (or enters a trial), the oncologist estimates survival to plan treatment intensity or stratify trial entry; the paper asks whether a patient questionnaire adds prognostic information to the physician's scores and names no decision; fit approximate. Target: death within a fixed horizon (for example one year) from `time` and `status`, patients censored earlier dropped (USE-5, as rotterdam_breast_cancer). Collection `Samples: Over Time` (patients enrolled over the study years), `Time: Lost` (no date, no ordered id), `Target: Varying Delay` (follow-up to death); one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per row) → ORDER.order no (no date, no id issued in sequence) → Forced step: FORCED.test nothing measurable, FORCED.reason and FORCED.risk answered no by the agent (a person's questions) → FORCED.groups: one row per patient, no periods → leaf [L-FORCED.random] `ForcedIIDFromTemporal`; open: whether the use case meets another institution (`inst`, CLI.meets → Place step), which few patients per institution may not support (the enough-groups check).
- Siblings and duplicates: `va_lung_cancer_trial_survival` (no verdict yet, the VA lung trial, other patients); `lung_cancer` (`No (Retired)`, another dataset); `gse120622_nsclc_relapse` (`TBD -> 2nd Tier`, other data). No other record holds survival::lung (grep on ncctg, Loprinzi, cancer/lung). External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), Rdatasets, the lifelines and scikit-survival example data.
- Better data: none found (a quick look: no larger NCCTG unit table is public; SEER holds lung cancer survival at scale with registry fields only, no performance scores).
- Papers and pages: https://rdrr.io/cran/survival/man/lung.html; Loprinzi et al. 1994 (abstract only); SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Metric: none from the source (the help page names none; the paper reports univariate and multivariate Cox analyses); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL side by side, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `time` and `status` are the outcome, only the target's inputs (LEAK-10); `inst` is an institution code (an id or a place key, SPLIT-24); missing values in `meal.cal` and `wt.loss`; the horizon must leave enough deaths and survivors per fold once censored patients are dropped (TP-5); patients of decades ago (`Outdated`, SEL-18, a note).
- Priority: gap 0 (medical, binary, IID are not thin), use case 0 (no decision named), source + (a JCO paper and the survival package), shape - (228 patients, seven inputs), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- cancer: survival (right-censored time-to-event); paper N=169, P=18 after one-hot/filters, 28% censored; domain Clinical; original: survival::cancer/lung, NCCTG advanced lung cancer (Loprinzi 1994), 228 patients; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny; classic teaching set.
