---
unique_name: qm7_atomization_energy
name: QM7 (Rupp et al. 2012 / MoleculeNet)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
original_source: Website
year: '2012'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- http://quantum-machine.org/datasets/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): every label is a DFT (PBE0) atomization energy computed for 7,165 GDB-13 molecules, simulated chemistry with its own benchmarks, as `qm9` and `qm8` (`No`, 2026-10-31) and `molecularproperties` (`No`, CC 2026-09-23, Lennart).
- Source: Rupp, Tkatchenko, Müller and von Lilienfeld, "Fast and Accurate Modeling of Molecular Atomization Energies with Machine Learning", Phys Rev Lett 108(5):058301, 2012; data at http://quantum-machine.org/datasets/ (QM7: a subset of GDB-13 "composed of all molecules of up to 23 atoms", 7,165 molecules, "their atomization energies computed similarly to the FHI-AIMS implementation" of the PBE0 hybrid functional); as published: Coulomb matrices, atomic charges and Cartesian coordinates with one energy per molecule; reused in MoleculeNet (Wu et al. 2018).
- Why out: the target is the output of a deterministic quantum-chemistry calculation on generated molecules (GDB-13 is an enumerated chemical space), not a measurement (SEL-16, PROV-3); the inputs are 3D geometries, a modality with its own models.
- Siblings and duplicates: `qm9`, `qm8` (`No`, AHDS), `molecularproperties` (`No`, DFT), `md22_dha_energies` (quantum-machine.org's GDML data); no other record holds QM7.
- Papers and pages: Rupp et al. 2012; Montavon et al., New J Phys 2013 (QM7b); MoleculeNet; Chen, Tian, Deng, Jiang and Cao, "TabPFN Opens New Avenues for Small-Data Tabular Learning in Drug Discovery", J Chem Inf Model 66(7):3525-3539, 2026 (the curator's Zotero item 20; abstract only).
- Metric: MAE in kcal/mol (Rupp et al. 2012; MoleculeNet's QM7 metric).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- QM7 (Rupp et al. 2012 / MoleculeNet): DFT atomization energy; regression; 7,165 molecules; access: open; the paper's use: chemrxiv-2025-szk5s (Chen et al., 'TabPFN Opens New Avenues for Small-Data Tabular Learning in Drug Discovery'): TabPFN competitive on QM7; remarks: Simulated (DFT) target.
