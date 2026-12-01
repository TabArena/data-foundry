---
unique_name: ispy2_990_breast_pcr
name: I-SPY2-990 mRNA resource (GSE194040)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
original_source: Other
year: '2022'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: the largest public pre-treatment expression table with pathologic complete response (987 patients, 10 arms of one trial), about seven times the HER2 breast cohort it was found for; the batch correction and arm effects are the care points.
- Source: Wolf et al. (I-SPY2 investigators), "I-SPY2-990 mRNA/RPPA Data Resource", GEO GSE194040 (submitted 2022-01-19, last update 2026-01-14; PMIDs 35623341 and 40905691). As published (GEO text read): "gene expression and clinical data for 987 patients from 10 arms" (control 210, veliparib/carboplatin 71, neratinib 114, MK2206 93, ganitumab 106, ganetespib 93, trebananib 134, TDM1/pertuzumab 52, H/P 44, pembrolizumab 69), pre-treatment full-transcriptome data on about 19,000 genes (Agilent 44K), clinical `hr`, `her2`, `mp` (MammaPrint), `pcr`, `arm`, a patient id; 988 samples in the series. Two array types (654 and 334 patients) were combined and "batch-adjusting using ComBat" on about 800 patients, the factors applied to about 100 more.
- Use case: at diagnosis of high-risk early breast cancer the clinician chooses the neoadjuvant regimen or enrols in a trial arm from the biopsy and receptor status; fit direct (predicting pCR before treatment). Collection: biopsies taken before treatment of the patients enrolled in the I-SPY2 platform trial; pCR is read at surgery after the neoadjuvant course (`Target: Fixed Delay`); no per-sample date in the series (`Time: Lost`), but arms were added over the years, so the arm is a coarse time (`Samples: Over Time`). One biopsy per patient (the 988 versus 987 difference is one extra sample, to check). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no date, [FORCED.groups] one row per patient; open: whether the patient ids follow enrolment (a rebuilt order, SPLIT-22), whether the arm is a group (a new arm is a new drug, SPLIT-24).
- Siblings and duplicates: `gse243375_her2_breast_pcr` (the 52 T-DM1/pertuzumab patients here are a different cohort), `gse163882_breast_nact_pcr`; no I-SPY2 record before this one (draft PR records checked: none). External collections: not found.
- Better data: found as better data for `gse243375_her2_breast_pcr` and `gse163882_breast_nact_pcr`.
- Papers and pages: Wolf et al., Cancer Cell 2022 (PMID 35623341); the 2025 follow-up on the RPPA data (PMID 40905691).
- Metric: none found on the GEO page, so the fallback `roc_auc` (MET-1, MET-8); inputs none (the arm column ships and would be a feature or a stratum).
- Risks for /add-dataset: the shipped matrix is ComBat-adjusted using about 800 patients' pooled data, so test patients informed the correction (LEAK-30 check); the arm decides the drug and the pCR rate (a feature, not a leak; its use is a design choice); `mp` and `her2`, `hr` are clinical features known before treatment; pCR rates differ by arm (calibration).
- Priority: gap 0, use case + (direct), source + (Cancer Cell, GEO), shape + (987 x 19k), risk - (pooled batch correction, arm effects).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse243375_her2_breast_pcr, gse163882_breast_nact_pcr`: about 987 pre-treatment breast biopsies from 10 neoadjuvant arms with pCR (Wolf et al. 2022); ComBat-adjusted matrix.
