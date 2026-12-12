---
unique_name: cfchip_sclc_subtyping
name: Plasma cell-free nucleosome / cfChIP, SCLC subtyping (Zenodo 13766909)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
- Many features
original_source: Other
year: '2024'
domain: medical & healthcare
source_links:
- https://zenodo.org/records/13766909
- https://doi.org/10.1172/JCI202151
- https://github.com/Nir-Friedman-Lab/SCLC_cfChIPseq
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: H3K4me3 cfChIP-seq promoter signal of about 441 plasma samples (SCLC, other neuroendocrine carcinomas, NSCLC, colorectal cancer, healthy donors), released as an open gene x sample matrix; cancer type from a blood draw is a real liquid-biopsy task, but the per-sample labels are not in the Zenodo files and the subtype labels exist for only about 49-73 samples.
- Source: Zenodo 10.5281/zenodo.13766909 (2024-09-16, CC BY 4.0), Fialkoff and Friedman, Hebrew University: "Subtyping of Small Cell Lung Cancer using plasma cell-free nucleosomes", 442 plasma samples; files `GeneCounts.gz` (67.6 MB, genes x plasma samples, normalised promoter coverage) and `RNAcpm.gz` (tumour RNA-seq CPM). Paper: Fialkoff, Takahashi, Sharkia et al., "Plasma nucleosome profiling reports on tumor burden and molecular subtypes in small cell lung cancer", J Clin Invest 136(19):e202151 (2026-10-01), doi 10.1172/JCI202151 (preprint bioRxiv 2022.06.24.497386), NCI and Hebrew University. Data availability (JCI): source data in a "Supporting Data Values" workbook, matrices on Zenodo, plasma reads in EGA, tumour RNA-seq in dbGaP phs003628.v1.p1; per-patient information in Supplemental Table 1 (not opened).
- Use case: an oncologist infers an SCLC patient's tumour burden and transcription-factor subtype (ASCL1, NEUROD1, POU2F3, ATOH1) from plasma when a biopsy is not feasible, "a liquid biopsy for tumor burden, tumor state, and subtype, not a replacement for tissue pathology" (JCI abstract). Fit approximate: subtype labels come from the matched tumour's RNA at fixed CPM cut-offs (ASCL1 10, NEUROD1 60, POU2F3 40, ATOH1 4; Methods), for the samples with matched tumours only; the cancer-type label (SCLC, NEC, NSCLC, CRC, healthy) is cohort membership. Collection: trial patients sampled at several time points (SCLC patients gave 195 plasma samples), no date in the Zenodo files; type Clinical Study.
- Split: leaf [L-FORCED.groups] (Grouped · `ForcedGroupedFromTemporal`, the patient) because the use case meets later patients of the same centres [CLI.meets], no date per patient is released [CLI.dated] and no order can be rebuilt (Order and windows step → Forced step); open: whether Supplemental Table 1 gives the centre (NCI, Hadassah, NCC Japan, Northwestern) for a place split, and the time points per patient.
- Siblings and duplicates: `gse243474_cfdna_medip_profiles` (this run: Baca et al., Nat Med 2023, Freedman lab, DFCI; 966 cfChIP-seq, 301 MeDIP-seq and 272 LPWGS profiles from 433 people with 15 cancers) is a related plasma-epigenomics task from another lab, no duplicate; `cancerseek_blood_cancer_detection` (`TBD -> Yes`) a related liquid-biopsy task. External collections: none found.
- Better data: the GSE243474 series (record `gse243474_cfdna_medip_profiles`): more cfChIP profiles (966 against 442) and more cancer types, from 2023; the same kind of task (cancer type from plasma histone ChIP), not SCLC subtypes.
- Papers and pages: JCI 2026 (above); code https://github.com/Nir-Friedman-Lab/SCLC_cfChIPseq (`subtype_classifiers.R`, `classification_ROC.R`).
- Metric: the paper shows ROC curves for single-gene subtype calls in 49 plasma samples with SCLC score above 0.1 (Fig. 5B), no numeric AUC and no trained classifier ("bypassed the need for independent 'train test' validation sets"); none ranked, so the fallback `log_loss` for the cancer type or `roc_auc` for a binary subtype call (MET-5, MET-8).
- Risks for /add-dataset: labels must come from the JCI supplement or the Supporting Data Values workbook, matched to the matrix's sample names (unverified); several samples per patient (group by patient, SPLIT-24); controls collected apart from cases (`Selection Bias`, possible Class-dependent Recording by site and batch, LEAK-39); about 25,000 promoters against 442 samples; the subtype task has about 49-73 labelled samples (TP-5).
- Priority: gap + (multiclass is thin), use case 0 (stated by the source, approximate fit), source + (JCI paper, Zenodo, code), shape 0 (442 samples, repeated patients), risk - (labels not in the release; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Plasma cell-free nucleosome / cfChIP, SCLC subtyping (Zenodo 13766909): Parked: cancer type/subtype from plasma histone ChIP; ~25,000 promoters x 442 samples; access: open (CC BY 4.0); the paper's use: Proposal only, no experiments: parked candidate (strongest histone task found); remarks: Very wide, small n.
