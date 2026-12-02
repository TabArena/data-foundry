---
unique_name: nlsy_children_math_reading
name: NLSY children math and reading achievement
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Unknown'
collections:
- ScoringBench (multivariate)
domain: education
problem_type: Regression
source_links:
- https://cran.r-project.org/web/packages/heplots/index.html
- https://doi.org/10.1198/106186007X255464
- http://web.archive.org/web/20050404145001/http://www.unc.edu/~curran/example.html
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_heplots_nlsy_achievement
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`No Good Target / Scientific Discovery`, SEL-3): a 243-child teaching subset for testing multivariate linear-model hypotheses, no actor or decision.
- Evidence: heplots `NLSY.Rd` (https://github.com/cran/heplots/blob/master/man/NLSY.Rd): "math and read scores are taken at the outcome variables ... Interest might then be focused on whether the behavioral variables antisoc and hyperact contribute beyond that."
- Precedent: `national_longitudinal_survey_binary` (`No`, "Survey data. Not a real predictive task"). Better data if this is ever revisited: the NLSY79 Children and Young Adults cohort (https://www.nlsinfo.org/content/cohorts/nlsy79-children), thousands of children; record `nlsy79_children_young_adults` (`TBD -> Yes`).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_heplots_nlsy_achievement`, family `tabular`, source `cran:heplots/data/NLSY.RData`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 243 rows, 4 features, 2 targets (math, read); licence: GPL (>= 2) (CRAN package data).
