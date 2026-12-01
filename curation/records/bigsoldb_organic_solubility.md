---
unique_name: bigsoldb_organic_solubility
name: BigSolDB (Krasnov et al.) / Leeds solubility data (Boobier et al.)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2022'
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/records/6984601
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/attia_data_2025
- https://zenodo.org/records/3686213
- https://github.com/BNNLab/Solubility_data
- https://doi.org/10.5281/zenodo.6809668
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: BigSolDB 1.0 (Krasnov et al., Zenodo 2022, CC BY 4.0), 54,273 literature mole-fraction solubilities of 830 solutes in 138 solvents at 243-403 K, each with its source article's DOI; a real solubility regression, but its publisher has since released larger versions (BigSolDB 2.2, 2026-09-07: 125,752 values, 1,627 solutes, 221 solvents), which should be the data this record ships; the Leeds set bundled into the record is a separate dataset.
- Source: Krasnov, Mikhaylov, Fedorov and Sosnin, "BigSolDB: solubility dataset of substances in organic solvents and water in a wide range of temperatures", Zenodo 10.5281/zenodo.6809668 and 6984601 (both 2022-07-08, `BigSolDB.csv`, CC BY 4.0): "54,273 solubility values (mole fractions) for 830 unique molecules and 138 solvents", 243.15-403.15 K at atmospheric pressure; header previewed: SMILES, T,K, Solubility, Solvent, SMILES_Solvent, Source (a DOI, such as 10.1021/acs.jced.9b01028). The page asks users to cite the BigSolDB 2.0 paper (Krasnov et al., Scientific Data 2025, doi 10.1038/s41597-025-05559-8) and points to BigSolDB 2.0 (Zenodo 15094979, 2025-03-27: 103,944 values, 1,448 solutes, 213 solvents, 1,595 articles; 12 columns with LogS in mol/L, CAS, PubChem CID, FDA flag, source DOI), followed by v2.1 (Zenodo 18552681, 2026-02-09: 112,465 values) and v2.2 (Zenodo 22648301, 2026-09-07: 125,752 values, 1,627 compounds, 221 solvents, 1,842 articles, with a layer of measurement methods and solid forms "to select a thermodynamically homogeneous subset"). The record's second dataset, Leeds (Boobier, Hose, Blacker and Nguyen, Nat Commun 2020; Zenodo 3686213, github.com/BNNLab/Solubility_data): 452 acetone, 464 benzene and 695 ethanol logS values at room temperature (run's note, not re-checked).
- Use case: a process or medicinal chemist choosing a solvent and temperature (crystallisation, reaction medium, formulation) estimates a compound's solubility before measuring it; the 2022 deposit names no actor; fit approximate (literature values from many laboratories, compounds measured because they were of interest). Collection: a literature compilation that grows by release, each value dated by its source article's DOI; solutes recur over temperatures and solvents; type `Expanding Science Catalogue`.
- Split: leaf [L-FAMILY.key] (Grouped · `UnseenGroup`, solute scaffold) likely, as `bigsoldb_2` ships its mixtures: [CAT.next-items] yes (solutes not yet measured) → [CAT.entry-date] (the article year rebuilt from each DOI dates every value: likely yes) → [CAT.arrival]; open: the measurement of [CAT.arrival] (whether the entry year changes how the target is recorded or which solutes come in, and the forward split's close-neighbour share against a random one), which decides between [L-CAT.entry-date] and the family key.
- Siblings and duplicates: `bigsoldb_2` (main `TBD -> Yes`; `Yes` and `DF: Yes` in draft PR #96) is MixtureSolDB, binary solvent mixtures by the same group, a distinct task (PROV-7); its screening lists BigSolDB 1.0 and 2.0 as related and says BigSolDB 2.0 "needs its own record", and PR #96 drops those links ("BigSolDB remains a distinct task"); no record holds BigSolDB 2.x. Other compilations, not duplicates: `aqsoldb`, `somas_aqueous_solubility`, `aqsoldbc_curated_aqueous_solubility` (water only), `drug_solubility_binary_solvent_mixtures`, `solprop_solvation_free_energy`. External collections: automatic-baselines (attia_data_2025: trains on BigSolDB, tests on SolProp and Leeds).
- Better data: https://doi.org/10.5281/zenodo.22648301 (BigSolDB 2.2, the same publisher, 2026-09-07: 125,752 values, 1,627 solutes, 221 solvents, 1,842 articles, against v1's 54,273, 830 and 138 from 2022): a later version of this source (PROV-6); the curator picks which version enters.
- Papers and pages: Krasnov et al. 2025 (BigSolDB 2.0, Scientific Data); Attia et al. 2025 (fastsolv), trained on BigSolDB 1.0; Boobier et al. 2020 (Leeds).
- Metric: Attia et al. score RMSE on logS (automatic-baselines README: fastsolv 0.95 against 1.10 for a constant), apparently the task definer's one criterion (MET-5; to confirm in the paper); the deposit defines none; inputs none.
- Risks for /add-dataset: inputs are two SMILES and a temperature (molecule encoding, CLEAN-24); the same solute-solvent-temperature from several articles (LEAK-17, label noise); v1 ships mole fraction, 2.x also mol/L and LogS (the scale the task means, MET-3); the version (PROV-6), and Leeds moved to its own record or dropped.
- Priority: gap 0 (chemistry & material science and regression are not thin), use case 0 (approximate, the actor ours), source + (the publisher's deposit and a data paper for 2.0), shape + (54,273 values, two molecules and a temperature, grouped structure), risk - (better data found: the publisher's v2.2).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- BigSolDB (Krasnov et al.): logS (log10 mol/L) from solute SMILES, solvent SMILES, temperature; regression; 54,273 raw rows (41,724 after the paper's filters), 3 inputs; access: open; the paper's use: Training corpus of attia_data_2025 (Attia et al. 2025, fastsolv); solute-extrapolation tests on SolProp and Leeds; RMSE on logS; reference DL RMSE 0.95 vs trivial 1.10; related records: `bigsoldb_2` (TBD -> Yes); remarks: Molecule (SMILES) inputs. bigsoldb_2 is the BigSolDB 2.0 / MixtureSolDB lineage and lists this Zenodo DOI among its links: same family, check whether it already covers v1.
- Leeds solubility data (Boobier et al.): logS in acetone, benzene, ethanol at room temperature; regression; 452+464+695 rows (1,294 after overlap drop); access: open; the paper's use: External test fold 'leeds' of attia_data_2025; RMSE; DL 0.95 (fastsolv); remarks: Small, three solvents; SMILES inputs.
