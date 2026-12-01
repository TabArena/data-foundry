---
unique_name: cns_tumor_methylation_antwerp_epicv2
name: Antwerp FFPE CNS tumour methylation, EPIC v2 (GSE325845)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- Many features
original_source: Other
year: '2026'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE325845
- https://doi.org/10.1111/bpa.70137
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 3: 205 FFPE CNS tumours of Antwerp University Hospital on EPIC v2 arrays with an integrated WHO CNS5 diagnosis per sample; a real diagnostic task, but small and dominated by two classes (glioblastoma 74, meningioma 65), and in practice another external test site of the reference set already recorded (`cns_tumor_methylation_classification`).
- Source: GEO GSE325845 (submitted 2026-03-24), deposited with Dahnoun, van Kempen, Koljenović, Op de Beeck, Menovsky, Feyen, Ahmed, Sieben and Zwaenepoel, "Clinical evaluation of the CrossNN DNA methylation classifier for central nervous system tumors", Brain Pathol (2026-09-02, online ahead of print), doi 10.1111/bpa.70137 (PMC13537830). As published: `GSE325845_merged_bval2.txt.gz` (beta values) plus IDATs; 205 samples (202 primary CNS tumours, 3 control tissues), sample characteristic `disease` with 25 values: glioblastoma IDH-wildtype 74, meningioma 65, pilocytic astrocytoma 9, oligodendroglioma 8, myxopapillary ependymoma 7, and 20 more of 1-6 samples each.
- Use case: a neuropathologist classifies a CNS tumour from its methylation profile in "routine CNS tumor diagnostics" (abstract); the paper compares the CrossNN and Heidelberg classifiers against the integrated WHO CNS5 diagnosis on "a retrospective cohort" and an independent prospective cohort of 41 (not in this series). Fit direct for a model trained elsewhere and applied here; collection: diagnostic cases of one centre over years, no date in the release; type Clinical Study.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`, one place) because the use case meets another hospital [CLI.meets] and the data holds one centre [PLACE.several]; open: whether patients recur [PLACE.units], and whether the curator would rather use the set as an external test site of `cns_tumor_methylation_classification` (train Heidelberg, test Antwerp), which needs a map from the WHO diagnoses to the Capper classes.
- Siblings and duplicates: `cns_tumor_methylation_classification` (GSE90496, `TBD -> Yes` on main, in draft PR 67) is the same task on the reference set; `cns_tumor_methylation_charite_epic` (GSE289137, 687 samples, `TBD -> 2nd Tier`, this run) and `cns_tumor_methylation_prospective_validation` (GSE109379) are the other validation sets; no duplicate by provenance (another centre, other samples). External collections: none found.
- Better data: the reference set (2,801 patients, 91 classes; record `cns_tumor_methylation_classification`) and the Charité set (687 samples; record `cns_tumor_methylation_charite_epic`).
- Papers and pages: Dahnoun et al. 2026 (above); Capper et al., Nature 2018 (the reference classifier); Yuan et al., Nature Cancer 2025 (crossNN).
- Metric: the paper reports the share of cases classified correctly ("CrossNN correctly classified 88.8% of cases") and concordance with the Heidelberg classifier, an evaluation of fixed classifiers, not a ranked metric for training; so the fallback `log_loss` (MET-5, MET-8).
- Risks for /add-dataset: 25 classes in 205 rows, 20 of them under 7 samples (TP-5, TP-8; a coarser label such as tumour family may be needed); the integrated WHO CNS5 diagnosis can itself rest on a methylation-classifier call, so the label may partly echo the features (USE-5, SEL-5, check per class); about 930,000 EPIC v2 probes need a fold-internal selection (LEAK-31).
- Priority: gap + (multiclass is thin), use case + (routine diagnostic classification, stated by the source), source + (Brain Pathology paper, GEO), shape 0 (205 rows, two dominant classes), risk - (better data for the task: the reference and Charité sets).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Antwerp FFPE CNS tumour methylation, EPIC v2 (GSE325845): ME1 external test: WHO diagnosis from EPIC v2; 205 FFPE samples; access: open (GEO); the paper's use: Proposal only, no experiments: external cross-platform test for ME1; remarks: Small; external validation set rather than a standalone task.
