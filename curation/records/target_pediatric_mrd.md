---
unique_name: target_pediatric_mrd
name: 'TARGET: minimal residual disease level'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Two-Regime Zeros
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: GOV Website
collection_period: 1996-2011
domain: medical & healthcare
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://portal.gdc.cancer.gov/
- https://portal.gdc.cancer.gov/projects/TARGET-AML
- https://portal.gdc.cancer.gov/projects/TARGET-ALL-P2
- https://github.com/BoevaLab/GeneICL
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: minimal residual disease after the first course of therapy, from the diagnostic RNA-seq of TARGET leukaemias (GeneICL's `TARGET::mrd`, regression, n = 453); a real prognostic quantity, but it is measured anyway about a month later, the target is mostly exact zeros under assay-dependent detection limits, and GeneICL's label code (project, time point, unit) is not public.
- Source: NCI's TARGET program on the GDC. Clinical files (open; previewed 2026-12-01): `TARGET_AML_ClinicalData_Discovery_20230720.xlsx`, 465 patients x 64 columns, with `MRD at end of course 1` (Yes/No), `MRD % at end of course 1` (328 values, 200 of them 0), the same for course 2 (291 values, 226 zero), `Year of Diagnosis` 1996-2010, `Protocol` (AAML0531 295, AAML03P1 97, CCG2961 55); `TARGET_ALL_ClinicalData_Phase_II_Validation_20230727.xlsx`, 766 patients x 44 columns, with `MRD Day 8` (227 values), `MRD Day 29` (763 values, 452 zero), `MRD Day 29 Sensitivity` (0.01 for 416, 0.001 for 196), `MRD End Consolidation` (48), `Year of Diagnosis` 2005-2011, `Protocol` (AALL0232, AALL0331, AALL0434). Cases with gene expression files: AML 2,281, ALL-P2 469, ALL-P3 110, ALL-P1 12 (GDC API). GeneICL (arXiv 2610.08694) lists `TARGET::mrd`, regression, n = 453, without saying which project or time point; 453 fits neither file alone.
- Use case: at diagnosis, the oncologist would assign a provisional risk group before the end-of-induction MRD result, which COG protocols use to stratify therapy; ours to state; fit weak, since the MRD itself arrives about four weeks later and decides (USE-2 doubt). Collection: `Samples: Over Time`, `Time: Dated` (`Year of Diagnosis`), `Target: Fixed Delay` (end of course 1 or day 29 of induction), `Entities: Recur` (TARGET holds diagnostic, remission and relapse samples per patient); type `Dated Event Log` (SPLIT-34 rule 3).
- Split: leaf `L-ORDER.windows` on the year of diagnosis (`LOG.meets` cases after the data, `ORDER.order` yes, gap of one course), a patient's samples together; open: the windows check, and the protocol, which changes with the year (AAML0531 against CCG2961), so a temporal split also tests a new protocol.
- Siblings and duplicates: `target_pediatric_relapse_transcriptome` (`TBD -> Yes`, 2; same TARGET RNA-seq, relapse: a distinct target, PROV-7); `target_nbl_inss_stage` (screened today); `beataml2_ex_vivo_drug_response` (adult AML, another target); `gse115525_all_prednisolone_lc50` (ALL drug response, another source). External collections: GeneICL.
- Better data: none found in a quick look (TARGET AML is the largest public paediatric AML expression cohort with MRD; larger paediatric ALL RNA-seq cohorts sit in controlled-access St. Jude Cloud or dbGaP releases with MRD not found in an open table).
- Papers and pages: the GDC project pages, API and the two clinical files; Bolouri et al., Nat Med 2018 (TARGET AML, not read); GeneICL.
- Metric: none found from a source that set the task (GeneICL reports Pearson, Spearman and R² together for its regressions); so the fallback `rmse` (MET-1, MET-8), on a scale to choose (log or a binary MRD-positive at the protocol's threshold, which the files also carry as Yes/No; USE-5, the curator's call); inputs none.
- Risks for /add-dataset: an undocumented label (project, time point, unit) to rebuild from the clinical files (USE-5); the target is mostly exact zeros below detection limits that differ by assay (0.01% against 0.001% in ALL), a censored measurement rather than a value (`Two-Regime Zeros`; the binary `MRD at end of course 1` column is the cleaner target); AML and ALL pooled would let the disease carry the signal (TP-4 baseline); only diagnostic samples may enter (relapse and remission samples exist, LEAK); samples per patient (SPLIT-24).
- Priority: gap 0 (medical and regression not thin), use case 0 (ours, weak), source + (NCI TARGET, documented clinical files), shape 0 (453 samples), risk - (undocumented label, zero-inflated censored target).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- TARGET: minimal residual disease level: MRD level from diagnostic tumour RNA-seq; regression; n=453; access: open (GDC); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; related records: `target_pediatric_relapse_transcriptome` (TBD -> Yes); remarks: Mentioned in the TARGET relapse record (TARGET::mrd); no own record. Likely AML/ALL projects.
