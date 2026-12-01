---
unique_name: tcga_atac_seq_tumours
name: TCGA ATAC-seq (Corces 2018, 410 tumours)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Many features
original_source: GOV Website
year: '2018'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://gdc.cancer.gov/about-data/publications/ATACseq-AWG
- https://doi.org/10.1126/science.aav1898
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: chromatin accessibility of 410 TCGA tumours of 23 cancer types; the tumour-type task it allows is the one `tcga_pancancer_tumor_type` covers with about 10,000 tumours of the same programme, and the proposal that names it parks it as trivially predictable.
- Source: Corces et al. 2018, "The chromatin accessibility landscape of primary human cancers", Science 362:eaav1898 (doi 10.1126/science.aav1898); GDC publication page: "410 tumor samples spanning 23 cancer types"; open files: pan-cancer raw and normalised count matrices (RDS, TXT), cancer-type-specific matrices, pan-cancer and per-type peak sets, a lookup table of TCGA sample identifiers, bigWigs per cohort, supplements S1-S10 (S1: cancer types, donor characteristics, sequencing statistics); the base-level mutation file is controlled. Rows and peaks not counted here (the paper reports about 560k pan-cancer peaks and technical replicates per sample).
- Use case: a pathologist or molecular tumour board determining the tissue of origin of a metastasis (cancer of unknown primary) from a molecular profile; the source is an atlas (discovery), the use case ours, as for `tcga_pancancer_tumor_type`; fit approximate (primary tumours of known type). Collection: banked specimens profiled once (no time dimension); replicates and donors recur; the type is set by pathology before profiling; type Experimental Results.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the donor) because a new tumour of the kinds the data holds ([EXP.meets] a new item) and replicates per sample and donor ([EXP.repeated] yes). Open: none beyond replicate handling (LEAK-19).
- Siblings and duplicates: `tcga_pancancer_tumor_type` (`TBD -> Yes`, 3: the same TCGA programme and task, RNA-seq of about 10,000 primary tumours) is a superset of the tumours but another assay, so not the same data (PROV-7 needs a distinct task, which this lacks: a PROV-6 question for the curator); `tcga_splicing_psi`, `tcga_multiomics_pfi_survival` and the other TCGA records: other tasks.
- Better data: `tcga_pancancer_tumor_type` (GDC PanCanAtlas, 2018, about 10,000 tumours of 33 types against 410 of 23), already a record.
- Papers and pages: Corces et al. 2018; the proposal (item 13) parks it ("cancer type trivially predictable") as an extra block.
- Metric: none (an atlas; the GDC page and abstract read), so the fallback (multiclass `log_loss`; MET-8).
- Risks for /add-dataset: the normalised matrix is quantile-normalised over all samples (use raw counts, LEAK-30); about 560k peak features on 410 rows; clustering-derived subgroups must not be targets (SEL-4); probably trivial (TP-4).
- Priority: gap 0, use case 0 (written by us), source + (Science paper, GDC), shape - (410 tumours), risk - (better data in an existing record).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- TCGA ATAC-seq (Corces 2018, 410 tumours): Extra sparse block for MO1; parked as standalone (cancer type trivially predictable); access: open; the paper's use: Proposal only, no experiments: parked; extra block in MO1; remarks: Parked by the proposal itself.
