---
unique_name: concrete_slump_test
name: Concrete slump, flow and compressive strength from the mix (Mulan slump, OpenML copy)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Lost'
- Tiny Data
collections:
- ScoringBench (multivariate)
original_source: UCI
year: '2007'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/41558
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_property/dataset_mulan_slump
- https://archive.ics.uci.edu/dataset/182/concrete+slump+test
- https://doi.org/10.24432/C5FG7D
- https://doi.org/10.1016/j.cemconcomp.2007.02.001
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: Yeh's Concrete Slump Test, 103 laboratory mixes with slump, flow and 28-day strength; three distinct targets of one mix, and the format ships one target per dataset (precedent `nantucket_sound_sea_duck_aerial_survey_counts`, 2nd Tier for being multi-target, CC 2026-11-03, Andrej); tiny, and its strength target is held far better by the siblings.
- Source: I-Cheng Yeh, "Modeling slump flow of concrete using second-order regressions and artificial neural networks", Cement and Concrete Composites 29(6):474-480 (2007), doi 10.1016/j.cemconcomp.2007.02.001; UCI 182 "Concrete Slump Test" (Yeh 2007, donated 2009-04-29, CC BY 4.0, doi 10.24432/C5FG7D). As published: 103 rows x 7 inputs (cement, slag, fly ash, water, superplasticizer, coarse and fine aggregate, kg per m3) and 3 outputs (slump cm, flow cm, 28-day compressive strength MPa). UCI: "The initial data set included 78 data. After several years, we got 25 new data points." The OpenML copy (41558, Mulan's `slump`, the record's start link) is the same table, re-uploaded for the multi-target regression study of Spyromitros-Xioufis et al. 2016.
- Use case: a concrete engineer, at mix design and before casting, predicts the workability (slump, flow) and the strength of a proposed mix to choose proportions; fit approximate (one lab's high-performance mixes, the use case named by the field, not by the source page). Collection: designed laboratory mixes tested in two batches years apart, no date per row (`Samples: Over Time`, `Time: Lost`; whether the file order keeps the 78 + 25 batches is unchecked); type Experimental Results.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new mix of the kinds the data contains and [EXP.repeated] unknown (one row per mix as far as the page says); open: whether some mixes repeat (then [L-EXP.item]), and whether the later 25 mixes are a step forward the use case meets.
- Siblings and duplicates: `concrete_compressive_strength` (UCI 165, Yeh 1998, 1,030 tests, `Yes`) and `concrete_compressive_strength_duplicate` (TabSTAR copy, `No`, Duplicate) are the same author's other data, another table (strength only, other mixes): a sibling, not a duplicate (PROV-7); `blended_cement_concrete_strength` (8,979 strength tests, `TBD -> Yes`) holds the strength task. No other record of slump or of UCI 182 / OpenML 41558 (grep slump, 41558, dataset/182, mulan). External collections: Mulan multi-target regression sets (`atp1d_airline_ticket_prices`, `scm1d_supply_chain_prices`, `rf1_river_flow` are other Mulan sets), OpenML 41558.
- Better data: none found for slump and flow together (quick look: UCI, OpenML, papers that cite Yeh 2007); for the strength target, `concrete_compressive_strength` and `blended_cement_concrete_strength` are larger.
- Papers and pages: Yeh 2007; Spyromitros-Xioufis, Tsoumakas, Groves and Vlahavas, "Multi-target regression via input space expansion", Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z.
- Metric: Yeh 2007 compares models by RMSE and R2 (one of several reported, not opened beyond the abstract); the Mulan study scores aRRMSE over the three targets (MET-5, habit); so the fallback `rmse` per target; inputs none.
- Risks for /add-dataset: 103 rows (`Tiny Data`, TP-5); three targets where the format ships one (the curator picks one target or keeps it 2nd Tier); flow and slump are two readings of one workability test, strongly linked; possible repeated mixes (LEAK-19).
- Priority: gap - (regression and materials not thin), use case - (not stated by the source), source + (paper + UCI), shape - (103 rows), risk - (multi-target, tiny).

Candidate from the `multitarget_datasets` collection (folder `dataset_mulan_slump`, family `multi_property`, source `openml:41558`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 103 rows, 7 features, 3 targets (SLUMP_cm, FLOW_cm, Compressive_Strength_Mpa); licence: Public (OpenML 'licence' field).
