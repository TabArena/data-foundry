---
unique_name: tb_treatment_outcome_gse89403
name: TB treatment response cohort (GSE89403)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Many features
original_source: Other
year: '2017'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89403
- https://pubmed.ncbi.nlm.nih.gov/29050771/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: blood RNA-seq of 100 TB patients at diagnosis and at days 7, week 4 and week 24 of treatment, with the clinical cure class assigned afterwards (definite, probable, possible cure, not cured); a real treatment-monitoring question and a clinical label, but 100 patients, a handful not cured, and replicates in the rows; found as better data for `gse157657_tb_treatment_response`.
- Source: Thompson, Du, Malherbe, ..., Walzl and Zak (Catalysis TB-Biomarker Consortium), "Host blood RNA signatures predict the outcome of tuberculosis treatment", Tuberculosis 107:48-58, 2017 (PMID 29050771); GEO GSE89403, "A blood RNA signature for predicting the treatment outcome in the Tuberculosis Treatment Response Cohort", public 2017-11-01, Illumina HiSeq (GPL11154). As published (series matrix read 2026-12-01): 914 samples, "100 cases and 38 controls. Most of the samples have 2 technical replicates ... Samples from the TB cases have been collected on the start day of TB treatment and on 1,4 and 24 weeks after treatment"; 142 `subject` ids; `disease state` TB 746, healthy controls 78, MTP controls 40, lung-diagnosis controls 36; `treatmentresult` (by sample) definite cure 568, probable cure 66, possible cure 44, not cured 56, unevaluable 12, NA 168; `time` (DX 272, day_7 198, week_4 226, week_24 192, week_8 18); `timetonegativity` (week 4 to 24), MGIT and Xpert values, TGRV; supplementary raw counts, log2 expression and junction counts.
- Use case: the TB clinician at diagnosis or after a week of treatment deciding who needs extended treatment or a closer check, from the blood; the cure class is the source's own outcome ("categorized by the nature of their response as definite, probable or possible cure"); fit approximate (the not-cured class is about 56 sample rows, so perhaps 8 patients, not counted per patient). Collection: patients treated over an undated period, visits ordered within each patient (`Samples: Over Time`, `Time: Within Entity`), the cure class set after treatment (`Target: Varying Delay`), 4 visits and 2 replicates per patient (`Entities: Recur`); type `Panel Data` (most rows from patients seen at several visits, SPLIT-34 rule 1).
- Split: leaf [L-PAN.new-units] (Grouped · `UnseenGroup`, new units) because the model predicts for new patients after the data ([PAN.when] after it, [PAN.units] only new units); one baseline row per patient, so the grouping is trivial once only the diagnosis visit enters; open: whether the cure class is binary (definite against the rest) or ordinal, and which visit is the prediction moment.
- Siblings and duplicates: `gse157657_tb_treatment_response` (found for; the Leicester cohort), `gse107995_tb_progression`, `gc6_tb_progression_gse94438`, `acs_tb_progression_gse79362` (progression, not treatment); no other record holds GSE89403 (grep; none in the draft PR records).
- Better data: found as better data for `gse157657_tb_treatment_response`. Nothing larger on a quick look.
- Papers and pages: Thompson et al. 2017 (abstract not re-read; the paper's metric from memory is the signature's accuracy for predicting treatment outcome).
- Metric: none found on the GEO page, the paper's evaluation was not read; so the fallback `log_loss` for the cure classes, `roc_auc` if binarised (MET-1, MET-5, MET-8); inputs the patient id for grouping (ships as `subject`).
- Risks for /add-dataset: the label is set from culture after treatment, and the later visits (`time` week 4 or 24, MGIT, Xpert, `timetonegativity`) are consequences of it (LEAK-10, USE-3): keep the diagnosis-visit rows and drop those columns; technical replicates must be merged, not split across folds (LEAK-19); few not-cured patients (TP-5, TP-8); controls have no cure class (drop); about 20k genes on 100 patients.
- Priority: gap 0 (multiclass is thin; binary once re-targeted), use case + (a clinical outcome the clinician acts on), source 0 (a consortium paper in Tuberculosis), shape - (100 patients, few not cured), risk - (replicates, tiny minority).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse157657_tb_treatment_response`: 914 samples of 100 TB cases and 38 controls at the start of treatment and weeks 1, 4 and 24, with cure classes (Thompson et al. 2017).
