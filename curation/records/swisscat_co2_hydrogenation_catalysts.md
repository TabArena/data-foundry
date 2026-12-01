---
unique_name: swisscat_co2_hydrogenation_catalysts
name: Swiss Cat+ CO2 hydrogenation high-throughput catalyst data (Zenodo 8314734)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Entities: Recur'
- Tiny Data
- Multi-target
original_source: Other
year: '2023'
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/records/8314734
- https://doi.org/10.1016/j.checat.2023.100888
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 143 real CO2-hydrogenation catalysts (composition in, conversion and selectivities out) from a Bayesian-optimisation campaign of ETH's Swiss Cat+ platform; a genuine catalyst-screening task, but tiny and chosen by the optimiser rather than drawn at random.
- Source: Zenodo 10.5281/zenodo.8314734 (2023-09-04, CC BY 4.0), ETH Zurich (Ramirez, Lam, Hou, Copéret, Laveille) and Atinary; paper Ramirez et al., "Accelerated exploration of heterogeneous CO2 hydrogenation catalysts by Bayesian-optimized high-throughput and automated experimentation", Chem Catalysis 4:100888 (2024), doi 10.1016/j.checat.2023.100888 (not opened; citation from search). As published: "synthesis of 144 heterogeneous catalysts with a Chemspeed unit (6 generations of 24)" (G1-G5 and G2NC), tested in Avantium fixed-bed units; raw xlsx per unit, processed files, and merged CSVs. Previewed: `A1_AllGen_275CDataProcessed_Merged.csv` has 143 rows x 29 columns (Generation, barcode, Support, total and per-metal loadings of Fe, In, Ce, Co, Cu, Zn, K, Cost, Merit, CO2 conversion, MeOH/CH4/CO/C2-C4 selectivity, formation rates per product); `A1_AllGen_AllDataProcessed_Merged.csv` has 545 rows (the same catalysts at several test conditions).
- Use case: a catalysis chemist (or the optimiser) predicts a candidate composition's CO2 conversion and methanol selectivity before synthesising it, to choose the next batch; the source's campaign does exactly this, with four objectives (conversion, MeOH selectivity, CH4 selectivity, metal cost; from the paper's summary). Fit direct; collection: designed runs ordered by generation (each generation chosen from the earlier ones), no calendar date in the merged files (`Time: Inferred` from the generation), each catalyst tested at several conditions; type Experimental Results.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the item) because the use case meets a new catalyst of the kinds tested [EXP.meets] and each catalyst has several rows over conditions [EXP.repeated]; open: whether the use case is the optimiser's next generation (later samples, [EXP.meets] → Order and windows step on `Generation`, five or six windows of 24 catalysts).
- Siblings and duplicates: none (grep swiss cat, hydrogenation, methanol, 8314734); external collections: none found.
- Better data: https://zenodo.org/record/6475435 (Suvarna, Araújo and Pérez-Ramírez, ETH Zurich, 2022, CC BY 4.0): 1,425 literature data points (file name says 1,234) on Cu-, Pd-, In2O3- and ZnO-ZrO2-based catalysts with 12 descriptors, target methanol space-time yield; larger and broader, but a literature compilation with mixed test conditions; no record yet. TheMeCat (Scientific Data 2026, doi 10.1038/s41597-025-06482-8, Zenodo 17085762) is a second literature compilation (size not checked).
- Papers and pages: Ramirez et al. 2024 (above); ETH Research Collection handle 20.500.11850/665732.
- Metric: none found (Zenodo page, the paper's abstract and summaries; the campaign ranks by a multi-objective merit, not a prediction score), so the fallback `rmse` per target (MET-8).
- Risks for /add-dataset: `Merit` and the formation rates are computed from the targets (drop, LEAK-10); several targets, one to choose (MET-1); the optimiser's choices make later generations cluster near good regions (`Selection Bias`); 143 catalysts (TP-5 for a grouped split); which test conditions to keep (275 °C file or all conditions with the condition as a feature).
- Priority: gap 0 (chemistry and regression not thin), use case + (the source's own screening loop), source + (paper and Zenodo), shape 0 (143 catalysts), risk - (better data found: the 1,425-point literature set).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- Swiss Cat+ CO2 hydrogenation high-throughput catalyst data (Zenodo 8314734): note group: 'CO2 Hydrogenation'; CO2 conversion / selectivity / rates of 144 heterogeneous catalysts (6 generations of 24, Bayesian-optimisation campaign) in fixed-bed units; regression; access: open (CC BY 4.0); the paper's use: listed in the curator's note (no paper use); remarks: About 4.5 GB incl. raw test data; 144 catalysts chosen by BO (not random); multiple test conditions per catalyst.
