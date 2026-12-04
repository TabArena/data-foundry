---
unique_name: calcofi_bottle_temperature_salinity
name: 'CalCOFI bottle database: temperature and salinity of a water sample from depth, depth < 200 m (del Barrio et al. 2024)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
collections:
- ScoringBench (multivariate)
domain: environmental science & climate
problem_type: Regression
source_links:
- https://calcofi.org/data/data-usage-policy/
- https://calcofi.org/data/oceanographic-data/bottle-database/
- https://doi.org/10.1080/01621459.2024.2366029
- https://arxiv.org/abs/2501.10533
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_dheur_calcofi_salinity_temperature
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`No Good Target / Scientific Discovery`, SEL-3): the cut ships depth as its only feature and two water properties as targets, a statistics illustration with no decision behind it.
- Evidence: del Barrio, González-Sanz and Hallin, JASA 2024 (arXiv 2204.11756, Sec. 4.2.1): "We are focusing here on the influence of X = 'depth' (in meters) on the pair Y = ('temperature,' 'salinity')"; the section draws conditional quantile contours and predicts nothing.
- Precedent: `basque_offshore_ctd_chlorophyll` (`No`, No Good Target), a CTD channel predicted from the same cast. The full CalCOFI bottle database could hold a different task; that would be its own record.
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_dheur_calcofi_salinity_temperature`, family `tabular`, source `github:Vekteur/multi-output-conformal-regression/data/del_barrio/calcofi.csv`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 100000 rows, 1 features, 2 targets (T_degC, Salnty); licence: CC BY 4.0 (CalCOFI data usage policy); copy distributed via github.com/Vekteur/multi-output-conformal-regression (MIT for its code).
