---
unique_name: polaris_pkis2_kinase_inhibition
name: 'Polaris pkis2-egfr-wt-reg-v2: PKIS2 kinase inhibitor set: EGFR wild-type activity / Polaris pkis2-kit-wt-cls-v2: PKIS2: KIT wild-type active yes/no / Polaris pkis2-kit-wt-reg-v2: PKIS2: KIT wild-type activity'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- Tiny Data
- Multi-target
- 'Samples: Unknown'
- Non-IID (Grouped)
original_source: Other
year: '2017'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://polarishub.io/
- https://polaris-hub.vercel.app/datasets/polaris/drewry2017-pkis2-subset-v2
- https://pubmed.ncbi.nlm.nih.gov/28767711/
- https://arxiv.org/abs/2604.16123
- https://arxiv.org/abs/2609.38744
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 640 kinase inhibitors measured by one group at one dose for five kinases (Polaris `drewry2017-pkis2-subset-v2`), with benchmarks for EGFR, KIT, RET, LOK, SLK; a clean single-assay set but tiny, heavily clustered and SMILES only.
- Source: Drewry et al., "Kinase inhibitor selectivity profiling of PKIS2" (PLOS ONE 12(8):e0181585, 2017; PubMed 28767711), the 645-compound PKIS2 set of GSK, Takeda and Pfizer inhibitors; Polaris `polaris/drewry2017-pkis2-subset-v2` (CC-BY-4.0, certified, created 2024-07-10; page read 2026-12-01): 640 datapoints, five readouts (EGFR, KIT, RET, LOK, SLK) as "percentage of inhibition", "carried out by one group under a consistent set of conditions"; "highly clustered with the largest cluster containing 50 compounds". Derived benchmarks include `pkis2-ret-wt-cls-v2`, `pkis2-ret-wt-reg-v2`, `pkis2-lok-slk-cls-v2` (2024-07-15); the record names also `pkis2-egfr-wt-reg-v2`, `pkis2-kit-wt-cls-v2`, `pkis2-kit-wt-reg-v2`, whose pages were not read.
- Use case: a medicinal chemist choosing which new inhibitor chemotypes to test on a kinase; the source states a kinome-selectivity profiling aim, not a prediction decision; fit approximate; collection: one profiling campaign with all compounds measured in one assay (`Samples: One Moment` is plausible but the date is not stated, so `Samples: Unknown`), % inhibition at one concentration; type `Experimental Results`.
- Split: leaf L-EXP.kind (EXP.meets: a chemical series the data does not contain; EXP.kind-key: scaffold or cluster computed from the structures, SPLIT-31), grouped; open: the Polaris splits (not read), whether the five kinases are one multi-target task or separate ones, the enough-groups check on 640 compounds with large clusters.
- Siblings and duplicates: `chembl36_kinase_bioactivity` (ChEMBL 36 human kinase pIC50 and similar, a different readout and scale, `TBD -> Yes`; no PKIS2 record exists, grep `PKIS`, `Drewry`, `Polaris` over the records and draft PR records, 2026-12-01), `instadeep_kinase_classification_challenge`. External collections: Polaris Hub, the two papers' 28-task Polaris suite.
- Better data: none found as the same task; `chembl36_kinase_bioactivity` (existing record) is far larger and newer but holds curated potency values across kinases, a different quantity from single-dose % inhibition; a curator call, not counted as a hit.
- Papers and pages: Drewry et al. 2017; Polaris dataset page; arXiv 2604.16123, 2609.38744 (users).
- Metric: the Polaris benchmarks score MSE for the regression ones and PR-AUC for the classification ones (extraction note, Polaris pages not read for the metric); a deliberate per-benchmark criterion; inputs none (MET-1, MET-5, MET-6: the "active" threshold of the classification variants is Polaris's, not read).
- Risks for /add-dataset: 640 rows is near the floor and the clusters make a grouped fold small (`Too Small` check, TP-5); % inhibition at one dose, with censoring at 0 and 100; the active/inactive cut of the classification variants (MET-6) and five targets on the same compounds (one group); features are the SMILES only (RDKit descriptors or fingerprints are the build's choice, as for `apistox`).
- Priority: gap -, use case -, source + (a documented profiling set), shape - (640 rows, SMILES only); risk none beyond shape.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- Polaris pkis2-egfr-wt-reg-v2: PKIS2 kinase inhibitor set: EGFR wild-type activity: regression (MSE); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `chembl36_kinase_bioactivity` (TBD -> Yes (related kinase bioactivity; no PKIS2 record)); remarks: SMILES only.
- Polaris pkis2-kit-wt-cls-v2: PKIS2: KIT wild-type active yes/no: binary (PR-AUC); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `chembl36_kinase_bioactivity` (TBD -> Yes (related only)); remarks: SMILES only.
- Polaris pkis2-kit-wt-reg-v2: PKIS2: KIT wild-type activity: regression (MSE); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `chembl36_kinase_bioactivity` (TBD -> Yes (related only)); remarks: SMILES only.
- Polaris pkis2-ret-wt-cls-v2: PKIS2: RET wild-type active yes/no: binary (PR-AUC); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `chembl36_kinase_bioactivity` (TBD -> Yes (related only)); remarks: SMILES only.
- Polaris pkis2-ret-wt-reg-v2: PKIS2: RET wild-type activity: regression (MSE); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); related records: `chembl36_kinase_bioactivity` (TBD -> Yes (related only)); remarks: SMILES only.
