---
unique_name: polysolv_flory_huggins_chi
name: 'PolySolv: Flory-Huggins chi parameters (Mark & Mark 2007; Liao et al. 2025)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
- Tiny Data
original_source: Other
year: '2007'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1021/acsengineeringau.5c00027
- https://doi.org/10.5281/zenodo.19605631
- https://git.rwth-aachen.de/avt-svt/public/tabpfn-molprop
- https://github.com/yoshida-lab/MTL_ChiParameter
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 1,208 Flory-Huggins chi values of 719 polymer-solvent pairs (38 polymers, 149 solvents) at a temperature and volume fraction, re-extracted from one handbook table; real measurements, but small, with an earlier open extraction of the same table and a larger compilation (1,586 points, 58 polymers) of the same quantity.
- Source: the values are the table of Orwoll and Arnold, "Polymer-solvent interaction parameter chi", in Mark (ed.), Physical Properties of Polymers Handbook, 2nd ed., Springer 2007 (literature measurements by osmometry, sorption, inverse gas chromatography). PolySolv is the extraction by Liao, Lin, Peng and Li, "Directed message passing neural networks for accurate prediction of polymer-solvent interaction parameters", ACS Engineering Au 5(5):530-539, 2025 (doi 10.1021/acsengineeringau.5c00027; chemRxiv April 2025), whose SI table (`eg5c00027_si_001.pdf`, pp. 15-50: Dataset, Polymer SMILES, Solvent SMILES, T(K), Volume fraction, chi, Reference) holds 1,208 rows. As published in machine-readable form: `datasets/interaction_clean.csv` of the Zenodo snapshot 10.5281/zenodo.19605631 (CC BY 4.0, Ben Hicham et al., arXiv 2604.16123), read 2026-12-01: 1,208 rows x 5 (polymer_smiles, solvent_smiles, T_K, volume_fraction, chi), 38 polymers, 149 solvents, 719 pairs, chi from -0.92 to 4.4, volume fraction 0 in 100 rows; one polymer (polystyrene) holds 202 rows. The SI's Reference column is dropped there. Aoki et al., Macromolecules 2023 (doi 10.1021/acs.macromol.2c02600), published the same handbook table earlier as `sample_data/data_Chi.csv` on GitHub yoshida-lab/MTL_ChiParameter (1,190 rows, 766 pairs, temperature but no volume fraction; README: "extracted from the supplementary table of Orwoll and Arnold, Physical Properties of Polymers Handbook").
- Use case: a formulation or process chemist screens solvents for a polymer (or polymers for a solvent) before measuring miscibility; arXiv 2604.16123 Section 2.2: "practically important task because miscibility strongly influences formulation, processing, and polymer product design"; no actor named, fit approximate (chi depends on the measuring method and the concentration). Collection: `Samples: Unknown` (fixed properties of a pair; the SI's Reference column could date each value by its paper, not read), `Entities: Recur` (a pair at several temperatures and volume fractions); type `Experimental Results` (a closed compilation of literature measurements, not a growing database).
- Split: leaf [L-EXP.kind] because [EXP.meets] the use case meets a polymer (or a solvent) the data does not contain, and [EXP.kind-key] the polymer SMILES keys it; open: polymer, solvent or pair as the group (38 polymers is few for the enough-groups check; a pair split [L-EXP.item] is the fallback), and how 2604.16123 split it (its code runs a shuffled KFold unless a group flag is set; the paper does not say).
- Siblings and duplicates: `polymer_gas_solubility_rhnet` (`TBD -> Yes`, 2; gas sorption in polymers, another quantity), `polymer_properties_kuenneth`, `bicerano_polymer_tg` (`TBD -> 2nd Tier`, 1), `drug_solubility_binary_solvent_mixtures`; no record holds chi (grep chi, Flory, Orwoll, Nistane, MTL_ChiParameter, PolySolv). Not in the open draft PRs' records. External collections: the TFM benchmark of arXiv 2604.16123 (task PolySolv).
- Better data: Nistane, Chen, Lee, Lively and Ramprasad, "Estimation of the Flory-Huggins interaction parameter of polymer-solvent mixtures using machine learning", MRS Communications 2022 (doi 10.1557/s43579-022-00237-x): "1586 data points corresponding to 58 polymers and 140 solvents, within a temperature range of 273-526 K", "collected from literature sources and online databases"; "The compiled chi dataset has been made available in the Supplemental Information" (not opened). The Aoki 2023 file is the same handbook table (a version, PROV-6), not better data.
- Papers and pages: Liao et al. 2025 (the PolySolv table; D-MPNN-TC, R2 0.93 +/- 0.03 per 2604.16123's Table 2); Ben Hicham, Rittig, Grohe and Mitsos, arXiv 2604.16123 (TFMs on PolySolv, ten folds); Aoki et al. 2023; Nistane et al. 2022.
- Metric: R2, the one criterion 2604.16123 ranks PolySolv by (Table 2: "polymer and PolySolv tasks are evaluated by R2"), mean over ten folds; Liao et al.'s own metrics not read (chemRxiv and ACS pages returned 403); R2 orders models like RMSE within a fold, so `rmse` serves the same goal (MET-1, MET-5); inputs none.
- Risks for /add-dataset: two SMILES columns need a featurisation (special features, molecules.md); values of one pair at several temperatures and fractions must stay together (SPLIT-24); a few polymers dominate (polystyrene 202 rows); chi from different methods and concentrations of one pair may disagree (the noise floor); the SI PDF is the primary table, the Zenodo CSV a third party's extraction (PROV-1), compare it with the SI and with Aoki's file.
- Priority: gap 0 (chemistry & material science and regression are not thin), use case 0 (no actor named), source + (handbook, paper SI and a CC BY extraction), shape 0 (1,208 rows of 719 pairs, four inputs), risk - (better data found: Nistane 2022, 58 polymers).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- PolySolv: Flory-Huggins chi parameters (Mark & Mark 2007; Liao et al. 2025): Flory-Huggins interaction parameter chi of polymer-solvent pairs; regression; 1,208 values, 38 polymers x 150 solvents; access: unknown (source link not located); the paper's use: arXiv:2604.16123 chemical-engineering task; R2; related records: `polymer_gas_solubility_rhnet` (TBD -> Yes (related polymer-solvent property only)); remarks: Pair data (polymer x solvent): grouped split needed; compiled from the Physical Properties of Polymers Handbook.
