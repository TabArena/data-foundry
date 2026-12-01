---
unique_name: energetic_materials_impact_sensitivity
name: Impact sensitivity of high explosives (Marrs et al., JCIM 2023)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Entities: Recur'
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.14462
original_source: Other
year: '2023'
domain: chemistry & material science
problem_type: Regression
source_links:
- https://doi.org/10.1021/acs.jcim.2c01154
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 1,533 drop-weight impact tests of 516 energetic compounds (log10 E50, J), mostly from Los Alamos, with 152 molecular descriptors and three test settings (laboratory, grit, test procedure), published with a grouped cross-validation and a deliberate balanced RMSE; the topic (explosives) needs the curator's ethics call (SEL-1).
- Source: Marrs et al., "Chemical Descriptors for a Large-Scale Study on Drop-Weight Impact Sensitivity of High Explosives", J Chem Inf Model 63(3):753-769 (2023), doi 10.1021/acs.jcim.2c01154 (PMC9930127, read via Europe PMC 2026-12-01). Data Availability Statement: "The data used in this article are publicly available as Supporting Information." The tests: "The main source of data was legacy LANL tests; however, many of the data were obtained from the published scientific literature"; "These data consisted of 1533 observations with 156 descriptors. There were 25 molecules with repeat observations (which made up 1032 of the 1533 observations); the remaining 501 molecules had a single observation" (PETN 490, HMX 164, RDX 130, NQ 44, TNT 40); laboratories LANL 870, NRL 204, other 440; grit 1,249, no grit 284; procedures Bruceton 746, Neyer and BAM (arXiv 2611.14462: 516 unique compounds, 526 in the paper being a typo). Licence CC BY-NC-ND 4.0 (noted only, EV-4). The SI file itself was not opened.
- Use case: an explosives chemist at the initial design stage estimates a candidate molecule's handling sensitivity before synthesis and testing (Introduction: "The most common method to evaluate material handling safety in the initial design stage is the use of a drop-weight impact test"; the CV "mimicking the use of the model to design new molecules"); fit direct for new molecules; collection: tests over decades from several laboratories, `Samples: Over Time` (unprescribed tests "were assumed to be Bruceton (for tests from before 1995) or Neyer (after 1995)"; whether the SI dates each test is unknown), target measured with the test, `Entities: Recur` (repeat tests of 25 compounds); type Expanding Science Catalogue (a compilation of a testing programme and the literature that keeps adding compounds), with Experimental Results the alternative if the curator reads it as a closed compilation.
- Split: leaf L-FAMILY.key (Grouped · `UnseenGroup`, the scaffold) likely, because CAT.next-items is yes (new molecules not yet made) and CAT.entry-date is probably no (no entry date known in the release), so the family-key step with a scaffold from the SMILES; the source itself holds out whole compounds (10 x 10-fold CV "with 10 different partitionings of the unique molecules"), which is the item key (SPLIT-37 step 1) and holds in any case; open: whether the SI carries a year or reference per test (CAT.entry-date), and whether SMILES ship for every compound.
- Siblings and duplicates: `energetic_materials_decomposition_temperature` (same Zotero item, other targets and compounds, a distinct task, PROV-7); no other record (grep explosive, energetic, impact sensitivity, E50, PETN, jcim.2c01154). External collections: arXiv 2611.14462 (the Zotero item).
- Better data: none public found (quick look: Hutchings et al. 2026, cited by arXiv 2611.14462, add impact data for 109 compounds to this set with no release found; Lansford et al., JCIM 2022, and Quayle et al., Digital Discovery 2025 (485 molecules, a classification) are smaller or other framings).
- Papers and pages: Marrs et al. 2023 (VSURF random forest best); arXiv 2611.14462 (TabPFN v3 0.293 vs VSURF 0.304, 10 x 10-fold CV grouped by compound).
- Metric: the weighted RMSE averaged over the mixing weight eta in [0, 1] between observation and compound weights (Marrs et al., eq. 7: "Averaging across the 10 random partitions and 1000 values of η gave a final error criterion, which we used to compare predictive models"), a deliberate choice (MET-5); inputs: the compound id (group) and its count of tests, both rebuildable from the SMILES or names if they ship.
- Risks for /add-dataset: SEL-1, a dual-use domain (explosives); the source frames it as handling safety, the curator decides; the target mixes procedures (BAM gives a limiting stimulus, not E50, per arXiv 2611.14462 footnote 2) and laboratories, kept as features; PETN alone is 32% of rows, so scoring needs the source's balancing (MET-5) and a grouped split; the descriptors include computed quantum-chemical values (DFTB levels, heat of explosion), features, not targets; the SI file format and identifiers unverified.
- Priority: gap 0 (chemistry & material science, regression, grouped not thin), use case + (the source names the design-stage safety screen), source + (JCIM paper with the data in its SI), shape + (1,533 tests of 516 compounds, 152 numeric descriptors and three categorical settings, grouped), risk - (the SEL-1 question).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 27: "Accurate predictions of properties of energetic materials with tabular foundation models" (https://arxiv.org/abs/2611.14462).
- Impact sensitivity of high explosives (Marrs et al., JCIM 2023): log10 E50 drop-weight impact energy (J); regression; 1,533 observations of 516 compounds, 152 descriptors + lab, grit, test procedure; access: open per the publication's SI (not checked); the paper's use: 10x repeated 10-fold CV grouped by compound; balanced RMSE (compounds weighted equally); TabPFN v3 RMSE-bar 0.279 / R2 0.688 vs best published (VSURF) 0.304 / 0.631; remarks: Repeated measurements: PETN alone 490 rows, five compounds over half the data, so a grouped split and weighting are needed. Mixed test procedures (BAM values are not strict E50). Dual-use topic (explosives): a screener should weigh ethics/scope.
