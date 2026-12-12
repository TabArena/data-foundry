---
unique_name: nistane_flory_huggins_chi
name: Experimental Flory-Huggins chi parameters (Nistane et al. 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
original_source: Other
year: '2022'
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1557/s43579-022-00237-x
- https://static-content.springer.com/esm/art%3A10.1557%2Fs43579-022-00237-x/MediaObjects/43579_2022_237_MOESM1_ESM.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 1,586 measured Flory-Huggins chi values of 881 polymer-solvent pairs (58 polymers, 140 solvents) at 273-526 K with both SMILES and a reference per row; the larger and earlier form of the handbook table that `polysolv_flory_huggins_chi` holds (1,096 of its rows come from the same Orwoll and Arnold chapter), with three inputs (two structures and a temperature).
- Source: Nistane, Chen, Lee, Lively and Ramprasad (Georgia Tech), "Estimation of the Flory-Huggins interaction parameter of polymer-solvent mixtures using machine learning", MRS Communications (online 2022-09-14; doi 10.1557/s43579-022-00237-x; main text paywalled, not read; supported by ExxonMobil per the SI): "1586 data points corresponding to 58 polymers and 140 solvents, within a temperature range of 273-526 K" (per the parent record). As published (ESM 1 CSV read 2026-12-01): 1,586 rows x Polymer, Polymer SMILES, Solvent, Solvent SMILES, chi, temperature, Reference Source; references: 1,096 rows doi 10.1007/978-0-387-69002-5_14 (Orwoll and Arnold, Physical Properties of Polymers Handbook, 2007), 317 the Polymer Handbook (4th ed., 2004), 135 doi 10.1016/0032-3861(80)90035-X, 23 polymerdatabase.com, 4 PPPDB, and 11 single articles. ESM 2 (PDF) describes a GPR model, a one-held-out-polymer (and solvent) analysis, and a production model on 1,600 points.
- Use case: a polymer or membrane chemist screens solvents for a polymer (or polymers for a solvent) by predicted miscibility before measuring; no actor named; fit approximate (chi depends on method and concentration, which the file does not carry); collection: literature and handbook values compiled once, no year per row, `Samples: Unknown`; a pair at several temperatures, a polymer with many solvents, `Entities: Recur`; type Experimental Results (a closed compilation, as the sibling `polysolv_flory_huggins_chi`).
- Split: [EXP.meets] a polymer the data does not contain → [EXP.kind-key] yes, the polymer SMILES → leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the polymer); the source's SI does the same ("the polymer (or solvent) group shuffle split"); open: polymer, solvent or pair as the group (58 polymers is few for the enough-groups check).
- Siblings and duplicates: `polysolv_flory_huggins_chi` (2nd Tier, 1; the record this was found for): 1,208 rows re-extracted in 2025 from the same Orwoll and Arnold table, so most of this table's handbook rows are the same measurements; a version question for the curator (PROV-6), one of the two should enter. No other record (grep Nistane, s43579, Flory).
- Better data: found as better data for `polysolv_flory_huggins_chi` (no further search round).
- Papers and pages: Nistane et al. 2022; Aoki et al., Macromolecules 2023 and Liao et al., ACS Eng Au 2025 (the handbook table, per the sibling).
- Metric: RMSE in the SI ("the prediction RMSE (Root Mean Square Error) was noted"; "average CV test RMSE"); the main text's metrics not read; so `rmse`, which is also the fallback (MET-1, MET-5); inputs none.
- Risks for /add-dataset: overlap with `polysolv_flory_huggins_chi` (PROV-6); exact duplicate rows across references to check (LEAK-19); no volume fraction column, so values at different concentrations collapse onto one pair and temperature; SI licence not stated (Springer ESM).
- Priority: gap 0, use case 0 (no actor), source + (paper and SI table), shape + (1,586 rows, 881 pairs, grouped), risk - (most rows shared with the sibling's table).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `polysolv_flory_huggins_chi`: 1,586 data points, 58 polymers and 140 solvents, 273-526 K, in the article's supplement.
