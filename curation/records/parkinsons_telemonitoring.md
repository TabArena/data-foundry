---
unique_name: parkinsons_telemonitoring
name: Parkinsons_Telemonitoring
checked_by:
- Lennart
suggestion: 'No'
decision_markers:
- Duplicate
collections:
- ScoringBench (univariate)
original_source: UCI
year: '2009'
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.24432/C5ZS3N
type_adapter_id: curation-record-v1
---

## Comments

Duplicate of `telemonitoring_parkinsons_biomedical_voice_measurements` (the kept canonical) — the
same UCI dataset (Tsanas et al. 2009, "Parkinsons Telemonitoring", UCI 189 /
https://doi.org/10.24432/C5ZS3N): voice/dysphonia measures from 42 patients for predicting UPDRS
progression. Redundant copy; the `telemonitoring_...` record is the one we keep. Distinct from
`parkinsons_biomedical_voice_measurements` (Little 2007 detection, UCI 174 / C59C74).

---

Imported from the TabArena curation workbook.

TabArena curation verdict: Audio.

voice measurements from 42 people

Lennart: Audio data

Andrej: Audio
