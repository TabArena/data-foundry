---
unique_name: wq_slovenian_river_bioindicators
name: Slovenian river bioindicator taxa from water chemistry (Mulan wq, OpenML copy)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
original_source: Other
year: '? (2000)'
collection_period: 1990-1995
domain: environmental science & climate
problem_type: Regression
source_links:
- https://www.openml.org/d/41491
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://doi.org/10.1023/A:1008323212047
- https://lirias.kuleuven.be/retrieve/437638
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1: 1,060 Slovenian river samples (Hydrometeorological Institute monitoring, 1990-1995) with 16 physico-chemical parameters and 14 bioindicator taxa; the source's task is the other direction (chemistry from the taxa), Mulan's copy predicts 14 ordinal abundances at once, and site and date are dropped.
- Source: Džeroski, Demšar and Grbović, "Predicting chemical parameters of river water quality from bioindicator data", Applied Intelligence 13:7-17 (2000), doi 10.1023/A:1008323212047; the data described in Blockeel, Džeroski and Grbović, "Simultaneous prediction of multiple chemical parameters of river water quality with TILDE" (PKDD 1999, https://lirias.kuleuven.be/retrieve/437638, Section 3): "The data come from the Hydrometeorological Institute of Slovenia (HMZ) that performs water quality monitoring for Slovenian rivers"; "cover a six year period (1990-1995). Biological samples are taken twice a year, once in summer and once in winter"; abundance "recorded by an expert biologist at three different qualitative levels, where 1 means the taxon occurs incidentally, 3 frequently, and 5 abundantly"; "This leaves a total of 1060 water samples for which complete biological and physico-chemical information is available". The database keys each sample by `Site, Year, Month, Day`. As published by Mulan / OpenML 41491 (`wq`, v2, uploaded 2019-03-14, licence "Public"): 1,060 rows x 16 inputs (physical and chemical parameters) and 14 targets (taxa, columns `x25400` ... `x37880`), no site or date column (OpenML: "14 target attributes that refer to the relative representation of plant and animal species in Slovenian rivers and 16 input attributes that refer to physical and chemical water quality parameters").
- Use case: the source's: a water agency infers chemical parameters from the biological samples it already takes, since "Regular monitoring for a very wide range of chemical pollutants would be very expensive" (TILDE paper, Section 1); Mulan's reverse direction (taxa from chemistry) has no actor in the source. Fit approximate (the copy holds the reverse task and only 14 of the taxa). Collection: samples over time at recurring sites, dated in the HMZ database but not in the published copy (`Samples: Over Time`, `Time: Lost`, `Entities: Recur`); type Panel Data (monitoring sites sampled twice a year).
- Split: leaf [L-FILL.no-key] (Random · `ForcedIIDFromGrouped`, no key) because [PAN.when] fill in (chemistry where only the biological sample exists, inside the period), [FILL.later] no, [FILL.scattered] whole sites (an unmonitored site) and [FILL.key] no site column in the copy; open: whether HMZ or the authors can supply site and date (then [L-FILL.whole] by site, or an order by date), and which direction the curator ships.
- Siblings and duplicates: no other record of wq, OpenML 41491 or the HMZ data (grep wq, 41491, Slovenia, bioindicator, Džeroski); `andro_andromeda_water_quality` and `rf1_river_flow` are other Mulan sets. External collections: Mulan multi-target regression (http://mulan.sourceforge.net/datasets-mtr.html), OpenML 41491; not in the ScoringBench multivariate set (no `dataset_mulan_wq` folder at commit 6293f47).
- Better data: `ukceh_english_rivers_macroinvertebrates_water_quality` (UKCEH EIDC, 1,519 English river sites, 1965-2018, taxa abundances with 41 water-quality determinands) and `epa_nrsa_2018_2019_benthic_macroinvertebrates` (EPA NRSA, 1,851 sites, benthic counts joined to chemistry), the same task, far larger and newer (data scout, 2026-12-18); each screened in its own record.
- Papers and pages: Džeroski et al. 2000; Blockeel et al. 1999 (TILDE, 10-fold cross-validation, correlation of predictions with actual values); Spyromitros-Xioufis, Tsoumakas, Groves and Vlahavas, "Multi-target regression via input space expansion: treating targets as inputs", Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z (arXiv 1211.6581, Appendix A); Borchani et al. 2015 survey on multi-output regression.
- Metric: Blockeel et al. 1999 score the correlation between predicted and actual values per chemical parameter under 10-fold cross-validation (the reverse task, one of several); Mulan scores aRRMSE (average relative RMSE over the targets) by k-fold cross-validation (habit), so the fallback `rmse` on one target (MET-1); inputs none.
- Risks for /add-dataset: `Multi-target` (one target per dataset; precedent `nantucket_sound_sea_duck_aerial_survey_counts` and `concrete_slump_test`); the targets are ordinal levels (0, 1, 3, 5), so a taxon is a multiclass or ordinal task rather than a regression (check the copy's values); the original direction needs the full taxa list, which the copy cuts to 14 (SEL-8); no site or date, so repeated sites cannot be grouped (LEAK-19); data as of 1995 (`Outdated` as a note, SEL-18). Open download from OpenML.
- Priority: gap 0 (environmental science and regression not thin), use case 0 (the source's direction is not the copy's), source + (paper and an agency's monitoring), shape + (1,060 rows, 16 features), risk - (multi-target, reversed direction). Better data found: -1, so 1.
