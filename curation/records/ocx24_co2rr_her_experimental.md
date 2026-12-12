---
unique_name: ocx24_co2rr_her_experimental
name: 'OCx24: Open Catalyst Experiments 2024 (CO2RR and HER experimental data)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Tiny Data
- Multi-target
original_source: Github
year: '2024'
domain: chemistry & material science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/facebookresearch/fairchem/tree/main/packages/fairchem-applications/fairchem-applications-ocx/src/fairchem/applications/ocx/data
- https://arxiv.org/abs/2411.11783
- https://github.com/facebookresearch/fairchem/tree/main/packages/fairchem-applications/fairchem-applications-ocx/src/fairchem/applications/ocx/data/experimental_data
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: measured CO2 reduction and HER performance of 441 electrode tests on synthesized alloy catalysts with composition and computed adsorption descriptors, a real catalyst-screening task, but only 179 modelling targets after averaging.
- Source: Abed, Kim, Shuaibi, ..., Zitnick (Meta FAIR, University of Toronto, VSParticle), "Open Catalyst Experiments 2024 (OCx24): Bridging Experiments and Computational Models", arXiv 2411.11783 (18 Nov 2024); data in the fairchem repository (`packages/fairchem-applications/fairchem-applications-ocx/src/fairchem/applications/ocx/data`; the old path in the curator's note returns 404), CC BY 4.0 per the extraction. As published: `experimental_data/ExpDataDump_241113.csv` and `_clean.csv` (`sample id`, `source` vsp or uoft, `batch number`, `batch date`, `composition`, `post processing id`, `rep`, `total reps`, `reaction` CO2R or HER, `current density`, `voltage`, `fe_<product>`), XRD and XRF tables, and `computational_data/` (adsorption energies on about 20,000 materials). 572 samples synthesized, 441 gas diffusion electrode tests, 230 "intended to be distinct sample preparations", "179 experimental targets for modeling efforts, 43 of which were matched" (Section 5).
- Use case: a catalysis group chooses which compositions to synthesize and test next from computed descriptors (the paper's aim: computational models useful for "selecting materials for experimental screening"); fit direct; collection `Samples: Over Time` (synthesis batches with a `batch date`), `Time: Dated`, `Entities: Recur` (replicates and several current densities per sample, compositions repeated); type `Experimental Results`.
- Split: leaf [L-EXP.item] because [EXP.meets] a new composition and [EXP.repeated] replicates and current densities per composition, as the paper's leave-one-composition-out (LOCO) CV holds out "all samples with a given composition"; open: whether the use case is an element system the data does not contain ([L-EXP.kind]), and the two synthesis routes (vsp, uoft) as places.
- Siblings and duplicates: `swisscat_co2_hydrogenation_catalysts` (thermal CO2 hydrogenation, another reaction and lab); no OCx24 record (grep open catalyst, fairchem, faradaic). External collections: none.
- Better data: none found (quick look for public experimental CO2RR catalyst sets on GitHub, Zenodo and in the OCx24 paper's related work).
- Papers and pages: the OCx24 paper; the computational side (about 685 million AI-accelerated relaxations) is simulated and stays a feature source, not a target.
- Metric: R2 under LOO and LOCO cross-validation (Section 5), the HER target the cell voltage at 50 mA/cm2 (linear model), the CO2RR targets H2, CO and liquid production rates interpolated to 3.3 V full-cell voltage (random forest); R2 is the one reported criterion (deliberate, MET-5), and per fold it ranks models as the MSE does; inputs none.
- Risks for /add-dataset: tiny (179 targets; `Too Small` is possible, TP-5); several targets (HER voltage, CO2RR product rates; pick one, CLEAN-18); the interpolation to a fixed voltage is the paper's processing; computed descriptors exist only for matched compositions ("43 of which were matched" needs reading); replicates to group; the 1.5 GB computational table is simulated (features only).
- Priority: gap 0, use case + (the source names the screening decision), source + (paper and repository), shape 0 (179 targets, Tiny Data), risk - (several targets to choose from; joins of the test, XRF and computed tables, descriptors matched for part of the compositions).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- OCx24: Open Catalyst Experiments 2024 (CO2RR and HER experimental data): note group: 'CO2RR yields, OCx24'; faradaic efficiencies / product yields of CO2 electroreduction and HER on 572 synthesized samples (441 gas diffusion electrodes), with XRF/XRD characterisation and computed descriptors; access: open (CC BY 4.0); the paper's use: listed in the curator's note (no paper use); remarks: The note's link (src/fairchem/applications/ocx/data) now returns 404; the data moved under packages/fairchem-applications/. Small experimental n; computational screening table (1.5 GB) is simulated.

**Multi-target (AI, 2026-12-02):** the CO2RR table also carries a multi-target task: cell voltage and the faradaic efficiencies `fe_h2`, `fe_co`, `fe_ch4`, `fe_c2h4`, `fe_liquid` per electrode and current density. The efficiencies are shares of one current and compete (H2 against CO), and selectivity trades off against voltage, so a joint predictive distribution matters for choosing a catalyst. Found again by a web search for multi-target tasks; no separate record.
