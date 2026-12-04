---
unique_name: lesoil_input_sensitivity_configurable_systems
name: Input Sensitivity on the Performance of Configurable Systems (Lesoil et al. 2023)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2021'
domain: technology & internet
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5281/zenodo.7675704
- https://arxiv.org/abs/2112.07279
- https://github.com/llesoil/input_sensitivity
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: measured performance of eight configurable programs, every sampled configuration run on every input (gcc 2,400 runs, ImageMagick 100,000, lingeling 35,100, nodeJS 96,950, poppler 23,680, SQLite 7,500, x264 280,797, xz 1,440), the input-aware form of configuration-performance learning; one or a few systems have to be chosen, and the x264 part already has its own record.
- Source: Lesoil, Acher, Blouin and Jezequel (Univ. Rennes, IRISA), "Input Sensitivity on the Performance of Configurable Systems: An Empirical Study", arXiv 2112.07279 (v1 2021-12-14, v2 2023-02-21), Journal of Systems and Software 2023; repository github.com/llesoil/input_sensitivity (MIT), replica Zenodo doi 10.5281/zenodo.7675704 (2023-02-24, CC BY 4.0, one 257.5 MB zip). Table 1 (read 2026-12-01): per system the commit, the configurations #C (gcc 80, ImageMagick 100, lingeling 100, nodeJS 50, poppler 16, SQLite 50, x264 201, xz 30), the inputs #I (30 PolyBench programs, 1,000 ImageNet images, 351 SAT 2018 formulae, 1,939 test-suite scripts, 1,480 PDFs, 150 TPC-H databases, 1,397 YouTube UGC videos, 48 Silesia and Canterbury files) and the performances (size, compile and run time; ops/s; conflicts and reductions; 15 query times; cpu, fps, kbs, size, time). Layout: data/<system>/ with one CSV per input listing the configurations and their measurements; each system measured on its own private server with the same configuration.
- Use case: a user or an auto-tuner picks the configuration of a program for the input at hand (the paper: tuning for the input "can multiply performance by up to ten", and input variability undermines prediction models "in field deployment"); fit direct for the performance of a configuration on an input; collection: a designed experiment, configurations sampled at random (plus presets) and run on every input, `Samples: No Time Dimension`; each configuration and each input in many rows, `Entities: Recur`; type Experimental Results.
- Split: [EXP.meets] a new input (a kind the data does not contain) → [EXP.kind-key] yes, the input file → leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the input); open: whether the use case is new configurations on known inputs instead ([EXP.repeated] → [L-EXP.item]), and which systems.
- Siblings and duplicates: `x264_ugc_encoding_time` (`TBD -> Yes`, 3) is this study's x264 part (Zenodo 3928253, 1,397 videos x 201 configurations): an overlap, so this record should cover the other seven systems or be merged with it (PROV-6, the curator decides); `dal_configurable_software_performance` (`TBD -> Yes`, 2; the record this was found for), `video_transcoding_time_prediction` (shipped, another source). No other record (grep 7675704, 2112.07279, input_sensitivity).
- Better data: found as better data for `dal_configurable_software_performance` (no further search round).
- Papers and pages: Lesoil et al. 2023 (JSS); the x264 data paper on Zenodo 3928253; the replication README and Docker images in the repository.
- Metric: none found for a prediction task (the paper measures Spearman correlations between inputs' performance distributions and performance ratios, not a model score; the repository README), so the fallback; a runtime spanning orders of magnitude, as the x264 sibling, may take `rmsle` (MET-3, MET-8); inputs none.
- Risks for /add-dataset: input properties (features of each image, script or PDF) ship for x264 only as far as seen; without them a new-input split has only the configuration options; several performance targets per system (pick one, USE-4); the x264 overlap (PROV-6); measurement noise per server.
- Priority: gap 0 (technology not thin), use case + (the paper names the configuration choice per input), source + (journal paper, replication package), shape + (tens of thousands of runs per system, grouped by input), risk - (system choice, input features, overlap with `x264_ugc_encoding_time`).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `dal_configurable_software_performance`: 8 systems (gcc, ImageMagick, lingeling, nodeJS, poppler, SQLite, x264, xz), configurations x inputs, 1,440 to 280,797 rows per system, CC BY 4.0; its x264 part is `x264_ugc_encoding_time`.
