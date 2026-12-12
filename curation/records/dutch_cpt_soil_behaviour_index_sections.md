---
unique_name: dutch_cpt_soil_behaviour_index_sections
name: Field CPT sections, Delft-Schiedam and Groningen-Delfzijl (SchemaGAN study)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.16088
original_source: Other
year: '2025'
collection_period: Unknown
domain: environmental science & climate
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/fabcamo/schemaGAN/tree/main/real_case
- https://doi.org/10.1016/j.compgeo.2025.107177
- https://www.broloket.nl/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: Ic interpolated over a 32 x 512 section from coordinates alone, sections unreleased; a likely `No`, kept only because the raw CPTs are open in BRO and TabPFN is reported competitive.
- Source: the field cases of Campos Montero et al., SchemaGAN, Computers and Geotechnics 183:107177 (2025): two Dutch sites (Delft-Schiedam and Groningen-Delfzijl), 2 sections each of 32 x 512 cells built from 32 and 101 CPTs, Ic computed per CPT by the Robertson interpretation (geolib_plus) and resampled; reused by Saito et al., arXiv 2611.16088 (2026), with 6 input CPTs per section and the rest held out. The raw CPTs are public in the Dutch BRO (https://www.broloket.nl/), but which soundings form the sections is not published.
- Use case: a geotechnical engineer builds a subsurface schematisation between soundings for a design; the inputs are only the position (x, depth), so each section is its own interpolation problem, not a table of entities with features.
- Split: leaf not reached: the collection type is unknown (`Samples: Unknown`) and the task is spatial interpolation per section; open: grouping by whole CPT.
- Siblings and duplicates: `schemagan_synthetic_sections` (the generated training sections, proposed `No`, SEL-16); `christchurch_lateral_spreading` (`TBD -> Yes`, a site table with geotechnical features, other data); `clay_10_7490_global_clay` mentions CPT (other data).
- Better data: not searched for a table of the same task; a CPT-based soil classification from the BRO (qc, fs, u2 against borehole lithology) would be a different task, not this one.
- Papers and pages: https://arxiv.org/abs/2611.16088, https://doi.org/10.1016/j.compgeo.2025.107177, https://github.com/fabcamo/schemaGAN/tree/main/real_case.
- Metric: MAE and RMSE of Ic over held-out CPT columns (arXiv 2611.16088).
- Fast reject refuted: a fast reject was proposed under `Wrong Domain / Source Modality`, SEL-12, and `Not Available (from Paper))` and refuted by the reject check, because: SEL-12 keeps vectorized data where tabular models are competitive, and arXiv 2611.16088 reports 'TabPFN achieved mean errors close to SchemaGAN's on synthetic sections and lower mean errors at both field sites'; the raw CPTs are open in BRO (https://www.broloket.nl/), only the prepared sections are unreleased.
- Risks for /add-dataset: trace the two sites' CPTs in BRO (PROV-1; the raw soundings are open, which sections they form is not published); split by whole CPT; Ic is a formula of qc, fs and u2 (SEL-5); judge a coordinates-only spatial-interpolation task under USE-2 and SEL-3; if not rebuildable from public CPTs, `No` (`Not Available (from Paper))`).
- Priority: gap 0, use case + (geotechnical schematisation), source 0, shape - (coordinates only), risk - (not released, SEL-12).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 30: "Subsurface schematisation from sparse CPT data using the tabular foundation model TabPFN" (https://arxiv.org/abs/2611.16088).
- Field CPT sections, Delft-Schiedam and Groningen-Delfzijl (SchemaGAN study): Soil behaviour type index Ic at (x, depth) grid cells from sparse CPT columns; spatial regression; 2 sites x 2 sections of 32 x 512 cells; 32 and 101 CPTs; access: open raw CPTs (BRO); preprocessed sections not found released; the paper's use: Held-out CPT columns at each field site, inputs from 6 CPTs per section; MAE/RMSE in Ic; TabPFN lower mean error than SchemaGAN at both sites; related records: `christchurch_lateral_spreading` (TBD -> Yes); remarks: Spatial interpolation (inputs are only coordinates), very few independent CPTs; the per-cell rows are strongly autocorrelated. Unclear whether this makes a benchmark task.
