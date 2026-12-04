---
unique_name: keel_laser
name: Laser (KEEL regression; Santa Fe competition laser series)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Inferred'
- Experimental Results
collections:
- ScoringBench (univariate)
original_source: Website
domain: physics & astronomy
problem_type: Regression
original_data_state: One Table
source_links:
- https://sci2s.ugr.es/keel/dataset.php?cod=47
- https://sci2s.ugr.es/keel/dataset/data/regression/laser.zip
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Time-series (Forecasting)`, SEL-10): KEEL's page (dataset.php?cod=47) describes "a univariate time record of a single observed quantity, recorded from a Far-Infrared-Laser in a chaotic state", turned into rows by taking "every set of four consecutive values as inputs, and the next one as output": the next value of one series from its four lags, the definition of forecasting. Precedent: `chatfield_4` (`No`, `Time-series (Forecasting)`, the sunspot series), and `air_quality` (`No`, `Time-series (Forecasting)`).
- Source: Santa Fe Time Series Prediction Competition (Weigend and Gershenfeld, 1993), data set A (laser intensity, 1,000 points of the original record); KEEL `laser`: 993 rows (duplicates removed) x 4 lag inputs, target the next value.
- Use case: none outside series prediction; the competition scored next-step forecasts of the series.
- Siblings and duplicates: none in `curation/records/` (searched laser, Santa Fe); `fbpic_laser_plasma_accelerator` is unrelated; external collections: KEEL, Santa Fe archive; ScoringBench (univariate) v4 Table 1.
- Metric: the competition's normalised mean squared error of the forecasts; not applied (rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as KEEL `Laser` (laser.zip); KEEL describes it as the far-infrared laser series of the Santa Fe time-series competition, embedded as lagged values.
