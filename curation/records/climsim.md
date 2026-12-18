---
unique_name: climsim
name: ClimSim (E3SM-MMF hybrid climate emulation)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Experimental Results
- Multi-target
original_source: Website
year: '2023'
collection_period: Not applicable (generated)
domain: environmental science & climate
problem_type: Regression
original_data_state: Other
source_links:
- https://leap-stc.github.io/ClimSim/models.html
- https://leap-stc.github.io/ClimSim/dataset.html
- https://arxiv.org/abs/2306.08754
- https://huggingface.co/datasets/LEAP/ClimSim_low-res
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-16):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): every input and every target is output of the E3SM-MMF climate model, and ClimSim is itself the benchmark for this task (NeurIPS 2023 Datasets and Benchmarks), so it is "simulated physics that has its own benchmarks" in SEL-16's words.
- Source: Yu et al., "ClimSim: A large multi-scale dataset for hybrid physics-ML climate emulation", NeurIPS 2023 Datasets and Benchmarks (Outstanding Paper Award); expanded as "ClimSim-Online" (arXiv 2306.08754, v6 2024), LEAP NSF center, 47 authors. The dataset page says: "Data from multi-scale climate model (E3SM-MMF) simulations were saved at 20-minute intervals for 10 simulated years" (https://leap-stc.github.io/ClimSim/dataset.html). As published: netCDF, one input (`mli`) and one output (`mlo`) file per 20-minute step, 525,600 steps per configuration; high-res real geography 21,600 columns, 5.7 billion pairs, 41.2 TB; low-res real geography and low-res aquaplanet 384 columns, 100 million pairs, about 744 GB each (the Hugging Face page says 637 GB); a subsampled, prenormalized quickstart set (LEAP/subsampled_low_res). Inputs: the host model's column state (temperature and humidity profiles over 60 levels, surface pressure, insolation, surface heat fluxes); targets: the embedded cloud-resolving model's heating and moistening tendencies (60 levels each) and 8 surface radiation and precipitation scalars (models.html).
- Use case: a climate modeller replaces the expensive cloud-resolving sub-model inside a hybrid climate model with an ML emulator; a real use, but the target is simulator output, which SEL-16 does not except (precedent `large_scale_wave_energy_farm`: a surrogate of a simulator is no exception). Collection: samples over simulated time, dated by simulated timestamps in the file names, 384 or 21,600 grid columns recurring every step; type `Experimental Results` (one designed simulation run).
- Split: not reached (rejected).
- Siblings and duplicates: no record of ClimSim, E3SM or LEAP (grep over `curation/records/`); precedents for simulated physics: `climate_model_simulation_crashes` (`No`, AHDS, Lennart), `wave_energy` (`No`), `large_scale_wave_energy_farm` (AI recommends `No`); `lattice_physics_pwr_fuel_assembly_neutronics_simulation_results` (TBD -> 2nd Tier with the AHDS marker) is a small UCI table with no benchmark of its own, so it does not transfer. External collections: Hugging Face LEAP/ClimSim_high-res, ClimSim_low-res, ClimSim_low-res_aqua-planet (CC-BY-4.0); a 2024 Kaggle competition "LEAP - Atmospheric Physics using AI (ClimSim)" on the same data (not verified in this run).
- Better data: none for the same task, since no observation measures the cloud-resolving model's tendencies at every level (data scout: grep over `curation/records/`, web searches over ARM, Zenodo, OSTI). Related observational task found: the ARM constrained variational analysis at the Southern Great Plains and Manaus sites as used for a machine-learned deep-convection trigger (Zhang et al. 2021, JAMES, https://doi.org/10.1029/2020MS002365), measured column state to a precipitation-based convection label; screened in its own record `arm_varanal_convection_trigger`. Flux-tower records `carbonfluxbench_flux_tower_upscaling` and `fluxtrapolation_flux_upscaling` already exist.
- Papers and pages: https://leap-stc.github.io/ClimSim/models.html (baselines MLP, CNN, encoder-decoder, heteroskedastic regression, randomized prior network, cVAE), https://leap-stc.github.io/ClimSim/dataset.html, https://arxiv.org/abs/2306.08754, https://github.com/leap-stc/ClimSim.
- Metric: not applied (rejected); the paper reports MAE, R2, RMSE and CRPS per output (the evaluation page was not read).
- Secondary notes, not the reason: 368 targets (profile regression), inputs that are vertical profiles of a gridded field, and neighbouring 20-minute steps and columns that are near copies. Reject-checker (2026-12-16): the reject stands on the source's own words; a curator who reopens it would need a single scalar target (for example precipitation) with a use the ClimSim benchmark does not already cover.
