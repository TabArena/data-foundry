---
unique_name: polaris_pgp_broccatelli
name: 'Polaris pgp-broccatelli: TDC Pgp_Broccatelli P-glycoprotein inhibition'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- Non-IID (Grouped)
original_source: Other
year: '2011'
collection_period: Unknown
domain: chemistry & material science
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://tdcommons.ai/single_pred_tasks/adme/
- https://doi.org/10.1021/jm101421d
- https://arxiv.org/abs/2604.16123
- https://arxiv.org/abs/2609.38744
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: a 2011 literature compilation of P-glycoprotein inhibitors and non-inhibitors (1,212 compounds in TDC), SMILES only, a real ADME screening task but small, old and without a decision actor in the source.
- Source: Broccatelli et al., "A Novel Approach for Predicting P-Glycoprotein (ABCB1) Inhibition Using Molecular Interaction Fields", J Med Chem 2011 (doi 10.1021/jm101421d, checked on Crossref); the compounds are gathered from the literature (a later study counts "1275 compounds from more than 60 literature references" in the Broccatelli collection; TDC serves 1,212, tdcommons.ai/single_pred_tasks/adme, read 2026-12-01). Columns as TDC: a SMILES, an inhibitor yes/no label.
- Use case: a medicinal chemist flagging a candidate that inhibits P-gp (drug-drug interaction, absorption) before synthesis or an in-vitro assay; no actor named by the source; fit approximate; collection: measurements of many labs over many years, merged, no date per compound (`Samples: Unknown`), label known with the features; type `Experimental Results` (a closed compilation).
- Split: leaf L-EXP.random with the scaffold grouping of SPLIT-31 (a new compound of the kinds the data contains; one row per compound), as TDC's scaffold split; open: which of the two splits (random or scaffold) the build keeps and the Polaris split, not read; whether compounds from the same literature source cluster by series.
- Siblings and duplicates: no P-gp record exists (grep `p-glycoprotein`, `Broccatelli`, `Pgp` over `curation/records/` and the draft PR records, 2026-12-01); the other ADME sets (`biogen_adme` has MDR1-MDCK efflux, a different readout; `tdc_cyp3a4_veith`, `tdc_bbb_martins`, `tdc_ames`) hold other endpoints. External collections: TDC ADMET Benchmark Group, Polaris Hub, the two papers' 28-task Polaris suite.
- Better data: none found (a quick search for larger public P-gp inhibitor sets gave a 2,512-compound multiclass collection of Molecules 2019 and a 2,548-compound Broccatelli plus Chen merge, both built on this literature; PharmaBench 2024 not checked for a P-gp endpoint; none is a clear, newer and larger measurement of the same label).
- Papers and pages: Broccatelli et al. 2011; TDC page; arXiv 2604.16123 and 2609.38744 (users, Polaris splits and metrics).
- Metric: the Polaris benchmark scores ROC-AUC (extraction note); the TDC page does not state a metric; one deliberate criterion per benchmark; inputs none (MET-1, MET-5).
- Risks for /add-dataset: a compilation across labs and assay types (cell and ATPase assays) makes the label noisy and source-dependent (PROV-15); features are the SMILES only (RDKit descriptors or fingerprints are the build's choice, as for `apistox`); the class balance and duplicate structures; the 1,212 against 1,275 compound counts to be reconciled.
- Priority: gap -, use case + (approximate), source + (peer-reviewed compilation), shape - (SMILES only, about 1,200 rows); risk -1 (old, 2011).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- Polaris pgp-broccatelli: TDC Pgp_Broccatelli P-glycoprotein inhibition: binary (ROC-AUC); molecule (SMILES) input; size per Polaris dataset (not given in the papers except where noted); access: open (Polaris Hub may need a free account); the paper's use: used in arXiv:2604.16123 and arXiv:2609.38744 (Polaris suite, 28 tasks; Polaris-provided splits and metrics); remarks: SMILES only.
