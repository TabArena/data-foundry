---
unique_name: calisol23_electrolyte_ionic_conductivity
name: CALiSol-23 (Li-ion liquid electrolyte conductivity)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2024'
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/Pele0599/CALiSol-23
- https://doi.org/10.1038/s41597-024-03575-8
- https://data.dtu.dk/collections/CALiSol-23_Experimental_electrolyte_conductivity_data_for_various_Li-salts_and_solvent_combinations/6929599
- https://data.dtu.dk/articles/dataset/CALiSol-23/24559960
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 13,825 measured conductivities of lithium-salt liquid electrolytes from 27 articles, with salt, 38 solvent fractions, concentration and temperature, a documented Scientific Data release and a direct screening use.
- Source: de Blasio, Elsborg, Vegge, Flores, Bhowmik (DTU Energy), "CALiSol-23: Experimental electrolyte conductivity data for various Li-salts and solvent combinations", Scientific Data 11 (2024), doi 10.1038/s41597-024-03575-8; data on DTU Data (figshare 24559960, posted Nov 2023), CC BY 4.0, scripts MIT; the GitHub repo Pele0599/CALiSol-23 (the start link) holds the same CSV plus a SMILES file and a notebook. As published (preview 2026-12-01: 13,825 rows): `doi`, `k` (conductivity, mS/cm, 0-38.1), `T` (K, 194-477), `c` (0-4.0) with `c units` (mol/kg or mol/L), `salt` (14 Li salts), `solvent ratio type` (molar, volume or weight), 38 solvent fraction columns that sum to 1.
- Use case: an electrolyte researcher screens candidate formulations (salt, solvent mix, concentration) for conductivity at the operating temperature before mixing and measuring them; the paper envisions model predictions replacing most experiments, with testing "reserved for only a few promising electrolyte candidates"; fit direct for the property, approximate for the actor (the scientific community); collection `Samples: Over Time` (measurements of 27 articles published 1991-2019, by the reference list), `Time: Dated` (each row's `doi` dates it by its article), `Entities: Recur` (one formulation measured over temperatures and concentrations); type `Experimental Results` (a one-off literature compilation, not a growing database, SPLIT-34 rule 4).
- Split: leaf [L-EXP.item] because [EXP.meets] a new formulation of the salts and solvents the data contains and [EXP.repeated] each salt-solvent system is measured at many temperatures and concentrations; open: whether the use case is a solvent combination the data does not contain ([L-EXP.kind], a key from the solvent fractions), or another laboratory ([PLACE.several], the 27 articles as groups, the measurement setup differs per article).
- Siblings and duplicates: `solid_polymer_electrolyte_ionic_conductivity` (`TBD -> Yes`, polymer electrolytes, another material class), `ilthermo_ionic_liquid_mixture_viscosity` and `nist_binary_liquid_mixture_viscosity` (mixture properties): no duplicate (PROV-4). External collections: none found (CheMixHub carries ionic liquids and polymer electrolytes, not CALiSol).
- Better data: none confirmed. Kumar, Vu, Ma, Amanchukwu, "Electrolytomics" (ChemRxiv, April 2024, https://chemrxiv.org/engage/chemrxiv/article-details/662741c921291e5d1d6f0b3b) claims "the largest small molecule experimental liquid electrolyte ionic conductivity data set"; its size and release could not be read (403), a lead for the curator.
- Papers and pages: the Sci Data descriptor; users: "Chemical Foundation Model Guided Design of High Ionic Conductivity Electrolyte Formulations" (arXiv 2503.14878, CALiSol-23 its largest source), "Geometric Mixture Models for Electrolyte Conductivity Prediction" (arXiv 2510.15403, 13,269 samples after filtering).
- Metric: none found (the descriptor's Technical Validation checks consistency across sources with plots and reports no model or metric; the two users above not read for a metric), so the fallback `rmse`; whether on `k` or on log conductivity is open (MET-1, MET-11).
- Risks for /add-dataset: group repeats of one formulation (curves over T and c) on one side; mixed units (mol/kg against mol/L; molar, volume and weight ratios: convert, the repo's code converts to molar ratios); values digitised from article figures (precision, near-duplicates across articles); article-level offsets in measurement (a place-like group); `doi` is an identifier, not a feature.
- Priority: gap 0 (chemistry and regression not thin), use case + (the source names the screening decision), source + (Sci Data descriptor, institutional repository), shape + (13,825 rows, categorical and numeric mix, grouped structure), risk - (formulation groups and unit mixing to resolve).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- CALiSol-23 (Li-ion liquid electrolyte conductivity): note group: 'Forward prediction / optimization - Li-ion conductivity'; ionic conductivity of liquid electrolytes from solvent/salt composition, concentration and temperature (from the dataset's name; the README gives no details); regression; access: open repository, no licence shown; the paper's use: listed in the curator's note (no paper use); related records: `solid_polymer_electrolyte_ionic_conductivity` (TBD -> Yes (related: solid polymer electrolytes, not liquid)); remarks: Files 'CALiSol-23 Dataset.csv' and 'calisolsmile.csv' (SMILES); size and paper not stated on the repository page; no licence = redistribution unclear.
