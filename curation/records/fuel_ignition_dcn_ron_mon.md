---
unique_name: fuel_ignition_dcn_ron_mon
name: Fuel ignition properties DCN / RON / MON (Schweidtmann et al. 2020; bin Javaid et al. 2025)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- Tiny Data
- Multi-target
- 'Samples: Unknown'
- Non-IID (Grouped)
original_source: Other
year: '2020'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1021/acs.energyfuels.0c01533
- https://git.rwth-aachen.de/avt-svt/public/graph_neural_network_for_fuel_ignition_quality
- https://arxiv.org/abs/2604.16123
- https://arxiv.org/abs/2206.00619
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: a literature compilation of derived cetane number (DCN), research (RON) and motor octane number (MON) for 505 molecules, a real fuel-design task but tiny per target and SMILES only.
- Source: Schweidtmann, Rittig, Koenig, Grohe, Mitsos, Dahmen, "Graph Neural Networks for Prediction of Fuel Ignition Quality", Energy & Fuels 34(9):11395-11407 (2020, doi 10.1021/acs.energyfuels.0c01533); a later paper citing it counts "335 RON, 318 MON and 236 DCN values for 505 unique molecules" (Rittig et al., arXiv 2206.00619, via search snippet); the ChemRxiv preprint lists a supplementary "SI-Data-DCN-RON-MON". arXiv 2604.16123 also cites bin Javaid et al. (2025) for the same 505-molecule set: "not every molecule has measurements for all three targets". Code (with the data, per the search) on the RWTH Aachen GitLab, which blocked the fetch (Anubis), so the file and its licence are unchecked.
- Use case: a fuel designer screening candidate molecules (oxygenated and non-oxygenated hydrocarbons) for ignition quality before synthesis or an engine test; stated in the paper's aim (molecular fuel design), fit approximate to direct; collection: values compiled from the literature, no date, one value per molecule and target (`Samples: Unknown`); type `Experimental Results`.
- Split: leaf L-EXP.random with the scaffold grouping of SPLIT-31 (new molecules; one row per molecule); open: the source's 85/15 random split and the 10-fold random CV of arXiv 2604.16123 against a scaffold or family split.
- Siblings and duplicates: `raman_fuel_benchtop` (draft PR 134, Raman spectra of fuels, related only), `shell_ai_2025_fuel_blend_properties` (blend properties, another task); no record holds DCN, RON or MON by structure (grep, 2026-12-01). External collections: none known.
- Better data: none found (Rittig et al. 2206.00619 reuse this compilation; an NREL physics-informed cetane GNN paper with a "systematic data quality analysis" exists but its data was not located).
- Papers and pages: Schweidtmann et al. 2020; Rittig et al. 2022 (arXiv 2206.00619, high-octane fuel design); arXiv 2604.16123 (user, RMSE).
- Metric: RMSE with matched 10-fold random CV in arXiv 2604.16123; the source paper's metric was not read; one of several (habit); inputs none (MET-1, MET-5).
- Risks for /add-dataset: the three targets have different molecule sets (Multi-target, missing targets); values come from many experimental sources and methods (the paper's own cleaning, PROV-15); only 236 to 335 rows per target (`Too Small`/`Tiny Data`, TP-5); the data file location is unconfirmed.
- Priority: gap -, use case -, source + (peer-reviewed), shape - (tiny); risk none beyond shape.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- Fuel ignition properties DCN / RON / MON (Schweidtmann et al. 2020; bin Javaid et al. 2025): derived cetane number, research and motor octane number; regression (3 targets); 505 molecules, not all with all targets; access: open per publication (DOI checked via Crossref; data location not checked); the paper's use: arXiv:2604.16123 chemical-engineering tasks; RMSE; related records: `raman_fuel_benchtop` (TBD -> Yes (related only: fuel property from Raman spectra)); remarks: Measured fuel properties compiled from literature; SMILES only; tiny per target.
