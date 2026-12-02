---
unique_name: prism_repurposing_drug_sensitivity
name: 'PRISM Repurposing 20Q2 secondary screen: cell-line sensitivity to related drugs (Broad / DepMap)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
original_source: Other
year: '2020'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://figshare.com/articles/dataset/PRISM_Repurposing_20Q2_Dataset/20564034
- https://doi.org/10.6084/m9.figshare.20564034.v1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 1: the Broad's PRISM secondary screen, 1,448 compounds in an 8-point dose response on 489 cancer cell lines, with the area under the curve as a measured target and DepMap's omics as features; `Yes` holds for one drug's sensitivity as in `cell_model_passports_creammist_ic50`, while the multi-target form (the drugs of one mechanism) is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent; fewer than 1,000 cell lines and a join to DepMap keep the priority low.
- Source: Broad DepMap, S. Corsello, M. Kocak, T. Golub, "PRISM Repurposing 20Q2 Dataset", figshare, posted 23 August 2022 (DOI 10.6084/m9.figshare.20564034.v1), CC BY 4.0; the paper is Corsello et al., "Discovering the anticancer potential of non-oncology drugs by systematic viability profiling", Nature Cancer 2020 (preprint DOI 10.1101/730119). As published (figshare description and the secondary-screen readme): "1,448 compounds screened against 489 cell lines in an 8-step, 4-fold dilution, starting from 10uM", and "192 oncology compounds (152 of them are technical redo's ...) are screened against 770 cell lines" as screen `MTS010`, "recommended ... when available"; files: replicate-level and collapsed log-fold changes, dose-response curve parameters (AUC, IC50 and the fit), cell-line info (`depmap_id`, tissue, STR profiling) and treatment info (`moa`, `target`, SMILES, phase). The primary screen: 5,274 compounds at one dose on 578 or 562 lines.
- Multi-target set: the AUC of the drugs that share one mechanism (`moa`, for example the MEK inhibitors) for one cell line. Their sensitivities co-move through the shared target, so a joint model borrows strength and the joint matters for selectivity (which drug of the class suits this line); per-target prediction suffices for one drug's response.
- Use case: the paper profiles non-oncology drugs for anticancer activity and models sensitivity from cell-line features to find the biomarkers that predict response; the actor (a drug-discovery team choosing the cancers to test a compound in) is our reading. Fit approximate: cell lines stand in for tumours. Collection: a designed screen, no time recorded; cell lines recur across compounds and doses; type `Experimental Results`.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new cell line of the kinds held and [EXP.repeated] one row per line in a one-drug table; open: whether the use case is a lineage the data does not hold ([L-EXP.kind] on `primary_tissue`).
- Siblings and duplicates: `cell_model_passports_creammist_ic50` (`TBD -> Yes`, Sanger GDSC IC50 integrated by CREAMMIST, another screen and assay: a sibling, PROV-7); `beataml2_ex_vivo_drug_response` (`TBD -> Yes`, patient specimens). GDSC and CTRP screen many of the same cell lines with other assays. External collections: not checked.
- Better data: DepMap 24Q2 PRISM Repurposing (Repurposing-1M and Repurposing-300: 1,522 compounds at 2.5 µM for 5 days on 906 cell lines, 859 passing QC; https://forum.depmap.org/t/announcing-the-24q2-release/3312), a newer release of the same source (PROV-6) with about 1.8 times the cell lines but one dose, a coarser measure than the dose-response AUC; for the curator, no point taken off.
- Papers and pages: the figshare record and readmes; Corsello et al. 2020; the processing code at https://github.com/broadinstitute/repurposing and https://github.com/broadinstitute/prism_data_processing.
- Metric: none found as one ranked criterion (figshare description, readme; the paper not read in full); the fallback `rmse` on the chosen drug's AUC.
- Risks for /add-dataset: the features are not in this release (DepMap expression, mutation and copy-number files joined by `depmap_id`, a separate download with its own terms); lines failing STR profiling; `MTS010` redo rows against the original compound rows (one compound, two screens); IC50 undefined where the curve stays above 50% (prefer AUC); which drug or mechanism group to ship; a wide shape (hundreds of lines against thousands of genes).
- Priority: gap 0 (biology & life sciences 13), use case 0 (the paper names discovery, not a decision), source + (Nature Cancer paper, readmes, code), shape 0 (489 cell lines, or 770 for `MTS010`, under 1,000), risk - (the DepMap join).
