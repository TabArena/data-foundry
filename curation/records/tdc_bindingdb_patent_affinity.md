---
unique_name: tdc_bindingdb_patent_affinity
name: TDC BindingDB patent DTI benchmark
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
collection_period: 2013-2021 (patent years)
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/mims-harvard/TDC
- https://tdcommons.ai
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/martinez_impact_2026
- https://tdcommons.ai/benchmark/dti_dg_group/overview/
- https://dataverse.harvard.edu/api/access/datafile/4724851
- https://doi.org/10.1093/nar/gkae1075
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: TDC's BindingDB_Patent cut (compound SMILES, target UniProt id and sequence, an affinity value and the patent year 2013-2021; about 232,000 pairs) is a real compound-protein affinity task with a dated catalogue, but it is a re-package of BindingDB's patent data, the full and newer BindingDB patents release holds the same task, and `papyrus_bioactivity` already ships pooled compound-protein potency.
- Source: BindingDB (Liu et al., Nucleic Acids Res. 2007; patent curation described by Gilson et al., NAR 2016; "BindingDB in 2024", NAR 2025, PMC11701568), repackaged by Therapeutics Data Commons (Huang et al., NeurIPS Datasets and Benchmarks 2021; TDC `dti_dg_group`, Harvard Dataverse file 4724851). As published (preview of the file's head, 2026-12-01): one CSV with `X1` (SMILES), `ID1` (PubChem CID), `ID2` (UniProt accession), `X2` (target sequence), `Y` (affinity value, e.g. 100.0, unit and measure type not stated in the file or on the page) and `Year` (patent year); TDC: "we use DTIs in TDC.BindingDB that have patent information ... each domain consisting of DTIs that are patented in a specific year", training on 2013-2018 and testing on 2019-2021 (the page also says "2018-2021 are only used during testing", a contradiction); 183,430 development and 49,028 test pairs (the Zotero paper's count, not recounted).
- Use case: a medicinal chemist ranks candidate compounds for a target by predicted affinity before synthesis or assay (ours; TDC frames it as domain generalisation to later patent years, without an actor); fit approximate (patent-reported values pool assay types). Collection: samples over time, dated by the patent year; compounds and targets recur across rows; the label arrives with the patent; type Expanding Science Catalogue (BindingDB keeps adding patents).
- Split: walk reaches [CAT.arrival] (the use case predicts for compounds the catalogue adds next, [CAT.next-items] yes; each row carries a `Year`, [CAT.entry-date] yes if the patent year counts as the entry date) and then L-CAT.entry-date (Temporal · entry date), matching TDC's year split, or the Family-key step; open: the arrival measurement, whether the patent year (not BindingDB's curation date) is the entry date, and which year a compound with several patents keys on.
- Siblings and duplicates: `papyrus_bioactivity` (`Yes`, shipped; ChEMBL-based compound-protein potency, temporal on the entry year) is the same task from another source; ChEMBL also imports BindingDB data, so rows may overlap (not checked); `nura_nuclear_receptor_activity` (TBD -> Yes) uses BindingDB for one endpoint set; `herg_karim`, `herg_blockers_wang` cite BindingDB for single targets; no record of BindingDB itself (grep `BindingDB`). External collections: TDC (DTI and DTI-DG groups), the automatic-baselines suite of arXiv 2610.40700.
- Better data: the BindingDB patents release itself (https://www.bindingdb.org/rwd/bind/chemsearch/marvin/Download.jsp, `BindingDB_Patents_<release>_tsv.zip`; 8,457 patents as of 2025-12-28 per the home page; the full June 2025 release 3,030,116 measurements, 1,319,535 compounds, 9,556 targets), with the measure type (Ki, Kd, IC50, EC50) and patent number per row and patents up to 2025, against TDC's 2013-2021 cut with an untyped value: a newer release of the same source (PROV-6).
- Papers and pages: https://tdcommons.ai/benchmark/dti_dg_group/overview/ (read), the BindingDB_Patent leaderboard (read: PCC, best 0.588 Otter-Knowledge-Ensemble, ERM 0.427), TDC metadata.py (`dti_dg_metrics = {"bindingdb_patent": "pcc"}`, `dti_dg_splits = {"bindingdb_patent": "group"}`); found through arXiv 2610.40700 (martinez_impact_2026: Pearson 0.64).
- Metric: Pearson correlation (PCC), TDC's leaderboard metric ("The evaluation metric is pearson correlation coefficient (PCC)", DTI-DG overview); deliberate (MET-4); inputs none.
- Risks for /add-dataset: `Y` mixes or hides the affinity measure (Ki, Kd, IC50) and its unit, to resolve from BindingDB before any log transform (MET, CLEAN); repeated compound-target pairs with different values (TDC's `harmonize_affinities` exists for the DTI sets); the protein sequence is a string a tabular model can only take as a category (as in `papyrus_bioactivity`, SEL-12 to weigh); SMILES as a special feature (CLEAN-24); overlap with `papyrus_bioactivity` through ChEMBL's BindingDB import (PROV-4, PROV-7).
- Priority: gap 0 (chemistry, regression, temporal not thin), use case 0 (our reading), source + (BindingDB and TDC papers), shape + (about 232,000 pairs, dated by year), risk - (better data found: the BindingDB patents release; untyped affinity).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- TDC BindingDB patent DTI benchmark: Affinity from drug SMILES and target sequence; regression; 183,430 dev / 49,028 test; access: open; the paper's use: martinez_impact_2026: temporal split by patent year (test 2019-2021); Pearson; DL 0.64; related records: `nura_nuclear_receptor_activity` (TBD -> Yes); remarks: SMILES + sequence inputs; BindingDB-derived (records that mention BindingDB are other tasks).
