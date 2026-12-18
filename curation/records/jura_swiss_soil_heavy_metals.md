---
unique_name: jura_swiss_soil_heavy_metals
name: Swiss Jura topsoil heavy metals (Mulan jura)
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
year: '1997'
collection_period: Unknown
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://www.openml.org/d/41554
- https://www.openml.org/d/41479
- https://r-spatial.github.io/gstat/reference/jura.html
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_mulan_jura
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1: Goovaerts' Swiss Jura set, 359 topsoil sites with seven heavy metals, land use and rock type; predicting the costly metals from the cheap ones at the same site is a named scenario, but the data are tiny, old, a geostatistics textbook set, and multi-target (precedent `meuse_floodplain_heavy_metals`).
- Source: P. Goovaerts, "Geostatistics for Natural Resources Evaluation", Oxford University Press (1997), Appendix C; the field survey is Atteia, Dubois and Webster, "Geostatistical analysis of soil contamination in the Swiss Jura", Environmental Pollution 86:315-327 (1994), and Webster, Atteia and Dubois, European Journal of Soil Science 45:205-218 (1994). gstat `jura` (https://r-spatial.github.io/gstat/reference/jura.html): `prediction.dat` (259 sites) and `validation.dat` (100 sites), each "Xloc, Yloc (local grid, km), Landuse, Rock, and seven topsoil metal concentrations in mg/kg: Cd, Co, Cr, Cu, Ni, Pb, Zn"; the points "came from a website that ... is no longer available". As published by Mulan: 359 rows, 15 features, 3 targets; OpenML 41479 (v2) and 41554 (v3, the ScoringBench copy) hold 359 x 18 numeric, land use and rock one-hot.
- Use case: Mulan, Appendix A: "In a typical scenario (Goovaerts 1997; Álvarez and Lawrence 2011), we are interested in the prediction of the concentration of metals that are more expensive to measure (primary variables) using measurements of metals that are cheaper to sample (secondary variables)"; the actor (a soil survey or its laboratory, before ordering the costly analyses) is ours; fit approximate. Collection: one survey campaign, no sampling date on the gstat page (`Samples: Unknown`; the 1994 papers may date it, not opened); type Survey.
- Split: leaf [L-FILL.random] (Random · `RetrospectiveFillIn`) because [SUR.meets] sites inside the surveyed area, [FILL.later] no, [FILL.scattered] scattered (the costly metals at sampled sites) and [FILL.units] one row per site; open: Goovaerts' own 259/100 prediction/validation split ships with the data (a definition may keep it), and mapping unsampled land would be [L-FILL.whole] on coordinate blocks.
- Siblings and duplicates: `meuse_floodplain_heavy_metals` (155 sites, `TBD -> 2nd Tier`, priority 1; it names this set as larger "but as small and old"); no other record of jura, 41479 or 41554 (grep jura, Goovaerts). External collections: Mulan multi-target regression, OpenML 41479 and 41554, ScoringBench multivariate (`dataset_mulan_jura`, source `openml:41554`, targets Cd, Co, Cu), GPRN and other multi-output GP benchmarks.
- Better data: `usgs_ds801_us_soil_geochemistry` (USGS DS 801, 4,857 US sites x 3 horizons, 45 elements) and `gemas_european_agricultural_soil_geochemistry` (GEMAS 2008-09, about 4,300 arable and grazing samples, 50+ elements, land use built in), the same task at 10x the sites (data scout, 2026-12-18); each screened in its own record. FOREGS (about 840 topsoils) is smaller; LUCAS 2009 metals only on request.
- Papers and pages: Goovaerts 1997; Atteia et al. 1994; Webster et al. 1994; Spyromitros-Xioufis, Tsoumakas, Groves and Vlahavas, "Multi-target regression via input space expansion: treating targets as inputs", Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z (arXiv 1211.6581, Appendix A); Álvarez and Lawrence 2011 (multi-output GPs).
- Metric: Goovaerts scores the validation set's 100 sites by mean absolute or squared error of kriging estimates (book, not opened); Mulan aRRMSE by k-fold cross-validation (habit); so the fallback `rmse` on one metal (MET-1); inputs none.
- Risks for /add-dataset: the targets differ between sources: Mulan's text says "cadmium, copper and lead are treated as target variables", OpenML 41554 and ScoringBench set Cd, Co, Cu (check which and pick one target; Cd is Goovaerts' main example); `Multi-target`; 359 rows (`Tiny Data`, TP-5); the coordinates and the co-located cheap metals make it a cokriging set, where a spatial method may be the fair comparison; `Outdated` as a note (SEL-18). Open download (OpenML, gstat).
- Priority: gap 0, use case 0 (the scenario is named, the actor is ours), source + (book and survey papers), shape 0 (359 rows), risk - (multi-target, target mismatch between copies).
