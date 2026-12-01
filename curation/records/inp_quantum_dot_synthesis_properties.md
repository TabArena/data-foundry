---
unique_name: inp_quantum_dot_synthesis_properties
name: InP quantum-dot synthesis outcomes (Nguyen et al., Chem Mater 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- Tiny Data
- Multi-target
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
year: '2022'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
source_links:
- https://doi.org/10.1021/acs.chemmater.2c00640
- https://github.com/cossairt-lab/indium-phosphide
- https://doi.org/10.26434/chemrxiv-2022-b3fgw
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: about 219 InP quantum-dot hot-injection syntheses compiled from the literature (reagents, amounts, temperature, time) with absorption peak, emission peak and diameter; tiny, three targets, and missing outputs filled by imputation.
- Source: Nguyen et al., "Predicting Indium Phosphide Quantum Dot Properties from Synthetic Procedures Using Machine Learning", Chem Mater 34:6296-6311 (2022), doi 10.1021/acs.chemmater.2c00640 (preprint doi 10.26434/chemrxiv-2022-b3fgw), Cossairt lab, University of Washington; data and notebooks at github.com/cossairt-lab/indium-phosphide (several CSV versions; `More condensed dataset/hao_dataset_test.csv` previewed: 219 rows x 27 columns: `doi`, indium and phosphorus sources and amounts, solvent, TOP, acid, amine, thiol, zinc and another additive with amounts, total volume, `temp_c`, `time_min`, `diameter_nm`, `abs_nm`, `emission_nm`, `date_input`, `user`). Per the paper's abstract as summarised by search pages (the paper not opened): missing outputs were imputed to give "a complete dataset of 216 entries"; best MAE 20.29, 11.46 and 0.33 nm for absorption, emission and diameter. The repository also holds a CdSe set.
- Use case: a synthetic chemist picks a recipe to reach a target absorption or emission wavelength (the paper's web app for designing InP syntheses); fit approximate (recipes from many papers, not one laboratory's runs). Collection: syntheses from publications, each row with its DOI (the publication year dates it; a parent source); type Experimental Results (a one-off literature compilation).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the source paper) because [EXP.meets] another laboratory (the rows come from many papers, and the user's laboratory is not among them) and [PLACE.several] yes (DOIs hold several syntheses each); open: whether a new recipe of known laboratories is the use case ([L-EXP.random]) and whether the publication year matters.
- Siblings and duplicates: none (grep quantum dot, InP). External collections: MatRecall (arXiv 2611.33195, item 52).
- Better data: a possible hit, not checked: the Nanocrystal Synthesis-Property (NSP) database, arXiv 2601.02424 (Gu et al., 2026), "nearly 160,000 aligned entries" of synthesis routes and product properties extracted from the literature by an LLM; whether it holds InP rows with measured absorption or emission, and where it is released, is not stated on the abstract page.
- Papers and pages: Nguyen et al. 2022 and its preprint; the MRS Spring 2022 abstract; arXiv 2611.33195 as a user.
- Metric: MAE per target is what the paper reports; whether it is its one tuning criterion was not read, so the fallback `rmse` on the chosen target until read (MET-5); inputs none.
- Risks for /add-dataset: the imputed outputs must be dropped (PROV-3), which leaves fewer rows (`Too Small` to check, TP-5); three targets, one to pick; reagent names as free categories; several file versions with no canonical one named; `date_input` and `user` are entry metadata, no features.
- Priority: gap 0 (chemistry and regression are not thin), use case 0 (an approximate fit), source + (paper and repository), shape - (about 219 rows), risk - (imputed targets).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- InP quantum-dot synthesis outcomes (Nguyen et al., Chem Mater 2022): absorption peak, emission peak, particle size (nm) from synthesis procedure; regression (3 targets); access: open per publication (DOI checked via Crossref; data location not checked); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Literature-compiled experimental syntheses; likely a few hundred rows; one table, three targets.
