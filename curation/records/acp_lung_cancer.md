---
unique_name: acp_lung_cancer
name: Anticancer peptides, lung cancer cell lines (Grisoni et al. 2018; UCI 589)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- 'Target: Unknown'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.09994
original_source: UCI
year: '2018'
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://archive.ics.uci.edu/dataset/589/anticancer+peptides
- https://doi.org/10.24432/C5T90F
- https://doi.org/10.1002/cmdc.201800204
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the lung half of the UCI anticancer-peptide set; the only input is the amino-acid sequence, 151 experimental rows after the paper dropped the 750 virtual inactives, three classes; follows the sibling `acp_breast_cancer`.
- Source: Grisoni et al., "Designing Anticancer Peptides by Constructive Machine Learning", ChemMedChem 2018 (doi 10.1002/cmdc.201800204; UCI states Grisoni et al., J Mol Model 25(5):112, 2019), donated to UCI 2019-10-10 (CC BY 4.0); peptides "curated manually from CancerPPD". UCI 589: 1,850 instances, 949 breast and 901 lung, files `ACPs_Lung_cancer.csv` and `ACPs_Breast_cancer.csv`; columns Peptide ID, Sequence, Class. Classes: very active (EC/IC/LD/LC50 up to 5 uM), moderately active (up to 50 uM), experimentally inactive (above 50 uM), and "virtual inactive": 750 presumed-inactive helical sequences (7-30 residues) cut at random from PDB crystal structures, added because CancerPPD leans to actives. Lung cell lines mainly H-1299 (45%) and A-549 (17.7%). The Zotero paper (Zhao, Voinea, Mabesoone; arXiv 2611.09994) keeps 151 experimental lung rows (virtual entries removed) and scores a stratified 80:20 split (120/31).
- Use case: a peptide designer, before synthesis, screens candidate anticancer peptides for activity on lung cancer cells; fit approximate (a sequence-only task on literature values from many labs and cell lines pooled into three potency bands). Collection: a manual compilation of a growing database (CancerPPD), the dates of its entries not in the file (`Samples: Unknown`, `Target: Unknown`); type `Expanding Science Catalogue`, a cut of a database.
- Split: leaf [L-FAMILY.random] (Family-key step, via CAT.next-items "no": items like those it contains) because no family key (scaffold, target) can be computed from a sequence; open: whether the designer asks for sequence clusters not yet met (the sequence similarity is the family key), and CAT.entry-date (no entry date in the file).
- Siblings and duplicates: `acp_breast_cancer` (the breast file of the same UCI entry, `TBD -> 2nd Tier`, markers Wrong Domain / Source Modality, AHDS, NLP: "Deterministic classes, features are just a text string from sequence"); a sibling table, another cell line, not a duplicate (PROV-4/PROV-7). Other sequence-only peptide sets: `peptides_hemolytic`, `peptides_nonfouling`, `peptides_soluble` (2nd Tier), `peptide_beta_sheet_formation_ir`, `peptide_self_assembly_njirjak`, `peptide_amphiphile_surface_activity` of this run.
- Better data: the origin CancerPPD (a larger, continually updated database of experimentally tested anticancer peptides, many more entries than 151; not checked for the present size or its download terms), the source to build from if the task is wanted.
- Papers and pages: Grisoni et al. 2018; the Zotero paper (macro-F1 0.540 best, TabFM; TabPFN v2 0.479; XGBoost 0.368 on 31 test peptides, the numbers show the noise at this size).
- Metric: none from the source; the Zotero paper scores macro-F1 on its test split (one metric of its comparison, MET-5, habit); so the fallback; inputs none.
- Risks for /add-dataset: sequence-only input (SEL-12: a text-like sequence the field models with protein language models; hemolytic precedent kept it as 2nd Tier because no evidence yet that sequence models are clearly better); the file mixes experimental rows with 750 generated virtual inactives (PROV-3: drop them, as the paper does, or the task is artificial); 151 rows, about 120 for training and a handful of very active peptides per fold (TP-5); the label pools cell lines and assays; the sequence must be turned into features (composition, length, physico-chemical descriptors) by the definition.
- Priority: gap +, use case +, source -, shape - (151 rows, one text column), minus for the tiny sequence-only shape and the generated rows; the sibling holds the topic.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 17: "A Systematic Comparison of In-Context Learning Strategies for Peptide Property Prediction in Low-Data Regimes" (https://arxiv.org/abs/2611.09994).
- Anticancer peptides, lung cancer cell lines (Grisoni et al. 2018; UCI 589): inactive / moderately active / very active; multiclass (3); 151 experimentally validated peptides; access: open; the paper's use: stratified 80:20 (120/31); macro-F1; TabFM 0.540 best, Jev 0.493, TabPFN v2 0.479, XGBoost 0.368; related records: `acp_breast_cancer` (TBD -> 2nd Tier (record covers the breast file of the same UCI entry; no lung record)); remarks: Second table of the same UCI entry; sequence-only; tiny.
