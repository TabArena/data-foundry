---
unique_name: psichic_pdbbind2020_affinity
name: PSICHIC PDBbind v2020 temporal split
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
original_source: Github
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/huankoh/PSICHIC
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/koh_physicochemical_2024
- https://doi.org/10.1038/s42256-024-00847-1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 18,000-odd PDBbind v2020 protein-ligand complexes as a protein sequence, a ligand SMILES and a measured affinity (pKd/pKi), with a published temporal split; a real drug-discovery regression task, but the inputs are strings (a protein sequence and a SMILES) and the same affinities appear in other records.
- Source: Koh et al., "A physicochemical graph neural network for protein-ligand interaction prediction" (PSICHIC), Nature Machine Intelligence 2024 (doi 10.1038/s42256-024-00847-1); data in github.com/huankoh/PSICHIC (`dataset/pdb2020`, three CSVs, about 19 MB); the affinities come from PDBbind (Wang et al. 2004 onward; v2020 general set), a curated database of PDB complexes with measured Kd, Ki or IC50. As published (per the paper's Extended Data Table 1, read through a task README of 2026-12-01, not the paper's PDF): 17,797 training, 968 validation and 363 test rows; columns protein sequence, ligand SMILES, affinity on the negative-log scale, plus complex accession and chain id; test mean 6.49, training mean 6.36.
- Use case: a medicinal chemist ranks candidate ligands for a target by predicted binding affinity before synthesis or docking; fit approximate (PDBbind complexes are crystallised, well-behaved binders; the temporal test mimics new complexes deposited later); collection `Samples: Over Time` (each complex has a PDB deposit year; the paper trains on complexes before 2019 and tests on 2019 onward), `Time: Dated` (the year of each accession via the PDBbind index, not a column of the CSV; not checked), `Entities: Recur` (proteins and ligands recur across complexes; the README counts two train/test sequence-ligand pairs and four repeats in test); type `Expanding Science Catalogue` (PDBbind grows with each release).
- Split: leaf L-CAT.entry-date (Temporal · entry date) if [CAT.next-items] is yes (new complexes), because the source's split is by deposit year and PDBbind adds items with a dated entry [CAT.entry-date]; open: [CAT.arrival] (whether the target or the intake changes with the year, unmeasured), [CAT.windows] (363 test rows from 2019 on make few windows), and the family-key step otherwise (protein families recur, the likely leak for a random draw).
- Siblings and duplicates: `ecloudbind_pdbbind_affinity` and `pdbbind_cleansplit_affinity` (same PDBbind affinities as structure inputs, the latter proposed `No` as graphs), `tdc_bindingdb_patent_affinity` (`TBD -> 2nd Tier`, sequence + SMILES from BindingDB patents, 2013-2021), `papyrus_bioactivity` (pooled compound-protein potency). PDBbind is one source: if the curator keeps one affinity set, this one and the BindingDB one are the tabular-closest. External collections: TDC and MoleculeNet carry PDBbind-derived sets; the paper's task `koh_physicochemical_2024` is in the benchmark of this run (https://arxiv.org/abs/2610.40700).
- Better data: BindingDB (continuously updated, millions of affinities, newer years) and Papyrus hold the same kind of target at far larger size, with no complex structures needed: the existing records `tdc_bindingdb_patent_affinity` and `papyrus_bioactivity`; PDBbind v2020 is the older, smaller, structure-backed set. A newer PDBbind release (v2021 and later) was not checked.
- Papers and pages: Koh et al. 2024 (PSICHIC against 15 baselines on this split, Table 1); PDBbind (Wang et al., J Med Chem 2004); the PDBbind licence is academic and registration-based (PDBbind-plus terms), which the add stage must read.
- Metric: MAE of the predicted pK on the 363 test complexes, Table 1's ranking measure (PSICHIC 1.015, TankBind 1.060, SIGN 1.086), with RMSE, Pearson, CI and modified r-squared also reported; one of several reported, picked for the ranking (MET-5); inputs none (MET-1).
- Risks for /add-dataset: the strings are the input (a protein sequence of hundreds of residues and a SMILES; SEL-12, a sequence encoder or fingerprints are our own choice, special features cover the SMILES only); repeated proteins and ligands cross the temporal split (SPLIT-9, LEAK-17); PDBbind licence terms for redistribution (EV-4); the test year (2019 on) is the paper's cut, not a published time column; the mean-prediction floor already has MAE 1.50.
- Priority: gap 0 (chemistry and biology are not thin, regression is not thin), use case + (a named drug-discovery decision, a dated split), source + (Nature Machine Intelligence, a maintained database), shape - (sequence and SMILES strings, 363 test rows), risk - (a larger BindingDB and Papyrus already hold the task); a score of 2.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- PSICHIC PDBbind v2020 temporal split: pKd/pKi from protein sequence and ligand SMILES; regression; 17,797 / 968 / 363 rows; access: open (CSV in the repository; PDBbind origin); the paper's use: koh_physicochemical_2024: temporal split (test from 2019); MAE; DL 1.015 vs 1.50; remarks: Sequence + SMILES inputs; related to the GEMS PDBbind entry above.
