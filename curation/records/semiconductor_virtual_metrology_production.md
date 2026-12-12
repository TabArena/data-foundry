---
unique_name: semiconductor_virtual_metrology_production
name: Production VM dataset DIFFA / Production VM dataset DIFFB / Production VM dataset DIFFC
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Not Available (from Paper))
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
collections:
- https://arxiv.org/abs/2611.37203
original_source: Other
year: '2026'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Regression
original_data_state: Other
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Not Available (from Paper))`): six production virtual-metrology datasets from an unnamed fab (four diffusion conditions DIFFA-DIFFD, one etch, one thin film; 3,622 wafers in all), which the only paper that uses them neither releases nor links; no data availability statement, no code.
- Source: Chi Li, Yu-Ming Hsieh, Fan-Tien Cheng (Intelligent Manufacturing Research Center, NCKU, Tainan), "Can Semiconductor Virtual Metrology Work with an Off-the-Shelf Model? Evaluating In-Context Learning with TabPFN-3.5", arXiv 2611.37203 (27 Nov 2026), sec. 4.1: "The production data cover six process conditions across three types of processes"; Table I: DIFFA 495 wafers x 57 sensors x 230 s, DIFFB 274 x 57 x 231, DIFFC 696 x 57 x 244, DIFFD 241 x 57 x 242, ETCH 1,226 x 53 x 441, TF 690 x 26 x 161 (flattened 4,186 to 23,373 columns); target the wafer's measured quality. The record's name lists DIFFA-DIFFC; the paper has six sets.
- Use case: a fab predicts each wafer's quality from its process sensor traces so that only a fraction is measured (the paper's "Note to Practitioners"); fit direct; collection: wafers over a production period, in lots, with production order known to the authors ("We do not order the folds by production time"); type `Dated Event Log` (likely; moot without the data). The input is a per-second multivariate trace per wafer, flattened.
- Siblings and duplicates: `secom_semiconductor_yield` (`TBD -> Yes`, a public fab's sensor summaries for pass/fail; related only); external collections: none.
- Better data: public virtual-metrology data from sensor traces: the PHM Society 2016 Data Challenge (CMP material removal rate per wafer from per-second tool signals, about 2,800 wafers; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf), no record yet (grep phm 2016, virtual metrology, CMP, 2026-12-01); a different process, the same kind of task.
- Papers and pages: arXiv 2611.37203 only (TabPFN-3.5 lowest MAE of nine models on all six sets in five-fold CV grouped by lot, not chronological).
- Metric: MAE, the paper's one ranked criterion (sec. 4.3, Table II); inputs: the lot as the group. Not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 55: "Can Semiconductor Virtual Metrology Work with an Off-the-Shelf Model? Evaluating In-Context Learning with TabPFN-3.5" (https://arxiv.org/abs/2611.37203).
- Production VM dataset DIFFA: Measured wafer quality (film thickness / etch depth style) from per-second sensor traces; regression; 495 samples x 57 sensors x 230 s (13,110 flattened columns); access: not released; the paper's use: Five-fold CV grouped by lot (not chronological); MAE; TabPFN-3.5 0.402 (XGBoost 0.572); related records: `secom_semiconductor_yield` (TBD -> Yes); remarks: Proprietary fab production data (NCKU partner); no data availability statement. Multivariate time series flattened into a very wide table. SECOM is related only.
- Production VM dataset DIFFB: Measured wafer quality (film thickness / etch depth style) from per-second sensor traces; regression; 274 samples x 57 sensors x 231 s (13,167 flattened columns); access: not released; the paper's use: Five-fold CV grouped by lot (not chronological); MAE; TabPFN-3.5 0.372 (XGBoost 0.463); related records: `secom_semiconductor_yield` (TBD -> Yes); remarks: Proprietary fab production data (NCKU partner); no data availability statement. Multivariate time series flattened into a very wide table. SECOM is related only.
- Production VM dataset DIFFC: Measured wafer quality (film thickness / etch depth style) from per-second sensor traces; regression; 696 samples x 57 sensors x 244 s (13,908 flattened columns); access: not released; the paper's use: Five-fold CV grouped by lot (not chronological); MAE; TabPFN-3.5 0.167 (XGBoost 0.188); related records: `secom_semiconductor_yield` (TBD -> Yes); remarks: Proprietary fab production data (NCKU partner); no data availability statement. Multivariate time series flattened into a very wide table. SECOM is related only.
- Production VM dataset DIFFD: Measured wafer quality (film thickness / etch depth style) from per-second sensor traces; regression; 241 samples x 57 sensors x 242 s (13,794 flattened columns); access: not released; the paper's use: Five-fold CV grouped by lot (not chronological); MAE; TabPFN-3.5 0.172 (RF 0.185); related records: `secom_semiconductor_yield` (TBD -> Yes); remarks: Proprietary fab production data (NCKU partner); no data availability statement. Multivariate time series flattened into a very wide table. SECOM is related only.
- Production VM dataset ETCH: Measured wafer quality (film thickness / etch depth style) from per-second sensor traces; regression; 1226 samples x 53 sensors x 441 s (23,373 flattened columns); access: not released; the paper's use: Five-fold CV grouped by lot (not chronological); MAE; TabPFN-3.5 13.36 (XGBoost 13.39); related records: `secom_semiconductor_yield` (TBD -> Yes); remarks: Proprietary fab production data (NCKU partner); no data availability statement. Multivariate time series flattened into a very wide table. SECOM is related only.
- Production VM dataset TF: Measured wafer quality (film thickness / etch depth style) from per-second sensor traces; regression; 690 samples x 26 sensors x 161 s (4,186 flattened columns); access: not released; the paper's use: Five-fold CV grouped by lot (not chronological); MAE; TabPFN-3.5 19.73 (RF 20.43); related records: `secom_semiconductor_yield` (TBD -> Yes); remarks: Proprietary fab production data (NCKU partner); no data availability statement. Multivariate time series flattened into a very wide table. SECOM is related only.
