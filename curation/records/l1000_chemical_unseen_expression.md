---
unique_name: l1000_chemical_unseen_expression
name: WAVE ChemUnseen L1000 benchmark
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- 'Target: Unknown'
- 'Entities: Recur'
- Multi-target
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://doi.org/10.6084/m9.figshare.29650832.v3
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/lv_learning_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the 978-gene expression profile of a cell line after a compound treatment, from the compound's SMILES and the untreated profile (27,095 compound x cell-line rows, 7,483 compounds, 7 cell lines); real LINCS L1000 measurements, but a 978-output target, an author-processed deposit and a task that needs a multi-output decoder.
- Source: Lv et al., the WAVE paper, Nature Communications 2026 (doi 10.1038/s41467-026-77645-3; not found by search and not read, so facts come from the task README of arXiv 2610.40700 and the deposit page); data: Figshare doi 10.6084/m9.figshare.29650832.v3 (`ChemUnseen-level3_benchmark.h5ad`, AnnData; a level 4 file too, both with published MD5), derived from the LINCS L1000 programme (Subramanian et al., Cell 2017, the NIH LINCS consortium). As published (task README): "27,095 compound–cell-line observations, 7,483 unique compound SMILES and 978 landmark genes", "Public inputs are the compound SMILES and the unperturbed expression vector. The target is the corresponding post-treatment expression vector."
- Use case: a pharmacologist or chemical biologist predicts the transcriptional response a not-yet-profiled compound would cause in a given cell line, to pick compounds before a costly L1000 run; fit approximate (the multi-output vector is the paper's quantity; dose and time are not stated as inputs). Collection: the compounds come from several LINCS release phases whose dates are not in the deposit (`Samples: Unknown`); the profile is the L1000 level 3 or 4 aggregate (`Target: Unknown`); a compound recurs across cell lines (`Entities: Recur`, 27,095 rows over 7,483 compounds); where time lives: none in the deposit; a parent source dates a compound by its LINCS release (GEO GSE92742 phase I, GSE70138 phase II), no id published in the deposit as far as seen; type `Expanding Science Catalogue` (a cut of an expanding screening programme).
- Split: leaf [L-FAMILY.key] (Grouped · `UnseenGroup`, compound scaffold or the compound itself) likely, because [CAT.next-items] is yes (compounds not yet profiled), [CAT.entry-date] has no date in the deposit, and a structure computes a scaffold key (SPLIT-31); the source holds out whole compounds (`smiles_split`, seed 1: 1,496 compounds, 5,510 observations in the common test set); open: whether a LINCS phase date can date the compounds, and whether the same compound in several cell lines is one group.
- Siblings and duplicates: no L1000 or LINCS record in `curation/records/` or the draft PR records (grep l1000, lincs, perturbation); `tdc_bindingdb_patent_affinity`-type drug-target tasks are other molecule data. External collections: DeepCE and `Chem-PerturBridge` (arXiv 2605.31522) build compendia of the same L1000 task.
- Better data: the full LINCS L1000 programme (GEO GSE92742 and GSE70138; the CLUE.io Level 5 signatures) is the parent and larger; `Chem-PerturBridge` (arXiv 2605.31522) is a harmonised compendium (found by search 2026-12-01, not opened); not entered as a record, no better single-target task found.
- Papers and pages: the WAVE paper (above), task README `lv_learning_2026` of arXiv 2610.40700 (compound-grouped split; mean profile Pearson; a deep model 0.973 against 0.862 for the mean profile).
- Metric: the mean over test observations of the Pearson correlation between predicted and observed 978-gene profile ("pcc", the first metric of Figure 2d, per the task README), with DGE PCC, R2 and Top-50 PCC secondary; deliberate (the paper's first listed, MET-5); inputs: none beyond the aligned control profile for the delta scores (shipped in the AnnData).
- Risks for /add-dataset: 978 targets (the benchmark's `Multi-target` shape; one decoded target or the mean profile is a different task); the high baseline of the control profile (a model that returns the input profile already scores 0.86 "mean profile"); an AnnData file, not a table (one object, two files); the unperturbed vector is itself a 978-column feature block; dose, time and cell-line metadata are retained outside the inputs and may be needed; SMILES as a structure column (CLEAN-24); a derived, aggregated deposit (level 3 or 4), not the raw LINCS data (PROV-3).
- Priority: gap +, use case +, source +, shape - (978 outputs, AnnData), known risk - (multi-output task, derived deposit).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- WAVE ChemUnseen L1000 benchmark: 978-gene post-treatment expression from compound SMILES and baseline expression; multi-output regression; 27,095 compound x cell-line rows, 7 cell lines; access: open; the paper's use: lv_learning_2026: compound-grouped split; mean profile Pearson; DL 0.973 vs 0.862; remarks: 978 outputs; derived from LINCS L1000.
