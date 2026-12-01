---
unique_name: polaris_clearance_microsome_az
name: 'Polaris clearance-microsome-az: TDC Clearance_Microsome_AZ / Polaris ppbr-az: TDC PPBR_AZ plasma protein binding rate'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- Non-IID (Grouped)
original_source: Company
year: '2016'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://tdcommons.ai/single_pred_tasks/adme/
- https://doi.org/10.6019/CHEMBL3301361
- https://tdcommons.ai/benchmark/admet_group/overview
- https://arxiv.org/abs/2604.16123
- https://arxiv.org/abs/2609.38744
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: two AstraZeneca in-house DMPK endpoints (microsomal intrinsic clearance, 1,102 compounds; human plasma protein binding, 1,614) of one ChEMBL deposition, SMILES only, with a ready benchmark; the closer and larger Biogen set already has a record.
- Source: AstraZeneca, "Experimental in vitro Dmpk and physicochemical data on a set of publicly disclosed compounds", ChEMBL deposition CHEMBL3301361 (doi 10.6019/chembl3301361; TDC dates it 2016); the microsome assay paper is Di, Li et al., Eur J Med Chem 57:441 (2012). As published by TDC (tdcommons.ai/single_pred_tasks/adme, read 2026-12-01): `Clearance_Microsome_AZ` "1,102 drugs" ("contains clearance measures from two experiments types, hepatocyte and microsomes", split by assay type), `PPBR_AZ` "1,614 drugs" (human assays by default; "assay across five species"). Polaris republishes both as `tdc-clearance-microsome-az` and `tdc-ppbr-az`-type datasets (Polaris Hub, not re-read; the exact Polaris names and row counts are not stated in the two papers that use them, arXiv 2604.16123 and 2609.38744).
- Use case: a DMPK scientist ranking project compounds by metabolic stability or free fraction before an in-vitro or in-vivo slot (as the sibling `hepatocyte_clearance_astrazeneca`); the source names the purpose, not an actor; fit approximate; collection: compounds measured in one company's labs over years, no date published (`Samples: Unknown`), one value per compound and endpoint, target exists with the features; type `Experimental Results` (a one-off deposit).
- Split: leaf L-EXP.random (EXP.meets: a new compound of the kind the data contains; EXP.repeated: no) with the scaffold grouping of SPLIT-31, because the benchmark (TDC, Polaris) holds out structurally distant drugs; open: Polaris's own split per task (not read), the compounds shared across the two endpoints.
- Siblings and duplicates: `hepatocyte_clearance_astrazeneca` (same deposition, hepatocyte clearance, `TBD -> Yes`, a distinct task, PROV-7), `astrazeneca_chembl_logd74` and `tdc_lipophilicity_astrazeneca` (same deposition, logD), `biogen_adme` (single-lab ADME set with human liver microsomal clearance and plasma protein binding, `TBD -> Yes`); no overlap with the draft PRs' records. This record bundles two tasks: the curator may split the PPBR task into its own record. External collections: TDC ADMET Benchmark Group, Polaris Hub, the two papers' suites (30 MoleculeACE and 28 Polaris tasks).
- Better data: `biogen_adme` (Fang et al., J Chem Inf Model 2023, 3,521 compounds, human liver microsomal clearance and human plasma protein binding, the same endpoints from one lab, newer and larger; existing record, not new).
- Papers and pages: AstraZeneca/ChEMBL deposition; Di et al. 2012; TDC page; arXiv 2604.16123 (Ben Hicham et al.) and 2609.38744 (Lee et al.) as users, with the Polaris-provided splits and metrics.
- Metric: the TDC ADMET Benchmark Group ranks Clearance_Microsome_AZ by Spearman and PPBR_AZ by MAE (tdcommons.ai/benchmark/admet_group/overview, as read for the sibling; not re-read for this record), deliberate per task; the two papers use the Polaris metrics; inputs none (MET-1, MET-5).
- Risks for /add-dataset: the microsome and hepatocyte values sit in one deposit, so the row set and assay type must be pinned (MET-2, PROV-15); clearance and PPBR are censored at assay limits and skewed (MET-3); PPBR rows come from five species in the deposit; features are the SMILES only (RDKit descriptors or fingerprints are the build's choice, as for `apistox`); the two tasks share compounds (group).
- Priority: gap -, use case + (DMPK ranking, approximate), source + (company deposition), shape - (SMILES only, about 1,100 to 1,600 rows); risk -1 (better data found: biogen_adme).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- Polaris clearance-microsome-az: TDC Clearance_Microsome_AZ: regression (Spearman); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `hepatocyte_clearance_astrazeneca` (TBD -> Yes (record names the microsome variant a sibling task with no record)); remarks: SMILES only.
- Polaris ppbr-az: TDC PPBR_AZ plasma protein binding rate: regression (MAE); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `hepatocyte_clearance_astrazeneca` (TBD -> Yes (related: same AstraZeneca ChEMBL deposition; no PPBR record)); remarks: SMILES only.
