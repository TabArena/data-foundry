---
unique_name: pmlb_satellite_image
name: satellite_image (PMLB regression copy of UCI Statlog Landsat Satellite)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
- Image
tags:
- AI-Filled (Verify)
- 'Samples: One Moment'
- Survey
collections:
- ScoringBench (univariate)
original_source: UCI
year: '1993'
domain: environmental science & climate
original_data_state: One Table
source_links:
- https://github.com/EpistasisLab/pmlb/tree/master/datasets/294_satellite_image
- https://archive.ics.uci.edu/dataset/146/statlog+landsat+satellite
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Duplicate`, PROV-4, PROV-6; `Image`, SEL-13; SEL-8): PMLB `294_satellite_image` is UCI 146 Statlog (Landsat Satellite) with the class codes served as a regression target. A preview of the PMLB file shows 6,435 rows x 36 anonymous columns (`attr1` to `attr36`, the 4 spectral bands of a 3x3 pixel neighbourhood) and a `target` taking only 1, 2, 3, 4, 5 and 7 (1,533 / 703 / 1,358 / 626 / 707 / 1,508 rows), UCI's land-cover classes (6 "mixture" absent); PMLB's metadata gives no description, source or target meaning. A regression on nominal class codes is a label the task never had (SEL-8). Precedent: `satimage` (`No`, `Image`, OpenML 182, the same UCI 146 data: "Features extracted from images").
- Source: UCI 146, Statlog project (Srinivasan, 1993), one Landsat MSS scene (82 x 100 pixels sampled); PMLB 294 (no metadata).
- Use case: none for the regression; the classification is image recognition (SEL-13).
- Siblings and duplicates: `satimage` (`No`, `Image`, the same data); `satellite` is OpenML 40900, an anomaly set, a different record; external collections: PMLB (regression), OpenML 182, KEEL; ScoringBench (univariate) v4 Table 1.
- Metric: none from the source (not applied; rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as PMLB `294_satellite_image`, 6,435 rows; PMLB lists it as regression though the UCI original is a land-cover classification.
