---
unique_name: tablet_manufacturing_batch_quality
name: 'Pharmaceutical tablet production: 1,005 batches, raw-material and process data vs release tests (Zagar & Mihelic, Sci Data 2022)'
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
original_source: Other
year: '2022'
collection_period: Nov 2018 - Apr 2021
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.6084/m9.figshare.c.5645578
- https://doi.org/10.6084/m9.figshare.c.5645578.v3
- https://doi.org/10.1038/s41597-022-01203-x
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 4: 1,005 real production batches of one cholesterol-lowering film-coated tablet (Nov 2018 - Apr 2021) with raw-material QC, in-process checks and tablet-press features against six release tests; `Yes` holds for one release test, while the joint multi-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent (the format ships one target).
- Source: Žagar and Mihelič, "Big data collection in pharmaceutical manufacturing and its use for product quality predictions", Scientific Data 9:99 (2022), doi 10.1038/s41597-022-01203-x (PMC8943063); data figshare collection 10.6084/m9.figshare.c.5645578 (v3, 2021-12-11; files CC BY 4.0): `Laboratory.csv` (one row per final batch), `Process.csv` (features the authors extracted from the press time series), `Normalization.csv` (batch-size factors), the 10-second press time series per product code, and code. As published (`Laboratory.csv` previewed, semicolon-separated, decimal comma): 1,005 batches x 55 columns: `batch`, `code` (25 product sub-families), `strength` (5, 10, 20, 40 mg), `size` (target tablet count), `start` (month, nov.18 to apr.21, 29 months), API and excipient batch ids (238 API batches), raw-material QC (water, impurities, particle sizes of API, lactose, SMCC, starch), tablet-core and film-coated checks (thickness, weight, hardness, diameter, tensile), `tbl_yield`, `batch_yield`, and the release tests `dissolution_av`, `dissolution_min`, `resodual_solvent` (sic), `impurities_total`, `impurity_o`, `impurity_l`. Descriptors anonymised for confidentiality.
- Multi-target set: the six release tests, which the paper recommends as the prediction targets ("the last six laboratory parameters", Usage Notes); a batch is released only when all specifications pass (Technical Validation), so the release decision is joint, but each test has its own limit and per-target prediction suffices for it; `dissolution_av` and `dissolution_min` are two framings of one test (r 0.86), `impurities_total` follows `impurity_l` (r 0.83), residual solvent and `impurity_o` are nearly independent of the rest.
- Use case: the manufacturer's quality unit predicts a batch's release results from raw-material, in-process and press data, to omit "current conventional and time consuming laboratory testing" (Abstract); fit direct. Collection: batches produced one after another, each row dated by its start month; the release tests come after production at an unstated delay; product codes, API batches and excipient batches recur; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] batches after the data and [ORDER.order] the start month dates each row; open: the month resolution (29 months, several batches per month), whether raw-material batches shared across the cut need grouping, and whether a new product code is the use case instead (Place step).
- Siblings and duplicates: none (grep tablet, pharmaceutical manufacturing, dissolution, the figshare DOI); `idrc_2002_shootout_tablets` and `ucph_tablets_nir` are NIR assay tasks on tablets, another source and task (PROV-7). External collections: none found.
- Better data: none found (quick look for public pharmaceutical batch-release datasets on figshare, Zenodo and Kaggle; industrial release data are rarely published).
- Papers and pages: the Sci Data paper; European Pharmaceutical Review, "Could process data offer a different approach for predicting quality?" (coverage of the same work).
- Metric: none found (the paper reports descriptive statistics and Ppk for dissolution, no model or score; Technical Validation and Usage Notes); fallback `rmse` on the chosen release test (MET-1, MET-8); inputs none.
- Risks for /add-dataset: which release test ships (dissolution has the most variance and the specification that matters most for release; residual solvent and impurity values sit on a coarse grid near the reporting limit); `batch_yield` and `tbl_yield` are counted after the batch is finished, to check against the prediction point (LEAK); `Process.csv` features and the time series to join by batch; anonymised codes (`Anonymized` concern); several batches per API lot.
- Priority: gap 0 (industry & manufacturing 14), use case + (the source names the release decision), source + (Sci Data descriptor, a manufacturer's records), shape + (1,005 batches, about 50 features of mixed kinds, dated), risk 0; multi-target form excluded by precedent.

## Reference

Žagar J., Mihelič J. (2022). Big data collection in pharmaceutical manufacturing and its use for product quality predictions. Scientific Data 9, 99. doi:10.1038/s41597-022-01203-x. Data: doi:10.6084/m9.figshare.c.5645578.v3 (CC BY 4.0).
