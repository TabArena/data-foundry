---
unique_name: leeds_organic_solubility_boobier
name: Leeds solubility set (Boobier et al. 2020)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- 'Entities: Recur'
- Tiny Data
original_source: Github
year: '2020'
domain: chemistry & material science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5281/zenodo.3686213
- https://github.com/BNNLab/Solubility_data
- https://doi.org/10.1038/s41467-020-19594-z
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: log solubility of 452 to 695 solutes in each of acetone, benzene and ethanol (from Reaxys) and 900 in water (Open Notebook Science), with DFT descriptors and the experimental melting point; real values, but four small per-solvent tables, and BigSolDB (organic solvents) and AqSolDB (water) hold the same task with far more rows.
- Source: Boobier, Hose, Blacker and Nguyen, "Machine learning with physicochemical relationships: solubility prediction in organic solvents and water", Nature Communications 11:5753 (2020; PMC7666209, read 2026-12-01): "Water and ethanol data came from the Open Notebook Science Challenge aqueous solubility dataset", the other organic-solvent data from Reaxys, neutral solutes in single solvents, measured at 14-30 C. Release: "Leeds Solubility Data" v1.0, BNNLab/Solubility_data on GitHub, Zenodo doi 10.5281/zenodo.3686213 (2020-02-24, licence "Other (Open)"). As published (zip read 2026-12-01): `Solubility Data/` acetone 452, benzene 464, ethanol 695 and water 900 rows (StdInChIKey, SMILES, LogS in log10 mol/L, T, Source: Reaxys for acetone and benzene, 639 Reaxys and 56 ONS rows for ethanol, ONS for water, whose rows carry up to five reference DOIs and no temperature); `Descriptors/` the same rows with Train_test and 41 descriptors (MW, experimental MP, molar volume, B3LYP and HF SMD solvation energies, HOMO/LUMO, dipoles, charges, SASA, shape); a water_set_narrow of 560 rows.
- Use case: a chemist predicts a compound's solubility in a solvent before measuring it, for "Drug development (ADMET), synthetic route and process design, solvent selection, extraction, crystallisation" (the paper's applications); no actor named; fit approximate (one solvent per table, temperatures pooled within 14-30 C); collection: literature and database values compiled once, the organic rows with no reference or year (`Samples: Unknown`), a solute in several solvent tables (`Entities: Recur`); type Expanding Science Catalogue (a cut of Reaxys and the ONS challenge, as `bigsoldb_organic_solubility`). Identifier a parent source could date the items by: the InChIKey (Reaxys, PubChem) and, for water, the reference DOIs.
- Split: [CAT.next-items] yes (solutes not yet measured) → [CAT.entry-date] no for the organic sets (no reference per row) → Family-key step → leaf [L-FAMILY.key] (Grouped · `UnseenGroup`, the solute scaffold); open: whether the water rows' DOIs give entry dates; the source's own split ("split into training and validation sets by LogS binning") is random.
- Siblings and duplicates: `bigsoldb_organic_solubility` (split out of it; 2nd Tier, 2), `bigsoldb_2` (BigSolDB 2.2), `aqsoldb` and `tdc_aqsoldb` (water), `somas_aqueous_solubility`, `drug_solubility_binary_solvent_mixtures`: other compilations, no shared release (PROV-4); no other Leeds record (grep 3686213, Boobier, BNNLab).
- Better data: split out of `bigsoldb_organic_solubility` (no further search round); for the same task, BigSolDB 2.2 (`bigsoldb_2`, 125,752 values in 221 solvents) and AqSolDB (`aqsoldb`, water) are larger and already have records.
- Papers and pages: Boobier et al. 2020; the ONS challenge solubility set (Bradley et al.).
- Metric: the paper's headline is "%LogS ± 0.7" (the share of predictions within 0.7 log units, the expected noise), with R2, RMSE and %LogS ± 1.0 also reported; the authors argue R2 and RMSE are less reliable given the experimental error; a tolerance the source fixes (MET-5, MET-6); inputs none.
- Risks for /add-dataset: the DFT descriptors are computed per solvent and fine as inputs, but the table is the paper's model input, not raw data; pool the solvents with a solvent column or pick one (USE-4); temperature not in the descriptor tables (and missing for the water rows); Reaxys terms behind the organic values (licence "Other (Open)", to check).
- Priority: gap 0, use case 0 (applications, no actor), source + (Nat Commun and a public release), shape 0 (452-900 rows per solvent), risk - (larger data for the same task with records).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Split out of `bigsoldb_organic_solubility`: the BigSolDB record bundled the Leeds set (about 1,600 logS values in acetone, benzene and ethanol; Nat Commun 2020).
