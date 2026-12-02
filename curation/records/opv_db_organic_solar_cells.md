---
unique_name: opv_db_organic_solar_cells
name: 'OPV-DB v2: organic photovoltaic devices from the literature, Voc / Jsc / FF'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
original_source: Other
year: '2026'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://zenodo.org/records/23951239
- https://github.com/sunyrain/OPV2D
- https://doi.org/10.5281/zenodo.23951239
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 2: 32,778 binary-blend organic solar cells mined from 7,360 papers, donor and acceptor (names, SMILES, HOMO/LUMO), device stack and processing against Voc, Jsc, FF and PCE; the largest public OPV device table, but published a month ago without a paper or a described extraction method, and PCE is the product of the other three targets.
- Source: Jiangjie Qiu and Xuan Yang (Tsinghua University), "OPV-DB: a literature-mined organic photovoltaic device performance dataset", Zenodo 10.5281/zenodo.23951239, v2.0.0 published 2026-11-04 (modified 2026-11-08), CC BY 4.0; "a literature-derived data resource" with source DOIs and table or passage locations; no paper linked. As published (zip, 5.6 MB): binary collection 32,778 observations from 7,360 DOIs (37 fields, as v1.1.0), subsets of 27,863 "performance-consistency" rows and 19,299 of those with donor and acceptor SMILES; ternary (2,588) and indoor (1,678) collections; a material reference table (4,988 entries). The v1 table (previewed, 39,998 x 37): `doi`, donor and acceptor (raw, canonical, SMILES), `voc`, `jsc`, `ff`, `pce`, `pce_recomputed`, `pce_avg`, `pce_best`, D:A ratio, additive, device structure and type, ETL, HTL, active-layer thickness, solvent, annealing temperature, HOMO/LUMO/gap of donor and acceptor; 13,005 donor-acceptor pairs. The browser `github.com/sunyrain/OPV2D` serves byte-identical copies.
- Multi-target set: Voc, Jsc and FF (PCE = Voc x Jsc x FF / incident power, recomputed in the file), which trade off through the donor-acceptor energy levels (Jsc-FF r 0.78 per the search notes); a joint distribution matters for PCE, which is fixed by the other three; per-target prediction suffices for screening a blend by PCE alone, which is the single-target form.
- Use case: a materials chemist screens donor-acceptor pairs and device recipes by predicted efficiency before making the device; the source states only "data-driven research on organic photovoltaics"; fit approximate (published, often champion, devices). Collection: devices published over the years; no year per row (the DOI can be dated through Crossref, a parent source); several devices per paper and per material pair (`Entities: Recur`); type `Experimental Results` (a one-off literature compilation, as `perovskite_database_solar_cells`, SPLIT-34 rule 4).
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the material pair or acceptor) because [EXP.meets] a material the data does not contain and [EXP.kind-key] the canonical names and SMILES compute it; open: grouping by DOI as well (devices of one paper share a lab), and whether later papers are the use case (dates only through Crossref).
- Siblings and duplicates: none (grep organic solar, OPV, non-fullerene); `olympus_experimental_datasets` holds an OPV photostability campaign (another task); `perovskite_database_solar_cells` (`TBD -> Yes`, priority 2) is the analogous literature database for perovskites. External collections: none found.
- Better data: none found (quick look: Seifrid et al., J. Mater. Chem. A 2024, about 565 devices with fabrication parameters; Cui, Ma and Yan, RSC 2026, 615 papers on Y-series acceptors; HOPV15, 350 molecules: all smaller).
- Papers and pages: the Zenodo record and the OPV2D browser only.
- Metric: none found (Zenodo page, OPV2D README); fallback `rmse` on PCE or the chosen target (MET-1, MET-8); inputs none.
- Risks for /add-dataset: how the rows were mined (no method or validation published, PROV-2; the release flags rows failing a PCE consistency check); PCE recomputable from the other targets (keep them out of the features, SEL-5 for PCE if they ship); mean against champion values mixed (`pce_avg`, `pce_best`, a statistic field in v2); SMILES or names as features need an encoding; v1 and v2 differ in rows (versions, PROV-6).
- Priority: gap 0 (chemistry & material science 17), use case 0 (the source names the field, not an actor), source 0 (a Zenodo deposit without a paper or method), shape + (32,778 devices, structures and processing, material and paper groups), risk 0.

## Reference

Qiu J., Yang X. (2026). OPV-DB: a literature-mined organic photovoltaic device performance dataset, v2.0.0. Zenodo. doi:10.5281/zenodo.23951239 (CC BY 4.0).
