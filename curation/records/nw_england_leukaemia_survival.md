---
unique_name: nw_england_leukaemia_survival
name: LeukSurv
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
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
- https://cran.r-project.org/package=spBayesSurv
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/spBayesSurv/man/LeukSurv.html
- https://doi.org/10.1198/016214502388618753
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 3: 1,043 adults with acute myeloid leukaemia in north-west England with age, sex, white cell count at diagnosis, Townsend deprivation score, district and residential coordinates, followed to death (84% died); a real regional cohort with a JASA paper, but five inputs besides place and a treatment era decades old.
- Source: Henderson, Shimakura and Gorst, "Modeling spatial variation in leukemia survival data", JASA 97(460):965-972 (2002, doi 10.1198/016214502388618753); released as `LeukSurv` in the R package spBayesSurv: 1,043 patients, columns `time` (days), `cens`, `xcoord`, `ycoord` (residence), `age`, `sex`, `wbc` (at diagnosis, truncated at 500), `tpi` (Townsend score), `district` (24 administrative districts). One table.
- Use case: at diagnosis the haematologist estimates survival from age, white cell count and deprivation, which bears on treatment intensity; the paper studies spatial variation after the known prognostic factors and names no decision; fit approximate. Target: death within one year of diagnosis (or another horizon) from `time` and `cens`, patients censored earlier dropped. Collection `Samples: Over Time` (patients diagnosed over years; the span is not on the help page), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study` (registry patients without a date per row).
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per row) → ORDER.order no (no date, no id issued in sequence) → Forced step: FORCED.test nothing measurable, FORCED.reason and FORCED.risk answered no by the agent (a person's questions) → FORCED.groups: one row per patient, no periods → leaf [L-FORCED.random] `ForcedIIDFromTemporal`; open: whether the use case meets another district (CLI.meets → Place step on `district`, 24 groups).
- Siblings and duplicates: none of LeukSurv (grep on LeukSurv, Henderson, leukaemia); `bullinger_aml_gene_expression_survival` (AML gene expression, 115 patients) and `beataml2_ex_vivo_drug_response` are other data and tasks. External collections: SurvSet; spBayesSurv; spatial survival papers (arXiv 2302.09392).
- Better data: none found in a quick look; SEER Research Data hold US AML cases at scale with age, sex and county but no white cell count, under a data-use agreement (a lead, not checked).
- Papers and pages: https://rdrr.io/cran/spBayesSurv/man/LeukSurv.html; Henderson et al. 2002 (abstract only); SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Metric: none from the source (the paper fits spatial frailty models); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL side by side, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the residential coordinates (place as a feature or a group, SPLIT-24); `wbc` truncated at 500; age may carry most of the signal (TP-4 to probe); the collection span unknown; an old treatment era (`Outdated`, SEL-18, a note).
- Priority: gap 0, use case 0 (no decision named), source + (a JASA paper and a CRAN package), shape + (1,043 patients, numeric and categorical inputs with place), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- LeukSurv: survival (right-censored time-to-event); paper N=1043, P=16 after one-hot/filters, 16% censored; domain Clinical; original: spBayesSurv::LeukSurv, acute myeloid leukaemia in north-west England (Henderson et al. 2002), with spatial district; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN).
