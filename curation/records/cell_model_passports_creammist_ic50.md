---
unique_name: cell_model_passports_creammist_ic50
name: Cell Model Passports expression + CREAMMIST drug response (pan-cancer cell lines, 10 drugs)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2023'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cellmodelpassports.sanger.ac.uk/downloads
- https://creammist.mtms.dev/doc/bulk/
- https://doi.org/10.1093/nar/gkac911
- https://doi.org/10.1093/nar/gky872
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: pan-cancer cell lines (1,177-1,202 per drug) with Sanger Cell Model Passports expression and CREAMMIST's integrated IC50 for ten drugs, GeneICL's `CMP` regression tasks; open preclinical data with a documented integration, but which ten drugs and which IC50 summary GeneICL used are not stated, and cell lines only stand in for patients.
- Source: labels from CREAMMIST, Yingtaweesittikul et al., "CREAMMIST: an integrative probabilistic database for cancer drug response prediction", Nucleic Acids Research 51(D1):D1242-D1248, 2023 (doi 10.1093/nar/gkac911, PMID 36259664; Genome Institute of Singapore), a Bayesian integration of the dose-response points of CCLE, GDSC1, GDSC2, CTRP1 and CTRP2 into one curve per cell line and drug with its uncertainty (1,325 cell lines of 31 cancer types, 1,132 drugs, 829,782 pairs, 14,174,707 dose-response points, per its listing); expression from Cell Model Passports, van der Meer et al., NAR 47(D1):D923-D929, 2019 (doi 10.1093/nar/gky872; Wellcome Sanger Institute). GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, Table 3): "CMP 1177-1202 reg IC50 drug sensitivity of pan-cancer cell lines for 10 drugs", footnote "Bulk gene expression data from Cell Model Passports (CMP). Corresponding labels are from CREAMMIST, which integrates drug-response curves from GDSC, CCLE, CTRP, and PRISM" (the NAR paper lists no PRISM); the paper names the download pages (cellmodelpassports.sanger.ac.uk/downloads, creammist.mtms.dev/doc/bulk/) but not the ten drugs. The CREAMMIST bulk page timed out on 2026-12-01.
- Use case: a translational oncology group predicts a tumour model's sensitivity to a drug from its expression profile, to pick models and biomarkers for a drug before screening (CREAMMIST names "identifying biomarkers, choosing drug concentrations for experiments, and training machine learning models"); fit approximate (cell lines stand for patients' tumours). Collection: `Samples: No Time Dimension` (a panel of established cell lines; the screens ran over years, but no dated item is published with CREAMMIST); type `Experimental Results` (a mostly closed panel of cell lines measured by screening labs).
- Split: leaf [L-EXP.random] because [EXP.meets] a new cell line of the kinds the panel holds and [EXP.repeated] one integrated value per cell line and drug; open: whether the use case is a new cancer type ([L-EXP.kind], tissue from Cell Model Passports' annotation as the key), and whether a cell line's other drugs may join as features (they would not be known for a new model).
- Siblings and duplicates: `beataml2_ex_vivo_drug_response` (`TBD -> Yes`, 2; patient AML cells ex vivo, GeneICL's other ten drug tasks), `gse115525_all_prednisolone_lc50` (this batch; patient ALL cells), `target_pediatric_relapse_transcriptome`, `tahoe100m_*` (single-cell perturbation, another task); no record of GDSC, CTRP, CCLE drug response or DepMap (grep gdsc, ctrp, depmap, creammist, cell model passports). External collections: GeneICL; the IMPROVE and DrEval benchmarks (GDSC, PRISM) are named in the curator's Zotero item 13 and parked, without records.
- Better data: none found beyond its own sources: GDSC1/GDSC2 and CTRP are the screens CREAMMIST integrates (the first publications of the measurements), DepMap PRISM repurposing a separate screen with other drugs; none adds cell lines for the same drugs (quick look only).
- Papers and pages: CREAMMIST (NAR 2023), Cell Model Passports (NAR 2019), GDSC (Yang et al. 2012), CCLE (Barretina et al. 2012), CTRP (Rees et al. 2016); GeneICL (arXiv 2610.08694, 2026).
- Metric: none found for prediction in CREAMMIST (a database paper); GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `rmse` on the IC50's log scale (MET-5, MET-8); inputs none.
- Risks for /add-dataset: which ten drugs and which CREAMMIST summary (posterior IC50, AUC, at which dose range) GeneICL took, not documented (USE-5); an IC50 extrapolated beyond the tested doses is a model value, not a measurement (check CREAMMIST's flags, PROV-3); ten drug tasks or one multi-target table; the join of Cell Model Passports' model ids to CREAMMIST's cell line names; tissue type may carry much of the signal (a tissue-only baseline, TP-4); about 20,000 gene columns normalised per sample (no transform across samples, LEAK-30); the GDSC terms on redistribution (sources_access.md).
- Priority: gap 0 (biology & life sciences and regression are not thin), use case 0 (approximate fit), source + (two NAR database papers from Sanger and A*STAR), shape + (about 1,200 cell lines, about 20,000 genes, tissue types), risk - (the drugs and the IC50 summary undocumented).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- Cell Model Passports expression + CREAMMIST drug response (pan-cancer cell lines, 10 drugs): IC50 per drug from cell-line expression; regression x10; n=1,177-1,202 per drug; access: open (Sanger terms; GDSC terms non-transferable per item 13); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Harmonised from GDSC, CCLE, CTRP, PRISM; drug-response cell-line data already covered by IMPROVE/DrEval/TabBioMed. No record (grep creammist, cell model passports).
