---
unique_name: house_8l
name: house_8L (Delve census-house, 8 features)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
- Missing source information
- Data Quality Issue
tags:
- AI-Filled (Verify)
- 'Samples: One Moment'
- Database Snapshot
collections:
- ScoringBench (univariate)
original_source: OpenML
collection_period: '1990'
domain: business & marketing
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/218
- https://github.com/EpistasisLab/pmlb/tree/master/datasets/218_house_8L
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Duplicate`, PROV-6; with `house_16h`'s grounds `Missing source information` and `Data Quality Issue`): OpenML 218 says "There are 4 different data sets obtained from this database: House(8H) House(8L) House(16H) House(16L) These are all concerned with predicting the median price of the house in the region"; house_8L is the same 22,784 State-Place rows of the 1990 census with another 8-attribute selection and the same target, a cut that adds no distinct task. The text is word for word the one `house_16h` was rejected on ("Most of the counts were changed into appropriate proportions"; Lennart: "not possible to restore the original values nor to determine the column names"), so its grounds apply here too. Precedents: `house_16h` (`No`, same database, same text), `bank32nh` (`No`, `Duplicate`, "Variant of bank8FM", another DELVE prototask cut).
- Source: DELVE census-house (University of Toronto, about 1996) from the US Census Bureau's 1990 Summary Tape File 1, via Torgo's repository; OpenML 218, PMLB `218_house_8L`; 22,784 rows x 8 features, target `price` (median house value).
- Use case: a valuation stand-in at best (the census publishes the value); fit approximate; collection one census moment (1990); type Database Snapshot (a census table, SPLIT-34 rule 6).
- Siblings and duplicates: `house_16h` (`No`), `houses` (`Yes`, a different table: California block groups, Pace and Barry, 1990 census); external collections: DELVE, OpenML, PMLB; ScoringBench (univariate) v4 Table 1.
- Metric: none from the source (not applied; rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as PMLB `218_house_8L`; the same Delve census-house data as `house_16h` with 8 instead of 16 features.
