---
unique_name: gse157657_tb_treatment_response
name: 'GSE157657: anti-tuberculosis therapy response from whole blood'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- Panel Data
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Entities: Recur'
- 'Target: Varying Delay'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2021'
collection_period: Sep 2015 - Sep 2018
domain: medical & healthcare
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157657
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE157nnn/GSE157657/suppl/GSE157657_norm.data.txt.gz
- https://pubmed.ncbi.nlm.nih.gov/34491266/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: longitudinal whole-blood RNA-seq of TB patients in Leicester (760 samples, 113 participants); GeneICL's 4-class "treatment response" is a grouping of each patient's own transcriptional trajectory, not a clinical outcome, so the task needs a new target (standard against extended treatment is the candidate), and GSE89403 holds a clinical treatment-outcome task with more patients.
- Source: Tabone, ..., O'Garra (Francis Crick Institute, University Hospitals of Leicester), "Blood transcriptomics reveal the evolution and resolution of the immune response in tuberculosis", J Exp Med 2021 (PMID 34491266, PMC8493863); GEO GSE157657, public 2021-09-04. As published: 760 samples of 113 patient ids (GEO characteristics): TB patients sampled before anti-TB treatment (ATT) and at set time points up to a year after, TB progressors among contacts, 38 controls; characteristics `days_from_att`, `subgroup_att` (Long_ATT, Short_ATT, Difficult TB Cases, Outbreak TB strain, TB Drug Resistance, Control), `response_group` (similar, weaker, stronger_initial, stronger_delayed), smear, culture, IGRA, resistance, ethnicity, birth place, age, sex; one normalised table `GSE157657_norm.data.txt.gz`. "Between September 2015 and September 2018, longitudinal cohorts of active TB and TB contacts were recruited from the clinical TB service at Glenfield Hospital" (Methods). GeneICL's 59 rows are the pre-treatment samples of the 59 patients with a `response_group` (similar 22, weaker 18, stronger_delayed 12, stronger_initial 7; counted from the series matrix).
- The target as GeneICL took it: "Each patient has been classified according to its transcriptional profile response, from TREAT-TB212 gene signature into expected ...; weaker ...; stronger initial ...; stronger delayed" (Fig. 7H legend), drawn as "the mean molecular distance from T0"; and "the TREAT-TB212 signature did not show a clear transcriptional response trend according to their clinical definition except for most of the drug-resistant group" (Results). The label is the distance of later samples from the baseline sample, which is the input row (SEL-5 in part; USE-5: no actor acts on it).
- Use case: the TB physician at diagnosis who would plan a longer course; the source names the need: "to evaluate robustly the duration of treatment required in TB patients to adapt drug treatment regimens"; "TB patients received either standard anti-TB treatment (ATT; 200 d or less) or extended ATT (>200 d ...), according to their clinical assessment through treatment". Re-targeted to `subgroup_att` Long against Short at baseline: about 39 against 16 patients with a pre-treatment sample (counted from the characteristics), fit approximate (the extension is a clinician's call during treatment, with smear-positive patients mostly extended). Collection: participants recruited over three years without a date per row, visits ordered by `days_from_att` within each patient (Time: Within Entity); type Panel Data (most rows from patients seen at several visits, SPLIT-34 rule 1).
- Split: leaf L-PAN.new-units (Grouped · `UnseenGroup`, new units) because the model predicts for new patients after the data ([PAN.when] after it, [PAN.units] only new units); one baseline row per patient, so the grouping is trivial; open: none beyond the target.
- Siblings and duplicates: `gse107995_tb_progression` (another GeneICL TB task, a different series); `treats_tb_crp_screening`, `coda_tb_clinical_triage` (TB diagnosis from other data). No other record holds GSE157657 (grep). External collections: GeneICL (task GSE157657, n = 59, 4-class).
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89403 (Thompson et al., Tuberculosis 2017, PMID 29050771; Catch-Up / Tuberculosis Treatment Response Cohort, South Africa: 914 samples of 100 TB cases and 38 controls at the start of treatment and weeks 1, 4 and 24; cases categorised "by the nature of their response as definite, probable or possible cure", with time to culture negativity; whether treatment failures are labelled not checked) against 59 here; no record yet (grep GSE89403).
- Papers and pages: Tabone et al. 2021; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4); the paper ranks no predictor; fallback `roc_auc` for the re-targeted binary task (`log_loss` if the 4 classes stayed) (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: the GeneICL target is no target (SEL-5, USE-5; re-target or drop); the extended-treatment label is set during treatment from clinical response and drug resistance (resistance and smear columns may encode it, LEAK-10); 16 short-course patients (TP-5); keep only pre-treatment samples (USE-3); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (binary once re-targeted), use case 0 (approximate), source + (peer-reviewed paper, GEO), shape 0 (about 55 to 59 patients), risk - (target to rebuild, better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE157657: anti-tuberculosis therapy response from whole blood: anti-tuberculosis therapy response from whole blood; multiclass (4); n=59 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
