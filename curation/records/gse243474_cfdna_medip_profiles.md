---
unique_name: gse243474_cfdna_medip_profiles
name: MeDIP / cfChIP profiles (GSE243474)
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
- 'Entities: Recur'
original_source: Other
year: '2023'
collection_period: Unknown
domain: medical & healthcare
original_data_state: Other
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243474
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: plasma epigenomic profiles (cfChIP of histone marks, cfMeDIP, low-pass WGS) of 433 people with one of 15 cancers or none, labelled by cancer type; a real liquid-biopsy subtyping task, but published as per-sample read BED files, so the feature table would be ours.
- Source: GEO GSE243474 "Clinical subtyping of cancer from plasma based on comprehensive epigenomic profiling" (public 2023-09-21; PubMed 37865722, 40634667, 41509217; Baca et al. 2023 and follow-ups): "we measured 1,268 epigenomic profiles in plasma from 433 individuals with one of 15 cancers"; "966 ChIP-seq Samples, 301 MeDIP-seq Samples, 272 LPWGS Samples". Series matrix (previewed): 1,539 GSM samples, `cell type` (Prostate 354, NSCLC 203, Breast 140, Healthy 135, Colorectal 132, Hepatocellular 78, Merkel cell 76, SCLC 72, NEPC 69, Ovarian 68, Thymic 51, Esophageal 42, Glioma 40, Renal 31, Melanoma 21, post_BMT 19, Small cell bladder 8) and `chip antibody` (H3K4me3 578, H3K27ac 309, MeDIP 301, LPWGS 272, PanH3ac 79). Supplementary: 2,803 BED files (fragments and peaks), 121 GB in total; "missing raw files are due to patient privacy concerns".
- Use case: an oncologist subtypes a cancer from a blood draw where a biopsy is hard (NEPC vs prostate adenocarcinoma, SCLC vs NSCLC), as the GEO summary states the aim ("to inform clinical decisions in cancer care"). Fit direct for the subtyping pairs, approximate for 15-way cancer type; collection: patients and controls sampled over years, no dates; several profiles (marks, replicates) per person; type Clinical Study.
- Split: leaf L-FORCED.groups (Grouped · `ForcedGroupedFromTemporal`, by individual) because later patients are the use case [CLI.meets], no date per row [CLI.dated], no order [ORDER.order]; open: the individual key across the sample titles (e.g. `advPC_18_JS8584_S123` and `advPC_18_JS8585_S96`), and which assay to take (MeDIP alone: 301 profiles).
- Siblings and duplicates: `cfmedip_plasma_cancer_detection` (GSE275598, 93 samples) and `cfchip_sclc_subtyping` (Zenodo 13766909, Friedman lab, 442 samples) are related tasks from other groups (PROV-7); `cfdna_targeted_methylation_gse97923`, `cfdna_5hmc_cancer_detection` are other cfDNA tasks. No duplicate.
- Better data: none found (quick look: the cfChIP Zenodo record has gene counts for 442 samples, a different lab and assay).
- Papers and pages: Baca et al. 2023 (PMID 37865722) and the two follow-ups on the GEO page (not read).
- Metric: not checked (the papers not read); fallback until then.
- Risks for /add-dataset: features to build by binning fragment BEDs (our processing choices: `Needs extensive data wrangling`); controls (Healthy, post_BMT) and cancers may come from different collections (`Selection Bias`, LEAK-13); several profiles per person (LEAK-17); classes of 8 to 21 samples per assay (TP-5).
- Priority: gap + (multiclass is thin), use case 0 (approximate for the type task), source + (GEO, papers), shape 0 (301 to 966 profiles per assay, a table to build), risk - (features to build); a score of 2.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- MeDIP / cfChIP profiles (GSE243474): ME2 (and parked cfChIP task): cancer type from 301 MeDIP profiles (1,539 profiles in the series overall per the parked list); access: open (GEO); the paper's use: Proposal only, no experiments: candidate set for ME2 and the parked plasma histone task; remarks: Counts per region; check which sub-assays carry labels.
