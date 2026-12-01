---
unique_name: mile_leukemia_expression_gse13159
name: MILE study stage 1 leukaemia expression (GSE13159)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Unknown'
original_source: Other
year: '2008'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE13159
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: a leukaemia diagnosis task of 2,096 samples from 11 centres and 18 classes on one array, about 29 times the 72 patients of Golub, and multiclass, which the benchmark has thin.
- Source: Microarray Innovations in LEukemia (MILE) study, European Leukemia Network and Roche Molecular Systems; GEO GSE13159 (submitted 2008-10-10, public 2009-09-30; PMIDs 18573112 and 20406941, the Haferlach et al. paper, J Clin Oncol 2010). As published (GEO text read 2026-12-01): "2096 blood or bone marrow samples of acute and chronic leukemia patients were hybridized to Affymetrix HG-U133 Plus 2.0 GeneChips" (GPL570, 54,675 probe sets), one sample file each; per-sample fields `sample type` (bone marrow or blood) and `leukemia class` (for example "mature B-ALL with t(8;14)"); "Samples are from untreated patients". The series is a subseries of GSE13204 (the stage 2 samples).
- Use case: a haematology lab assigns a new patient's sample to one of the leukaemia entities (AML, ALL, CLL, CML, MDS subtypes) before treatment; fit direct (the MILE aim: the clinical utility of expression profiling in diagnosis and sub-classification). Collection: "retrospective whole-genome analysis phase" of 11 centres on three continents; no date or centre column in the series fields; `Samples: Unknown`; the class is the diagnosis at sampling. Type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`) because [CLI.meets] is another laboratory and [PLACE.several] finds 11 centres in the study but none in the released fields; L-PLACE.groups if the centre is recoverable (probably the sample ids N1_0003 style or the paper's supplement); open: the centre, and the stage 1 / stage 2 split of the study (the independent validation in the paper).
- Siblings and duplicates: `golub_all_aml_leukemia_expression` (the small classic, found for it; PROV-4 no duplicate). No GSE13159 or GSE13204 record. External collections: part of GEO and ArrayExpress compendia (not checked).
- Better data: found as better data for `golub_all_aml_leukemia_expression`.
- Papers and pages: Kohlmann et al. 2008 and Haferlach et al., J Clin Oncol 2010 (PMIDs on the series; the abstracts not read here).
- Metric: none found on the GEO page; the papers' accuracy/sensitivity per class was not read, so the fallback `log_loss` for 18 classes (MET-1, MET-8); inputs none.
- Risks for /add-dataset: classes with few samples (a handful per fold, TP-8); 54,675 probe sets for 2,096 rows (many features); data pre-normalised by quantile normalisation on the full set (LEAK-30 check); blood versus bone marrow `sample type` is a feature of the sample, known at prediction; whether stage 2 (GSE13204) should be added.
- Priority: gap + (multiclass, thin), use case + (direct), source + (ELN, J Clin Oncol), shape + (2,096), risk - (rare classes, no centre column).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `golub_all_aml_leukemia_expression`: 2,096 samples from 11 centres, HG-U133 Plus 2.0, 18 leukaemia classes (Haferlach et al. 2010).
