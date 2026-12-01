---
unique_name: uromol2021_nmibc_recurrence
name: UROMOL2021 non-muscle-invasive bladder cancer (EGA)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Unknown'
- 'Target: Varying Delay'
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://ega-archive.org/studies/EGAS00001004693
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: bulk RNA-seq of 535 non-muscle-invasive bladder cancers with recurrence and progression follow-up, seven times the patients of the GEO BCG cohort, but under controlled access.
- Source: Lindskrog, Prip, ..., Dyrskjot, "An integrated multi-omics analysis identifies prognostic molecular subtypes of non-muscle-invasive bladder cancer", Nature Communications 12:2301, 2021 (doi 10.1038/s41467-021-22465-w, PMC8052448); the UROMOL project, EGA study EGAS00001004693 (dataset EGAD00001006656 per a sibling record). As published (search result): tumours of 834 patients in the project, bulk RNA-seq of 535 patients (395 Ta, 137 T1, 3 CIS), an expansion of an earlier 460-patient cohort; four transcriptomic classes; a 1,228-sample validation set classified with an online tool (nmibc-class.dk). The columns of the shared files were not seen.
- Use case: after transurethral resection the urologist decides on intravesical therapy and the cystoscopy schedule from the recurrence and progression risk; fit approximate (follow-up, treatment mix). Collection: patients enrolled by the UROMOL project at several hospitals; no date per sample seen (`Samples: Unknown`); recurrence and progression after a varying delay (`Target: Varying Delay`). Type Clinical Study.
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, the hospital) if [CLI.meets] is another hospital and the files name it; else L-FORCED.random; open: the hospital column, the access terms.
- Siblings and duplicates: `gse154261_nmibc_recurrence`, `gse294705_nmibc_bcg_recurrence`, `gse176178_bladder_bcg_response` (smaller bladder cohorts, found for them); the 460-patient earlier UROMOL cohort is part of this one (no record). External collections: not found.
- Better data: found as better data for `gse154261_nmibc_recurrence` and `gse294705_nmibc_bcg_recurrence`.
- Papers and pages: Lindskrog et al. 2021 (abstract via search); the data availability statement and the processed-file availability were not read.
- Metric: none found in the search result, so the fallback `roc_auc` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: controlled access through the EGA (a data access agreement, no reject by itself); whether processed expression and clinical tables are public (unchecked); censoring (USE-5); time-to-event columns carry the label (LEAK-10); the transcriptomic class is derived from the same expression (a derived label, not to be used as an input).
- Priority: gap 0, use case + , source + (Nature Communications, EGA), shape 0 (535), risk - (controlled access, censoring).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse154261_nmibc_recurrence, gse294705_nmibc_bcg_recurrence`: RNA-seq of 535 NMIBC patients with recurrence and progression follow-up (Lindskrog et al. 2021); controlled access.
