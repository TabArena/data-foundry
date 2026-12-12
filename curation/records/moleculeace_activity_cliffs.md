---
unique_name: moleculeace_activity_cliffs
name: 'MoleculeACE (30 ChEMBL targets) / MoleculeACE (van Tilborg et al., JCIM 2022): 30 ChEMBL bioactivity endpoints'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- 'Target: Unknown'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2022'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
source_links:
- https://github.com/molML/MoleculeACE
- https://github.com/bidd-group/MPCD
- https://doi.org/10.5281/zenodo.20608055
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/cui_activity_2026
- https://doi.org/10.1021/acs.jcim.2c01073
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 30 per-target ChEMBL v29 potency sets (pKi or pEC50 from a SMILES; 615 to 3,657 molecules each, 48,707 rows in all) with a fixed split and RMSE; real measured potencies and a clear use case, but each is one per-target cut of ChEMBL, which `papyrus_bioactivity` and `chembl36_kinase_bioactivity` hold wider and newer.
- Source: van Tilborg, Alenicheva and Grisoni, "Exposing the Limitations of Molecular Machine Learning with Activity Cliffs", J. Chem. Inf. Model. 62(23), 2022 (doi 10.1021/acs.jcim.2c01073, PMC9749029, read 2026-12-01); code and data https://github.com/molML/MoleculeACE (MIT) and Zenodo 6384561. As published: "ChEMBL v29, restricted to Homo sapiens targets", 30 targets, "48,707 molecules, of which 35,632 are unique" (so a structure recurs across targets), 615 (JAK1) to 3,657 (DRD3) per target; one CSV per target (`CHEMBL204_Ki` ... `CHEMBL4792_Ki`) with `smiles`, `exp_mean [nM]` (mean of replicates), `y`, `cliff_mol` and `split` in the copy of the Nature Communications 2026 paper that adopts it (https://github.com/bidd-group/MPCD, Zenodo 20608055; the arXiv 2610.40700 task build counts 38,912 train + 9,802 test = 48,714; the 7-row gap against the paper is to check). Curation in the paper: RDKit sanitising and neutralising, salts removed, Dixon outliers flagged, replicates with SD above 1 log unit removed, stereo-driven duplicates removed. The paper gives no date range.
- Use case: a medicinal chemist ranks candidate compounds by predicted potency on one target before synthesis or assay, with activity cliffs (similar structures, tenfold potency gap) as the failure case; fit approximate (one model per target; pooled pKi and pEC50 of different laboratories). Collection: `Samples: Unknown` (ChEMBL v29, years not stated), the target is the mean of replicates (`Target: Unknown`), one structure sits in several target tables (`Entities: Recur`); where time lives: none in the release; a parent source dates a molecule by its ChEMBL document year, but the CSVs carry no ChEMBL id, only a SMILES (a match back is possible, not published); type `Expanding Science Catalogue` (a cut of ChEMBL).
- Split: leaf [CAT.next-items] yes (compounds not yet made) → [CAT.entry-date] (not in the release; document year only by a SMILES match to ChEMBL) → most likely [L-FAMILY.key] (Grouped · `UnseenGroup`, Murcko scaffold, SPLIT-31) because the release has structures and no date; open: whether the entry year rebuilt from ChEMBL decides [CAT.entry-date] and [CAT.arrival] as for `qsar_tid_11` (then [L-CAT.entry-date]), and the paper's own split (5 spectral clusters of ECFP, then 80/20 stratified on the cliff flag) counts only where chosen for the use case.
- Siblings and duplicates: `qsar_tid_11` (`Yes`) and `qsar_tid_10980` are MetaQSAR per-target cuts (ChEMBL 17, FCFP bits), `chembl206_estrogen_receptor` and `chembl2034_glucocorticoid_receptor` (`No`, `Duplicate`) are ChEMBL 37 cuts of two targets that also sit in MoleculeACE (CHEMBL206 is not among its 30; CHEMBL2034_Ki is), `chembl36_kinase_bioactivity` and `papyrus_bioactivity` are pooled ChEMBL collections. All end at ChEMBL, so which cut enters is the curator's choice (PROV-4, PROV-6, PROV-7); none is a duplicate by itself. External collections: Therapeutics Data Commons (the MPC task), the 2026 papers `arXiv:2604.16123` and `arXiv:2609.38744` use the 30 tasks (from the Zotero notes, not re-read).
- Better data: `papyrus_bioactivity` (Papyrus, ChEMBL 34 and other sources, 2024 release, 1.27 million structures) and `chembl36_kinase_bioactivity` (ChEMBL 36, about 353,000 kinase potencies) hold the same quantity on more rows, newer; both have records. No new hit; quick look at ChEMBL and the papers that cite MoleculeACE.
- Papers and pages: the JCIM paper and Zenodo 6384561 above; uses: Cui et al., Nature Communications 2026 (doi 10.1038/s41467-026-75713-2), listed with Table 2 of arXiv 2610.40700.
- Metric: RMSE on all test molecules and RMSE_cliff on test molecules in at least one cliff pair, both from the JCIM paper's evaluation section and `calc_rmse`, `calc_cliff_rmse` in the repository; RMSE is the headline, RMSE_cliff the second; R2 and Q2 deliberately not used (the paper); the 2026 adopter ranks by the negated mean per-target RMSE. Deliberate (a paper's ranked criterion, MET-5); inputs: RMSE_cliff needs the `cliff_mol` flag, which the CSVs ship, defined over train and test together (so it is no feature); none for RMSE.
- Risks for /add-dataset: 30 separate tables (one definition or one per target, USE-10); `cliff_mol` is computed from held-out potencies and must stay out of the features (LEAK); SMILES must be a structure column (CLEAN-24); duplicates of a structure across targets and within a ChEMBL cut; `exp_mean [nM]` and `y` encode the same value (leak if both ship); the row-count gap (48,707 against 48,714); the licence of the data (the repository is MIT, ChEMBL is CC BY-SA 3.0, to confirm).
- Priority: gap +, use case +, source +, shape - (30 per-target tables of 615 to 3,657 rows), known risk - (better data exists: Papyrus, ChEMBL 36).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700); item 20: "" ().
- MoleculeACE (30 ChEMBL targets): Potency (pKi/pEC50) from SMILES for 30 targets; regression; 48,714 compounds (38,912 train / 9,802 test); access: open; the paper's use: cui_activity_2026: fixed MoleculeACE split; RMSE averaged over 30 targets (also on cliff compounds); DL 0.646 vs 1.21; related records: `qsar_tid_11`, `chembl2034_glucocorticoid_receptor` (Yes / 'No'); remarks: Molecule (SMILES) inputs; 30 sub-datasets. Existing ChEMBL QSAR records are related targets only.
- MoleculeACE (van Tilborg et al., JCIM 2022): 30 ChEMBL bioactivity endpoints: pKi / pEC50 regression per target; 30 tasks (CHEMBL1862_Ki, CHEMBL1871_Ki, CHEMBL2034_Ki, CHEMBL2047_EC50, CHEMBL204_Ki, CHEMBL2147_Ki, CHEMBL214_Ki, CHEMBL218_EC50, CHEMBL219_Ki, CHEMBL228_Ki, CHEMBL231_Ki, CHEMBL233_Ki, CHEMBL234_Ki, CHEMBL235_EC50, CHEMBL236_Ki, CHEMBL237_EC50, CHEMBL237_Ki, CHEMBL238_Ki, CHEMBL239_EC50, CHEMBL244_Ki, CHEMBL262_Ki, CHEMBL264_Ki, CHEMBL2835_Ki, CHEMBL287_Ki, CHEMBL2971_Ki, CHEMBL3979_EC50, CHEMBL4005_Ki, CHEMBL4203_Ki, CHEMBL4616_EC50, CHEMBL4792_Ki); about 600-3,700 molecules each; access: open; the paper's use: 30 tasks in both arXiv:2604.16123 (TabPFN + CheMeleon embeddings up to 100% win rate) and arXiv:2609.38744 (MolPAIR); MoleculeACE's activity-cliff-aware splits; RMSE; remarks: Derived from ChEMBL (curated per target); SMILES only; 30 separate tables. Related: chembl36_kinase_bioactivity (TBD -> Yes) for ChEMBL activity in general.
