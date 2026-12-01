---
unique_name: hirid_icu
name: HiRID
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Time: Within Entity'
- 'Target: Varying Delay'
original_source: Other
year: '2020'
collection_period: Jan 2008 - Jun 2016
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.physionet.org/content/hirid/
- https://physionet.org/content/hirid/1.1.1/
- https://doi.org/10.13026/nkwc-js72
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: a documented single-centre ICU database (almost 34,000 admissions, Bern, 2008-2016) with high-resolution time series and real outcomes, but no task as published, credentialed access with contributor review, and long-format measurements to aggregate; screened like `amsterdamumcdb`, `mimic_iv` and `eicu_collaborative_research_database`.
- Source: HiRID on PhysioNet (Faltys et al., doi 10.13026/nkwc-js72; v1.0 of 31 May 2020, v1.1.1 of 18 Feb 2021), extracted for Hyland et al. 2020, "Early prediction of circulatory failure in the intensive care unit using machine learning", Nature Medicine. As published: "almost 34 thousand admissions" of the Department of Intensive Care Medicine, Bern University Hospital (60-bed adult ICU), Jan 2008 - Jun 2016; raw tables (observations, pharma records, general data; 681 or 685 variables, the page gives both), a merged stage (sparse grid) and an imputed stage (5-minute grid) of 18 meta-variables, reference tables; CSV and Parquet. Access: PhysioNet credential, CITI training, DUA, a stated research question and the contributor's review (PhysioNet Contributor Review Health Data License 1.5.0); no criterion (EV-4).
- Use case: an ICU clinician at 24 h after admission (mortality, admission phenotype) or continuously during the stay (circulatory or respiratory failure in the next 12 h); Hyland et al. name the early-warning alarm for circulatory failure, but that task is a dynamic per-5-minute prediction (time-series territory), and the stay-level tasks are the benchmark's own; fit approximate. Collection: admissions over 2008-2016, but "Dates were shifted by a random offset such that the admission date lies between 2100 and 2200" (seasonality, time of day and weekday kept), and the HiRID-ICU-Benchmark says "information about admission time was removed to preserve anonymity", so the calendar order across admissions is lost; time lives only within each stay; the outcome (death, failure onset) arrives after a varying delay; each ICU (re-)admission has its own patient id, so repeat admissions cannot be linked; type Clinical Study.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`, one place) because the use case meets another ICU ([CLI.meets] another site), the release has one hospital ([PLACE.several] no) and admissions cannot be linked into units ([PLACE.units] no); for later patients at Bern instead, [CLI.dated] no and [ORDER.order] no lead to the Forced step, [L-FORCED.random]. Open: which of the two the curator wants, and whether the shifted year keeps any order (the page says random offset).
- Siblings and duplicates: `amsterdamumcdb` (`TBD -> 2nd Tier`, 2, names HiRID as a sibling via ricu), `mimic_iv` (`TBD -> 2nd Tier`, 1), `eicu_collaborative_research_database` (`TBD -> 2nd Tier`, 2), `eicu_crd_2020_2021` (1): another hospital each, no duplicate. External collections: HiRID-ICU-Benchmark (Yèche et al., NeurIPS 2021 Datasets and Benchmarks, github ratschlab/HIRID-ICU-Benchmark), YAIB (harmonises MIMIC, eICU, HiRID, AUMCdb), ricu.
- Better data: none found for the same task beyond the sibling ICU databases already recorded (quick look: YAIB's sources, PhysioNet).
- Papers and pages: Hyland et al. 2020 (Nature Medicine); Yèche et al. 2021, arXiv 2111.08536 (six tasks: ICU mortality at 24 h, binary, 8.4% positive; patient phenotyping at 24 h, multiclass on APACHE groups; circulatory and respiratory failure in the next 12 h; kidney function, urine rate in the next 2 h; remaining length of stay; "a random split of patients", 70/15/15).
- Metric: HiRID-ICU-Benchmark, Sec. 4.4: "AUROC and AUPRC metrics in the binary case, and balanced accuracy (B-Accuracy) in the multi-class one ... mean absolute error (MAE)" for regression; hyper-parameters "selected ... on the validation set performance for either AUPRC, B-Accuracy, or MAE" (Sec. 5.1), so AUPRC is the deliberate tuning criterion for the binary tasks (MET-5); inputs none.
- Risks for /add-dataset: a cohort, prediction point and target have to be defined from long-format time series (first 24 h aggregates); features charted after the prediction point (LEAK-1, LEAK-10); the benchmark's own imputed stage is fit over all stays (LEAK-30); heavy joins; credentialed data cannot be redistributed (house rules on access, sources_access.md).
- Priority: gap 0 (medical not thin), use case 0 (the stay-level tasks are a benchmark's, not a named decision), source + (PhysioNet page, Nature Medicine paper), shape + (34k admissions, mixed types), risk - (heavy wrangling, a task to define).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- HiRID: CL1 external: ICU mortality; ~34k admissions; access: restricted (credentialed + contributor approval); the paper's use: Proposal only, no experiments: CL1 external test; remarks: Mentioned in amsterdamumcdb.md as a sibling (ricu) but no own record.
