---
unique_name: platelet_rna_pancancer_gse183635
name: Tumour-educated platelet RNA, 18 tumour types (GSE183635)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Unknown'
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE183635
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 2,351 tumour-educated platelet RNA-seq samples (18 tumour types, 390 asymptomatic and 333 symptomatic controls), about eight times the 285-sample Best 2015 set; a liquid-biopsy task with a research-stage use case.
- Source: In 't Veld, ..., Wurdinger, "Detection and localization of early- and late-stage cancers using platelet RNA", Cancer Cell 2022 (PMID 36055228; a second paper PMID 37291189); GEO GSE183635 (submitted 2021-09-07, last update 2023-06-12). As published (GEO text read): "RNA-sequencing data of 2351 blood platelet samples, including 1628 patients with stage I-IV cancer (of which 18 different tumor types), 390 asymptomatic controls and 333 symptomatic controls", HiSeq 2500/4000; per-sample `classification group` (malignant or nonMalignant) and `patient group` (for example Asymptomatic Controls); supplementary file: the count matrix as an RData object (`GSE183635_TEP_Count_Matrix.RData.gz`, plus a TSO-filtered variant).
- Use case: a blood draw from a person with a suspicion of cancer is classified as cancer or control and, if cancer, assigned its tumour type (detection and localisation); fit approximate (a research biomarker, not a clinical test; the controls are from set recruitment). Collection: platelets isolated from EDTA blood at several hospitals; no dates, batches or hospitals in the series fields seen (`Samples: Unknown`); the label is the diagnosis at the draw. Type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`) because [CLI.meets] is other hospitals and the release names no site [PLACE.several]; L-PLACE.groups if the sample name encodes the hospital (the first sample is "Vumc-HD-108-TR924", so a site prefix may exist); open: that, and the sequencing batches.
- Siblings and duplicates: `gse68086_platelet_pancancer` (Best 2015, likely contained in this set, PROV-4: check the overlap by sample ids before adding both) and `gse156902_platelet_brain_tumour`. External collections: not found.
- Better data: found as better data for `gse68086_platelet_pancancer`.
- Papers and pages: In 't Veld et al. 2022; the papers' text not read.
- Metric: none found on the GEO page (the paper reports AUC for detection and accuracy for localisation, unverified), so the fallback `log_loss` for the multiclass task (MET-1, MET-8); inputs none.
- Risks for /add-dataset: samples shared with GSE68086 and GSE156902; an RData count matrix; batch and hospital confounded with the class (controls from different sites than cancers, LEAK-15); library-size normalisation per sample; the target (cancer versus control, or 19 classes) is open.
- Priority: gap + (multiclass), use case 0 (approximate), source + (Cancer Cell), shape + (2,351), risk - (overlap, site-class confound).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse68086_platelet_pancancer`: 2,351 platelet samples, 18 tumour types plus controls (In 't Veld et al. 2022); likely shares samples with GSE68086 and GSE156902.
