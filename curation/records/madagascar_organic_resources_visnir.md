---
unique_name: madagascar_organic_resources_visnir
name: Organic resources of animal, agro-industrial and urban origin in Madagascar, Vis-NIR and lab composition (CIRAD Dataverse)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2022'
collection_period: 2007-2011
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.18167/DVN1/SZSTBD
- https://doi.org/10.18167/DVN1/YRMQ52
- https://doi.org/10.1016/j.dib.2022.108350
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 1,000 organic resources (manures, urban wastes, agro-industrial by-products) collected in Madagascar, each with a Vis-NIR spectrum (ASD, 400-2498 nm) and rich sampling metadata, but the lab composition covers few of them (TOC and N 179, fibre fractions 86, metals 38); a documented CIRAD deposit whose labelled part is tiny, under a non-commercial licence.
- Source: Rabetokotany-Rarivoson, Thuriès, Ramahefarison and Razafimbelo (Univ. Antananarivo, CIRAD), two CIRAD Dataverse deposits: spectra doi 10.18167/DVN1/SZSTBD and composition and metadata doi 10.18167/DVN1/YRMQ52 (published April 2022, CC BY-NC-SA 4.0); data paper: "Organic resources from Madagascar: Dataset of chemical and near-infrared spectroscopy measurements", Data in Brief 43:108350, 2022. As published (composition and metadata previewed; spectra xlsx, 11 MB each, not opened): `Madagascar_organic_resources_compositional_analysis` (1,000 IDs; TOC, TOM, ASH, SOL, HEM, CEL, LIC, TN, totP, totK, totCa, totMg, Cd, Cr, Cu, Ni, Pb, Zn, mostly empty), `..._detailed_metadata` (`Collection_date`, town (7), township, category (Animal 863, Urban 81, Agroindustrial 36, mixed 20), origin (19), animal stage, feed, litter, composting); spectra on a portable ASD LabSpec, raw and standardised to a FOSS XDS.
- Use case: an agronomist or farmer advisor in Madagascar estimates the carbon and nutrient content of a locally available organic fertiliser before applying it; the deposits frame recycling and fertilisation (keywords), actor not named; fit approximate. Collection: samples from several studies with a collection date per row (2007-2011 in the file; the page says 2009-2012), the composition measured in a lab on the same sample; type `Experimental Results` (a closed set of specimens from several studies measured by one laboratory, its dated rows kept).
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new resource of the kinds the data holds, [EXP.repeated] one row per sample; open: whether the use case meets another region (Place step, [L-PLACE.groups] on the town, seven groups) and how the dates spread over the 179 labelled rows.
- Siblings and duplicates: `manure_fresh_dried_nir_jigo8r` (CIRAD co-author Thuriès; French and Reunion manures), `manure_raw_nir_e1ji8u`; other NIR records `mango_dmc_nir`, `beef_marbling_nir`; RamanBench records (PR 134) are Raman. No duplicate (grep for SZSTBD, YRMQ52, Madagascar). External collections: nirs4all catalogue (arXiv 2611.31245, entry `cirad_madagascar_organic_resources_asd_visnir`).
- Better data: none found for Madagascar or tropical organic resources (quick look at CIRAD Dataverse); for manure composition by NIR the French sets above hold more labelled samples (490 against 179), another region and population, so no hit.
- Papers and pages: the Data in Brief paper (not read); two PhD theses named in the deposit notes.
- Metric: none read: the fallback `rmse` per constituent (MET-8); inputs none.
- Risks for /add-dataset: the labelled rows (179 for TOC and TN, fewer for the rest) are the task's size, not the 1,000 spectra; a classification of the resource's origin is no real task (the collector knows the origin); raw or standardised spectra (the source's choice of state, spectra.md); the non-commercial licence is noted only (EV-4); unclear target set; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0, source + (two deposits, a data paper, rich metadata), shape 0 (179 labelled rows), risk - (an unclear target: few labelled rows, many candidate constituents).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Organic resources of animal, agro-industrial and urban origin in Madagascar, Vis-NIR and lab composition (CIRAD Dataverse): targets: TOC, organic matter, ash, soluble/hemicellulose/cellulose fractions and more (regression), resource type (class); 1,000 samples x 2100 bands; access: open download, CC BY-NC-SA 4.0 (CIRAD Dataverse SZSTBD spectra + YRMQ52 composition); non-commercial clause noted only (EV-4); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Two DOIs (spectra, composition) are one source. ASD spectra raw and standardised to an XDS: choose one.
