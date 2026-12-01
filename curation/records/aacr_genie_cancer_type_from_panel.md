---
unique_name: aacr_genie_cancer_type_from_panel
name: AACR Project GENIE 19.0-public (panel mutations + CNA, OncoTree code)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Many features
- Many class
original_source: Other
year: '2017'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.synapse.org/genie
- https://docs.cbioportal.org/news-genie/
- https://doi.org/10.1158/2159-8290.CD-17-0151
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: AACR Project GENIE 19.0-public, 271,837 tumour samples of 227,696 patients from clinical sequencing panels with an OncoTree diagnosis per sample; cancer type from panel mutations and copy number is a real task (classifying cancers of unknown primary), large and multiclass, behind a registration and a no-redistribution term.
- Source: AACR Project GENIE Consortium, "AACR Project GENIE: Powering Precision Medicine Through an International Consortium", Cancer Discov 7(8):818-831 (2017), doi 10.1158/2159-8290.CD-17-0151; first public release 2017; release 19.0-public of 2026-01-29 "now contains over 271,837 sequenced samples from over 227,696 patients" (cBioPortal GENIE news page). As published (16.0 data guide, 2024-06-25, read): `data_clinical_patient.txt`, `data_clinical_sample.txt` (SAMPLE_ID, PATIENT_ID, AGE_AT_SEQ_REPORT, ONCOTREE_CODE, SAMPLE_TYPE primary or metastasis, SEQ_ASSAY_ID "[Center]-[Panel]", CANCER_TYPE, CANCER_TYPE_DETAILED), `data_mutations_extended.txt` (MAF), CNA and SV files, `genomic_information.txt` (the regions each panel covers), joined by SAMPLE_ID; `SEQ_YEAR` and `AGE_AT_SEQ_REPORT_DAYS` are "Not available for public releases".
- Use case: a pathologist or oncologist predicts the primary site of a tumour from its clinical panel result, for cancers of unknown primary where histology is inconclusive, to choose site-specific treatment; OncoNPC (Moon et al., Nat Med 2023, 36,445 tumours of DFCI, MSK and VICC in GENIE) is the published model (not opened; from the curator's proposal). Fit direct for tumours of known primary as training, approximate for the CUP patients themselves (their true primary is unknown). Collection: samples sequenced over years at 19+ centres, several samples per patient; no date per row in the public files, but each sample's first public release dates it (earlier releases on Synapse, matched by SAMPLE_ID); type Clinical Study (a registry, SPLIT-34 rule 5).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the centre) because the use case meets another centre's panels [CLI.meets] and the data holds many centres [PLACE.several]; open: whether the use case is later patients at the known centres instead ([CLI.meets] → [CLI.dated] no → Order and windows step on the release of first appearance), and that the centre and its panel (SEQ_ASSAY_ID) are confounded with the case mix.
- Siblings and duplicates: none (grep genie, oncotree, synapse); `treehouse_pediatric_tumor_type` (draft PR 67, tumour type from expression) and `cuplr_wgs_tissue_of_origin` (named in the same proposal, WGS) are related tasks on other data; external collections: cBioPortal hosts GENIE.
- Better data: none found (GENIE is the largest public panel registry and holds MSK-IMPACT and DFCI OncoPanel; checked the cBioPortal release list).
- Papers and pages: the GENIE consortium paper (2017); the release notes on docs.cbioportal.org; Moon et al., "Machine learning for genetics-based classification and treatment response prediction in cancer of unknown primary", Nat Med 2023 (OncoNPC).
- Metric: GENIE defines no task; OncoNPC's evaluation not opened (the curator's proposal names macro-F1 and top-3 accuracy, and cites OncoNPC's per-centre AUC-PR), so the fallback `log_loss` (MET-5, MET-8) until the paper is read.
- Risks for /add-dataset: access by Synapse registration, and "Users will not redistribute the data without express written permission from the AACR Project GENIE Coordinating Center" (data guide, Terms of Access): the data cannot ship with the benchmark, a practical point for the curator (EV-4); genes off a sample's panel are unmeasured, not wild type (missing by panel, LEAK-13/CLEAN); SEQ_ASSAY_ID and CENTER fingerprint the site and its case mix (Class-dependent Recording, LEAK-39); several samples per patient, primary and metastasis (group by PATIENT_ID, SPLIT-24); OncoTree codes follow one ontology version per release and can be revised between releases; heavy feature engineering from the MAF and CNA tables (`Needs extensive data wrangling`).
- Priority: gap + (multiclass is thin), use case + (CUP classification, stated by OncoNPC), source + (consortium paper, data guide), shape + (over 200,000 samples, hundreds of genes), risk - (no redistribution, heavy joins and panel confounding).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- AACR Project GENIE 19.0-public (panel mutations + CNA, OncoTree code): Task D1: cancer type (22-38 classes) from targeted-panel mutations and copy-number calls; multiclass; ~30-40k tumours after filtering (est.), 275-468 genes or ~4,487 engineered features; access: registration (Synapse terms; no redistribution without AACR permission); the paper's use: Proposal only, no experiments: proposed leave-one-centre-out / leave-one-panel-version-out, macro-F1, top-3 accuracy; cites OncoNPC (36,445 tumours, AUC-PR 0.89 DFCI / 0.85 MSK / 0.76 VICC); remarks: Sparse binary, genes off-panel are unmeasured not wild type; SEQ_ASSAY_ID gives centre/panel (site fingerprint); several samples per patient. Cannot be redistributed.
