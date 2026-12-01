---
unique_name: als_blood_expression_gse112681
name: ALS whole-blood expression with ALS mimics (GSE112681)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- Many features
original_source: Other
year: '2018'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112681
- https://pubmed.ncbi.nlm.nih.gov/29939990/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: whole-blood expression arrays of 1,117 people at a Dutch tertiary referral centre, 397 with ALS, 645 controls and 75 ALS mimics; the largest open ALS blood set and the only one with mimics, but the mimics are in one of the two array batches, controls dominate, and two columns carry the label; found as better data for `gse234297_als_blood_diagnosis`.
- Source: van Rheenen, Diekstra, ..., Veldink et al., "Whole blood transcriptome analysis in amyotrophic lateral sclerosis: a biomarker study", PLoS ONE 13(6):e0198874, 2018 (PMID 29939990); GEO SuperSeries GSE112681, public 2018-04-05, of GSE112676 (HT-12 v3, 741 samples) and GSE112680 (HT-12 v4, 376 samples). The design: "mRNA was obtained from whole blood around the time of diagnosis and expression profiles were compared between ALS patients, controls and mimics in a biomarker design". As published (series matrices read 2026-12-01): v3 ALS 233, controls 508; v4 ALS 164, controls 137, mimics 75; characteristics `Sex`, `diagnosis`, `site_onset` (spinal or bulbar), `age_onset`, `survival_yr`, `censored`; the SuperSeries itself carries only per-sample raw files (RAW.tar), the matrices are in the SubSeries.
- Use case: a neurologist deciding whether a patient with motor symptoms has ALS, from a blood test at the time of diagnosis; fit approximate (most controls are healthy people, not the mimics the clinic sees: `Selection Bias`). Collection: patients and controls collected over an undated period, one sample each, the diagnosis exists with the sample (`Samples: Over Time`, `Time: Lost`); type `Clinical Study`.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`, one place) because a test meets another clinic ([CLI.meets] another site), the data holds one centre with one sample per person ([PLACE.several] no, [PLACE.units] no); open: whether the two array versions are two laboratories or batches (then [L-PLACE.groups]); they are confounded with the class mix.
- Siblings and duplicates: `gse234297_als_blood_diagnosis` (found for; 144 Australian RNA-seq samples, no mimics), `pro_act_als_progression` (another task); no record holds GSE112681 (grep; none in the draft PR records). External collections: none found.
- Better data: found as better data for `gse234297_als_blood_diagnosis`. The sibling's alternative, Zhao et al., Nature Communications 2025 (422 ALS and 272 controls, whole-blood RNA-seq, controlled access on EGA), is RNA-seq but not open.
- Papers and pages: van Rheenen et al. 2018 (not read); the GEO pages (read).
- Metric: none found on the GEO pages; the paper was not read, so the fallback `roc_auc` for ALS against the rest (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `age_onset`, `site_onset` and `survival_yr` are NA for every control, so each encodes the label (LEAK-10, drop them; no age is left for the controls, so age and sex matching cannot be checked, LEAK-15); the class share differs by array version (v3: 31% ALS; v4: 44% ALS, 19% mimics), so a batch-only baseline carries signal (TP-4); the two versions have different probe sets (join on the common ones); expression is normalised in each SubSeries (LEAK-30, rebuild from the raw files if needed); 48k-probe arrays on 1,117 rows.
- Priority: gap 0, use case 0 (approximate, healthy controls), source + (PLoS ONE, GEO), shape + (1,117 people), risk - (label-bearing columns, platform confound, few mimics).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse234297_als_blood_diagnosis`: 1,117 whole-blood samples, ALS against controls and ALS mimics at a Dutch referral centre (van Rheenen et al. 2018).
