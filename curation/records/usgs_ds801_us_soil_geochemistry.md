---
unique_name: usgs_ds801_us_soil_geochemistry
name: 'USGS DS 801: geochemistry of US soils, 4,857 sites x 3 horizons (Smith et al. 2013)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Entities: Recur'
original_source: GOV Website
year: '2013'
collection_period: 2007-2010
domain: environmental science & climate
problem_type: Regression
source_links:
- https://doi.org/10.3133/ds801
- https://pubs.usgs.gov/publication/ds801
- https://pubs.usgs.gov/ds/801
- https://pubs.usgs.gov/sir/2017/5118/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> Yes`, priority 3: the USGS low-density soil geochemical survey of the conterminous US (4,857 sites, 1 per 1,600 km², three samples per site), 45 elements by total-digestion methods plus mineralogy; the jura task (predict a costly metal from cheaper ones, land cover and parent material) at continental scale.
- Source: Smith, Cannon, Woodruff, Solano, Kilburn, Fey, "Geochemical and mineralogical data for soils of the conterminous United States", USGS Data Series 801, 2013 (doi 10.3133/ds801), public domain. Sampling completed 2010 (2007-2010), analyses May 2013; the <2 mm fraction analysed for 45 major and trace elements; samples of the 0-5 cm layer, the A horizon and the C horizon per site (the site count is stated in SIR 2017-5118: "4,857 sites"). Land cover and site descriptors ship with the site data (not verified in the files).
- Use case: a soil survey or environmental agency predicts a costly or rarely analysed element (Hg, Se, Cd, As) at a site from a cheap multi-element panel (portable XRF-type elements), land cover and geology, to target confirmatory analysis; fit approximate (in DS 801 all elements were measured). Collection: samples over the 2007-2010 campaign; whether each row carries a collection date is not verified (no `Time:` tag); sites recur across three horizons. Type `Survey` (a sampling design).
- Split: walk [SUR.meets] places the survey did not sample, inside the US → Fill-in step → [FILL.scattered] scattered new sites → [FILL.units] a site has three horizon rows → leaf [L-FILL.unit] (Grouped · `RetrospectiveFillIn`, whole sites); open: one horizon per task or all three.
- Siblings and duplicates: `jura_swiss_soil_heavy_metals` (Mulan jura, 359 sites, the task this one scales up); `gemas_european_agricultural_soil_geochemistry` (another survey, Europe, distinct source, PROV-4 does not apply); `open_soil_spectral_library` (spectra, other task). External collections: none found.
- Better data: found as better data for `jura_swiss_soil_heavy_metals`.
- Papers and pages: DS 801; OFR 2014-1082 (maps); SIR 2017-5118.
- Metric: none found (a data report), so the fallback (`rmse` on log concentration).
- Risks for /add-dataset: censored values below detection limits (coded negative or with a qualifier); which elements count as features is a choice the use case must fix (USE-3); three horizons per site group by site; pubs.usgs.gov answered 403 to the fetch tool, so the download files were not listed. Fetch by direct download expected.
- Priority: gap 0, use case 0 (approximate), source + (USGS, DOI), shape + (about 14,500 samples), risk 0.
