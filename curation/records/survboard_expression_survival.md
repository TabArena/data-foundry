---
unique_name: survboard_expression_survival
name: 'SurvBoard (28 cancer survival datasets: TCGA, ICGC, TARGET, METABRIC), expression modality'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Target: Varying Delay'
- Many features
collections:
- https://arxiv.org/abs/2610.08694
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.survboard.science/
- https://github.com/BoevaLab/survboard
- https://doi.org/10.1093/bib/bbaf521
- https://doi.org/10.1101/2022.11.18.517043
- https://doi.org/10.5281/zenodo.11066226
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: SurvBoard is a benchmark that re-processes 28 cancer cohorts of four programs (TCGA, ICGC, TARGET, METABRIC) for overall survival from clinical and omics blocks; a compilation, not a first source, whose TCGA, TARGET and METABRIC parts already have records of their own, so its value here is the standardised endpoints and splits and the ICGC cohorts.
- Source: Wissel, Janakarajan, Grover, Toniato, Rodríguez Martínez, Boeva, "SurvBoard: standardized benchmarking for multi-omics cancer survival models", Briefings in Bioinformatics 26(5):bbaf521, 2025 (doi 10.1093/bib/bbaf521, CC BY 4.0; preprint bioRxiv 2022, doi 10.1101/2022.11.18.517043; full text read through Europe PMC PMC12486238). "The SurvBoard benchmark includes a total of 28 cancer datasets from four projects: TCGA ..., ICGC ..., the pediatric cancer database TARGET ..., and the large breast cancer dataset METABRIC" (Materials and methods; the per-program counts and sample sizes are in its Supplementary Tables S1 and S2, not read). Endpoint overall survival (time and event, right-censored); modalities vary per dataset (clinical and gene expression always, plus others). Code MIT (github.com/BoevaLab/survboard); the preprocessing needs "raw data files which can be obtained from the official TCGA/ICGC/TARGET websites or from cBioPortal" (README); benchmark outputs on Zenodo (doi 10.5281/zenodo.11066226).
- Use case: an oncologist estimates a patient's prognosis from the tumour's profile at diagnosis to plan treatment intensity; ours (SurvBoard is a methods benchmark and names no decision); fit approximate (pooled stages and treatments, open-ended follow-up). Collection: `Samples: Over Time` (patients diagnosed over years in each program), `Target: Varying Delay` (survival follow-up of differing length, censored); whether the cohorts' diagnosis dates survive differs by program (TCGA and TARGET clinical files carry a year of diagnosis, the others not checked), so no `Time:` fact is set; type `Clinical Study` as SurvBoard ships the rows (patients with a follow-up outcome, no date per row), to revisit per program.
- Split: leaf `L-FORCED.random` as SurvBoard ships it (no date per row), through `CLI.meets` later patients, `CLI.dated` no, `ORDER.order` no; open: per program the year of diagnosis in the parent clinical files (TCGA, TARGET) would turn the type into `Dated Event Log` and the leaf into `L-ORDER.windows`, and a new hospital or program would go to the place step (TCGA's tissue source site, ICGC's projects). SurvBoard's own splits: "five-fold cross-validation, repeated five times ... stratified ... by the event indicator" (Validation).
- Siblings and duplicates (partial overlap, PROV-4, PROV-7): `tcga_multiomics_pfi_survival` (no verdict yet; TCGA PanCanAtlas omics with TCGA-CDR endpoints, the same patients and source as SurvBoard's TCGA part, there with PFI), `tcga_brca_2y_survival_omics`, `tcga_kirc_2y_survival_omics`, `tcga_ucec_2y_survival_omics` (single TCGA cancers, fixed-horizon OS), `metabric_breast_cancer_clinical` (`TBD -> Yes`, 2; METABRIC survival from the clinical table), `target_pediatric_relapse_transcriptome` (`TBD -> Yes`, 2; TARGET RNA-seq, relapse). No record holds the ICGC cohorts. External collections: GeneICL (arXiv 2610.08694) uses "the first 5 of 25 SurvBoard fixed splits" (assessment below).
- Better data: not searched as such: SurvBoard is itself a cut of the programs, whose own releases (GDC, cBioPortal) are the first sources and are already records.
- Papers and pages: the SurvBoard paper and repository (read); the leaderboard site (empty to a fetch, needs a browser); GeneICL.
- Metric: SurvBoard scores three, "Antolini's Concordance", "the Integrated Brier Score IBS" and "D-Calibration D-CAL" (Performance metrics), one of several and none ranked first, on survival functions; a fixed-horizon binary task from the same endpoint would take the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs: the survival time and event (they ship).
- Risks for /add-dataset: one record for 28 cohorts: a definition would be per program or per cancer, and most of them are covered by the records above (PROV-7: a shared source with the same target is a duplicate; OS against PFI or relapse is a distinct target); the ICGC Data Portal that SurvBoard downloaded from was retired in 2024 (per the assessment below; ICGC's 25K data now through ICGC ARGO and other portals, not checked); survival targets need a fixed horizon and censoring rules (USE-5, LEAK-22 to LEAK-26); SurvBoard imputes and preprocesses over all samples ("could lead to some information leakage", Preprocessing; LEAK-30).
- Priority: gap 0 (medical & healthcare not thin), use case 0 (ours), source + (peer-reviewed benchmark, public code), shape + (28 cohorts, thousands of patients, clinical and omics blocks), risk - (overlaps the program records; a compilation, not one dataset).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- SurvBoard (28 cancer survival datasets: TCGA, ICGC, TARGET, METABRIC), expression modality: overall survival; survival (right-censored); 28 datasets, sizes not listed in the paper; access: open for TCGA/TARGET/METABRIC; ICGC partly (ICGC portal retired 2024); the paper's use: first 5 of 25 SurvBoard fixed splits; Antolini C-index, IBS, D-calibration; GeneICL-Cox best aggregate C-index 0.635; remarks: The 28 datasets are not enumerated in the paper; expand from SurvBoard (Wissel et al. 2025). SurvBoard link from my knowledge, not checked. No record mentions SurvBoard.
