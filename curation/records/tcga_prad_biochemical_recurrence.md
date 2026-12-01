---
unique_name: tcga_prad_biochemical_recurrence
name: TCGA prostate adenocarcinoma biochemical recurrence (TCGA-PRAD)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
original_source: Other
year: '2015'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://portal.gdc.cancer.gov/projects/TCGA-PRAD
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: open TCGA expression with a recurrence flag for about 431 prostatectomy patients (58 events), four times the patients of GSE54460, but few events and a censored follow-up.
- Source: The Cancer Genome Atlas Research Network, "The Molecular Taxonomy of Primary Prostate Cancer", Cell 2015 (333 tumours in the paper; the project holds about 500 cases); GDC project TCGA-PRAD (open expression files). As published (from the assessment, cBioPortal `prad_tcga`, not re-read): a biochemical-recurrence indicator for about 431 patients with 58 recurrences, with clinical columns (PSA, Gleason, stage, age).
- Use case: after radical prostatectomy the urologist decides on adjuvant radiotherapy or the follow-up schedule from the recurrence risk; fit approximate (follow-up length varies, censoring). Collection: tumours from tissue source sites of the programme, banked over years without a sample date (`Samples: Over Time`, `Time: Lost`); recurrence after a varying delay (`Target: Varying Delay`). Type Clinical Study.
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, the tissue source site in the TCGA barcode) if [CLI.meets] is another hospital and [PLACE.several] passes the enough-groups check; else L-FORCED.random; open: the site sizes and the minimum group of positives.
- Siblings and duplicates: `gse54460_prostate_bcr` and `gse316750_prostate_bcr` (found for them); TCGA records `tcga_multiomics_pfi_survival`, `tcga_pancancer_tumor_type` (may include PRAD for other labels; PROV-4, different target); no PRAD recurrence record. External collections: GDC, cBioPortal, UCSC Xena.
- Better data: found as better data for `gse54460_prostate_bcr` and `gse316750_prostate_bcr`.
- Papers and pages: Abeshouse et al. Cell 2015; the recurrence field's definition was not read.
- Metric: none found (TCGA is a resource), so the fallback `roc_auc` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: only 58 events (a handful per fold, TP-5); censoring of the non-recurrent (fix a horizon, USE-5); recurrence definition and follow-up length; TCGA's open versus controlled files (expression is open).
- Priority: gap 0, use case + , source + (TCGA), shape 0 (431, 58 events), risk - (censoring, few events).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse54460_prostate_bcr, gse316750_prostate_bcr`: recurrence indicator for about 431 patients (58 recurrences), open expression on the GDC.
