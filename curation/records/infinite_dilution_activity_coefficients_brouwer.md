---
unique_name: infinite_dilution_activity_coefficients_brouwer
name: Infinite-dilution activity coefficients (Brouwer et al. 2021)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
- Non-IID (Grouped)
original_source: Other
year: '2021'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1016/j.seppur.2021.118727
- https://arxiv.org/abs/2206.07048
- https://arxiv.org/abs/2604.16123
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: the largest public literature compilation of infinite-dilution activity coefficients (77,173 points in the original, about 20,870 non-ionic-liquid points after cleaning), a real chemical-engineering task (solvent selection) with a pair structure that needs grouped splits; access and the clean table need pinning.
- Source: Brouwer, Kersten, Bargeman and Schuur, "Trends in solvent impact on infinite dilution activity coefficients of solutes reviewed and visualized using an algorithm to support selection of solvents for greener fluid separations", Separation and Purification Technology 272:118727 (2021, doi 10.1016/j.seppur.2021.118727); Winter et al. (arXiv 2206.07048) describe it: "the largest publicly available dataset on limiting activity coefficients ... 77 173 limiting activity coefficients for various solute/solvent combinations and temperatures gathered from the literature", about 52,000 with ionic liquids or deep eutectic solvents, and after exclusions and error corrections "20 870 suitable data points ... 349 solvents and 373 solutes in 6416 unique combinations in a temperature range from 250 K to 555.6 K" (their Supporting Information S2 holds the corrected table). arXiv 2604.16123 uses "approximately 21,000 measurements". As published: solute, solvent (names or CAS in the original, SMILES added by Winter et al.), temperature, ln gamma-infinity (a gamma versus ln mix-up in some rows is among the corrected errors). Where the original table is downloadable was not found (the SPT supplementary file is the likely place, not opened).
- Use case: a process engineer picking a solvent for a separation, needing gamma-infinity for solute-solvent pairs nobody measured; the source's aim is solvent selection for greener separations; fit direct to approximate; collection: measurements of many labs over decades merged into one table, dates per entry unknown (`Samples: Unknown`); pairs recur at several temperatures (`Entities: Recur`); type `Experimental Results` (a compilation).
- Split: leaf L-EXP.item (EXP.meets: a new item of the kinds the data contains; EXP.repeated: yes, a pair measured at several temperatures; the pair, or the solute or solvent, as the group) or L-EXP.kind if unseen solutes or solvents are the use case; open: pair, solute or solvent as the held-out unit (Winter et al. use n-fold CV and edge cases of unseen components), the thin groups.
- Siblings and duplicates: none (grep `activity coefficient`, `infinite dilution`, `Brouwer` over the records and draft PR records, 2026-12-01); related only: `polymer_gas_solubility_rhnet`, `polysolv_flory_huggins_chi`. External collections: the Dortmund Data Bank (the licensed source of the field's models, not open), ThermoML (NIST), the GH-GNN and SPT papers' tables.
- Better data: none found (the licensed DDB is larger but not open; Winter et al.'s corrected 20,870-row table is a cleaned version of this same data, a version choice, PROV-6).
- Papers and pages: Brouwer et al. 2021; Brouwer and Schuur 2019 (Ind Eng Chem Res 58:8903, model comparison at 298.15 K); Winter et al. 2022 (arXiv 2206.07048); Sanchez Medina et al. 2022 (Digital Discovery, GNN); arXiv 2604.16123 (user, supplement S3.1, truncated in the fetch).
- Metric: none found in the source (a review and visualisation paper; searched the abstract and the citing papers); downstream papers report MAE and MSE of ln gamma-infinity (Winter et al.: "MAE and MSE"), habit, so the fallback; inputs none (MET-1, MET-5).
- Risks for /add-dataset: the file location and licence (SI of an Elsevier article), the original errors (exponents, gamma versus ln gamma, misclassified solvents) and the missing SMILES (10 entities) need the Winter et al. corrections (PROV-15); duplicates of one pair-temperature across papers (LEAK-19); few features (pair identity plus temperature, SMILES only); 52,000 ionic-liquid rows to keep or drop; the original 77,173 rows against the 21,000 used.
- Priority: gap -, use case + (solvent selection), source + (peer-reviewed compilation), shape + (grouped structure, about 21,000 rows); risk -1 (access and the cleaned table unconfirmed, few columns).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- Infinite-dilution activity coefficients (Brouwer et al. 2021): ln gamma-infinity of solute-solvent pairs; regression; about 21,000 measurements; access: unknown (link not located); the paper's use: arXiv:2604.16123 supplementary section S3.1 only (text truncated in the fetch); remarks: Pair data with temperature; grouped by solute/solvent. Inclusion in the main benchmark unclear.
