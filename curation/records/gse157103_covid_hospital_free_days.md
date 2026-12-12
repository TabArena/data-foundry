---
unique_name: gse157103_covid_hospital_free_days
name: 'GSE157103: hospital-free days (45 d) of COVID-19 ICU patients from leukocytes'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2020'
domain: medical & healthcare
problem_type: Regression
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157103
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE157nnn/GSE157103/suppl/GSE157103_genes.ec.tsv.gz
- https://pubmed.ncbi.nlm.nih.gov/33096026/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: leukocyte RNA-seq and admission labs of 126 hospitalised patients (100 with COVID-19) at Albany Medical Center, with hospital-free days over 45 days; GeneICL's task keeps the 66 ICU patients, a regression on a few dozen rows, and the much larger IMPACC cohort holds the same question under controlled access.
- Source: Overmyer, Shishkova, ..., Jaitovitch and Coon, "Large-Scale Multi-omic Analysis of COVID-19 Severity", Cell Systems 2021 (PMID 33096026, PMC7543711); GEO GSE157103, public 2020-08-29. As published: "RNA-seq and high-resolution mass spectrometry on 128 blood samples from COVID-19-positive and COVID-19-negative patients" (abstract); 126 samples on GEO (COVID-19 100, non-COVID-19 26; ICU yes 66, no 60), two expression tables (`genes.ec.tsv.gz` expected counts, `genes.tpm.tsv.gz`); characteristics: age, sex, ICU, APACHE II, Charlson score, mechanical ventilation, ventilator-free days, diabetes, "hospital-free days post 45 day followup (days)", ferritin, CRP, D-dimer, procalcitonin, lactate, fibrinogen, SOFA. The proteomics, metabolomics and lipidomics sit in the authors' database, not on GEO.
- Use case: the ICU physician at enrolment who plans resources and escalation from the expected hospital course; ours to state (the paper relates molecules to outcomes, it ranks no predictor); fit approximate (one centre, spring 2020, research RNA-seq). Collection: patients enrolled over time, no date per row (Time: Lost); hospital-free days counted over a fixed 45-day window from enrolment (Target: Fixed Delay); type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`, one place) because the model would serve other hospitals ([CLI.meets] another site) and the data holds one centre, one sample per patient ([PLACE.several] no, [PLACE.units] no); open: a later wave at the same hospital would ask for an order the release does not keep.
- Siblings and duplicates: no other record holds GSE157103 (grep for the accession); COVID records of other sources: `combat_covid_donor_level_scrna`, `stephenson_covid_donor_level_scrna` (single-cell, donor level), `curial_covid_ed_triage` (routine ED data). External collections: GeneICL (task GSE157103, n = 66, regression).
- Better data: https://ega-archive.org/studies/phs002686 (IMPACC, NIAID; prospective cohort of hospitalised COVID-19 patients at about 20 US hospitals, 2020-2021, about 1,100 patients per the ImmPort pages, PBMC and nasal RNA-seq with clinical trajectory groups; controlled access through dbGaP phs002686 and ImmPort SDY1760, moved to AccessClinicalData@NIAID in 2026; patient count and outcome fields not checked) against 66 here; no record yet (grep IMPACC, phs002686).
- Papers and pages: Overmyer et al. 2021; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports Pearson, Spearman and R² side by side (Section 4), the paper ranks no predictor; fallback `rmse` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `mechanical ventilation`, `ventilator-free days`, and SOFA or APACHE II if scored after enrolment are outcome or later columns (LEAK-10, USE-3; ventilator-free days is a sibling of the target); death counts as 0 hospital-free days, a floor to check for `Two-Regime Zeros`; COVID and non-COVID ICU patients mixed in GeneICL's 66 (state the population, USE-5); 66 rows for a regression (TP-5); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical & healthcare and regression are not thin), use case 0 (ours), source + (peer-reviewed paper, GEO), shape 0 (66 to 126 patients), risk - (better data found, outcome columns, tiny).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE157103: hospital-free days (45 d) of COVID-19 ICU patients from leukocytes: hospital-free days (45 d) of COVID-19 ICU patients from leukocytes; regression; n=66 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
