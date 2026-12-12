---
unique_name: phm_2016_cmp_virtual_metrology
name: PHM Society 2016 Data Challenge (CMP material removal rate)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2016'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf
- https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/
- '# the original zips answer 404 (2026-12-01); Web Archive copy of the answers (the training zip is archived truncated)'
- http://web.archive.org/web/20210224234745/https://www.phmsociety.org/sites/phmsociety.org/files/PHM16TestValidationAnswers.zip
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: the PHM Society 2016 Data Challenge: predict each wafer's average CMP material removal rate from the polishing tool's per-second signals and its pad, dresser and membrane usage counters; a real virtual-metrology task with a leaderboard metric, but the original download links are dead and the inputs are short multivariate traces to summarise per wafer.
- Source: PHM Society, "PHM Data Challenge 2016" (chairs Nicholas Propes, Seagate Technology, and Justinian Rosca, Siemens Corporate Technology), call for participation (read): open 15 May 2016, closed 8 Sept 2016. As published: `CMP-training-ddd.csv` files of 25 columns per time instance (MACHINE_ID, MACHINE_DATA, TIMESTAMP in seconds, WAFER_ID, STAGE A or B, CHAMBER, usage of backing film, dresser, polishing table, dresser table, membrane and pressurized sheet, five air-bag and chamber pressures, three slurry flows, wafer, stage and head rotation, dressing water status), joined on wafer and stage to `CMP-training-removalrate.csv` (WAFER_ID, STAGE, AVG_REMOVAL_RATE); "Each column of data in Table 1 has been scaled with hidden values to protect proprietary information." Test and a later validation set come without the rate; the answers zip (previewed from the Web Archive copy) holds `orig_CMP-test-removalrate.csv` (424 rows) and a validation file of the same size; secondary papers count about 1,980 training wafer-stages (arXiv 2503.01176, Table I: 2,556 samples over train, validation and test).
- Use case: a fab estimates each wafer's removal rate from the tool's signals instead of measuring thickness, and tracks pad and dresser wear (the CFP: "If these states can be estimated, then polishing time estimates can possibly be improved"); fit direct; collection: wafers polished over the tool's life, each with a scaled per-second TIMESTAMP and usage counters that grow with use (`Samples: Over Time`, `Time: Dated`, no calendar), the rate from thickness "before and after CMP polishing"; machines and chambers recur (`Entities: Recur`); type `Dated Event Log` (a polishing run per wafer and stage).
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] wafers after the data and [ORDER.order] the timestamp and the usage counters order the runs; open: whether TIMESTAMP orders wafers across runs or only within a run (then the usage counters are a rebuilt order, `Time: Inferred`, and the type is `Database Snapshot`), and whether the challenge cut its train, validation and test sets at random from one period.
- Siblings and duplicates: `semiconductor_virtual_metrology_production` (`No`, never released), `secom_semiconductor_yield` (related: pass/fail from fab sensor summaries); no duplicate (grep phm, CMP, removal rate, virtual metrology). External collections: none found.
- Better data: found as better data for `semiconductor_virtual_metrology_production`; a quick look found no larger public CMP or virtual-metrology set.
- Papers and pages: the challenge page on phmsociety.org (final scores 71.62-90.05 for 17 teams, 7 without a score); winners' papers in the PHM 2016 proceedings (not read); arXiv 2503.01176 (autoencoder, 2025) and several removal-rate papers (stacking ensembles, hypergraph models) use it.
- Metric: mean squared error, the leaderboard metric ("scoring will be calculated using mean squared error (MSE) accuracy"; the final score gave 90% to MSE and 10% to the physics-based approach), deliberate (MET-4; a research society's challenge); declare `mse` (`rmse` ranks the same); inputs none.
- Risks for /add-dataset: access: the three zips on phmsociety.org return 404 and the CFP's Dropbox link answers with an error page; the Web Archive holds the answers in full but the training zip only truncated (1 MB of 9.4 MB), so a complete copy (a mirror, the organisers) must be found first; per-second traces need per-wafer summaries (a feature-engineering choice; `Time-series (Regression)` to weigh, SEL-12); values scaled with hidden factors; strong solutions used the rates of wafers polished just before (the temporal split answers it, SPLIT-9); stages A and B differ in level.
- Priority: gap 0, use case + (the CFP names the decision), source + (the society's documented challenge), shape + (about 2,800 wafer-stages, a time order), risk - (data access).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `semiconductor_virtual_metrology_production`: about 2,829 wafers with per-second tool signals and the CMP removal rate (sizes from secondary papers).
