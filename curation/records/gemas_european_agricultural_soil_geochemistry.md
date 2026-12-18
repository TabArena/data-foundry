---
unique_name: gemas_european_agricultural_soil_geochemistry
name: 'GEMAS: European agricultural and grazing land soil geochemistry (EuroGeoSurveys, 2008-09)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
original_source: Other
year: '2014'
collection_period: 2008-2009
domain: environmental science & climate
problem_type: Regression
source_links:
- https://gdk.gdi-de.org/geonetwork/srv/api/records/0554568e-c60f-4106-b099-839bb30f9c44
- https://data.gov.ie/en_GB/dataset/gsi-gemas-european-geochemical-data
- https://www.bgs.ac.uk/gbase/GEMAS.html
- https://hosted-metadata.bgs.ac.uk/geonetwork/srv/api/records/13e23678-37c5-440f-b395-959e71c636d0
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> Yes`, priority 2: the EuroGeoSurveys GEMAS survey of agricultural (2,211 Ap samples, 0-20 cm) and grazing land soil (2,118 samples, 0-10 cm) at 1 site per 2,500 km² across Europe, about 50-60 elements; the jura task at continental scale, but the full-data access route and licence are unconfirmed.
- Source: GEMAS (Geochemical Mapping of Agricultural and grazing land Soil), EuroGeoSurveys with Eurometaux, sampled 2008-09; atlas Reimann et al. 2014 (BGS metadata gives publication 2014-01-01); project site https://gemas.eurogeosurveys.org/ (older http://gemas.geolba.ac.at/). Counts from the BGS metadata record. The Geological Survey Ireland copy (https://data.gov.ie/en_GB/dataset/gsi-gemas-european-geochemical-data) is CC BY 4.0 and served through an ESRI REST service; whether it holds all of Europe or only Ireland is not verified.
- Use case: as `usgs_ds801_us_soil_geochemistry`: a soil agency predicts a costly element (Cd, Hg) at a sample from a cheap panel, land use and parent material, to target analysis; fit approximate. Collection: one campaign 2008-09; per-row dates not verified (no `Time:` tag). Type `Survey`.
- Split: walk [SUR.meets] unsampled places inside the surveyed countries → Fill-in step → [FILL.scattered] scattered → [FILL.units] Ap and Gr samples share a grid cell → leaf [L-FILL.unit] (Grouped · `RetrospectiveFillIn`, grid cells), or [L-FILL.random] if the two land uses become separate tasks; open: the grid-cell key, and countries as groups (Place step) if the use case is a new country.
- Siblings and duplicates: `jura_swiss_soil_heavy_metals`, `usgs_ds801_us_soil_geochemistry` (distinct sources). External collections: none found.
- Better data: found as better data for `jura_swiss_soil_heavy_metals`.
- Papers and pages: the GEMAS atlas (Reimann et al. 2014); BGS metadata and NORA report IR10064 (https://nora.nerc.ac.uk/id/eprint/517585/).
- Metric: none found, so the fallback (`rmse` on log concentration).
- Risks for /add-dataset: **how the data is fetched**: the full European table may be only on request from EuroGeoSurveys or behind the project portal; the CC BY 4.0 licence was seen only on the Irish copy; if no scriptable download of all samples exists the record comes back `blocked on data`. Several analytical methods per element (aqua regia, XRF total, MMI) are partly the same quantity (LEAK-type redundancy); detection-limit censoring.
- Priority: gap 0, use case 0 (approximate), source + (EuroGeoSurveys), shape 0 (about 4,300 samples), risk - (access and licence unconfirmed).
