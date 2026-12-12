---
unique_name: student_math_performance
name: UCI Student Performance, mathematics course (OpenML UCI-student-performance-mat)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- AI-Filled (Verify)
- 'Samples: One Moment'
- 'Target: Fixed Delay'
- Database Snapshot
collections:
- ScoringBench (univariate)
original_source: UCI
year: '2008'
collection_period: 2005-2006
domain: education
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/42352
- https://archive.ics.uci.edu/dataset/320/student+performance
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Duplicate`, PROV-6): the mathematics file of Cortez and Silva (2008) is the same study, the same two schools and largely the same students as the shipped `student_portuguese_performance`: the release's own `student-merge.R` merges `student-mat.csv` (395 students) with `student-por.csv` (649) and notes "382 students", so 382 of the 395 are in the Portuguese file, with the same questionnaire features and only the course's grades differing. PROV-6 names "a swapped target, another slice of the same cohort" as a version. The curators decided this already on the shipped record: "We use the port data and ignore the math data, as it is more or less a different version/target (382 students overlap) and the port data is larger. We only predict G3" (`student_portuguese_performance`, `Yes`); `student_performance_por` (`No`, `Duplicate`) is the other copy. The steelman for PROV-7 (a different course's grade is another target) is the curator's call to reopen; nothing in the source sets the math file apart beyond its target.
- Source: Cortez and Silva, FUBUTEC 2008; UCI 320 (CC BY 4.0); OpenML 42352 (`UCI-student-performance-mat`, 2020, target G3); 395 rows x 32 features + G3.
- Use case: as the Portuguese record (a school offering early support; G1 and G2 dropped); collection one 2005-06 school year, the final grade issued at the year's end (Target: Fixed Delay); type Database Snapshot, as the shipped sibling.
- Siblings and duplicates: `student_portuguese_performance` (`Yes`, shipped), `student_performance_por` (`No`, Duplicate); external collections: UCI, OpenML 42352, Kaggle mirrors; ScoringBench (univariate) v4 Table 1.
- Metric: the paper's RMSE of G3 (regression setup), as the shipped sibling declares; not applied (rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as OpenML 42352; the mathematics course of the Cortez and Silva (2008) study whose Portuguese course is `student_portuguese_performance` (`Yes`).
