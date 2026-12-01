---
unique_name: rtlogd_chembl_logd74_time_split
name: 'RTlogD logD7.4 data: DB29-data and T-data (Wang et al., J Cheminform 2023)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.32568
original_source: Github
year: '2023'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
source_links:
- https://doi.org/10.1186/s13321-023-00754-4
- https://github.com/WangYitian123/RTlogD
- https://github.com/WangYitian123/RTlogD/tree/main/original_data
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10478446/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 21,881 logD7.4 values (19,128 from ChEMBL 29, 2,753 added by ChEMBL 32), checked by hand and deduplicated by the RTlogD authors, as SMILES and logD in two CSV files; five times the AstraZeneca deposit, with a later era built in.
- Source: Wang et al., "LogD7.4 prediction enhanced by transferring knowledge from chromatographic retention time, microscopic pKa and logP", J Cheminform 15 (2023-09-05), doi 10.1186/s13321-023-00754-4; data in github.com/WangYitian123/RTlogD (`original_data/DB29-data.csv`, 19,128 rows `smiles,logD`; `T-data_predictions(chembl32_logD).csv`, 2,753 rows with `standard_value` and the paper's model predictions as further columns; both previewed). Methods, "DB29-data": ChEMBL 29 logD values from shake-flask, chromatographic and potentiometric methods; "Records with pH values outside the range of 7.2–7.6 were removed"; replicates averaged when they agree, else dropped; "a logD7.4 modeling data set with 19,128 compounds was obtained". "T-data": ChEMBL 32 under the same protocol, "2753 newly added logD7.4 data". The repository has no licence file (EV-4: no reason).
- Use case: a medicinal chemist estimates a compound's logD7.4 before making it ("crucial for successful drug discovery and design", abstract); the paper names the field, not an actor or a decision, so the use case is ours to state; fit direct for that screen. Collection: compounds enter ChEMBL from publications over decades; the release keeps only the era (in ChEMBL 29, or added by 32), and ChEMBL dates each compound's documents by its structure; logD is a fixed property of the compound, so no target delay; type Expanding Science Catalogue (a cut of a bioactivity database's releases).
- Split: leaf [L-CAT.entry-date] (Temporal · entry date) because [CAT.next-items] yes (the source's own external test is the compounds ChEMBL added after release 29, for new drug candidates) and [CAT.entry-date] yes in part (the two eras ship; a first-document year per compound would be rebuilt from ChEMBL by structure); open: [CAT.arrival] (whether a forward split leaves clearly fewer close neighbours than a random draw; ChEMBL adds compounds in paper series, as qsar_tid_11) and [CAT.windows] (the two eras give one window, three need ChEMBL's document years); otherwise [L-FAMILY.key] (the scaffold, the split the paper used for its multitask training).
- Siblings and duplicates: `astrazeneca_chembl_logd74` (`Yes`, 4,200 AstraZeneca shake-flask values deposited in ChEMBL 20, MoleculeNet's Lipophilicity) is very likely contained in DB29-data (not checked by structure); the repository also ships it as `original_data/Lipo_logD.csv`, the paper's benchmark. Another source (a ChEMBL compilation), so no duplicate (PROV-4), but the two should not both ship with the overlap left in; `tdc_lipophilicity_astrazeneca` is `No` (`Duplicate`). External collections: arXiv 2611.32568 (the Zotero item, item 49) uses T-data as an external test for Lipophilicity-trained models.
- Better data: this record is itself larger data for the task of `astrazeneca_chembl_logd74`; nothing larger found for logD7.4 (quick look: the paper's comparison sets; logP compilations measure another quantity).
- Papers and pages: Wang et al. 2023 (PMC10478446, Methods "Data sets" and "Evaluation metrics"); arXiv 2611.32568 as a user (RMSE RF 1.177 against TabFM 1.086 on T-data, per the run's extraction).
- Metric: MAE, RMSE and R² reported side by side (Methods, "Evaluation metrics": "three metrics to assess the model's performance"), none named as the criterion, so the fallback `rmse` on logD (MET-5); inputs none.
- Risks for /add-dataset: three measurement methods pooled without a method column (label noise; the method can be re-pulled from ChEMBL); the AstraZeneca overlap with `astrazeneca_chembl_logd74`; entry dates must be rebuilt from ChEMBL by a join on the standardized structure (salts stripped and charges neutralized by the authors; collapsed stereoisomers, LEAK-17); the T-data file carries the paper's model predictions as columns, never features (LEAK-27).
- Priority: gap 0 (chemistry and regression are not thin), use case 0 (the paper names the field), source + (paper with methods, data on GitHub), shape + (21,881 compounds with an entry era), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 49: "Representation and Model Contributions on Small Molecular Benchmarks: Controlled Comparisons and External Evaluation" (https://arxiv.org/abs/2611.32568).
- RTlogD T-data (Wang et al., J Cheminform 2023): logD7.4; regression; 2,668 molecules after filtering (values added to ChEMBL between releases 29 and 32); access: open (paper DOI checked via Crossref; GitHub repo resolves); the paper's use: external test only for Lipophilicity-trained models; RMSE RF 1.177 vs TabFM 1.086 (significant); remarks: A temporal external set built from ChEMBL logD records (RTlogD paper's T-data).
