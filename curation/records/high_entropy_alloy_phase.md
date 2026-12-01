---
unique_name: high_entropy_alloy_phase
name: ML_HEAs_Phase_Dataset (Peivaste et al., Sci Rep 2023)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Many class
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
year: '2023'
collection_period: Unknown
domain: chemistry & material science
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.1038/s41598-023-50044-0
- https://github.com/Iman-Peivaste/ML_HEAs_Phase_Dataset
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 11,252 literature records of high-entropy alloy compositions with their reported phase (12 labels: BCC, FCC, their mixtures with intermetallic or amorphous phases, HCP), cleaned by the authors to about 5,680; a multiclass task on composition and composition-derived descriptors, compiled from earlier compilations.
- Source: Peivaste, Jossou and Tiamiyu, "Data-driven analysis and prediction of stable phases for high-entropy alloy design", Sci Rep 13:22556 (2023-12-18), doi 10.1038/s41598-023-50044-0; data at github.com/Iman-Peivaste/ML_HEAs_Phase_Dataset (CC BY 4.0): `Dataset_HEAs.xlsx` (the compilation), `dataset11252_79.csv` (11,252 rows x 80 columns, previewed: fractions of 62 elements, VEC, electronegativity, melting point, radius difference, mixing entropy and enthalpy and other aggregates, `Phase`: BCC 3,357, FCC 2,251, BCC+FCC 1,661, AM 1,279, IM 1,186, FCC+IM 500, BCC+IM 432, BCC+FCC+IM 182, HCP 153, FCC+AM 145, BCC+AM 72, BCC+FCC+AM 34), `dataset10387_70.csv` after the first cleaning; the README gives 5,677 records after the later steps, the abstract 5,692. Methods, "Data processing": "sourced from various references ... comprising a total of 11,252 records of HEAs"; "we encountered about 900 records with the same composition but different reported phases. These variations can be attributed to differences in the fabrication process ... we excluded these records as well".
- Use case: an alloy designer picks compositions likely to form the wanted phase before making them ("develop reliable predictive models for future alloy design and synthesis", Introduction); the paper names the field, not an actor; fit approximate (the processing, which also sets the phase, is not recorded). Collection: phases reported by many groups over the years, with no reference or year per row; type Experimental Results (a one-off compilation, SPLIT-34 rule 4).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the composition) because [EXP.meets] a new composition of the kinds the data holds (the paper splits at random, 90/10) and [EXP.repeated] yes (the 11,252 rows hold 7,085 compositions); open: whether the use case is a new alloy system ([L-EXP.kind] on the element set, as superconductivity's family key), and which cleaned version ships.
- Siblings and duplicates: none (grep high entropy, Peivaste, MPEA); the compilation draws on earlier ones (Methods, refs 2, 53-55, 60, 70, 89-103) whose first publications PROV-8 asks to trace; none has a record. External collections: MatRecall (arXiv 2611.33195, item 52).
- Better data: none found (quick look: the multi-principal-element alloy database of Borg et al., Sci Data 2020, is smaller and centred on mechanical properties; this compilation already pools the published phase sets).
- Papers and pages: Peivaste et al. 2023 (PMC10728133, "Data availability": "Github.com/Iman-Peivaste/ML_HEAs_Phase_..."); arXiv 2611.33195 as a user.
- Metric: accuracy ("achieving 86% accuracy in predicting all phases", abstract) on a training set augmented to about 1,500 records per class; a threshold metric by habit with no fixed decision (MET-6), so the fallback `log_loss`; inputs none.
- Risks for /add-dataset: a compilation of compilations (PROV-8: the first publications, and duplicates across them); the phase depends on processing (as-cast or annealed), which is not recorded, and records with conflicting phases were dropped, a selection by label agreement; the descriptors are formulas of the composition (CLEAN-24); the cleaning to about 5,680 lives in a notebook to reproduce; the class-balancing augmentation must not be used; HCP and the AM mixtures are small classes.
- Priority: gap + (multiclass is thin), use case 0 (the paper names the field), source + (paper and documented repository), shape + (about 5,700 to 11,252 rows, 12 classes), risk - (compilation of compilations, processing not recorded).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- ML_HEAs_Phase_Dataset (Peivaste et al., Sci Rep 2023): phase of high-entropy alloys (e.g. FCC/BCC/mixed/intermetallic); classification; access: open per publication (Peivaste, Jossou, Tiamiyu, Sci Rep 13:22556, 2023); DOI and data location not found; the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Experimental literature compilation of alloy compositions.
