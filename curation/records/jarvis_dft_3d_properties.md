---
unique_name: jarvis_dft_3d_properties
name: JARVIS-DFT (bulk_modulus_kv, formation_energy_peratom, magmom_oszicar, mbj_bandgap, optb88vdw_bandgap)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.33195
original_source: GOV Website
year: '2020'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://jarvis.nist.gov/
- https://doi.org/10.1038/s41524-020-00440-1
- https://arxiv.org/abs/2007.01831
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): every target is a DFT calculation of NIST's JARVIS-DFT (bulk modulus, formation energy, magnetic moment, two band gaps by two functionals), simulated physics with its own benchmarks; precedent `oqmd`, `mp_formation_energies` and `molecularproperties` (`No`, CC 2026-09-23, Lennart).
- Source: Choudhary et al., "The joint automated repository for various integrated simulations (JARVIS) for data-driven materials design", npj Comput. Mater. 6:173, 2020 (doi 10.1038/s41524-020-00440-1; arXiv 2007.01831): JARVIS "is an integrated infrastructure to accelerate materials discovery and design using density functional theory (DFT)"; "JARVIS consists of 40,000 materials and 1 million calculated properties in JARVIS-DFT" (2020); the 3D set in jarvis-tools has grown to about 76,000 crystals (the extraction's count, not checked). Inputs are crystal structures; `magmom_oszicar` is read off VASP's OSZICAR output, the band gaps carry the functional in their names.
- Use case: a materials scientist screens hypothetical crystals before computing or making them; the model would learn DFT output, not a measurement (SEL-16).
- Siblings and duplicates: `oqmd`, `mp_formation_energies`, `materials_project_properties`, `nomad_structure` (all `No`, DFT databases); `experimental_band_gap_zhuo` (the measured counterpart for band gaps). No other JARVIS record (grep jarvis). External collections: Matbench and the JARVIS-Leaderboard carry these targets; MatRecall (arXiv 2611.33195), the paper that brought the record in.
- Papers and pages: Choudhary et al. 2020 (abstract read); https://jarvis.nist.gov/.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- JARVIS-DFT (bulk_modulus_kv, formation_energy_peratom, magmom_oszicar, mbj_bandgap, optb88vdw_bandgap): 5 DFT-computed crystal properties; regression (MAE); structure input; JARVIS-DFT 3D has about 76k materials; access: open; the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); baseline ALIGNN 2.0; related records: `materials_project_properties`, `oqmd` (No (related DFT databases; no JARVIS record)); remarks: Simulated (DFT) targets; crystal structure input, not a flat table.
