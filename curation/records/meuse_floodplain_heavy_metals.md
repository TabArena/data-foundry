---
unique_name: meuse_floodplain_heavy_metals
name: Meuse river floodplain topsoil heavy metals (Cd, Cu, Pb, Zn)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Outdated
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Unknown'
- Tiny Data
collections:
- ScoringBench (multivariate)
original_source: Other
year: '1993'
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://cran.r-project.org/web/packages/sp/index.html
- https://github.com/r-spatial/gstat/tree/06dbdbfa6b861bf8db73fd01cb2b6a9daaf8e5c5
- https://doi.org/10.1016/j.cageo.2004.03.012
- https://github.com/edzer/sp/blob/main/man/meuse.Rd
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_meuse_heavy_metals
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages, papers and a preview of the files, NOT from a full inspection of the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: the textbook geostatistics set, 155 topsoil samples of one floodplain near Stein (NL) with Cd, Cu, Pb and Zn; mapping heavy metals at unsampled places is a real fill-in task, but the data are tiny, old and used as a kriging demo, and the collection's cut keeps only x, y and distance to the river.
- Source: field survey of Rikken and Van Rijn (1993, "Soil pollution with heavy metals - an inquiry into spatial variation, cost of mapping and the risk evaluation of copper, cadmium, lead and zinc in the floodplains of the Meuse west of Stein", MSc field report, Utrecht University; not online), compiled by Pebesma in R `sp` (`meuse`, GPL >= 2) and used in `gstat` (Pebesma 2004, Computers & Geosciences, doi 10.1016/j.cageo.2004.03.012) and Burrough and McDonnell (1998). As published: 155 x 14: x, y (RD metres), cadmium, copper, lead, zinc (mg/kg, composite samples of about 15 x 15 m; zero cadmium shifted to 0.2), elev, dist, om, ffreq, soil, lime, landuse, dist.m (sp `meuse.Rd`).
- Use case: a soil authority maps pollution between sample points for risk evaluation (the report's title); fit approximate (the R sources use it to demonstrate cokriging); collection: one survey campaign whose date the documentation does not give (`Samples: Unknown`); type Survey.
- Split: leaf [L-FILL.random] because [SUR.meets] places inside the surveyed floodplain that were not sampled, [FILL.later] no, [FILL.scattered] scattered, [FILL.units] one row per location; open: the samples cluster along the river, so whole areas ([L-FILL.whole] on coordinate blocks) may be what the map needs.
- Siblings and duplicates: no other record (grep meuse, gstat, cokriging, heavy metal, cadmium; `nhanes_childhood_blood_lead_2017_2023` is blood lead, unrelated). The Swiss Jura heavy-metal set (Goovaerts 1997, 359 samples, 7 metals, the GPRN multi-output benchmark) has no record. External collections: ScoringBench (multivariate).
- Better data: none open found. LUCAS 2009 topsoil heavy metals (JRC ESDAC, Tóth et al. 2016) publishes only maps (https://esdac.jrc.ec.europa.eu/node/55283), the point data are not public; the Jura set is larger (359) but as small and old.
- Papers and pages: sp and gstat documentation; Pebesma 2004; Burrough and McDonnell 1998 (textbook use).
- Metric: none found (gstat demo and vignette fit variograms and krige; no held-out score), so the fallback `rmse` (MET-1).
- Risks for /add-dataset: `Multi-target` (one target per dataset; nantucket_sound_sea_duck_aerial_survey_counts precedent), and the four metals share one pollution source, so pick one (zinc is the usual one); `om` and `lime` are lab results of the same samples (features or a discovery table, SEL-3); the collection's cut drops elev, ffreq, soil and landuse, which a mapping task would keep; 155 rows (`Tiny Data`, TP-5); `Outdated` as a note (SEL-18).
- Priority: gap 0, use case 0 (a demo; the decision is the report's, not read), source + (documented in sp, published uses), shape 0 (155 rows), risk - (multi-target).

Candidate from the `multitarget_datasets` collection (folder `dataset_meuse_heavy_metals`, family `tabular`, source `github:edzer/sp/data/meuse.rda`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 155 rows, 3 features, 4 targets (cadmium, copper, lead, zinc); licence: GPL (>= 2) (R package sp data; gstat GPL (>= 2.0)).
