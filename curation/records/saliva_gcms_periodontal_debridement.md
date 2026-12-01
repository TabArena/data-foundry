---
unique_name: saliva_gcms_periodontal_debridement
name: ST000496
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Tiny Data
- 'Samples: Unknown'
- 'Entities: Recur'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.23779
original_source: Website
year: '2017'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?StudyID=ST000496
- https://github.com/CIMCB/MetabComparisonBinaryML
- https://doi.org/10.1038/srep42818
- https://doi.org/10.21228/M8TW22
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: tell saliva taken before from saliva taken after plaque removal from 69 GC-MS metabolites of 100 samples of 50 people; a manipulation check of a metabolomics study, with no decision attached and only 100 rows.
- Source: Sakanaka et al., "Distinct signatures of dental plaque metabolic byproducts dictated by periodontal inflammatory status", Scientific Reports 7:42818 (2017, doi 10.1038/srep42818); Metabolomics Workbench study ST000496 (submitted 2016-10-23, released 2017-11-20, doi 10.21228/M8TW22). As published: 100 samples (SA025649 to SA025748), 50 pre-debridement and 50 post-debridement, unstimulated whole saliva "collected between 1:00 and 3:00 p.m., then again 15 minutes after ultrasonic supragingival plaque removal", Shimadzu GCMS-QP2010 Ultra, peak areas, factor Debridement (No/Yes). The ML table (69 named metabolites, Class 0 before and 1 after) is Mendez et al.'s, in https://github.com/CIMCB/MetabComparisonBinaryML (ten clinical metabolomics sets; the paper, Metabolomics 2019, "A comparative evaluation of the generalised predictive ability of eight machine learning algorithms across ten clinical metabolomics data sets for binary classification", is named from memory and not opened).
- Use case: none beyond a method check: the debridement state is known to the clinician; the study's real question (biomarkers of periodontal inflammation, PISA) is a different target. Fit approximate at best. Collection: one saliva sample before and one after the procedure in the same session, two rows per person (`Entities: Recur`), no dates (`Samples: Unknown`). Type Clinical Study.
- Split: leaf L-FORCED.groups (Grouped, `ForcedGroupedFromTemporal`, the patient) because [CLI.meets] reads new patients, [CLI.dated] finds no date and [ORDER.order] has no order; open: the use case is unclear (then a retire question, [SEL] no decision), and the pairing makes patient groups mandatory (TabBioMed keeps each patient's two samples together).
- Siblings and duplicates: none for ST000496 (grep on ST000496, Metabolomics Workbench, saliva). External collections: Mendez et al. 2019 (ten sets); TabBioMed task #46.
- Better data: none found (a quick look at Metabolomics Workbench saliva studies: other small studies, no larger periodontal set).
- Papers and pages: Sakanaka et al. 2017; the Workbench study page (read); the CIMCB repository README (read).
- Metric: test AUC with out-of-bag bootstrap in the CIMCB repository ("The Test (with OOB 95% CI) AUC is used as an unbiased estimator of generalised predictive ability", about two thirds train and one third test, 100 bootstrap models), a deliberate single criterion for the comparison (MET-5); the TabBioMed suite uses ROC-AUC for binary tasks too; inputs the patient id for the pairing (ships in the Workbench sample sheet).
- Risks for /add-dataset: 100 rows (TP-5; 5-fold grouped folds of 10 patients); the paired design (a patient's two samples must stay together, LEAK-19); an easy intervention target (state known to the clinician, USE-1); the CIMCB table is a processed copy of the Workbench peaks (PROV-1).
- Priority: gap 0, use case 0 (no decision), source + (Scientific Reports, Workbench), shape 0, risk - (tiny, no use case).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- ST000496: binary; 100 x 69; domain Metabolomics. A saliva GC-MS dataset consisting of 69 named metabolites. We compare after debridement (Class=1) and before debridement (Class=0). The 100 samples are paired within 50 patients; outer and inner cross-validation keep each patient's samples together. Patient identifiers are split metadata, not features; access: open; the paper's use: TabBioMed task #46: 5-fold outer CV (paper default for n <= 500); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: 100 samples from 50 patients (paired before/after); tiny n.
