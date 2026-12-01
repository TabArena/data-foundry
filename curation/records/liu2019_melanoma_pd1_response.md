---
unique_name: liu2019_melanoma_pd1_response
name: Liu 2019 anti-PD-1 melanoma (dbGaP)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Tiny Data
- Many features
original_source: Other
year: '2019'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://pubmed.ncbi.nlm.nih.gov/31792460/
- https://doi.org/10.1038/s41591-019-0654-5
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: response to anti-PD-1 in metastatic melanoma from pre-treatment exome and transcriptome (144 patients, RNA for 121), a real treatment decision, but tiny and with the sequencing behind a dbGaP data access committee.
- Source: Liu et al. 2019, "Integrative molecular and clinical modeling of clinical outcomes to PD1 blockade in patients with metastatic melanoma", Nature Medicine 25:1916-1927 (doi 10.1038/s41591-019-0654-5). As published: "a clinically annotated cohort of patients with melanoma (n = 144) treated with anti-PD1 ICB, with whole-exome and whole-transcriptome sequencing of pre-treatment tumors"; the full text: WES for 144 and RNA-seq for 121 patients; clinical annotation and response in the supplement (not read); raw data controlled at dbGaP (the proposal names it; accession not checked). Access by a DAC is no criterion (EV-4).
- Use case: an oncologist deciding on anti-PD-1 for a patient with metastatic melanoma from the pre-treatment biopsy; fit direct for the label (all treated, a multi-centre cohort). Collection: patients treated over several years, no date per row known; response read during follow-up; type Clinical Study.
- Split: leaf [L-FORCED.random] (Random · `ForcedIIDFromTemporal`), the same walk as `imvigor210_checkpoint_response`: later patients, no date, no order, no unit. Open: whether prior anti-CTLA-4 exposure (a column in the paper's model) defines groups, and whether the supplement's processed tables carry expression or only clinical and mutation summaries.
- Siblings and duplicates: `imvigor210_checkpoint_response`, `gide_melanoma_checkpoint_response`, `gse78220_melanoma_antipd1_response` (this run): other cohorts, no duplicate.
- Better data: CRI iAtlas immune checkpoint inhibitor modules (https://www.cri-iatlas.org/, Synapse; ISB and the Cancer Research Institute, 2020), 12 trials harmonised; whether Liu 2019 is among them is not verified; no record.
- Papers and pages: Liu et al. 2019; reanalyses in TIDE and iAtlas-style pooled studies.
- Metric: none read (the paper's modelling section was not opened; it fits a multivariable clinical-genomic model whose reported criterion is not checked), so the fallback until read (`roc_auc`, `log_loss`; MET-1, MET-5).
- Risks for /add-dataset: whether open processed expression exists at all, else controlled access only; tiny (121 with RNA; TP-5, TP-8); responder rule; on-treatment variables (LEAK-10).
- Priority: gap 0, use case + (a treatment decision), source + (Nature Medicine paper), shape 0 (144 patients), risk - (controlled data, better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Liu 2019 anti-PD-1 melanoma (dbGaP): R1: response; 144 patients; access: restricted (dbGaP DAC); the paper's use: Proposal only, no experiments: R1 cohort; remarks: Controlled access.
