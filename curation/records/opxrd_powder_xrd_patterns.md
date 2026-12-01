---
unique_name: opxrd_powder_xrd_patterns
name: 'opXRD: Open Experimental Powder X-ray Diffraction Database'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
original_source: Other
domain: chemistry & material science
original_data_state: Other
source_links:
- https://zenodo.org/records/15298026
- https://arxiv.org/abs/2503.05577
- https://doi.org/10.1002/aidi.202500044
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 92,552 measured powder diffractograms from several labs, of which only 2,179 carry (partly) structural labels; the task would be phase or symmetry identification from a 1D pattern, where pattern models dominate, and the labelled part is meant for testing.
- Source: Hollarek, Friederich et al. (KIT and contributing groups), "opXRD: Open Experimental Powder X-ray Diffraction Database", arXiv 2503.05577 (March 2025), Advanced Intelligent Discovery (doi 10.1002/aidi.202500044); data on Zenodo 15298026 (v11, 2025-04-28, `opxrd.zip` 1.4 GB, CC BY 4.0; 19 data collectors across 11 affiliations). As published (abstract): "92552 diffractograms, 2179 of them labeled"; labels are "at least partial structural information of the underlying sample" (phases, lattice parameters, space group where given); the unlabelled part is meant for transfer learning, the labelled part "to test and benchmark" automated analysis.
- Use case: a diffraction lab identifies the phase or symmetry of a new sample's pattern automatically; fit approximate (no actor, labels partial); collection `Samples: Unknown`; type `Experimental Results` (measurements of several labs; whether the versioned Zenodo deposit is a growing catalogue is open, SPLIT-34 rule 4).
- Split: leaf [L-PLACE.groups] because [EXP.meets] patterns from another lab and instrument and [PLACE.several] six or more contributing institutions; open: whether the use case is new samples of the same labs ([L-EXP.random]), and which label is the task.
- Siblings and duplicates: RRUFF (1,290 powder patterns, lattice parameters only) has no record; the Raman records of PR #134 are another technique. External collections: none.
- Better data: none found; the paper reports it exceeds the previous largest open experimental set (RRUFF) by two orders of magnitude.
- Papers and pages: the opXRD paper.
- Metric: none found on the Zenodo page and abstract (the paper's benchmark section not read), so the fallback for the chosen label.
- Risks for /add-dataset: the modality (SEL-12, SEL-15): a diffractogram is a 1D measured pattern; tabular models on binned intensities are not the field's tool (CNNs on patterns, often trained on simulated patterns); `Spectral Data` is not set, as records.md lists Raman, NIR/IR and mass spectra (a curator's call); 2,179 labels spread over labs and label kinds (a small, heterogeneous task); differing angle ranges and wavelengths per instrument need resampling; the year of first release (Zenodo versions from late 2024) not confirmed.
- Priority: gap 0, use case 0, source + (paper and Zenodo), shape 0 (2,179 labelled patterns of mixed labels), risk - (pattern modality, partial labels).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- opXRD: Open Experimental Powder X-ray Diffraction Database: note group: 'Extraction / labelling - XRD labelling'; labels (phase, space group) not stated on the Zenodo page; pattern count not stated; 1.4 GB zip; access: open (CC BY 4.0); the paper's use: listed in the curator's note (no paper use); remarks: Diffraction patterns (1D signals), i.e. spectrum-like data; labelling task, label coverage unknown. Creators Hollarek and Friederich (KIT), v11 2025-04-28.
