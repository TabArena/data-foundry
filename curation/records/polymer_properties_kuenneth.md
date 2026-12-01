---
unique_name: polymer_properties_kuenneth
name: 'Polymer property datasets (Kuenneth & Ramprasad 2023, polyBERT): Egc, Egb, EPS, Nc, Ei, Eea, Xc'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
original_source: Other
year: '2023'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1038/s41467-023-39868-6
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): six of the seven polymer property sets (band gaps, dielectric constant, refractive index, ionization energy, electron affinity) are density-functional-theory computed, and the seventh (crystallization tendency Xc) is a group-contribution estimate from experimental heats of fusion, not a measurement.
- Source: Kuenneth and Ramprasad, "polyBERT: a chemical language model to enable fully machine-driven ultrafast polymer informatics", Nat Commun 14:4099 (2023, doi 10.1038/s41467-023-39868-6); the seven property datasets (Egc, Egb, EPS, Nc, Ei, Eea, Xc) in its Table 1, sizes not found in the text read (about 13,000 polymers with property values per the figure of the preprint). arXiv 2604.16123 (Ben Hicham et al., appendix, read 2026-12-01): "All targets except Xc are obtained from density functional theory calculations", Xc "from experimental heats of fusion with a group-contribution method"; R2 under matched 5-fold random CV.
- Use case: polymer design screening, but on computed values; no decision acts on a DFT number as a measured outcome. Closer to a surrogate of a simulation than a real random draw.
- Siblings and duplicates: `bicerano_polymer_tg`, `block_copolymer_phase`, `polymer_gas_solubility_rhnet`, `polysolv_flory_huggins_chi` hold other polymer tasks (checked by name, 2026-12-01). Better data: not searched (rejected on the source's own words).
- Metric: R2 as used in arXiv 2604.16123 (the polyBERT paper reports its own R2 per property); not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 20: "" ().
- Polymer property datasets (Kuenneth & Ramprasad 2023, polyBERT): Egc, Egb, EPS, Nc, Ei, Eea, Xc: 7 polymer property regressions (band gaps chain/bulk, dielectric constant, refractive index, ionization energy, electron affinity, crystallization tendency); sizes not given in the paper text; access: open per publication (DOI checked via Crossref; data location not checked); the paper's use: arXiv:2604.16123 chemical-engineering tasks; R2; remarks: All targets except Xc are DFT-computed (simulated); Xc from group contribution on experimental heats of fusion. Polymer SMILES input.
