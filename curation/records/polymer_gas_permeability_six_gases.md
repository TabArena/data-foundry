---
unique_name: polymer_gas_permeability_six_gases
name: Polymer membrane permeability for He, H2, O2, N2, CO2, CH4 (Shastry et al. 2024, Dryad)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
original_source: Other
year: '2024'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.5061/dryad.5x69p8dbm
- https://doi.org/10.1016/j.memsci.2024.122563
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: about 500 polymers with literature pure-gas permeabilities for He, H2, O2, N2, CO2 and CH4 and their SMILES; a real membrane-screening task but small and sparse per gas, with a larger compilation of the same kind (the Membrane Society of Australasia database) as a lead.
- Source: Shastry, Basdogan, Wang, Kumar and Carbone (Columbia, Brookhaven, Caltech, RIT), "Machine learning-based discovery of molecular descriptors that control polymer gas permeation", J. Membrane Science 697 (2024), doi 10.1016/j.memsci.2024.122563 (preprint at OSTI 2338112); data Dryad 10.5061/dryad.5x69p8dbm (2024-02-29, Dryad's CC0 terms): `Perm_Data-1.csv` (1.1 MB: polymer name, SMILES, permeability per gas, temperature and pressure where available, a reference index), `Perm_Data_refs-1.csv` (citations) and a README ("6 gases under study"; blank lines separate polymer families). "~500 polymers with experimental gas permeation data" (Abstract), drawn from papers mainly in Macromolecules and J. Membrane Science. Not downloaded: the Dryad file API refused an anonymous download; judged from the Dryad page, the README and the paper's abstract (the search notes give about 370 to 660 values per gas, unverified).
- Multi-target set: log permeability of the six gases; selectivities (CO2/CH4, O2/N2) are ratios of the targets, and the Robeson trade-off ties them, so a joint distribution matters for a selectivity decision; per-target prediction suffices for one gas.
- Use case: a membrane chemist screens candidate polymers by predicted permeability and selectivity before synthesis (the paper's interpretable-ML aim; the related work screens millions of SMILES); fit approximate (the paper names the field and its descriptors, not an actor). Collection: values from papers, one row per polymer, families of related polymers, no date column seen; type `Experimental Results` (a one-off literature compilation, as `copper_alloys_properties`).
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the polymer family or scaffold, SPLIT-31) because [EXP.meets] a polymer family the data does not contain and [EXP.kind-key] the SMILES and the README's family blocks compute it; open: how the families are marked in the file (blank lines only).
- Siblings and duplicates: none (grep permeability, polymer membrane, Robeson; the permeability hits are drug-absorption tasks). `qmof_gcmc` is simulated MOF adsorption (another material and task). The GitHub repository `jsunn-y/PolymerGasMembraneML` (Yang et al., Science Advances 2022) ships a six-gas training set with imputed values, another compilation, not this one.
- Better data: lead, not verified: the Membrane Society of Australasia polymer gas separation membrane database (Thornton, Freeman and Robeson 2012, hosted by CSIRO, https://research.csiro.au/virtualscreening/membrane-database-polymer-gas-separation-membranes), the field's reference compilation for the same six gases, used by Yang et al. 2022 and by the imputation study of Hu et al. (J. Membrane Science 2021); its size and download terms were not checked.
- Papers and pages: the J. Membrane Science paper; Basdogan et al. 2023 (preprint, CO2 separation); Phan et al., arXiv 2406.14809 (experiment-simulation fusion for the same property).
- Metric: not read (the paper is paywalled; the OSTI preprint not opened); fallback `rmse` on log permeability (MET-1, MET-8); inputs none.
- Risks for /add-dataset: sparse targets (each gas filled for part of the polymers); temperature and pressure filled only "where available"; polymers without SMILES left blank; duplicates of a polymer from several papers to group (SPLIT-24); the descriptors the paper computes are our construction, the SMILES the input.
- Priority: gap 0 (chemistry & material science 17), use case 0 (the field, not an actor), source + (paper and Dryad), shape 0 (about 500 polymers, under 1,000), risk - (a larger compilation of the same task as a lead).

## Reference

Shastry T., Basdogan Y., Wang Z.-G., Kumar S.K., Carbone M.R. (2024). Machine learning-based discovery of molecular descriptors that control polymer gas permeation. Journal of Membrane Science 697, 122563. doi:10.1016/j.memsci.2024.122563. Data: doi:10.5061/dryad.5x69p8dbm.
