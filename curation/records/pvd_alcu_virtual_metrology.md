---
unique_name: pvd_alcu_virtual_metrology
name: PVD AlCu metal layer APC/SPC virtual metrology (thickness and sheet resistance at 17 wafer points)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2025'
collection_period: 2021-07 to 2025-05
domain: industry & manufacturing
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.5281/zenodo.23442538
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_pvd_alcu_apc_spc_metrology
- https://zenodo.org/records/23442538
- https://ojs.aaai.org/index.php/AAAI/article/view/35219
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 4: real virtual metrology from Infineon's PVD tools, 5,208 wafers dated July 2021 to May 2025 on 16 chambers of 6 machines, 114 process summaries and measured layer thickness and sheet resistance at 17 wafer points; `Yes` holds for one target (the source offers "single-output and multi-output regression"; `mean_thickness` is published), while the 34-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: A. Mević (University of Sarajevo), A. Laber (Infineon Technologies Austria), S. Krivić, "Advanced Process Control and Statistical Process Control Data for Thickness Prediction of AlCu and WTi Metal Layer in Semiconductor Manufacturing", Zenodo: v1 15 Aug 2025 (record 16881338, anonymised `Sensor_i` names), v2 17 Oct 2026 (record 23442538, descriptive names, extended AlCu), CC BY 4.0. As published: one CSV of 5,208 wafers x 178 columns: ids and times (`bat_id`, `wafer_id`, `lot`, batch and run start and end), `equipment` (16), `machine` (6), `slot`, `stable_state`, APC summaries (mean, moving range, SD, range, median, min, max of power, voltage, pressure, temperature, lifetimes, times), SPC outputs: thickness `RAW_VALUE_t_1..17`, sheet resistance `RAW_VALUE_r_1..17`, resistivity `RAW_VALUE_1..17` (their product), wafer means and Good/Bad labels (335 bad). "The data originate from equipment testing activities"; APC values are scaled by random factors per variable for confidentiality. Preview of the file read 2026-12-02.
- Use case: the fab predicts each wafer's layer thickness from the tool's process data so that only a sample of wafers goes to metrology (virtual metrology, the source's stated use); fit direct, though the rows come from equipment testing rather than production. Collection: wafers processed one after another, `runstart` dated 2021-07-31 to 2025-05-31; metrology after deposition at an unstated delay; chambers recur; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] wafers after the data and the run start dates them; open: whether a new chamber is the use case instead (Place step, `equipment` is the key), and whether lots of up to 3 wafers need grouping.
- Siblings and duplicates: `phm_2016_cmp_virtual_metrology` (`TBD -> Yes`, CMP removal rate, PHM 2016: another process and source, PROV-7); `semiconductor_virtual_metrology_production` (`No`, not released); `secom_semiconductor_yield` (`TBD -> Yes`, pass/fail yield, anonymous). The WTi table of the same Zenodo record is a sibling cut (another layer, v1 only). External collections: ScoringBench (multivariate).
- Better data: none found (Zenodo and the records' semiconductor VM candidates; public PVD VM data are rare).
- Papers and pages: the Zenodo record; Mević, "Human Interpretable Virtual Metrology in the Semiconductor Manufacturing", AAAI 2025 doctoral consortium (https://ojs.aaai.org/index.php/AAAI/article/view/35219), and a CEUR-WS paper on multi-output variable selection (ProjSe) with data from "16 chambers of six PVD machines".
- Metric: none found as one ranked criterion (Zenodo description, the AAAI abstract); fallback `rmse` on the chosen target.
- Risks for /add-dataset: the target choice (mean thickness, one point, or multi-target as 2nd Tier); resistivity, wafer means and quality labels are functions of the targets and leave the features; anonymising scale factors (relationships between summaries may not hold); `stable_state` and the times `TIME_POST_PROCESS_X` to check for post-process information (LEAK); equipment-test rows may not represent production (`Not Representative`).
- Priority: gap 0 (industry & manufacturing 14), use case + (virtual metrology named by the source), source + (Infineon co-author, documented release, papers), shape + (5,208 wafers, 114 features, dated, chambers), risk 0; multi-target form excluded by precedent.

Candidate from the `multitarget_datasets` collection (folder `dataset_pvd_alcu_apc_spc_metrology`, family `tabular`, source `zenodo:23442538`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 5208 rows, 114 features, 34 targets (RAW_VALUE_t_1, RAW_VALUE_t_2, RAW_VALUE_t_3, RAW_VALUE_t_4, RAW_VALUE_t_5, RAW_VALUE_t_6, RAW_VALUE_t_7, RAW_VALUE_t_8 ...); licence: CC BY 4.0.
