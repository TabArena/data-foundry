---
unique_name: papyrus_bioactivity
name: 'Papyrus: a large-scale curated dataset aimed at bioactivity predictions'
checked_by:
- Myunghwan
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
tags:
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Entities: Recur'
- Expanding Science Catalogue
original_source: Other
collection_period: 1971-2024 (the years of the documents behind the activities; release 2024.2, on ChEMBL 34)
domain: chemistry & material science
required_split:
- Temporal (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1186/s13321-022-00672-x
- https://doi.org/10.4121/16896406.v3
- https://doi.org/10.5281/zenodo.13987985
- https://doi.org/10.5281/zenodo.10944245
v2_path: datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 2: a curated compound-protein bioactivity collection (59.8 million data points, 1.27 million compounds, 6,926 proteins; the current release on ChEMBL 34) from which per-target potency sets are cut; the QSAR-TID task on newer data, but a collection to split, and its ChEMBL rows overlap the other ChEMBL records.
- Source: Bequignon, Bongers, Jespers, IJzerman, van de Water and van Westen (Leiden University), "Papyrus: a large-scale curated dataset aimed at bioactivity predictions", J. Cheminform. 15:3 (2023, PMC9824924, read through Europe PMC): ChEMBL 30 combined with ExCAPE-DB and smaller high-quality sets, standardised and normalised; 59,775,087 activity values, 1,270,570 unique 2D structures, 6,926 proteins of 499 organisms; 1,238,835 high-quality points (exact values on a single protein or complex subunit). Data on 4TU.ResearchData (doi 10.4121/16896406.v3) and Zenodo; the release "Papyrus 2024" (version 2024.2, files 05.7, 2024-10-24, Zenodo 13987985, CC BY-SA 4.0) moves to ChEMBL 34, adds IUPHAR/BPS and an MMP-12 set and narrows Papyrus++; 16 files, 13.6 GB: activity tables with and without stereochemistry, a Papyrus++ table, precomputed molecular descriptors (ECFP6, Mordred, Mold2, CDDD, E3FP) and protein descriptors.
- Use case: a medicinal chemist ranks candidate compounds by predicted potency on a target before synthesis or assay (ours; the paper aims at "bioactivity predictions" and a benchmark, without an actor); fit approximate (pChEMBL pools assay types and laboratories). Regime: the paper's benchmark uses random and temporal splits ("data points associated with the year 2013 and above constituted the test set") and says the temporal one "better assesses the prediction performance of the models"; the house rule for molecules is a scaffold split (SPLIT-31 as amended); one regime to pick (USE-10).
- Siblings and duplicates: `qsar_tid_11` (`Yes`, shipped) and `qsar_tid_10980` (Lennart `TBD -> Yes`: "Should only include one of these datasets") are MetaQSAR per-target cuts of ChEMBL 17 as FCFP bits; `chembl206_estrogen_receptor` and `chembl2034_glucocorticoid_receptor` (AI `TBD -> 2nd Tier`, TabBench-Bio cuts of ChEMBL 37) and `chembl36_kinase_bioactivity` (AI `TBD -> Yes`) are other cuts of ChEMBL; `drug_discovery_virtual_screening_dataset` is a generated table. Papyrus shares ChEMBL as the underlying source with all of them: per-target sets are versions or cuts (PROV-6), and the curator decides which target enters once, not a duplicate by itself. External collections: none of our vocabulary.
- Better data: found through the related drug-discovery and QSAR candidates listed above; no further source search this round.
- Papers and pages: the paper and the data DOIs above.
- Metric: the paper reports MCC for classifiers and Pearson r and RMSE for regressors side by side, with no single criterion, so the fallback `rmse` for a pChEMBL regression (MET-5, MET-8); inputs none.
- Risks for /add-dataset: choose the targets (one record or a few, after the curator's note on QSAR-TID), the quality level and the stereochemistry variant; the year the temporal split needs is used by the paper, to confirm as a column in the README; a target already shipped through another ChEMBL cut must not ship twice (PROV-6); 13.6 GB of compressed files to cut down.
- Priority: gap 0 (chemistry, regression not thin), use case 0 (ours), source + (paper, versioned releases with a README), shape + (thousands of compounds for well-covered targets, a year for a temporal split), risk - (a collection to cut, overlap with the ChEMBL records).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `drug_discovery_virtual_screening_dataset`, `qsar_tid_10980`, `qsar_tid_11`; the awesome-chemistry-datasets list (github.com/kjappelbaum/awesome-chemistry-datasets).
- as published: about 1.2M compounds and about 6,900 protein targets, standardised pChEMBL values per compound-target pair, with precomputed descriptors and a high-quality subset; target: bioactivity (pChEMBL) of a compound on one protein target, the quantity of the QSAR-TID records; access: open.
- Why: already found by the 2026-10-30 better-data scouting (scout_41, scout_51) and still without a record; the awesome-chemistry list points at the same source, so the merge should keep one candidate | same task as qsar_tid_10980 and qsar_tid_11: potency of compounds on one drug target from molecular fingerprints; the ...
- Adds: see scout_41: ChEMBL 34 instead of ChEMBL 17, with structures and quality flags | per-target sets from ChEMBL 34 (2024) instead of 17, plus other sources, with standardised structures, quality flags and the SMILES (the MetaQSAR files have only 1024-bit FCFP fingerprints); more compounds per target and the choice of ...

**Assessment (AI, 2026-11-09):** screening review requested by Myunghwan after the dependency/label-maturity shortlist. Recommend investigating one pooled compound-protein regression task; do not default to separate per-protein cuts. This is a recommendation, not screening approval. Existing suggestion/priority/markers remain unchanged. Papyrus2024.2 (Zenodo13987985, files05.7) and its README were read; no activity file or model was inspected/run. Original-paper59,775,087 pairs and1,238,835 high-quality points do not establish counts for this release or the eventual eligible cohort.
- Row/target correction: the release row is an Activity_ID compound-protein pair, with possibly multiple pchembl_value measurements and published Mean/Median/dispersion summaries, rather than necessarily one measurement. Propose exact high-quality Ki-only pairs and the source-provided mean pKi, without computing a new cross-measurement aggregate; compatible endpoint support must be measured before adopting the cohort. Ki measures inhibition equilibrium concentration; pKi=-log10(Ki in mol/L), higher is stronger; illustrative10nM gives8. Exclude censored/binary-only and mixed-type labels from this proposed regression. If these restrictions destroy support or the published mean cannot represent the task, return the factual result rather than silently changing endpoint or rebuilding labels.
- Proposed inputs: compound SMILES as typed molecular structure (CLEAN-24), target protein sequence-derived features joined by target_id, and justified intrinsic target metadata. IDs, assay/document provenance, Quality, relation, dates and all target-derived summary statistics are audit/filter fields, not predictors. Source molecular descriptors are alternatives for diagnosis, not default shipped molecule inputs. Protein representation/availability and tabular competitiveness are add-stage checks.
- Timing warning directly relevant to the curator's concern: README Year refers to the first document describing the interaction, not necessarily the documents supplying its label measurements; all_docs_id/all_years identify those contributing documents. Splitting an all-years pchembl_value_Mean on Year alone can backdate later measurements. Source Papyrus++ reproducibility filtering also uses outcomes across assays; do not assume label-independent preprocessing. No affected-row count or actual temporal leak is demonstrated yet. Any temporal task must prove all contributing train measurements/quality decisions were available before test prediction; unknown lineage is not a pass.
- Recommended evaluation for the initial investigation: new-compound prediction across represented proteins, grouped on compound scaffold (SPLIT-31), same compound/pair never across train/test, proteins may recur (USE-10). This is not a prospective temporal claim or a both-endpoint holdout. A temporal interpretation is an alternative requiring the availability audit above. RMSE on the pKi scale, fallback origin (MET-5/MET-8), since the paper reports regression RMSE and Pearson side by side. No invented custom score.
- Further agent-owned checks: exact file/count/schema/quality and endpoint alignment, raw pair-to-protein joins and duplicate lineage, ChEMBL/QSAR-TID overlap, repeat/salt/stereo handling, grouped support and close analogs, simple baselines versus stronger models, faithful source-label preservation. Release2024.2 fixes activity-type alignment/structure standardization and shrinks Papyrus++ after reproducibility-threshold correction; pin this release rather than borrowing earlier counts. Access to release page/README verified, not raw file download or redistribution. Recommendation remains approximate until these checks. Curator choice now is proceed/defer/reject and whether the proposed pooled/source-mean/scaffold task is the intended pursuit; no add/build/publication authorization inferred.
- Primary sources: https://zenodo.org/records/13987985 ; https://zenodo.org/records/13987985/preview/README.txt?include_deleted=0 ; https://link.springer.com/article/10.1186/s13321-022-00672-x .

CC (2026-11-09, Myunghwan): explicitly requested tabarena-add-dataset on Papyrus after the original mean-pChEMBL regression target and endpoint alternatives were explained. Proceed with actual-data qualification of a pooled compound-protein continuous-potency task; inspect endpoint coverage before narrowing the task. The earlier Ki-only recommendation is not an approved restriction. Preserve source label meaning and prior no-default-new-aggregation and temporal-label-availability constraints. This is screening approval to investigate, not final inclusion/build/publication.

**Assessment (AI, 2026-11-09):** independent precedent check finds this investigation approval consistent with the pipeline and USE-5/8, SPLIT-31 and PROV-6/7; unresolved label, duplicate and evaluation facts remain add-stage checks, not waived rules. No reflection or exception needed. Existing official triage reservation is preserved under the adapter's no-stage-change rule; record work state follows accepted add work.

**Assessment (AI, 2026-11-09):** actual-data addition preserves 692,017 publisher mean-pChEMBL labels from Papyrus2024.2/files05.7, across 455,961 source compounds/5,057 proteins/174,933 scaffold groups and seven intrinsic query inputs. This supersedes earlier per-target/Ki-only screening proposals: no new label aggregate, extra logarithm or per-protein cut. All three folds have zero compound/source-identity/pair/scaffold overlap; proteins and close analogs may recur. This is approximate pre-assay structural generalization, not prospective chronology. In 9,386 eligible pairs, first-document Year predates a later contributing measurement: any temporal variant must prove every training label complete before test prediction. Endpoint/laboratory heterogeneity, omitted stereochemistry, measured-cohort selection and sequence representation remain explicit limits.

- Repaired a confirmed target-dependent inherited row-hash ordering channel: training-only recovery185/200 labels, independently360/400. Sort known structure/protein inputs then fixed-seed shuffle, with inherited ordering disabled; full target perturbations leave current order invariant. Union source-connectivity aliases across scaffold keys; mask11,732 exact unknown classification cells. All source labels/cohort/full source-level folds remain unchanged. Fit transformations only on training rows and freeze per-query predictions; no held-out-record statistics, including preloaded compound assay counts. Executed batch/single/chunk/permutation controls validate the qualification implementation and detect the concrete transductive counterexample, not every future method.
- Final strict100k-train/100k-test-per-fold controls: pooled RMSE LightGBM0.977244, converged full-category Ridge1.080116, full-training protein mean1.130486;9.524% reduction versus Ridge. Fixed-prediction scaffold-cluster interval for Ridge-minus-LightGBM[0.09972,0.10589]; bounded model probes, not exhaustive HPO or full-data training. Current task flags empty; final native check27checks/0errors/0warnings. Source, label, split, copy and protocol checks are summarized in the review; current model snapshot00e4131a5285caf2568a42ffd6982d6980038950f29470cbd2474c7aa8a501c9 remains bound to its runs; metadata-equivalence receipt binds final text.
- PROV-7 collection rationale: protein-conditioned interaction prediction is distinct from fixed-target QSAR;129,427 multi-protein compounds account for365,480rows. Measured ChEMBL overlap1,616IDs/2,257rows includes864 same-thrombin matches. Small fraction/pooling alone does not prove uniqueness. Parent/stereo equivalence and comprehensive sibling overlap remain unverified; no disjointness claim or legacy-task change. Inclusion remains an ordinary curator verdict. Historical wrangling marker removed after completed source preparation/join/audits; claim remains Myunghwan/triage under the adapter, record WIP(DF). No final acceptance/build/publication recorded.

**Assessment (AI, 2026-11-09):** review panel (full): ship after documentation changes, applied and checked; disputed: none remaining (LEAK-5/6/10/28 ordering repaired; LEAK-9 pointwise protocol explicit; PROV-7 distinction/overlap carried in ordinary inclusion judgment); for the curator: 0 separate issues, inclusion verdict only. Priority 3: gap 0 (159 accepted definitions; chemistry/regression/grouped regime not thin), use case 0 (inferred actor, approximate fit), source + (first-publisher paper/versioned release/checksums), shape + (692,017 units, seven mixed-type inputs, scaffold groups), risk 0 (confirmed ordering repaired, alias/target/protocol checks complete, no unresolved likely leak or duplicate finding). The full panel reports and historical supplements remain in adjacent the Review; review-editor applies clarity fixes without a scientific redesign.

CC (2026-11-10, Myunghwan): "ship it", in response to the presented recommendation to ship Papyrus with RMSE as declared. Accept the reviewed pooled compound–protein source-mean potency definition, including its scaffold generalization, pointwise prediction contract and approximate-fit limitations. This is scientific inclusion acceptance for a later explicitly requested build.

CC (2026-11-10, Myunghwan): the declared metric, fallback RMSE on unchanged mean pChEMBL, is checked and kept as declared; contextual acceptance in the same "ship it" response.

**Assessment (AI, 2026-11-10):** actual ship/metric decision saved against the reviewed source snapshot and independently checked for consistency before application. No rule departure, drift, third exception or separate reflection is required. PROV-7 distinguishes the protein-conditioned task from fixed-target QSAR while preserving864same-thrombin matches and unverified comprehensive parent/stereo overlap. Prior no-new-aggregation and temporal-label-availability requirements remain in force; this scaffold evaluation claims no chronology. Confirmed ordering leak was repaired; no held-out assay-count context is permitted. Definition/README/data/model/split evidence is unchanged; all prior full-panel reports remain preserved. Scientific review complete; retain Yes/WIP(DF), priority3 and existing claim until requested integration. No build, curation commit, publication, DF:Yes or claim release follows from this verdict.

CC (2026-11-10, Myunghwan): requested tabarena-build-commit on the accepted Papyrus definition. Scope is the local build, required reproducibility checks and scoped commits; no push, PR or merge requested.

**Assessment (AI, 2026-11-10):** built format 2 as `01a1c4a3-5dd9-7593-8c3b-19181baab684`, checksum `v2:08eb2e46164bb6dbb4f13509ecae23b7f124da5557b178805cc24bb11ddaf47c`, from clean accepted-definition commit `f3f5797fde2b9cd7eeca788bb5bbf35e5f905499`, using pinned Data Foundry runtime `9048f36a1bcf7da3687fde04b18ef79cd7a1201e`. Native build reports 692,017 rows/seven predictors, three unchanged scaffold folds, zero errors/warnings. Save/reload checksum and check-only reproduction from traced inputs both match. Safe isolated source preparation regenerates both prepared tables exactly without writing through cached-file symlinks. Local manifested backup contains 5 files/856,881,288bytes and passes archive/source hash checks; actual inputs/container remain outside Git. Exhaustive built-frame/split/prediction-label equality with qualification supports reuse of the completed strict models and probes, with their original budgets and limits. No model or split redesign.

- Checks: pinned Ruff0.15.15 lint/format, strict2091-record vocabulary, pointers, review parser and diffs pass. Framework tests2014passed/285skipped across the completed test runs. Full catalog retains 17 pre-existing RowBudget import failures; isolated owned-definition catalog passes. Local commit-only build, not final repository integration; preserve Yes/WIP(DF), priority3 and current claim. No DF:Yes, collection registration, claim release, push, PR change or deletion.

CC (2026-11-10, Myunghwan): update the Papyrus claim and add its verified build to the existing draft PR.

**Assessment (AI, 2026-11-10):** integrate the accepted Papyrus package into draft PR59, preserving original source/build commits f3f5797fde2b9cd7eeca788bb5bbf35e5f905499 and9b5ce230726f7afb2893208f356a57793750609b and the exact three package files. DF:Yes is the accepted integration proposal; retain actual Myunghwan/triage/WIP mirror until main. Official claim note and expiry refreshed at520660544f9453244dc4a84f69209624faf71152; original claim time/stage preserved, expiry2026-11-17T09:13:56Z. All six previous packages and all seven prior rejection/hold decisions remain unchanged. No rebuild/model fit, raw/container upload, legacy retirement, registry change, ready transition or merge.

**Assessment (AI, 2026-11-21):** collection facts set from the split audit of PR #59, measured by re-running the definition on the publisher's two files. The source is a cut of a bioactivity database that keeps growing (releases 05.4 to 05.7, on ChEMBL 30 to 34; the paper: "as Papyrus is a static dataset, updates or corrections are possible but limited. The authors are planning to update this dataset every year along with the releases of ChEMBL"), so the collection type is `Expanding Science Catalogue`. Every activity carries the year of the document that first reports the compound-protein pair (`Year`) and the years of every document its mean averages (`all_years`), both published in the release: `Samples: Over Time`, `Time: Dated`. The kept pairs' documents run from 1976 to 2023 (1971-2024 over the whole high-quality slice), which is `collection_period`. The label averages those documents and takes in later ones (`Target: Revised Later`): 134,588 of 692,017 rows (19.4%) combine more than one measurement, and 31,125 (4.5%) take in a document published after the row's own `Year`, by a median of 4 years (up to 44). Compounds and proteins recur (`Entities: Recur`): 129,427 compounds are measured against several proteins, in 365,480 rows.

The re-run reproduces the shipped frame exactly, and with it every count the curation notes state: 692,017 rows, 455,964 canonical compounds, 5,057 proteins, 174,933 scaffolds, 557,429 single-measurement labels, 11,732 masked `Unclassified protein` cells, 60 rows without a sequence over 9 proteins, 129,427 multi-protein compounds, and no duplicate compound-protein pair. The protein table is internally consistent: one sequence per protein id, and every one of the 5,048 proteins with both has a length equal to its sequence length. Feature arrival holds: the structure and the protein's identity, sequence, organism, classification, length and variant are all properties the chemist holds before the assay, and nothing dated or outcome-derived enters the predictors. Two facts are new. 3,015 rows (1,803 compounds, 1,608 of which have no dated row at all) carry no `Year`, all from undated ChEMBL deposits, which a split by date would have to place or drop. And the newest year is cut by the release: 2023 holds 4,202 rows against 29,053 in 2022, at an unchanged label mean (6.54 against 6.62), so it is a coverage cut rather than a change in what was measured. The split question these facts raise is issue 1.

CC (2026-11-24, Andrej): review issue 1, change to C: "Option C: Windows on the year a compound's measurements end." The split is now expanding one-year windows on `entry_year`, the newest document year behind any of a compound's means (the source's `all_years`), taken per source connectivity so chemical aliases share one year; it orders and splits the rows and is no model input. The scaffold grouping and the `scaffold` column leave with it — the column was the group key, never a model input, and the Bemis-Murcko scaffold stays recomputable from the shipped SMILES. `split_leaf = "L-CAT.entry-date"`, the leaf the split tree reaches with this key (the answer of 2026-11-24). The 1,667 compounds with no dated document (2,791 rows, 0.40%) take the earliest year, 1976, and always train. The windows themselves wait for the Horizon sign-off (review item H).

CC (2026-11-24, Andrej): the Horizon's test windows, as asked in review: 2022 and 2023 together, then 2021, then 2020 (option D). The definition builds them in `_make_splits` from the constant `TEST_WINDOWS`, since one `TemporalSplits` window length cannot state a two-year window beside one-year ones, and declares a horizon of two years, the newest window's span. Training is every compound whose measurements ended before the window: 93.6%, 87.3% and 81.2% of the rows. The sign-off itself stays open as review item H.

CC (2026-11-25, Andrej): the declared horizon (two years, the newest window's span; no gap; test windows 2022 with 2023, then 2021, then 2020) is checked and signed off as implemented, option D ("Perfect, I sign off."). Asked first whether a rule or the framework stood against windows of unequal length: neither does. The window length is the curator's judgment, the rule on small windows asks for the wider window where a short one would only add noise, the horizon check measures the newest window, and ten temporal definitions of the working copy build their windows in `_make_splits` as this one does.

CC (2026-11-25, Andrej): the declared split (windows on `entry_year`, the year a compound's measurements end: 2022 with 2023, then 2021, then 2020, each training on every compound whose measurements ended before it; leaf L-CAT.entry-date) is checked, as implemented. The review's Outcome now names these windows in place of "one-year windows".

CC (2026-11-25, Andrej): verdict ship; nothing open in the review. The build is stale until rebuilt.

**Assessment (AI, 2026-11-30):** the curator's windows are now declared, `TemporalSplits(window=None, unit="unique", cutoffs=(2022, 2021, 2020))`, each window running from its start to the next and the newest to the end of the data (2023), in place of `_make_splits` and the constant `TEST_WINDOWS`. Checked on the data: the splits and the frame are identical to the custom version (train 647,885 / 604,169 / 561,960, test 44,132 / 43,716 / 42,209 rows). The splits comment no longer repeats the window sizes and train shares the build generates.

CC (2026-11-30, Lennart; changes Andrej's issue 1 C of 2026-11-24): "I agree with (b)": review issue 2 B. A compound is dated by its first document, so a test window holds only compounds new to the catalogue, and a training row needs its own label final before the window (`label_known_on="label_year"`). Andrej's three windows and the two-year horizon stay.

**Assessment (AI, 2026-11-30):** found by a re-review agent and re-measured: keyed on the last document year, 18.8% of the newest window's rows had all their measurements published before 2022 (13.8% five or more years before) and 24.7% came from compounds first documented three or more years earlier (mean label 6.09 against 6.62). With the first-document key and the train filter, `dataset check` gives 0 errors, 0 warnings and 2 info; the windows test 31,892 / 37,279 / 38,422 rows (20,776 / 23,504 / 23,611 compounds), train on 94.8% / 89.1% / 83.2% of the rows and leave out 3,875 / 6,422 / 8,558 training rows in flight; 3,012 rows are in no split. The forward shift in protein classes holds (total variation distance 0.09-0.10 against 0.005-0.008 at random).

## Review

**Outcome:** added. Myunghwan accepted inclusion on 2026-11-10 ("ship it"). Validity: the confirmed label-dependent ordering leak is repaired; the task preserves published mean log potency and uses a train-fitted, pointwise evaluation contract with test windows (2022 with 2023, then 2021, then 2020) on the year each compound enters the catalogue, training only on labels final before the window (Lennart, 2026-11-30, issue 2 B, after Andrej's last-document key of 2026-11-24, issue 1 C; windows signed off 2026-11-25). Value: useful signal remains beyond converged linear and protein-mean controls. Quality: the exact unknown classification is made missing and molecular structures are typed. Provenance and measured signal favor inclusion; endpoint and laboratory heterogeneity, omitted stereochemistry, the measured-only cohort and limited sequence representation constrain the approximate use case. No unresolved Must violation is demonstrated. Scientific review is complete with RMSE as declared and zero separate issues. The separately requested local build is verified.

**Main points:** Accepted with RMSE as declared. Preserve the pooled compound–protein task, source means and the train-fitted pointwise contract, now split by the year each compound enters the catalogue with a filter on final training labels (issue 2 B, replacing issue 1 C), including the disclosed 864 same-thrombin matches; the test windows (2022 with 2023, then 2021, then 2020) are signed off, and nothing is left open. The separately requested local build is verified; repository publication remains separate. Second round (2026-11-30, for Lennart): issue 2 (first-document key).

**Record judgment:** Scientific inclusion accepted by Myunghwan on 2026-11-10. Exact response: “ship it”, to the recommendation to ship with RMSE as declared. Independent consistency review found no exception or further issue. Scientific acceptance required no definition, data, model or split change. The subsequent requested local build `01a1c4a3-5dd9-7593-8c3b-19181baab684` reproduces qualification and traced-input checksums without warnings. Full historical panel below is retained.

**Horizon:**

* **Verdict:** the curator's three windows, 2022 with 2023, then 2021, then 2020, with no gap (option D, implemented 2026-11-24); asked because issue 1 C makes the task temporal.
* **Length:** one year: the source dates a document by its year alone, so a year is the finest step, and neither the source nor the pre-assay use case names a refit cadence, which makes the length the curator's sign-off. The smallest window, 2023, holds 7,698 rows, far above the minimum of 33 scored units; the scored unit is the row, since the RMSE has no group input and no window cuts a compound.
* **Gap:** none: a published measurement is known when its paper appears, and the key of issue 1 C leaves no training label in flight (0 of the 604,169, 647,885 and 684,319 training rows take in a document from the test year or later).
* **Time frame:** the dates are the source's own, the `Year` and `all_years` columns of release 05.7 (2024.2, on ChEMBL 34); over the shipped rows the last document behind a compound's means runs 1976-2023. 2,791 rows (1,667 compounds, 0.40%) carry no dated document and take 1976, so they always train. 2023 is the release's newest year and holds about a fifth of a usual year, because ChEMBL curates a paper some time after it appears. Candidate windows, each training on every compound whose measurements ended earlier:

  | Test year | Test rows | Test compounds | Test proteins | Train share | Label mean | Label SD | Rows of a human protein | Rows of a mean over several documents |
  |---|---|---|---|---|---|---|---|---|
  | 2023 | 7,698 | 2,814 | 1,325 | 98.9% | 6.33 | 1.25 | 87.6% | 31.9% |
  | 2022 | 36,434 | 19,978 | 2,069 | 93.6% | 6.52 | 1.32 | 85.9% | 23.8% |
  | 2021 | 43,716 | 24,837 | 2,016 | 87.3% | 6.53 | 1.34 | 87.5% | 21.0% |
  | 2020 | 42,209 | 24,770 | 1,860 | 81.2% | 6.60 | 1.30 | 89.5% | 20.4% |
  | 2019 | 37,278 | 21,750 | 1,703 | 75.8% | 6.45 | 1.30 | 84.5% | 21.4% |
  | 2018 | 39,717 | 25,211 | 1,702 | 70.1% | 6.55 | 1.25 | 85.9% | 23.4% |
  | 2017 | 38,807 | 23,382 | 1,664 | 64.5% | 6.52 | 1.28 | 84.3% | 20.7% |
  | 2016 | 40,465 | 24,290 | 1,455 | 58.6% | 6.53 | 1.29 | 84.0% | 21.4% |
  | 2015 | 54,454 | 36,412 | 1,377 | 50.8% | 6.85 | 1.32 | 85.6% | 19.2% |

* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | The three newest years | One-year windows 2023, 2022 and 2021, newest first, no gap; training 98.9%, 93.6% and 87.3% of the rows | 3: 7,698, 36,434 and 43,716 rows (2,814, 19,978 and 24,837 compounds) | the newest window is a test window, as the deployment period; exactly the 3 splits an IID split of 692,017 rows would get; every row stays in the frame | the newest window is the thinnest, a fifth of a usual year, because the release stops in the middle of the catalogue's work on 2023 |
  | B | 2022, 2021, 2020, as issue 1 C named them | The same three windows the option text named; training 93.6%, 87.3% and 81.2% | 3: 36,434, 43,716 and 42,209 rows (19,978, 24,837 and 24,770 compounds) | three windows of a usual size; no window depends on a year the release cuts short | the newest year is not tested, which the newest-window rule forbids; the 7,698 rows of 2023 have to leave the frame, since the splitter requires the newest window to hold the newest rows |
  | D | 2022 with 2023, then 2021, then 2020 (implemented) | The curator's layout: the newest window joins 2022 and 2023, the two before it are single years; training 93.6%, 87.3% and 81.2% of the rows | 3: 44,132, 43,716 and 42,209 rows (22,792, 24,837 and 24,770 compounds) | the newest data is tested and no row leaves the frame; three windows of nearly the same size, where A's newest holds a fifth of the others; the thin 2023 is carried by 2022 rather than scored on its own | the newest window scores compounds up to two years after its training cut, while the 2021 and 2020 windows score one year ahead, so one declared horizon covers two reaches |
  | C | Nine one-year windows, 2023 back to 2015 | As A, with 2020 to 2015 added; training 98.9% down to 50.8%, every window above the half-the-rows floor | 9: A's three and 42,209, 37,278, 39,717, 38,807, 40,465 and 54,454 rows | six more test periods, over a decade in which the catalogue's protein mix moves; all above the floor | three times the splits the task's size asks for, at three times the fitting cost; the rule asks for as many windows as reach the target, not more |

* **Recommendation:** D, the curator's layout, now implemented. It keeps what A and B each lose: the newest data is tested, as the rule asks[^p22a], and no window is a fifth of its neighbours, since the year the release cuts short rides with 2022 instead of being scored alone. Three windows is exactly the count the task's size asks for, so C's six extra test periods buy evidence the rule does not ask for and the benchmark pays for. What D costs: the newest window spans two years and the other two one, so its score reaches two years ahead while theirs reach one. **Decision:** the curator's layout (D), the three newest years (A), the three years issue 1 C named (B), or nine windows back to 2015 (C)?

[^p22b]: **SPLIT-17** (Should): widen windows that get too small; where windows near the least test window make each window's score noise, use wider windows and fewer splits, since finer windows add no test rows and cut the test pool into smaller, noisier pieces.

[^p22a]: **SPLIT-15** (Must for the newest window, Should for the others): the newest window is always a test window, the deployment period; the number of windows aims at **SPLIT-33**'s count for two thirds of the scored units (3 for 692,017 rows: one repeat of 3-fold cross-validation once a train side holds 250,000 units or more), and within the floor and the least test window, as many windows as reach it. **SPLIT-14** (Must): every window trains on at least half the data and tests at least 33 scored units, counted as SPLIT-33 counts them (a temporal split has no group, so the row). **SPLIT-36** (Should): a window length the source does not give is a person's sign-off, and the definition names its leaf in `split_leaf`. **SPLIT-10**: the gap covers the delay between the prediction point and the label; here the key of issue 1 C makes every training label final at the cut. **SPLIT-12** (Should): the horizon is a human judgment from the source, and the curator signs off the horizon and the test windows of every new temporal dataset.

**Notes for the AI:** D is implemented: `Temporal(on="entry_year", horizon=2, horizon_unit="years", time_unit="years", time_of="label")` with the windows in `_make_splits` from the module constant `TEST_WINDOWS` ((2022, 2024), (2021, 2022), (2020, 2021)), each training on every row of an earlier `entry_year`. A, B and C are declarative instead: `TemporalSplits(window=1, unit="unique", cutoffs=...)` with the years of the option, `horizon=1`, and `_make_splits` removed; on B the rows whose `entry_year` is 2023 leave in `_clean` (the splitter refuses cutoffs whose newest window does not hold the newest rows) and the splits comment names the dropped year and the departure from the newest-window rule; on C the comment names the target of 3 and why more windows ship. Every option keeps the gap at none.

**Andrej (2026-11-24, discuss):** Use the following three test splits: 2022+2023 combined, 2021, 2020.

**Answer (AI, 2026-11-24, later):** applied as option D, the row the definition now ships. The windows and what each tests, measured on the shipped frame:

| Test window | Test rows | Test compounds | Test proteins | Train rows | Train share | Label mean | Label SD |
|---|---|---|---|---|---|---|---|
| 2022-2023 | 44,132 | 22,792 | 2,372 | 647,885 | 93.6% | 6.49 | 1.31 |
| 2021 | 43,716 | 24,837 | 2,016 | 604,169 | 87.3% | 6.53 | 1.34 |
| 2020 | 42,209 | 24,770 | 1,860 | 561,960 | 81.2% | 6.60 | 1.30 |

- Two consequences worth your word, both named in the splits comment: the declared horizon is now two years, the newest window's span, while the 2021 and 2020 windows test one year ahead; and `TemporalSplits` cannot state windows of two different lengths, so the three windows are built in the definition, from a constant that names them.
- The rest is unchanged: no gap, every training label final at its cut, all rows of a compound in one window, and 3 splits, the count the task's size asks for. `dataset check`: 0 errors, 0 warnings, 1 info (a horizon in years cannot be cross-checked against an integer year column); 692,017 rows, 7 inputs, the three windows above.

**Andrej (2026-11-25, discuss):** Are there rules or specific implementation choices preventing this split?

**Answer (AI, 2026-11-25):** no: neither point the option's Con named was an obstacle, and the Con now names only the task property that remains.

- Windows of different lengths break no rule. The window length is the curator's judgment from the use case and the source, and only the newest window is fixed by rule[^p22a]; the rule on small windows asks for exactly this remedy, wider windows and fewer splits where a window near the floor makes its score noise[^p22b], which is what joining the cut-short 2023 to 2022 does. Precedent: `medical_facility_operational_data` (14-day windows in place of equal-count 42-53-day ones) and `meituan_food_delivery_time`, whose newest window runs past the day boundary to the end of the data.
- The declared horizon is right as the field is defined: the container holds one `time_horizon`, and the check that cross-checks it measures the newest test window, which is the two years declared. The 2021 and 2020 windows reach one year; that is the Con above, not a rule.
- Building the windows in the definition is the ordinary mechanism, not a workaround: 13 definitions of the working copy build their splits there, 10 of them temporal (meituan, chicago_traffic_crashes, brazilian_ecommerce, hotel_booking_demand, alfa_battle_2_0_task_2, african_credit_scoring_challenge, medical_facility_operational_data, sf_permit_time, fugaku_hpc_job_failure_1m and this one). `TemporalSplits` is the shorthand for one repeated window length.

**Resolved (2026-11-25, Andrej):** D, signed off ("Perfect, I sign off."). The shipped windows are 2022 with 2023, then 2021, then 2020, training on 93.6%, 87.3% and 81.2% of the rows, no gap, horizon two years, built in `_make_splits` from `TEST_WINDOWS`. Nothing changed in the definition with the sign-off; the Con of option D was rewritten to the task property it names, since the check above found no rule or framework obstacle behind the other two points.

**Issues for the curator:**
1. **Hold the compounds out by their scaffold, or by the year their first paper appeared?**

   - **Problem:**
     - The source splits this same pooled compound-protein task by publication year and says why - the time split "better assesses the prediction performance of the models and minimizes congeneric series being split between training and test sets" - while this definition holds out chemical scaffolds and keeps no date at all[^p21a].
     - The scaffold folds do split those series: for 92-94% of the test compounds a compound from one of their own papers sits in training, against 15-32% under a forward split by year.
     - The release carries the dates to split on, but a pair's mean averages documents published after its first year, which is why the definition, and the curator's standing requirement that a temporal variant establish all training outcomes before the test prediction, set a date split aside.
   - **Background:** Papyrus is a cut of ChEMBL and five smaller sets that keeps growing (releases 05.4 to 05.7, on ChEMBL 30 to 34; the paper: "The authors are planning to update this dataset every year along with the releases of ChEMBL"), and the kept pairs' documents run from 1976 to 2023. Its use case, a potency estimate for a candidate compound before the assay, reaches compounds the catalogue does not hold yet, and the paper names no scope that would keep the model to the chemistry it already holds, so the choice falls to the measurements below. The first split audit (2026-11-09) found the scaffold regime right with notes and left chronology "explicitly unproven"; it predates the split rules this review applies.
   - **Effect on the task:** under scaffold groups a test compound stands for a ring system the catalogue has not measured, but its paper's other compounds, its assay and its era are nearly always in training, and the model is scored partly on the targets and assay types of the 1990s. Under year windows it stands for a pair the literature publishes next, with its paper held out and the target mix the one the field is turning to, which is the position of the chemist in the use case and the split the source itself reports.
   - **Experiments:** on the frame rebuilt from the publisher's two files (692,017 rows, 455,964 compounds, 5,057 proteins, identical to the shipped one). A window's test compounds are those whose first document is of that year; the training side is every compound first reported earlier, and the random draw is a training side of the same size.

     A compound from the test compound's own paper in training (the series the source says a time split keeps together), on every test compound of each split:

     | Split | Test compounds | Share with a training paper-mate |
     |---|---|---|
     | Scaffold fold 0 (shipped) | 160,017 | 92.3% |
     | Scaffold fold 1 | 149,753 | 93.6% |
     | Scaffold fold 2 | 146,194 | 93.8% |
     | Entry date, 2015 | 36,388 | 14.6% |
     | Entry date, 2018 | 24,564 | 21.9% |
     | Entry date, 2020 | 23,272 | 28.4% |
     | Entry date, 2021 | 23,318 | 32.2% |
     | Entry date, 2022 | 18,171 | 30.8% |
     | Random draw, 2015 to 2022 sizes | as above | 99.2-99.3% |

     Close training analogues, the measurement the guideline names for a catalogue: the share of test compounds with a training compound at Tanimoto 0.7 or more (Morgan radius 2, 2,048 bits), 1,000 sampled test compounds a window, the same ones under each key.

     | Test window | Entry date | Random draw | Scaffold key |
     |---|---|---|---|
     | 2015 | 14.3% | 16.6% | 6.9% |
     | 2018 | 15.2% | 16.6% | 9.1% |
     | 2020 | 17.8% | 19.2% | 10.0% |
     | 2021 | 14.2% | 18.8% | 10.0% |
     | 2022 | 17.4% | 17.3% | 6.2% |
     | The three shipped scaffold folds, on their own test compounds | | | 46.7%, 47.5%, 46.9% |

     What the catalogue takes in moves with the era, while the label itself stays put:

     | Era | Rows | Proteins | Human | Membrane receptors | Epigenetic regulators | IC50 | Ki | Mean label |
     |---|---|---|---|---|---|---|---|---|
     | 1976-2000 | 29,803 | 812 | 34.1% | 34.1% | 0.0% | 64.3% | 31.9% | 6.67 |
     | 2001-05 | 37,851 | 1,110 | 67.6% | 27.3% | 0.6% | 61.4% | 33.5% | 6.65 |
     | 2006-10 | 136,474 | 2,234 | 76.5% | 26.6% | 1.0% | 63.9% | 25.0% | 6.37 |
     | 2011-15 | 223,112 | 2,834 | 83.9% | 19.9% | 3.2% | 69.0% | 25.2% | 6.65 |
     | 2016-20 | 190,007 | 2,825 | 86.2% | 18.4% | 7.7% | 69.0% | 21.0% | 6.54 |
     | 2021-23 | 71,755 | 1,831 | 87.9% | 16.8% | 9.3% | 72.2% | 18.3% | 6.59 |

     Untuned LightGBM on Morgan counts and the protein columns, 150,000 training rows and 25,000 test rows a split, one seed; RMSE on the pChEMBL scale, lower is better. It sizes the step, it does not choose the key.

     | Split | RMSE | Training mean only |
     |---|---|---|
     | Scaffold fold 0 | 0.985 | 1.339 |
     | Scaffold fold 1 | 0.964 | 1.340 |
     | Scaffold fold 2 | 0.973 | 1.339 |
     | Entry date, 2020 | 1.136 | 1.289 |
     | Entry date, 2021 | 1.148 | 1.331 |
     | Entry date, 2022 | 1.130 | 1.296 |

     What a split by date would cost: the share of the frame each window trains on, and the training rows whose mean is not final at its cut.

     | Window | Training rows | Of all rows | Training rows whose mean takes in a later document | Rows of a compound measured again later |
     |---|---|---|---|---|
     | 2020 | 583,053 | 84.3% | 1.70% | 4.08% |
     | 2021 | 620,860 | 89.7% | 1.15% | 3.13% |
     | 2022 | 657,868 | 95.1% | 0.66% | 1.93% |

   - **Consistency:** qsar_tid_11, the thrombin cut of ChEMBL with which this set shares 864 pairs by the panel's own count, moved from scaffold groups to first-publication-year windows on 2026-11-11, and apistox ships windows on the decade of first publication; chromophore_optical_properties_db is asked the same question in its issue 3 of this round, where the forward split leaves 3.9-7.1% close analogues against 44-56% at random. qsar_biodeg and superconductivity kept the family key, because their sources keep their models to chemistry like the data holds; this source does not. Unlike all of those, here the date is no stricter than a random draw by the Tanimoto measure, and is dramatically stricter by the paper-mate one.
   - **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Scaffold groups (implemented) | Keeps the three scaffold folds and the frame; adds the time-basis tag and a `Time basis:` line with the measurements above, and drops the "unseen chemical series" wording the paper-mate share contradicts | the key that leaves the fewest close analogues, 6-10% against 17-19% at random; the default for molecules; nothing to rebuild | trains on a paper-mate of 92-94% of the test compounds, which the chemist does not have; the test stands for series from the whole span, not for what the literature reports next; the source's own split stays untested |
     | B | Windows on the first document's year | Declares the compound's earliest year as a time column that is no input; three one-year windows (2020, 2021, 2022), each training on every compound first reported earlier, no gap | the source's own axis, and the key the sibling ChEMBL set uses; a paper-mate for only 28-32% of test compounds | 0.7-1.7% of training rows carry a mean that takes in a later document, which the standing requirement forbids; the 3,015 undated rows need a rule; a rebuild and a horizon sign-off |
     | C | Windows on the year a compound's measurements end | As B, but keyed on the last year of any document behind the compound's means, so every training label is final at its cut; windows 2020, 2021, 2022 (training 80.8%, 86.9%, 93.2% of the rows) | no training label in flight, which is what the standing requirement asks; the same hold-out of the test compound's papers as B | the window mixes compounds first reported in it with older ones measured again, so a test compound is not always new chemistry; a rebuild and a horizon sign-off |

   - **Recommendation:** C. The source's aim reaches the compounds the catalogue does not hold yet and its own evaluation of this task is temporal; the scaffold key leaves the test compound's own paper in training for 92-94% of the test compounds, which is the shortcut the date is meant to close, and what the catalogue takes in moves with the era. C is B with the one objection the definition and the curator raised removed: keying on the last contributing year leaves no training label in flight. A stays defensible if the Tanimoto measure is read as the one that decides, since by it the date is no stricter than a random draw. **Decision:** keep the scaffold groups (A), or split by the entry date (B or C)?

   **Notes for the AI:** On A, add `data_tags = ("UnseenGroup",)` and a `Time basis: UnseenGroup` line to the curation notes with the source's pre-assay aim, the measured shares (paper-mate 92-94%, close analogues 47% on the shipped folds against 6-10% for a year cohort's scaffold hold-out), the era drift, and what the split cannot test - the next years' target mix and endpoint shift, and the source's own temporal split; change `task_summary.split`, which says "The test compounds are from unseen chemical series", since the series are in training; the splits comment names the leaf (SPLIT-37 step 5) and why the source's split is not followed (SPLIT-36), and `splits.md`'s SPLIT-37 table takes a `papyrus_bioactivity` row (scaffold 6-10%, entry date 14-18%, random 17-19%, with the paper-mate shares beside them). On B or C, declare `temporal = Temporal(column="entry_year", feature=False)` with the year built in `_clean` from `Year` (B) or from the maximum of `all_years` (C), taken per compound so a compound's rows stay on one side (the source's own cut is per row and would split a compound); place or drop the 3,015 rows with no `Year` (1,608 of their compounds have no dated row at all; qsar_tid_11 gave its undated deposit the year its ChEMBL release loaded it); leave 2023 out of the windows or merge it into 2022, since the release cuts it short (4,202 rows against 29,053 in 2022, at an unchanged label mean); no gap is needed, since a published measurement is known when its paper appears; add a `**Horizon:**` block for the window length, the step and the gap, and keep the protein columns and the pointwise contract unchanged. The scaffold column stays in either case: the group of record under A, a disclosed structure under B and C. Measurement code and outputs: the papyrus split audit's run folder (`prepare.py`, `years.py`, `analogs.py`, `analogs2.py`, `docs.py`, `models.py`). With the decision, set `split_leaf` to the leaf the chosen option reaches (cross-dataset item, Andrej 2026-11-24): A `L-FAMILY.key`; B or C `L-CAT.entry-date` only if the entry-date question is answered yes as in the answer of 2026-11-24, otherwise the shipped windows are a departure that a reviewer adds to the table "Definitions that ship another split" in split_tree.md before `split_leaf` is set.

   **Answer (AI, 2026-11-24):** the latest split rules (PR #110, on main since 2026-11-24) route this choice through the split tree, and the tree's walk ends at option A, so the recommended C would ship as a departure that a reviewer confirms.
   - The walk from the record's collection type (Expanding Science Catalogue): the use case reaches the compounds the catalogue adds next `[CAT.next-items]`: yes. "Does each item carry a final date of entry into this catalogue, with a final label?" `[CAT.entry-date]`: no as the data is shipped, since the record carries `Target: Revised Later` (a compound's mean takes in later documents: 1.70 / 1.15 / 0.66% of the training rows at the 2020 / 2021 / 2022 cuts). Option C's key, the year a compound's measurements end, would make every training label final at its cut, so under C this question can be read yes.
   - Even then, "Does arrival change how the target is recorded or which items are taken in, or does a forward split leave clearly fewer close training neighbours than a random draw?" `[CAT.arrival]` has no yes in the record: the close-analogue test gives 14-18% under a forward split against 17-19% under a random draw, not clearly fewer, and no change in recording or intake with the date was measured.
   - Either "no" leads to the family-key step: a scaffold can be computed, so the leaf is Grouped · `UnseenGroup` (the family key) `[L-FAMILY.key]`, option A.
   - The recommendation's reasons (the source's own temporal evaluation, the paper-mate share of 92-94% under scaffold folds) are not questions the tree asks; with B or C they become the departure's reason, recorded in the table "Definitions that ship another split" in split_tree.md once a reviewer confirms it. A measurement of step 4a (whether assay types or the targets taken in shift with the entry year) could still turn `[CAT.arrival]` to yes.

   **Andrej (2026-11-24, discuss):** Could it be that we miss a question for whether the dates or order can be restored?

   **Answer (AI, 2026-11-24, later):** yes, and with it and one new measurement the walk reaches the entry-date leaf with option C.
   - The gap: the catalogue's entry-date question `[CAT.entry-date]` asks whether each item carries a final date of entry with a final label. Unlike the order question of the event logs `[ORDER.order]`, which accepts an order rebuilt from the data and checked (SPLIT-22), it never asks whether a final date can be rebuilt. Here it can: the year a compound's last measurement arrives (option C's key) makes every training label final at its cut.
   - The arrival question `[CAT.arrival]`, its first half measured now (one run on the shipped frame): what the catalogue takes in shifts with the entry year. Each forward window's mix of protein families, organisms and sources differs from its training side's 10 to 30 times more than a random split's (total variation distance, 0 = same mix):

     | Window (C: the year a compound's measurements end) | Families | Random | Organisms | Random | Sources | Random |
     |---|---|---|---|---|---|---|
     | 2020 | 0.152 | 0.009 | 0.114 | 0.008 | 0.091 | 0.003 |
     | 2021 | 0.150 | 0.008 | 0.110 | 0.008 | 0.072 | 0.003 |
     | 2022 | 0.152 | 0.010 | 0.091 | 0.009 | 0.069 | 0.003 |

   - For example, GPCRs are 20.5% of the rows before 2020 and 14.0% in 2020-2022; kinases 19.6% and 22.7%; lyases 2.6% and 5.2%. Keyed on the first year (B) the shift is the same size (families 0.149-0.168).
   - So: entry date yes if a rebuilt final date counts (C), arrival yes (intake shifts; the close-analogue half stays no), windows yes (three one-year windows training on 80.8-93.2%) → Temporal · entry date `[L-CAT.entry-date]`, the leaf of apistox and qsar_tid_11. Without the rebuild clause C stays a departure for a reviewer.
   - The clause is a rule change, so it is a cross-dataset item ("Let the catalogue's entry-date question accept a final date rebuilt from the data?"). The recommendation here stays C; it now follows the tree once that item takes B.

   **Answer (AI, 2026-11-24, evening):** the rebuild clause is in the split tree now (the cross-dataset item, B). The walk with option C: entry date yes (the year a compound's last measurement arrives, rebuilt and checked against the documents' years), arrival yes (intake shifts with the entry year), windows yes → Temporal · entry date `[L-CAT.entry-date]`. Option C is therefore the tree's own leaf, A (scaffold groups) a departure; the recommendation stays C.

   [^p21a]: Béquignon et al. 2023, J Cheminform 15:3, doi:10.1186/s13321-022-00672-x, "Bioactivity modelling" in the methods and the results. Its proteochemometric models, the pooled form this definition ships, train on the pairs published before 2013 and are tested on 2013 and later: average Pearson r 0.79 against 0.42 and RMSE 0.75 against 1.17, over its five protein-family subsets, not over this frame.
   [^p21b]: SPLIT-37 steps 3 to 5: the source's purpose sets which items the test stands for; the entry date replaces the family key when the use case reaches the items the catalogue adds next, the labels are final, and either arrival changes which items are selected (4a) or a forward split leaves clearly fewer close training neighbours than a random draw (4b, Tanimoto 0.7 on Morgan radius 2 for molecules); otherwise the family key stands and its `Time basis: UnseenGroup` line gives the forward split's share against a random draw's. The wave 4b looks for is "a family key still trains on the siblings that arrived with the test item, which the actor does not have". SPLIT-31: a molecule dataset with exact structures groups on the Bemis-Murcko scaffold. SPLIT-36: a definition that ships another split than its leaf names the leaf and the reason in its splits comment, and a question no answer fits goes to a reviewer. SPLIT-9 and the record's CC of 2026-11-10: a temporal variant must establish that all training outcomes were collected before the test prediction.

   **Andrej (2026-11-24, change):** Option C: Windows on the year a compound's measurements end.

   **Resolved (2026-11-24, Andrej):** C, applied. `entry_year` is the newest document year behind any of a
   compound's means (the source's `all_years`), taken per source connectivity so chemical aliases share one
   year and every row of a compound carries it; it orders and splits the rows and is no model input. The
   scaffold grouping and the `scaffold` column leave: the column was the group key, never a model input, and
   the scaffold stays recomputable from the shipped SMILES. `split_leaf = "L-CAT.entry-date"`, the leaf the
   tree reaches with this key. The 1,667 compounds with no dated document (2,791 rows, 0.40%) take the
   earliest year, 1976, and always train. No training label is in flight at any cut, which was the objection
   to a date split:

   | Test window | Train rows | Train share | Training rows taking in a document of the test year or later | Test rows | Test compounds |
   |---|---|---|---|---|---|
   | 2023 | 684,319 | 98.9% | 0 | 7,698 | 2,814 |
   | 2022 | 647,885 | 93.6% | 0 | 36,434 | 19,978 |
   | 2021 | 604,169 | 87.3% | 0 | 43,716 | 24,837 |

   Under the first document's year (option B) 0.7-1.7% of the training rows would still be in flight. Which
   years the windows cover is the Horizon block's question (item H), where the three newest years are
   implemented and the 2020-2022 windows the option text named are offered as B. `dataset check`: 0 errors, 0 warnings, 1 info; 692,017 rows and the same 7 inputs as before, 3 windows (train 684,319 / 647,885 / 604,169 rows). The info says a horizon in years cannot be cross-checked against an integer year column.


2. **Date a compound by its first document instead of its last, so a test window holds only compounds new to the catalogue?**

   * **Problem:**
     - Keyed on the last document year over all of a compound's proteins, a compound that is measured again on any protein moves into that window with every pair it has, including pairs published decades earlier.
     - In the newest window, 18.8% of the rows had all their measurements published before 2022 (13.8% five or more years before). These pairs never train in any window.
     - The definition says "a test compound is new to the catalogue's record" and "the windows test the compounds the literature measures next".
   * **Reopens:** issue 1, settled by Andrej on 2026-11-24 as option C (the year a compound's measurements end), whose Con named the mix ("not always new chemistry") without its size.
   * **Background:** option B of issue 1 keyed on the first document's year and was set aside because 0.7-1.7% of its training rows carry a mean that takes in a later document. The framework's train filter (`Temporal(label_known_on=...)`) removes exactly those rows, so the first-document key no longer needs the last-document key's cost.
   * **Effect on the task:** the newest window, which the newest-window rule makes the deployment period[^split15], tests a quarter of its rows on old compounds measured again, at a lower mean label than the new compounds, so its score mixes two questions; the old compounds' earlier pairs are held out of training although a chemist at the cut would have them.
   * **Experiments:** measured on the shipped frame (692,017 rows) by a re-review agent and re-run by the main session, 2026-11-30:

     | Test window | Rows | Rows whose own measurements all predate the window | ... five or more years before | Rows of compounds first documented 3+ years before | Mean label, those rows / new compounds |
     |---|---|---|---|---|---|
     | 2022-23 | 44,132 | 18.8% | 13.8% | 24.7% (7.1% of compounds) | 6.09 / 6.62 |
     | 2021 | 43,716 | 10.3% | 7.6% | 14.2% | 6.16 / 6.59 |
     | 2020 | 42,209 | 6.0% | 3.9% | 9.4% | 6.34 / 6.63 |

     With the first-document key and the train filter (option B), from `dataset check` on the changed definition:

     | Test window | Test rows | Test compounds | Train rows | Train share | Training rows in flight, left out |
     |---|---|---|---|---|---|
     | 2022-23 | 31,892 | 20,776 | 656,250 | 94.8% | 3,875 |
     | 2021 | 37,279 | 23,504 | 616,424 | 89.1% | 6,422 |
     | 2020 | 38,422 | 23,611 | 575,866 | 83.2% | 8,558 |

     The test means are 6.62, 6.60 and 6.62. 3,012 rows (0.4%), older compounds' pairs whose label is final only from 2022, are in no split. The shift in intake that put the dataset on the entry-date leaf holds: each window's top-level protein classes are 0.09-0.10 from its training side's in total variation distance, against 0.005-0.008 for a random split.

   * **Consistency:** the entry-date leaf asks for "a final date of entry into this catalogue, with a final label"[^cat]; the first document is the entry, and the filter makes every training label final at its cut, as option C did.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Last document (implemented) | Issue 1 C as shipped; correct the definition's text with the shares above | Nothing to rebuild; every training label final | A quarter of the newest window is old compounds measured again; their earlier pairs never train |
     | B | First document, with the train filter | `entry_year` is the compound's first document year; `label_year`, the last document behind each row's mean, keeps rows in flight out of training (`label_known_on`); the curator's windows stay | Each test compound is new to the catalogue; no training label in flight; no test row that was published before the cut | Drops 3,875-8,558 training rows in flight per window; an older compound's pairs measured again neither train nor test in that window; a rebuild |
     | C | Last document, new compounds scored | Keeps A's key and drops from each test window the compounds first documented before it | Test compounds are new | Throws away the dropped compounds' rows, which also never train |

   * **Recommendation:** B: it tests what the use case says, keeps every training label final, and stays a declaration. **Decision:** A, B or C?

   **Notes for the AI:** B: `_entry_years` takes the first document year per connectivity; `_label_years` the last document behind each row (a row without a dated document takes its compound's year); `Temporal(..., label_known_on="label_year")`; the splits comment, task summary, notes and split walk say the new key.

   [^split15]: **SPLIT-15**: the newest window is always one of the test windows.

   [^cat]: SPLIT-37 and the split tree's `[CAT.entry-date]`: "Does each item carry a final date of entry into this catalogue, with a final label?"

   **Lennart (2026-11-30, change):** Option B (in chat: "I agree with (b)").

   **Resolved (2026-11-30, Lennart):** B, applied. `entry_year` is the first document year over a compound's rows (per source connectivity); `label_year`, the last document behind each row's mean (a row without a dated document takes its compound's year), keeps rows in flight out of training through `Temporal(label_known_on="label_year")`; neither is a model input. Andrej's windows (2022 with 2023, then 2021, then 2020) and the two-year horizon stay. The splits comment, task summary, curation notes and split walk say the new key. `dataset check`: 0 errors, 0 warnings, 2 info (the 3,012 rows in no split; `splits_feature_rare_rate_shift` on `protein_variant`).


**Review panel:** ship (mediator; documentation changes applied). Full tier: seven evidence roles, advocate and critic with one rebuttal each, mediator and review editor. Independent attacks confirmed a target-dependent ordering channel, and an independent audit validated its repair. The existing pointwise evaluation contract prohibits the held-out record-count shortcut. Completed evidence supports inclusion with zero separate curator issues and no consistency exception. Earlier incomplete-run and order-safety statements are historical; the supplements and completed mediator synthesis supersede them.

<details><summary>Mediator</summary>

**Recommendation — ship after the documentation changes below.**

**Validity:** SEL-3 and USE-1/3/5/6/8 hold for an explicitly approximate, pre-assay prediction of published mean log potency. The confirmed P4 hash-order leak is fixed under LEAK-5/6/10/28; independent counterfactual tests support closure of that mechanism. SPLIT-1/3/4/23/24 hold for compound-side scaffold generalization. The held-out degree shortcut requires enforcement of the existing pointwise contract under LEAK-9; it is not a shipped feature. PROV-1/5 hold, and PROV-7 supports a distinct protein-conditioned task alongside fixed-target QSAR, with the measured overlap retained.

**Value:** TP-2 supports keeping the useful signal; neither TP-4 triviality nor SPLIT-28 absence of cross-group signal is demonstrated. Fallback RMSE follows MET-2/3/5/8/11 and is computable on every full fold.

**Quality:** The exact unknown-classification mask resolves CLEAN-10. Typed canonical SMILES follows CLEAN-24; the fixed, label-independent shuffle satisfies CLEAN-23. Protein sequence representation remains a disclosed limitation.

**Weighed:** Clear source provenance and useful structure-conditioned signal favor inclusion. Endpoint/protocol heterogeneity, omitted stereochemistry, the selected measured cohort and limited sequence representation constrain interpretation. These limitations support the stated approximate fit; they do not outweigh an unresolved Must violation—none is demonstrated in the repaired definition.

**For the curator:** **0 separate issues.** This is an advisory inclusion recommendation, not a recorded curator acceptance or authorization to build.

**Changes to make now — no scientific decision needed**

1. In `datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py`, introduce the inferred actor with **“For example, a medicinal chemist…”**. Consistently describe the prediction as published mean log potency; “consensus” must not imply independent replication for every row. **USE-1 Methods; EV-2 Must.**
2. State the existing evaluation contract explicitly: learn transformations from training rows only; use a frozen predictor for each query; prohibit statistics derived from other held-out assay records, including externally preloaded held-out counts. Investigate and exclude methods that violate this contract. Preserve `prediction_unit="row"` and `context="none"`. **LEAK-6/10 Must; LEAK-9 Should; SPLIT-23 Must.**
3. Tighten the curation notes while retaining the ordering repair, source-mean construction, approximate-fit limitations, temporal disclaimer and collection rationale. Record **864 same-target matches** and explain the substantive protein-conditioned task distinction under **PROV-7 Must**, without claiming disjointness or changing `qsar_tid_11`.
4. Regenerate the README through the native check after those text edits and verify current frame/source-level split equivalence. Bind final performance wording to `final-models.json` and `final-model-comparison.json`; preserve historical results and superseded order-safety conclusions as historical evidence. **EV-2/7 Must; EV-8 Should.**

**Issues for the curator — 0**

The remaining requests are documentation and application of an existing evaluation restriction. Completed current-version runs resolve the openings’ and rebuttals’ incomplete-evidence concern.

The advocate’s request for explicit collection recognition is satisfied by explaining PROV-7 in the ordinary inclusion judgment. The critic expressly accepts this treatment. No separate numbered issue changes the proposed action. A future proposal to replace or retire a legacy task would require its own explicit reconciliation; none follows here.

**Agreed facts and settled disputes**

- **Version and source:** The inspected definition SHA256 is `00e4131a5285caf2568a42ffd6982d6980038950f29470cbd2474c7aa8a501c9`, using runtime `9048f36a1bcf7da3687fde04b18ef79cd7a1201e`. It pins Papyrus2024.2/files05.7 and publisher checksums. The [paper, Bioactivity modelling](https://link.springer.com/article/10.1186/s13321-022-00672-x), states: “Regressors were trained to predict mean pChEMBL values.” The [release](https://zenodo.org/records/13987985) supplies the selected artifact. Source lineage and measured values outrank earlier screening descriptions under EV-2.

- **Target and approximation:** All **692,017** retained labels equal their traced publisher means. Audits cover **893,794** underlying readings with recognized-only endpoint membership and no alignment mismatch. No new averaging, Ki-only restriction or per-protein task construction occurs. There are **30,723 mixed-endpoint rows**, while **557,429** means contain one measurement. Among 14,107 Ki/IC50 pairs, mean Ki-minus-IC50 is **0.563 log units**, and **27.2%** differ by more than one log unit. These facts establish heterogeneity, not an endpoint conversion or label corruption. USE-5/8 Must require the existing approximation; TP-6 Must does not justify inventing another aggregate.

- **Population and inputs:** The task contains **455,964 canonical compounds**, **5,057 proteins** and **174,933 scaffold groups**, with seven model inputs. Protein identity and intrinsic metadata are available for the selected query. Outcome summaries, assay/document provenance, years, measurement counts and endpoint flags are excluded. Exactly **11,732** top-level `Unclassified protein` cells become missing; meaningful `Other` and partial classifications remain. Sixty rows lack sequence/length. The blind reviewer’s absent-release, encoding and split-contract concerns were limitations of the isolated kit: the actual definition supplies those contracts. Exact sequence identity encoding does not establish sequence-similarity generalization.

- **Split:** Exhaustive current audits find **zero** cross-fold canonical-compound, source-connectivity, pair or scaffold overlap. Every row is tested once. Test folds contain **224,319 / 238,625 / 229,073** rows and **58,311 groups each**. Only **639 / 761 / 677** test rows have unseen proteins. Thus the evaluation principally tests new chemistry against represented targets. Close analogs remain: sampled nearest-training Tanimoto ≥0.7 shares are **44.3–50.0%**. SPLIT-31 Should supplies the scaffold convention; SPLIT-24 Must does not permit an arbitrary similarity-threshold regrouping. No both-endpoint holdout follows.

- **Chronology:** This is not a temporal evaluation. The **9,386** first-year backdating examples invalidate treating `Year` as complete label availability. Any temporal variant must establish that all contributing training outcomes preceded test prediction. No temporal waiver or redesign is part of this judgment.

- **Current qualification:** Fresh repaired-data comparisons use **100,000 training and 100,000 test rows per fold**, train-fitted transformations, complete categorical identities, proper categorical LightGBM handling and converged Ridge. Ridge converged in **1,013 / 1,017 / 1,021** iterations.

  | RMSE | Fold 0 | Fold 1 | Fold 2 | Pooled |
  |---|---:|---:|---:|---:|
  | Ridge | 1.075421 | 1.081410 | 1.083502 | 1.080116 |
  | LightGBM | 0.972013 | 0.977072 | 0.982618 | 0.977244 |
  | Full-training protein mean | 1.125404 | 1.131209 | 1.134825 | 1.130486 |

  LightGBM reduces pooled RMSE by **9.524%** against Ridge and **13.555%** against protein means. The fixed-prediction scaffold-cluster bootstrap interval for Ridge-minus-LightGBM is **[0.09972, 0.10589]**. This is conditional test-sampling uncertainty, not retraining uncertainty or exhaustive HPO. All endpoint subgroups favor LightGBM over these two controls. All **692,017 rows** remain in the dataset.

- **Completed diagnostics:** Current native task flags are empty. The small group diagnostic uses **10,067 rows/2,723 groups** and finds LightGBM IID R² approximately **0.483**, scaffold R² **0.167**; the gap does not choose the split. Current leak diagnostics use **10,000 rows per side**, screen 300 single features, and independently retain exhaustive zero-copy checks across all 692,017 test evaluations. Native preprocessing/category limitations make the strict comparison the appropriate performance evidence. Check6 records **27 checks, zero errors and zero warnings**.

**Exploit-to-rule mapping**

| Exploit | Finding and rule | Disposition |
|---|---|---|
| Root’s target-dependent hash-order recovery | New, strong P4 defect in the original prototype: **185/200** exact recovery, independently **360/400**, with sealed predictions and a failing wrong-seed control. **LEAK-5/6/10/28 Must.** | Fixed in the definition. Full target permutations, constant targets and incoming-row permutation preserve repaired order; the old hash prerequisite fails. Earlier “no order leak” inferences are superseded. |
| Gamer’s full-corpus compound degree | New unavailable-context evaluation shortcut. Stronger current model gains **0.003897 / 0.001821 / 0.007233**, pooled **0.004321 RMSE**; train-only degree worsens pooled RMSE to **0.981738**. **LEAK-6/10 Must; LEAK-9 Should.** | Apply the existing train-only, pointwise contract. No degree field ships; do not remove interaction rows. Gains are not universal across endpoint subgroups. |
| Training protein/sequence means and same-protein chemical neighbors | Available training information; neighbor blends improve the gamer’s bounded model. **USE-6/10 and LEAK-37 Must; SPLIT-31 Should.** | Legitimate signal within the declared regime. Retain close-analog and represented-protein limitations. |
| Exact compound/scaffold lookup | Zero cross-fold matches; scaffold is metadata. **LEAK-16/17/33 Must.** | No corrective finding; keep scaffold excluded from predictors. |
| Row-position, formatting and target-rounding attempts | Gamer’s simple attempts show negligible/inconsistent gains. **EV-3 Must.** | Negative tests do not refute the independently confirmed original hash mechanism. |
| Test-label averages/recentering | Explicit oracle analyses use unavailable targets. **LEAK-10/28 Must.** | Excluded regardless of their small or negative gains. |
| Public-label lookup | Generic public-dataset route; full reconstruction was not executed. | No dataset-specific corruption demonstrated; preserve the stated evidential limit. |

Neither confirmed channel is an accepted leak kept in a supplied feature. The current README has **no `Potential leak, kept on purpose:` allowance and no accepted warnings**. The hash channel is repaired; degree transduction is prohibited by the evaluation contract.

`pointwise-protocol-current.json` tests **164 queries/64 compound groups** after fitting on 30,000 training rows, without reading test labels. Honest predictions are exactly equal across full-batch, single-query, chunked and permuted calls. The concrete degree-transductive learner changes **33 queries**, maximum **0.120998**. This verifies the qualification implementation and a negative control; it does not certify every future method or detect all preloaded statistics.

**Consistency with precedent**

No consistency question or exception is needed.

- The typed-SMILES and scaffold choices follow the dated `qsar_tid_11` and `qsar_bioconcentration` decisions; residual analog similarity does not distinguish Papyrus adversely.
- LEAK-9’s medical-facility/causal-prediction precedents support correcting the evaluation protocol while preserving valid data. The hash defect instead required direct repair because the artifact itself encoded targets.
- The source-mean approximation follows USE-5/8’s distinction between an imperfect stand-in and a demonstrably wrong target; it is not the `corporate_credit_rating` failure.
- **PROV-7 expressly narrows PROV-4/6.** Papyrus supplies one compound–protein interaction task: **129,427 multi-protein compounds account for 365,480 rows**, with compound outcomes grouped together. That distinguishes it from another fixed-target cut or the representation-only HIVA duplicate. The **864 same-thrombin matches**, **1,616 shared compound IDs** and legacy undated “only one” single-target instruction remain in the rationale. Their small fraction does not decide uniqueness. Parent/stereochemical equivalence and comprehensive sibling overlap remain unverified; no disjointness claim or silent legacy-task change is warranted.

**Completion supplement (2026-11-09 Pacific):** The documentation requests above are applied. The current definition SHA256 is `ab84f801451ad67c44de8df66a46f052cea8f9607495ea6b923e0aec39dffbb6`. The definition and generated README introduce the inferred actor with “For example”, state the train-fitted, frozen-query restriction including preloaded held-out counts, and retain the measured overlap and distinct-task rationale. The final native check reports 27 checks, zero errors and zero warnings. Exhaustive final-metadata equivalence confirms unchanged rows, feature/target/group values and every split index against the completed qualification snapshot. Scientific measurements retain their stated snapshot and budget attribution. Recommendation: ship for the curator's inclusion verdict, with zero separate issues.

</details>

<details><summary>Claim audit</summary>

**Claim-auditor result.** No current scientific claim was refuted by the tests below. The current source-mean/scaffold prototype survives an independent exhaustive frame, lineage, endpoint and split check, and RMSE is computable on every full fold. This is an audit of the stated approximate structural task, not final inclusion, prospective validation, all-protein transfer, or collection acceptance. The tighter Ridge evidence became complete during this audit; its three saved predictions were independently checked, so the earlier partial snapshot is superseded. Final performance wording must use the stronger comparison below.

**Scope and evidence identity.** `dataset.py` below means `datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py`; `README.md` means its generated sibling; `record` means `curation/records/papyrus_bioactivity.md`. Current definition SHA256 is `29970e5e20a20da75ec0835afc828b32bd90bf9ee54b1f8d5e67341e77912438`. The runtime/role/rules were inspected at `9048f36a1bcf7da3687fde04b18ef79cd7a1201e`. Original probes retain SHA256 `c462f6427e1b53595870538a69f963fceb27cd8af80506740c228cfc4791964c`; `cache-equivalence.json` maps that version to the current definition. Independently loading the current definition through `dataset_io.from_definition(..., encode_special=False)` reproduced the entire cached frame and every train/test index. Molecular encodings were not recomputed. New executable evidence is `audit.py`, `results.json`, and `performance.json`. Other named JSONs are pre-existing measurements inspected by this auditor, distinguished below from independently repeated checks. No new learner was fitted.

**Claim table.** Exact quoted clauses identify the claims; shared README repetitions are covered by the same row. “Holds” means the stated bounded claim survived the specified test, not that every possible failure mechanism was eliminated.

| Claim | Source | Refutation test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| “What mean log potency will a new compound have against a specified protein target?” / “before an assay, to choose compounds for experimental follow-up” | `dataset.py`, `task_summary.question/use_case`; README In brief | Inspect target construction, inputs and evaluation entities for an already-known outcome or a mismatched decision. | Holds as an explicit plausible use case, with the stated approximate fit; no practitioner deployment was observed. | Actual input inventory and full label/split audit; paper modelling sections corroborate the task family, rather than establishing this particular actor. | USE-1/3/5/8; EV-2/6 |
| “One standardized compound-protein pair in Papyrus2024.2” | `task_summary.row`; README One row | Count repeated canonical `(SMILES, protein_id)` keys and source-lineage reuse. | Holds: 692,017 unique canonical pairs, unique retained raw positions. | Independent `results.json`; `audit-probe.json`. | P5; EV-1/2 |
| “exact source mean derived only from recognized Ki, KD, IC50 or EC50 measurements” | `task_summary.row` | Parse every retained measurement and all five endpoint masks; test relation, coverage and list lengths. | Holds: all source retained relations `=`, no retained `type_other` measurement, no uncovered or multiply typed measurement, no count/alignment mismatch. Scalar masks are expanded over a measurement list before checking. | Independent `results.json`; `eligible-label-audit.json`. | USE-5; EV-1/2 |
| “Multiple proteins and organisms remain pooled.” | `task_summary.row` | Count identities/species and repeated partners. | Holds: 5,057 proteins and 331 nonmissing organism categories; 129,427 compounds have multiple proteins. | Frame/README counts; `dependency-support.json` (365,480 rows in multi-protein compounds). | USE-5/10; EV-2 |
| “already a negative-log molar potency scale; higher is stronger” / “not a new mean of our construction” | `task_summary.predicted`; target assignment | Compare every target with its traced published mean; recompute means only as an audit, test rounding and transformations. | Holds: exact stored-target equality; independently recomputed measurement means differ by at most 0.000500000000003, consistent with source rounding. The task is pooled potency, not a claim that IC50/EC50 equal binding constants. | Independent `results.json`; original paper Methods, Bioactivity modelling. | USE-5; MET-3; EV-1 |
| “The compound's structure and the selected protein's identity, sequence when available, organism, classification, length and mutation identity.” | `task_summary.known` | Inspect the seven raw model inputs, the protein join and the derivations for a post-assay field or outcome-derived feature. | Holds for the stated structural task: structure; protein ID, sequence, organism, classification, numeric length, variant. There is no assay result among them. Intrinsic availability is supported by what these fields represent, not a historical timestamp audit. | Independent input inventory/source sequence-organism-classification mapping; `_clean`; `intrinsic-audit.json`; `protein-variant-audit.json` (62/62 checked substitutions match mutant residues). | USE-3/6; EV-2/6 |
| “No assay result, source potency summary or outcome history.” | `task_summary.known`; curation notes | Compare actual model columns with every source outcome/provenance field; inspect encoding pipeline. | Holds: target/group excluded from features; no counts, dispersion, measurement lists, dates, source IDs, quality/type flags or source descriptors enter. Protein ID is the chosen target, not a row identifier. | Independent `feature_cols`; `_clean`; `probe-cache.json`; `strict_models.py`. | P4; EV-1/2 |
| “Published consensus potency combines assay types and laboratories without a fixed experimental protocol.” / `fit="approximate"` | `task_summary.fit/fit_reason` | Attempt to establish that labels instead specify one protocol or one endpoint; inspect aligned mixed labels. | Holds as a limitation: 30,723 labels mix recognized endpoints; endpoint-paired differences are substantial. No protocol-specific or causal endpoint-conversion validity is claimed. | Independent mixed-row count; `mixed-endpoint-audit.json`: Ki−IC50 mean 0.563 log units over 14,107 pairs; 27.2% differ by more than one log unit. | USE-5/8; EV-2/6 |
| “Chemical scaffolds are held out across all proteins.” / “A compound and every one of its compound-protein outcomes remain on one side.” | `task_summary.split`; `splits_comment` | Exhaustively intersect scaffold, canonical molecule and original connectivity keys across every shipped split. | Holds: zero overlaps for all three keys in every full fold; zero train/test row intersections. | Independent `results.json`; corroborates `audit-probe.json`. | P4; SPLIT-31; EV-1 |
| “The test compounds are from unseen chemical series; proteins may recur.” | `task_summary.split`; grouping | Check what “series” means mechanically and whether close structural analogs survive. | Holds only with “series” defined by the declared scaffold grouping, including ringless/oversized-scaffold exceptions. It does not establish universal chemical novelty. | `analog-audit.json`: 44.3–50.0% of 1,000 sampled test compounds/fold have a training ECFP4 Tanimoto ≥0.7; binarized 1,024-bit fingerprint collisions are not proof of identity. Exact source identities do not cross. | SPLIT-31; EV-6/8/9 |
| “not a prospective chronological evaluation” / “does not establish that historical training labels preceded test dates” | `task_summary.split/fit_reason`; notes | Inspect the split code for a calendar guarantee; compare earliest/contributing years. | Holds: no time split is declared. Existing all-row label audit records 9,386 potential Year<2013 backdating cases and 3,131 missing contributing-year lists. Neither this audit nor the grouped folds establishes prospective validity. | `_make_splits`; `eligible-label-audit.json`. Specific README wording defining Year could not be independently reopened in this audit. | P4; EV-6/7 |
| “The full activity file has 59,460,216 rows; 1,369,350 have source Quality High and exact relation '='.” | curation note 2; README Decisions | Check the publisher metadata and measured full-file profile; independently count prepared High rows and relations. | Holds: publisher `data_size.json` and measured `source-profile.json` agree on the full count; the prepared 1,369,350 rows are all High and `=`. Full 59-million-row scan was not repeated. | Independent prepared-row checks; `source-profile.json`; `data_size.json`. | EV-1/2/7 |
| “Preparation preserves those rows and their source-row locations without computing any new label.” | note 2; preparation | Inspect `_prepare_raw_files`, trace final rows and compare source means. | Holds for the retained cohort; preparation copies values and source offsets. Full-file extraction history is supported by the existing source profile and native preparation, not an independently repeated xz scan. | `_prepare_raw_files`; independent `results.json`; `audit-base.json`. | P5; EV-2/7 |
| “We retain 692,017 complete pair means” / “Rows containing type_other are excluded” / “do not ... recompute a mean, restrict to Ki-only, or create per-protein tasks.” | note 3 | Independently parse all retained source rows; inspect `_clean` and its target assignment. | Holds: 692,017 retained; all four recognized endpoint types present; 557,429 labels have one measurement; source means are assigned unchanged. | Independent `results.json`; `source-label-audit.json`. | USE-5; EV-1/2 |
| “Protein metadata join ... is many-to-one; all high-quality pairs find one target.” | note 5 | Test protein-table uniqueness and exact source mappings; inspect all-row merge assertion. | Holds: source protein key unique and `_load_raw` validates every High row joined. Independently compared sequence, organism and classification for every retained row. | Independent `results.json`; `_load_raw` assertions executed while loading current definition. | P5; EV-1/2 |
| “Missing sequences remain missing.” | note 5 | Count missing sequences and inspect imputation in the definition. | Holds: 60 retained rows / 9 proteins lack sequences; definition does not fill them. Missingness handling inside diagnostic learners is separate. | Frame; `intrinsic-audit.json`; `_clean`. | P7; EV-2 |
| “Protein sequence is retained as a string.” / “no declared protein-sequence encoding” / “optional UniRep file is not shipped” | note 6 | Inspect feature typing, special features, raw/encoded feature inventories and strict model code. | Holds. Standard molecule encoding is separate; strict model controls treat exact sequence identity as a full category, not sequence similarity. | `_feature_types`; `probe-cache.json`; `strict_models.py`. | P4/P7; EV-2/8 |
| “Compound structures ship as typed canonical SMILES” / “source molecular descriptors do not ship.” | note 7 | Inspect special-feature declaration, raw columns and cache encoding identifier. | Holds: typed `Smiles(column="SMILES")`, standard native downstream encoding, no published Mold2/Mordred/CDDD descriptors imported. | `dataset.py`; `probe-cache.json` encoding `rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1`. No full encoding rerun. | P7; EV-2/7 |
| “Every compound's canonical form and scaffold are computed once then joined to all its protein pairs.” | note 7 | Inspect unique structure keys and group calculation order for a pair-frequency weighting error. | Holds by implementation: canonical distinct structures precede `scaffold_groups`; the helper uses the number of input molecules. | `_prepare_raw_files`; `data_foundry/v2/chemistry.py::scaffold_groups`; existing structure-key audit. | SPLIT-31; EV-2 |
| “Salts/fragments remain as published; stereo was absent in the selected standardized source release.” | note 7 | Inspect whether `_clean` strips fragments/stereo or swaps source versions; inspect primary source recommendation and measured fragment count. | Holds as source-version/recipe description. No further fragment removal is performed; intrinsic audit finds zero multi-fragment compounds in the retained cohort. 3D/stereospecific superiority was not tested or claimed. | `intrinsic-audit.json`; paper Internal limitations; [authors' README](https://github.com/OlivierBeq/Papyrus-scripts#-dataset-versions) recommends 2D for ML. | P5/P7; EV-2/7 |
| “Source connectivity links three alternate-structure pairs; two cross scaffold keys. Their scaffold components are joined ... with no label used.” | note 7 | Check source-key alias statistics, union code and all-fold original-connectivity intersections. | Holds: three aliases/two scaffold links recorded; union reads connectivity and scaffold only; no original connectivity crosses any fold. | `compound-alias-audit.json`; `_alias_safe_scaffolds`; independent `results.json`. | P4; EV-1/2 |
| “Exact canonical compound/protein/target copies are removed. Conflicting labels ... leave as ambiguous copies; neither operation averages outcomes.” | note 8 | Inspect ambiguity filter/deduplication and compare before/after counts and labels. | Holds; in this cohort representation checks remove zero rows, so this is defensive code rather than a demonstrated altered population. | `_clean`; README Decisions 692,017→692,017; independent unique pairs/labels. | P4/P5; EV-1/2 |
| “Source assay identifiers, quality/type flags, activity class, provenance, years, measurement lists, dispersion and measurement counts ... never model features.” | note 9 | Exhaustive raw feature inventory; inspect dropped-source diagnostics for an accidental alias. | Holds. Raw mean/list predict the label as expected and are excluded. Raw-row diagnostics require the explicit source-target alias because the model target is renamed. | Independent `feature_cols`; `raw-probe.json` / preserved `raw-probe-initial.json`; `_clean`. | P4; EV-2/3 |
| “Papyrus++ ... is not used here” / “does not certify ... broader quality/standardization process as independent of every label.” | note 11 | Inspect chosen activity filename, filtering logic and publisher changes. | Holds for the chosen file/filter. Universal label independence of upstream curation is untested and explicitly not claimed. | `ACTIVITY_FILE`; publisher release description; paper Construction of Papyrus++. | P4/P5; EV-6/7 |
| “reports RMSE and Pearson correlation side by side; no unique primary regression metric” | metric reason; note 12; record Metric | Read full primary paper Methods and Results/Fig.5; look for one ranked/tuned/selected regression criterion. | Holds: no exclusive evaluation criterion found; DNN squared-error training loss alone does not establish a unique evaluation metric. | [Paper](https://link.springer.com/article/10.1186/s13321-022-00672-x), Bioactivity modelling/Fig.5; Methods QSAR/PCM/DNN. | MET-1/5/8/11 |
| `Metric.fallback(...)`, `rmse`, identity target scale, no scoring columns | `dataset.py`; README Metric | Resolve current task spec; call `data_foundry.v2.metrics.scorer` with a train-mean dummy on each entire test fold; compare with hand-computed RMSE. | Holds: row-level finite scores match manual square-root mean squared errors in every fold; no costs, k, weights, groups or class inputs required. No inverse concentration or extra logarithm is applied. | Independent `results.json`; full-fold table below. | MET-2/3/11/12/13 |
| “Ringless compounds and compounds in a scaffold exceeding 10% of unique compounds are individually grouped by structure.” | grouping definition | Inspect helper input uniqueness and its threshold/fallback logic. | Holds by implementation, subject to the explicit source-alias union needed to prevent identity crossing. No arbitrary clustering is substituted for source identity. | `_prepare_raw_files`; `_alias_safe_scaffolds`; `chemistry.py::scaffold_groups`. | SPLIT-31; EV-2 |
| “Proteins may be present on both sides; some sparse targets may occur only in test.” | `splits_comment` | Count test rows with unseen protein IDs. | Holds: 639, 761 and 677 rows in folds 0–2, respectively. This is not a both-endpoint holdout, and missing protein representation cannot invalidate rowwise RMSE computability. | Independent `results.json`. | USE-10; MET-2; EV-1 |
| “numeric scaffold codes ... published scaffold values and default folds are unchanged.” | `splits_comment`; `_make_splits` | Compare live frame/all cached split indices and inspect sorted one-to-one coding; inspect original default text-key equivalence experiment. | Holds: current live frame and all six index arrays match exhaustively; the original 5,000-actual-key text/default splitter equivalence is recorded separately. The 5,000-key test is not described as a full text-split rerun. | Independent `results.json`; `audit-base.json`; `cache-equivalence.json`. | P4; EV-1/7/8 |
| `year="2021"`, original DOI, “pins release 2024.2 / files05.7” | metadata/download description | Check first-publication citation versus actual downloaded release and publisher checksums. | Holds: paper reference 20 dates original data 2021; release page identifies version 2024.2 and matching two MD5s. First DOI could not be directly reopened, but the paper citation was read. | [Paper reference 20](https://link.springer.com/article/10.1186/s13321-022-00672-x); [pinned release](https://zenodo.org/records/13987985); `source-downloads.json`. | P5; EV-2/7 |
| “publisher MD5 values are checked before preparation” / download commands save expected filenames / CC BY-SA 4.0 | download description; metadata | Inspect commands, source receipt and `_check_md5`; read local publisher license. | Holds by code plus existing verified receipts; license is recorded, not a scientific gate. No new download or full checksum scan was run. | `source-downloads.json`; `LICENSE.txt`; `_prepare_raw_files`. | P5; EV-4/7 |
| “692,017 rows and 7 features”, 174,933 groups, three folds; “Not built yet.” | generated README | Recompute live shape/input inventory/groups and full fold partitions; inspect README build metadata and check5 receipt. | Holds: all rows tested once; 58,311 groups in each test fold; current check5 records 27 checks, zero errors/warnings; build metadata null. Native check was read, not rerun by this auditor. | Independent `results.json`; README; `native-check-5.log`. | P4/P6; EV-1/7 |
| “ChEMBL source overlap ... remains a collection-level review check; pooling alone is not proof of unique value.” | note 13; record sibling discussion | Inspect actual original Meta-QSAR ID intersection, and ask whether all collection siblings have been compared. | Holds as a warning. Exact-ID audit finds 864 same-thrombin rows, 2,257 rows across targets, 1,616 shared compounds. Parent/stereo equivalence and every other named sibling remain untested here. | `qsar-overlap.json`; original ARFF and `qsar_overlap_audit.py`. No assertion of zero overlap or automatic unique value survives as evidence. | P5; EV-2/6/7 |
| Earlier “59.8 million ... 1.27 million ... 6,926 proteins” / Ki-only proposal / per-target-cut suggestions | record dated AI screening/assessments | Compare current release data and latest explicit curator scope. | Superseded historical claims/proposals, not current acceptance evidence. Original paper counts are not current release counts. Latest CC approves pooled actual-data investigation, explicitly not Ki-only or final inclusion. | `source-profile.json`; `data_size.json`; record CC 2026-11-09; current full cohort. | EV-2; principles precedence |
| Implied absence of shipped-order leakage or supervised all-data feature transforms | definition pipeline | Compare source versus final row-order correlation; inspect actual features and transforms rather than infer from a raw-order flag. | Holds for the tested mechanism: lag-1 target correlation is 0.172043 in source order, 0.00005814 in shipped order; no row counter/source offset is a feature, and no learned source embedding/target encoding is shipped. This is not proof that every upstream source decision was outcome independent. | Independent `results.json`; `_clean`; `raw-probe.json`; native feature/strict-transform code. | P4; EV-3/6 |
| Implied learnability/nontriviality | native probes/qualification evidence | Check matched strict held-out predictions against train-only protein means and a stronger converged Ridge. | Holds for measured capped controls: LightGBM beats both in all three folds; no source headline score is used as qualification. This does not establish full-scale tuned-family rankings or sequence-similarity adequacy. | `strict-models-100000.json`; `ridge-converged-all.json`; independent `performance.json`; native task flags empty. | P6; EV-3/7/8 |

**Metric computability on every full fold.** Evaluation unit is one compound–protein row; all true targets are finite. Each test fold contains 58,311 scaffold groups and over 224,000 rows. There is no minimum-positive, class, time-window or auxiliary-scoring-input requirement for this standard metric. The independent native-scorer values agree with direct RMSE:

| Fold | Train rows | Test/evaluation units | Native train-mean RMSE | Manual RMSE |
|---|---:|---:|---:|---:|
| 0 | 467,698 | 224,319 | 1.337290040 | 1.337290040 |
| 1 | 453,392 | 238,625 | 1.335879688 | 1.335879688 |
| 2 | 462,944 | 229,073 | 1.334874067 | 1.334874067 |

The source's target scale remains mean pChEMBL. Our recognized-only pooled cohort is broader than the paper's individual example families, and the source reported multiple evaluation statistics; we are not importing its published scores or claiming an exact reproduction. The fallback RMSE is therefore an explicitly reasoned current metric, rather than an accidentally transformed concentration metric. MET-4/6/7 do not require a competition score, threshold or invented cost here.

**Ranked findings and untested limits.** No demonstrated P1–P5 validity defect was found. The following are bounded evidence/reporting limits, not invented violations or reasons to change a scientific verdict automatically.

1. **P3/P4, already disclosed: protocol-specific and prospective validity remain untested.** The measured mixed endpoint variation supports the approximate label interpretation, not one standardized assay result. Historical training-label availability was not established, and this grouped task expressly makes no temporal guarantee. Mildest remedy: keep those scope statements in final notes; any future temporal variant must independently establish all contributing training outcomes before test prediction. Do not turn absent temporal evidence into a failure of the present structural task (USE-5/8; EV-6/7).
2. **P5, unresolved collection decision:** exact known Meta-QSAR overlap is real. It neither proves that the entire pooled task is a duplicate nor establishes collection value. Parent/stereo equivalence and all other ChEMBL siblings were not exhaustively compared by this auditor. Mildest remedy: let collection review explicitly accept/reconcile the measured shared task component and record remaining identity bounds; do not claim no overlap (EV-2/6/7; principles P5).
3. **P6, update the performance estimate:** the original strict Ridge solve was under-optimized relative to the completed tighter refits. On the same 100,000 test rows per fold, converged Ridge RMSE is **1.079521 / 1.082475 / 1.084520**, versus LightGBM **0.973650 / 0.983786 / 0.981035** and full-train protein means **1.131231 / 1.128070 / 1.134743**. Independent pooled values are **1.082174 versus 0.979500**, a **9.49%** RMSE reduction, replacing the prior comparison's **11.15%**. All three tighter prediction artifacts now exist and align exactly; this completion was verified rather than assumed. Mildest remedy: use the converged comparisons and revised effect size; recompute any final confidence interval/subgroup claim against those predictions. The original interval applies to the original fixed predictions only. Alpha=10 selection used the original inner-solve tolerance; this is not exhaustive HPO (EV-7/8).
4. **P6/P7, representation and scale remain bounded:** strict learners trained on at most 100,000 rows per outer train side and scored 100,000 rows per outer test side. The native task/leak probes use 50,000-row model caps, with leak single-feature screening capped at 300, while the group diagnostic uses about 10,000 whole-group rows (actual 10,065). The dataset remains **692,017 rows**, and all full splits/identities were audited. Native whole-frame median/rare-category preprocessing and numeric categorical codes are diagnostic limitations; the strict comparison fits medians/scaling/vocabularies on training data, retains full categories, and supplies proper LightGBM categorical inputs. Exact sequence identity is not a sequence-similarity representation. Mildest remedy: retain this disclosure and avoid claims about tuned full-data family dominance or transferable unseen-protein representations (EV-3/4/8).

**Source inspection and remaining verification boundaries.** The [paper](https://link.springer.com/article/10.1186/s13321-022-00672-x) was read in full at the pertinent Methods, Results/Fig.5, Internal limitations and reference-20 passages. It supports experimental mean-pChEMBL regression, the multi-metric report, source caveats, and the standardized 2D choice. The [release page](https://zenodo.org/records/13987985) independently confirms version/checksums and the activity-type/standardization corrections. The publisher README preview/download and first DOI did not open through the browsing tool; their unavailable contents were not silently promoted to newly verified source evidence. Existing data measurements and explicit caveats carry the specific lineage/timing assertions. No exhaustive upstream deduplication audit, 3D comparison, new full molecular encoding, full xz rescan, tuned benchmark run, build, repository edit, or curator decision occurred. No unavailable check is counted as a pass (EV-7).

**Supplement / rebuttal (supersedes conflicting earlier inferences):**

**Supplemental claim audit: confirmed target information in published row positions.** This independently reproduced finding supersedes the original claim-auditor report's conclusion about shipped-order leakage and its opening “no current scientific claim was refuted” statement for the original cached prototype. The earlier report remains preserved as historical evidence; its other independently measured target/cohort/scaffold/metric facts are not reversed. The source data and real prediction task remain valid candidates for a local repair.

**Ranked finding: P4, Must — the final public shuffle hides a target-dependent order without removing it.** At the pinned runtime, `src/data_foundry/v2/preprocessing.py::content_order` hashes every column, including the target, and sorts those hashes. `order_positions` subsequently applies a length-only permutation with public seed 42. Its code comment that this removes source-order signal does not establish independence from the held-out targets. The full preparation pipeline applies this to the standardized frame. A row's published position and the known permutation recover its rank in the whole-row hash ordering. Known training labels then give neighboring hash bounds for a held-out row; a bounded list of plausible target values can be hashed alongside that row's public non-target contents and tested against those bounds.

The original report's measured shipped-order lag-1 correlation of 0.00005814 is correct but does not refute this mechanism. Random-looking marginal order is insufficient when an invertible public transformation preserves a target-derived ordering. The current cached prototype's implied “no shipped-order leakage” claim is refuted. Apply LEAK-5/6 (dependency and decisive measurement), LEAK-10 (another encoding of the target), and the label-aware-transform principle of LEAK-28; EV-1/6 require the independent attempted refutation below. This is repairable and does not establish irreparable supervised source features under LEAK-27.

**Attempted refutation of the first proof.** I checked the target-order recovery implementation, its measured results, the runtime ordering code and the participant-input contract. Held-out labels score the first proof; they do not choose its candidate grid, bounds, recovered predictions or fallback. No accidental test-target input was found in those steps. The proof depends on the original column order/dtypes, decimal parsing and public release positions; these are concrete reproduction conditions, not evidence of hidden-label access.

**Independent second test.** `hash_order_second_test.py` was implemented separately in this role's scratch directory. It uses **fold 1** rather than the first proof's fold 0, a different seed **19873**, **400** independently sampled test rows, and a broader fixed candidate domain **0 through 16 in 0.001 steps**. It reads the non-target frame separately, constructs only the fold-1 training target object for the attack, and derives the fallback from full fold-1 training protein means. Cached LightGBM predictions supply only an honest comparison; their cached `y` array is never accessed. No raw source outcome or test label is used during prediction construction.

Predictions were written and SHA256-sealed **before** the separate evaluation-only read of held-out labels. The prediction artifact remained unchanged after scoring. Its SHA256 is `064719be31fbbdffd444e63d3ba59697f5d20f00f9f3d76cb6fe06924e6a1108`.

| Check | Independent result |
|---|---:|
| Training whole-row hashes monotone after seed-42 rank recovery | true |
| Same test with wrong seed 43 | false |
| Test sample size | 400 |
| Exactly one candidate inside training-neighbor hash bounds | 360 |
| Those unique candidates equal the later-read held-out labels | 360 / 360 |
| Two / three / zero candidates | 25 / 2 / 13 |
| Exact label recovery over the entire sample | 90.0% |
| Hash attack with train-only protein-mean fallback RMSE | 0.3951686103 |
| Cached honest LightGBM RMSE on those identical rows | 0.9558590332 |
| Full-training protein-mean fallback RMSE | 1.0901284065 |

The wrong-seed negative control attempts to break the necessary rank/hash link; it does. The independent fold/sample and prediction/evaluation separation attempt to refute accidental use of hidden labels; they instead reproduce the large recovery effect. The 17-second experiment used no new learner or molecular encoding.

**What is proven and what remains bounded.** This proves a strong label-recovery channel in the **original cached order** for the tested fold/sample, corroborating the first fold's 185/200 recovery. It does not prove a 90% recovery rate over every held-out row, nor that an ordinary LightGBM run automatically exploits the channel. Thirteen rows had no grid candidate; floating-point/source precision is a relevant bound, and no claim about those failures is needed to establish the leak. The attack reads public positions and the released non-target contents, including the scaffold key. The participant kit exposes full row positions/split indices and the grouping key while saying it is not a model feature; thus this is an artifact/metadata recovery attack, not an ordinary lawful use of group context by the reference learners. A runner that suppresses such metadata may prevent this particular exploit, but the retained ordering is still a deterministic function of hidden labels. A direct data repair removes that dependency rather than relying on a metadata restriction.

**Mildest remedy and required repair validation.** The proposed dataset-local change — disable the inherited content-hash ordering and construct a deterministic order from **canonical SMILES and protein ID only**, followed by a label-independent fixed shuffle — addresses the demonstrated cause without changing targets, eligibility or scaffold identities. It must actually disable the inherited final content-hash step; a shuffle added inside `_clean` alone would be overwritten. The key pair is unique in the existing cohort, so a stable lexical sort does not need target-derived tie breaking.

The repair is **not yet validated by this supplement**. Before claiming closure, independently compare canonical pair→target and grouping membership with the original; establish that perturbing targets cannot alter the new order; verify actual new splits and native metric checks; and rerun the attack against the new release order. Any reuse of encoded/model artifacts needs explicit row remapping and value/split equivalence, not the old `cache-equivalence.json` assertion. The separately proposed `Unclassified`→missing cleanup is not tested here and changes feature values, so its cache/model implications must be assessed separately. No repository file, scientific verdict, curator mark or runtime pin was changed by this auditor.

**Evidence.** The original and independent recovery experiments are described quantitatively above. The mechanism is the target-dependent ordering in `src/data_foundry/v2/preprocessing.py` and `src/data_foundry/v2/dataset.py`; no source label was rebuilt. Independent samples, grid bounds, controls and recovery rates remain explicit.

</details>

<details><summary>Column audit</summary>

**Column-auditor result**

One minor quality finding under CLEAN-10 (Should/P7); no demonstrated retained post-assay predictor or target transformation error. This is a column audit of the current pooled, approximate-fit, scaffold-generalization prototype, not approval of inclusion, temporal deployment, or collection uniqueness. Repository files were not edited.

**Scope and evidence**

Reviewed `datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py`, its record, the exact pinned `.claude/agents/column-auditor.md`, and the full applicable principles/use-case/leak/cleaning references at vendor commit `9048f36a1bcf7da3687fde04b18ef79cd7a1201e`. Definition SHA256 `29970e5e20a20da75ec0835afc828b32bd90bf9ee54b1f8d5e67341e77912438` matches `cache-equivalence.json`; the original cache hash is `c462f6427e1b53595870538a69f963fceb27cd8af80506740c228cfc4791964c`. Verified the binding between them before using caches. `dataset_io.from_definition(..., encode_special=False)` loaded the cached split plan without molecular re-encoding; the native `dtype_probes.py` command was also rerun from the current definition (`--no-fetch --jobs 1`). Full-cohort checks and scripts are in ``; no model was fitted for this audit.

The prediction point is before assaying a specified compound against a selected target. The source [paper](https://link.springer.com/article/10.1186/s13321-022-00672-x) supports mean-pChEMBL regression, maps targets to UniProt/ChEMBL annotations, and favors the extensively standardized 2D artifact over its lightly standardized stereo alternative. Its historical counts are not used for this release. The [2024.2 release page](https://zenodo.org/records/13987985) confirms repaired measurement-type metadata and molecular standardization. Attempts to retrieve the release README through the web tool failed; exact AID/CID namespace details are therefore not independently established here. They are excluded and do not affect the predictor-timing conclusion.

**Every retained column**

| Column | Meaning | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `SMILES` | Standardized compound structure from the publisher's non-stereochemical release | Yes: candidate structure | String storage, explicitly `Smiles` special feature; 455,964 unique structures, no missing values; canonical form replaces the source spelling, no source descriptor block ships | Fine; stereo-specific interpretation is unavailable | USE-6; CLEAN-24 |
| `protein_id` | Selected UniProt-based target plus WT/mutation identity | Yes: the experimental target is selected before assay | Unordered category; 5,057 identities, no missing values. Meaningful repeating entity, not a row key | Fine; repeated proteins are intended in this split | USE-6; LEAK-37; CLEAN-3/14 |
| `protein_sequence` | Amino-acid sequence of that target, including its specified substitution | Yes when available; intrinsic to selected target | String; 5,014 distinct nonmissing sequences; 60 rows missing, retained. No learned embedding in definition | Fine data; current representation limitation below | CLEAN-2/6/9/14 |
| `protein_organism` | Species/strain of target | Yes | Unordered category, 331 values; 60 missing. Names are nominal species, with no single ordinal scale | Fine; native `ordinal_like` flag rejected by context | CLEAN-10/14 |
| `protein_classification` | ChEMBL protein-family/function hierarchy | Yes as an intrinsic target annotation; no claim that historical annotation snapshots are reproduced | Unordered category, 554 values; branching hierarchy has no total order. `Unclassified protein` survives as a literal level in 11,732 rows | Minor cleaning problem for that exact unknown-annotation level; other classifications fine | CLEAN-10 (Should); CLEAN-14 |
| `protein_length` | Number of amino-acid residues | Yes | Nullable integer; 9–7,096, 60 missing. Nonpositive values are masked; every observed length agrees with observed sequence length | Fine; a count, not an ordinal code | CLEAN-10/11/14 |
| `protein_variant` | WT or specified amino-acid substitution | Yes: identity of the experimental construct | Unordered category; 59 values; 62 mutant target identities. All 62 parsed substitutions match the mutant residue in the source sequence | Fine; mutation identity is not an assay outcome | USE-6; LEAK-37; CLEAN-14 |
| `scaffold` | Structure-derived scaffold/alias-connected split group | Computable from structure | String split metadata, 174,933 groups, no missing values. Verified absent from `dataset_io` model inputs | Fine as metadata only | LEAK-33 |
| `mean_pchembl` | Publisher's mean of published log-molar potency readings for this pair | No; this is the target | Nullable float; no missing values, range 3.007–13.939. Exact equality to source `pchembl_value_Mean` for every retained row; no new averaging/log transform | Fine as declared approximate source-consensus target; not a single fixed-protocol assay endpoint | USE-5/8; CLEAN-15/16 |

**Every excluded raw field and source block**

All raw source fields are initially strings except generated `source_row`; their temporary raw dtype is not a shipped dtype. Rows below also distinguish replacements from fields actually discarded.

| Field | Meaning | Known at prediction? | Dtype/cleaning treatment | Verdict | Rule |
|---|---|---|---|---|---|
| `Activity_ID` | Publisher's interaction-record identifier | Release-assigned; not candidate biology | Excluded | Fine | CLEAN-3 |
| `Quality` | Source confidence/quality designation for the activity record | Defined from the assembled evidence, not a pre-assay input | High used only to select cohort; excluded as predictor | Fine; selection is not proof that every upstream decision was label-independent | LEAK-10; USE-8 |
| `source` | Contributing database/publication provenance | Depends on which published measurements exist | Excluded | Fine | LEAK-10; CLEAN-22 |
| `CID` | Source compound identifier(s); exact identifier namespace unverified here | Compound identity may be known; source membership is not required | Excluded; structure retains chemical meaning | Fine | CLEAN-3/24 |
| Raw `SMILES` | Publisher structure spelling | Yes | Replaced by mapped canonical `SMILES` | Fine | CLEAN-24 |
| `connectivity` | Source compound-connectivity identity linking structural aliases | Yes from structure | Used only for alias-safe grouping, excluded as input | Fine | CLEAN-3; LEAK-17/33 |
| `target_id` | Source protein/variant join key | Yes | Many-to-one protein join; retained meaning under `protein_id`, not lost | Fine | USE-6; CLEAN-3 |
| `Protein_Type` | WT or mutation code | Yes | Renamed `protein_variant` | Fine | CLEAN-14 |
| `AID` | Activity/assay provenance identifier(s); exact namespace unverified | Realized historical assay record, not candidate property | Excluded | Fine | LEAK-10; CLEAN-3 |
| `doc_id` | Document provenance for interaction | Depends on published measurements | Excluded | Fine | LEAK-10 |
| `Year` | First document year for interaction | Historical publication metadata, not an intrinsic candidate input | Excluded; not used to date all contributing labels | Fine | LEAK-10/12 |
| `all_doc_ids` | Contributing measurement-document identifiers | Known only after those records exist | Audit only, excluded | Fine | LEAK-10 |
| `all_years` | Contributing document years | Known after measurement publication | Audit only, excluded; preserved lineage must establish availability for any future temporal task | Fine | LEAK-10/12 |
| `type_IC50` | Whether each contributing reading is IC50 | A planned assay type could be known, but this field describes realized source-mean composition | Eligibility/audit only; scalar constant flags broadcast across readings for audit | Fine excluded | LEAK-10; USE-5/8 |
| `type_EC50` | Whether each contributing reading is EC50 | Same distinction | Eligibility/audit only, excluded | Fine excluded | LEAK-10; USE-5/8 |
| `type_KD` | Whether each contributing reading is KD | Same distinction | Eligibility/audit only, excluded | Fine excluded | LEAK-10; USE-5/8 |
| `type_Ki` | Whether each contributing reading is Ki | Same distinction | Eligibility/audit only, excluded | Fine excluded | LEAK-10; USE-5/8 |
| `type_other` | Unrecognized/derived activity-type membership | Describes collected evidence | Any such reading excludes the complete source mean; never re-average selected readings | Fine | USE-5; LEAK-10 |
| `Activity_class` | Source activity classification | Outcome-derived | Excluded | Fine | LEAK-10 |
| `relation` | Exact or censored measurement relation | Outcome reporting | Exact `=` used for eligibility; excluded as predictor | Fine | USE-5; LEAK-10 |
| `pchembl_value` | Individual published log-potency readings | After assay | Excluded; checked against source mean without constructing a shipped label | Fine | LEAK-10 |
| `pchembl_value_Mean` | Published consensus mean | After assay | Target rename only; never a predictor | Fine | LEAK-10; USE-5 |
| `pchembl_value_StdDev` | Dispersion of constituent readings | After assay | Excluded | Fine | LEAK-10 |
| `pchembl_value_N` | Number of constituent measurements | After evidence collection | Excluded | Fine | LEAK-10 |
| `source_row` | Original source-file location for lineage | Storage metadata | Integer audit key, excluded | Fine | CLEAN-3 |
| Joined `protein_sequence`, `protein_organism`, `protein_classification`, `protein_length` | Intrinsic protein metadata | As above | Retained and typed as above | See retained table | USE-6; CLEAN-14 |
| `canonical_SMILES`, `compound_scaffold` | Cached per-structure canonical form/scaffold | Derived from intrinsic structure | Replaced by final `SMILES`/`scaffold`; helper columns excluded | Fine | CLEAN-24; LEAK-33 |
| Other source molecular representations (ECFP6, Mold2, Mordred, CDDD, E3FP, 3D artifact) | Alternate structure encodings/standardization | Structure-derived, but modeling choices | Not loaded/shipped; typed 2D structure supplies the molecule | Fine; no claim of a 3D/stereo performance comparison | CLEAN-24 |
| Optional UniRep/protein descriptor files | Source learned sequence embedding or descriptor representation | Computable model representation, not a direct intrinsic reading | Not shipped; raw sequence retained | Fine under current recipe; absent sequence similarity remains a pipeline limitation | CLEAN-2/6 |

**Ranked finding**

1. **Minor quality: explicit unknown classification remains a category — CLEAN-10, Should/P7.** `classification-proxy.json` independently finds exactly `Unclassified protein` for 11,732 rows (1.70%) spanning 377 target identities. This says no functional classification was assigned, rather than naming one protein family. The literal level remains nonmissing because `_clean` copies the source classification directly. The factual presence/count is demonstrated; the classification-as-missing interpretation follows the source wording and CLEAN-10, not a model-score comparison. Mildest remedy: mask exactly this top-level label to missing while retaining all rows. Keep meaningful `Other ...` classes and partially classified hierarchy paths such as an enzyme/protease with an unclassified subtype: they retain known biological information. This is not an outcome leak, and it does not justify narrowing or excluding the task.

**Refutations and limits**

`audit-result.json` independently verifies all 692,017 target values exactly preserve the source mean. All 893,794 underlying readings have matching counts and recognized-only endpoint membership after interpreting a scalar type flag as constant across its measurement list; zero bad alignment or unrecognized readings remain. A naive equal-list-length check was refuted by examining scalar source flags and corrected before reporting. Recomputed descriptive list means differ from publisher means by at most 0.0005, consistent with source rounding; these recomputations are audit checks only. There are 30,723 mixed recognized-endpoint rows (4.44%). Their assay/endpoint heterogeneity is real and already named by `fit="approximate"`; source-mean preservation does not turn that consensus into Ki or a fixed laboratory protocol. Endpoint-type flags would describe the eventual evidence mixture, not solve this gap as honest pre-assay predictors.

Every observed protein length matches its sequence; all 62 substitutions match mutant residues, not wild-type residues. The 60 missing sequences/lengths remain missing, and ambiguous amino-acid letters are valid sequence uncertainty rather than numeric missing sentinels. The two native ordinal flags do not describe ordered scales: species are nominal, and functional classifications branch. No total order should be invented. The explicit top-level unknown label is the separate CLEAN-10 issue above.

The dataset preserves sequence as a string, not a declared biological special feature. The current strict prototype encodes entire sequences as exact category identities in both models; it does not model residue motifs or protein similarity. Native diagnostics can also reduce a sequence to a category code and their linear path pools rare levels. Consequently, a strong protein-only score is consistent with protein conditioning and cannot establish biological sequence generalization. Keep this representation limit in the review; importing UniRep into the shipped data is not the appropriate repair. No new sequence model was run here, and model comparisons must disclose their own 50,000/100,000-row caps and Ridge convergence limitations; these are model budgets, not dataset size reductions.

Shipped target lag-1 autocorrelation is 0.000058, versus the source-order flag approximately 0.172. The raw-order flag is therefore not evidence of exploitable shipped row order. This audit establishes neither historical annotation snapshot availability nor all contributing training-label availability before a test date. Those questions require a separately authorized temporal design; the current definition makes no chronological claim. The source's broader standardization and possible duplication within its precomputed means remain source-faithfulness limits, not demonstrated retained feature leaks.

</details>

<details><summary>Split audit</summary>

**Split verdict: right with notes.** Zero corrective split findings. The declared task is compound-side structural cold start across specified proteins; the three folds implement that regime. Preserve the explicit approximate fit and absence of a chronological or both-endpoint guarantee. This verdict concerns the split, not final dataset inclusion.

**Scope and evidence identity.** Read the pinned `split-auditor.md`, full `principles.md`, `use_case.md`, `splits.md` and `evidence.md`, the current `datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py`, generated README, record and panel claims. Vendor HEAD is `9048f36a1bcf7da3687fde04b18ef79cd7a1201e`. Current definition SHA256 is `29970e5e20a20da75ec0835afc828b32bd90bf9ee54b1f8d5e67341e77912438`; original probe hash is `c462f6427e1b53595870538a69f963fceb27cd8af80506740c228cfc4791964c`. My own `dataset_io.from_definition(..., encode_special=False, raw=True)` reconstruction confirms every cached raw feature/target/group value, raw lineage position and all six stored train/test arrays. This independently supports `cache-equivalence.json`; no descriptor re-encoding or build was performed. Reproducible code/results: `independent.py` and `independent.json`. All Python repository files were unchanged.

**Application and regime — tested implementation, contextual judgment.** A row predicts one source mean potency for a new compound against a selected protein, without group aggregation or other rows as prediction context. Compound structure and protein identity/sequence/organism/classification/length/variant are intrinsic inputs; source results, measurement lists, dates, assay/document IDs and outcome summaries are excluded. Recurring protein identity is useful conditional information, not evidence that the compound is already known. Thus USE-3/6/10, SPLIT-1/3/4/23 apply to a new compound and potentially familiar protein. SPLIT-31 explicitly supplies the molecular scaffold exception to generic similarity-cluster concerns under SPLIT-24. Alias union uses recorded connectivity, rather than a similarity threshold or label.

The [paper, Construction and Bioactivity modelling](https://link.springer.com/article/10.1186/s13321-022-00672-x), supports standardized ligand–protein pairs and pooled PCM, while its experiments use selected protein families and other representations. It does not independently validate this all-protein prototype or prescribe its scaffold evaluation. The [2024.2 release](https://zenodo.org/records/13987985) documents corrected structure standardization and endpoint alignment; current release counts take precedence over original-paper counts.

**Exhaustive fold/identity proof.** All 692,017 rows appear in test exactly once; each train/test pair is disjoint and covers the frame. Every fold has 58,311 final groups. For every fold, intersections are **zero** for canonical compound, source connectivity, compound–protein pair, compound–sequence pair, source `Activity_ID`, and final scaffold. Source activity IDs and canonical compound–protein pairs are unique; the shipped target exactly equals its traced source mean. Consequently a source pair mean, or another protein outcome of the same recorded compound, cannot cross a fold.

| Fold | Train rows | Test rows | Shared protein IDs | Test rows with unseen protein |
|---|---:|---:|---:|---:|
| 0 | 467,698 | 224,319 | 3,653 | 639 |
| 1 | 453,392 | 238,625 | 3,740 | 761 |
| 2 | 462,944 | 229,073 | 3,743 | 677 |

Sequence IDs also recur (3,629/3,718/3,719 shared); accession-level and variant-related recurrence is expected. Only about 0.28–0.32% of test rows have unseen protein IDs: scores principally measure new chemistry against represented targets, not new-protein generalization. Common assay/document context or equal numeric potency values across different compounds do not establish shared outcomes. Independent measurement-level deduplication inside the publisher's aggregated means remains unverified; the paper explicitly acknowledges residual source duplication. That uncertainty does not overturn the measured source-compound separation.

**Scaffolds, aliases and numeric keys — proof with bounded chemistry validation.** Prepared keys have 455,964 unique canonical compounds. Every source connectivity maps to exactly one final group. Three connectivity identities each have two canonical forms; two span distinct pre-union scaffold keys and are joined. Every compound's protein partners therefore remain together. The largest ordinary scaffold has 5,505 unique compounds (1.207%), below the 10% cutoff. All 1,368 singleton fallbacks were independently parsed and confirmed ringless; 2,000 randomly selected nonfallback compounds also matched independently recomputed Murcko scaffolds, with zero mismatches. The denominator is unique compounds, not pair counts. This is not an independent reconstruction of all 455,964 scaffolds.

Sorted text and numeric keys produce identical shuffled assignments over **all 174,933 unique groups**, reconstructed from the installed GroupKFold algorithm and checked against every full test group set. A separate actual sklearn text-versus-numeric run on 6,000 sampled rows also produced identical arrays. Numeric codes do not alter the published keys or folds.

**Near analogs and order — measured limits, not a new grouping prescription.** `analog-audit.json` compares 1,000 uniformly sampled test compounds per fold against every unique training compound using binarized native ECFP4/1024 Tanimoto. Shares with a nearest analog at least 0.7 are 50.0%, 44.3%, and 47.5%; exact fingerprint matches are 0.6%, 0.2%, and 1.2%. These are sampled fingerprint results, not exhaustive identity findings, and fingerprint collisions do not establish duplicates. Treat “unseen chemical series” operationally as held-out Bemis–Murcko scaffold components: chemically close analogs can remain. A threshold-based regrouping is neither required nor justified by these figures (SPLIT-24/31, EV-3/9).

Native `leak-probe.json` finds zero exact feature copies across all rows/all three folds. Its nearest-neighbor R² is 0.112 for the closest tenth and −0.127 overall, on the native bounded diagnostic, offering no evidence of a near-copy lookup dominating prediction. Native leak/model diagnostics use at most 50,000 sampled rows and screen at most 300 single features; these limits do not apply to its exhaustive copy counts. I independently measured shipped-order target lag-one correlation **0.000058**, versus the raw-order flag 0.172. That raw sorting signal is not a shipped row-order feature or a reason to claim chronology.

**Chronology — explicitly unproven.** No time column, rolling window, training history, gap or label-availability cutoff is declared. The source `Year`/all-years aggregation cannot certify that training labels were fully collected before test prediction, as the definition itself explains. The curator's stricter temporal criterion would require evidence for all contributing training measurements before any temporal claim. The present structural scope is stated honestly in the summary, fit reason and notes; no temporal alternative is needed to validate this particular claim (SPLIT-1/3/5, USE-8). Prospective deployment accuracy remains unknown.

**Learnability and alternatives.** Existing native group diagnostics compare IID against grouped folds on 10,065 whole-group sampled rows (2,774 groups); they are approximate diagnostics, not grounds to choose a split by its score. More relevant matched strict controls use 100,000 train and 100,000 test rows from each full outer fold with complete feature content and train-only transformations. `ridge-converged-all.json` is now complete: converged Ridge RMSE 1.0795/1.0825/1.0845, versus LightGBM 0.9736/0.9838/0.9810 and dummy about 1.335–1.338. These strengthen evidence against SPLIT-28's no-cross-group-signal concern; the looser original Ridge figures should not be presented as final. Alpha selection used the earlier tolerance, so this is not exhaustive tuning. No alternative split/model was run independently because the identity and scope checks did not establish a competing regime whose result would change the split decision (EV-1/7/8).

**For the curator.** Keep the scaffold split. Retain recurring proteins and the chronological disclaimer; avoid implying distant-chemistry, unseen-protein, assay-independent or prospective validation from these folds. No re-split, gap, row filter or additional entity holdout is supported by this audit. Exhaustive analog/measurement-provenance validation and protein-representation adequacy remain separate questions, not passed checks.

**Supplement / rebuttal (supersedes conflicting earlier inferences):**

**Focused verdict: ordering repair independently validated; source-level split unchanged.** The confirmed hash-order leak was a P4/Must defect in the original prototype. My original `split-auditor.md` remains historical: its near-zero shipped lag-one correlation did not test an invertible target-dependent ordering, and its implication that the original release order was safe is withdrawn. Its compound/scaffold membership measurements remain supported. The new repair removes the demonstrated ordering dependency without changing sample identities, targets or scaffold-fold membership. No remaining defect in this focused repair was found.

**Mechanism and version.** Read `hash-order-supplement.md`, the repaired definition and the actual native ordering/lineage implementation. `content_order` hashes the target along with every other column; the inherited public shuffle preserves that recoverable rank. The claim-auditor's sealed independent 360/400 recovery establishes more than a marginal-order correlation can refute. The repaired `datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py` sets `shuffle=False` and returns a stable lexical sort on canonical `SMILES` and `protein_id`, followed by a seed-42 shuffle. The native `order_positions(..., shuffle=False)` uses positional identity, so it does not reintroduce content hashing. Verified definition SHA256: `00e4131a5285caf2568a42ffd6982d6980038950f29470cbd2474c7aa8a501c9`; unchanged during my full experiment. Applicable rules: LEAK-5/6/7/10, the label-aware-transform principle of LEAK-28, and EV-1/6/7.

**Independent full native counterfactual proof.** `order_repair_verify.py` loads prepared source/structure keys without molecular re-encoding, runs native processing with verified index lineage, then runs native traced cleaning **and standardization** after changing only finite source `pchembl_value_Mean` values. These tests cover all 1,369,350 finite High-source means and all 692,017 retained rows; they are not model samples.

| Target perturbation | Retained target values changed | Final source-row order | All non-target values |
|---|---:|---|---|
| Random permutation, seed 6371 | 690,414 | identical | identical |
| Random permutation, seed 8727 | 690,342 | identical | identical |
| Replace finite values by 4.2 | 691,402 | identical | identical |

Every output has identical ordered source identities, not merely identical row counts or pair sets. Independently permuting incoming source rows also yields the identical cleaned frame/order, because the compound–protein sort key is unique. This establishes label-independent ordering for the current finite eligible cohort; it does not assert that deliberately changing label availability or introducing conflicting duplicate pairs would preserve cohort selection.

**Refutation controls.** `order_hash_control.py` independently tests the ordering mechanism on the original frame and the repaired values reconstructed through my verified source mapping. Changing target values changes **692,016** positions with the inherited `shuffle=True` path; `shuffle=False` remains invariant. Thus the test detects the old dependency rather than merely overlooking ordering. After reversing the known seed-42 permutation, original whole-row hashes have zero adjacent inversions, while repaired values have **346,252**. The confirmed attack's monotone-hash-rank prerequisite is broken. This is a mechanism/negative-control test, not a fresh exhaustive grid-recovery attack or a claim that every conceivable side channel has been excluded.

**Source and fold preservation — exhaustive proof.** The repaired lineage contains exactly the same 692,017 distinct source rows as the original cache; **692,015 positions change**, so positional cache equality must not be reused. My `new_to_original.npy` maps each new position to its original cached position. By that mapping, `SMILES`, protein ID, sequence, organism, length, variant, scaffold and target are unchanged. Each target also equals its traced publisher mean directly.

| Fold | Train/test rows | Train source identities | Test source identities |
|---|---|---|---|
| 0 | 467,698 / 224,319 | exactly unchanged | exactly unchanged |
| 1 | 453,392 / 238,625 | exactly unchanged | exactly unchanged |
| 2 | 462,944 / 229,073 | exactly unchanged | exactly unchanged |

Actual new split arrays were generated through the current definition's native splitter and compared by source positions against the original arrays. Canonical-compound and scaffold intersections remain zero in each fold. Since pair/group values and every source-level membership are identical, the previous alias, compound–protein, sequence-pair and recurring-protein dependency conclusions carry over. No additional entity holdout, temporal gap or change of regime follows from this ordering repair.

**Classification mask is a separate feature change.** Exactly **11,732** source-aligned classification cells change from the literal `Unclassified protein` to missing; missing count changes from 0 to 11,732. Every nonmasked classification value, including genuine `Other` and partial hierarchy paths, is unchanged. Pre-masking the raw source classification produces the identical cleaned output/order. The mask changes neither targets, cohort, grouping nor source-level folds. It therefore does not explain the order repair and is not another split correction.

It **does** change model input values. Original encoded molecular columns can be reused through an explicit verified row mapping, but the classification column must be replaced with the repaired values. Old model scores and predictions remain evidence for the original feature version, even when remapped to identical source test rows; no model was refit here, so identical current-recipe performance is not certified. The original `cache-equivalence.json` assertion of index/value identity must not be applied to this definition. Root's subsequent remapping/model records require their own explicit bindings.

**Artifacts and limits.** Full reproducible proofs: `order_repair_verify.py`, `order-repair-results.json`, `new_to_original.npy`, `order_hash_control.py`, and `order-hash-control.json`. The ordered native lineage digest is `f589e64238b44c54f0d80aea77902498cc80022e2648afb34e07e81025d484fc`; mapping-array digest is `5af00fbde1552657b31b35a01165b33da8eee0c0c247a6bc81f7ded08daeaf06`. no repository edits, models, molecular encodings, or builds were performed. Native check6 and any final repaired-cache/model checks are owned by the root review, not claimed as executed here. Structural-only scope, close-analog limitations and absent chronological guarantees remain as in the original split report.

</details>

<details><summary>Domain practitioner</summary>

**Fit: approximate.** As a medicinal chemist choosing candidate–protein experiments before assay, I would use predicted public-data potency as an initial prioritization signal, but the published mean across endpoints and experimental settings is an imperfect stand-in for the potency of my specific stereochemical compound in my planned assay (USE-1, USE-5, USE-8).

**Prediction point and inputs.** I have selected a candidate structure and experimental protein target; the assay outcome is still unknown.

| Shipped input | Would I have it then? |
|---|---|
| `SMILES` | Yes, its connectivity is known before synthesis or assay. This release omits stereochemistry that I would normally specify for a stereochemically defined candidate. |
| `protein_id` | Yes: the intended target is part of the experiment. A recurring protein is useful biological context, rather than an arbitrary sample identifier. |
| `protein_sequence` | Usually, for a characterized selected target. Missing sequences may remain missing; knowing the target does not require a complete sequence annotation in every case. |
| `protein_organism` | Yes: the species is part of target selection. |
| `protein_classification` | Available from target annotation; useful, although redundant with identity for known proteins. |
| `protein_length` | Available from the sequence annotation; no assay outcome is needed. |
| `protein_variant` | Yes: wild type or the intended mutation is part of target selection. |
| `scaffold` | Derivable from structure before assay; appropriately used for splitting rather than as a predictor here. |

I find no inherently post-assay predictor among these columns (USE-3, USE-6, USE-7). The definition excludes activity summaries, measurement counts, assay identifiers, provenance and years. `intrinsic-audit.json` reports 60 rows with missing sequence and no sequence-length mismatches; `protein-variant-audit.json` confirms the stated mutant residue for all 62 checked single-substitution targets. These checks support intrinsic metadata consistency, without proving every experimental protein construct matches its full annotation.

**Target and decision unit.** I want a number describing expected potency and its uncertainty before deciding which experiment to perform. The release explicitly defines `pchembl_value_Mean` as the mean of the available log activity values for a compound–protein pair. It also distinguishes the first interaction document from the documents contributing measurements. This establishes the published target and explains why its mean cannot simply be dated by `Year`. [Papyrus release README](https://zenodo.org/records/13987985/files/README.txt?download=1)

One row is a reasonable unit for one candidate–protein experiment. Multiple protein rows for the same compound represent different experiments, so they should remain. They do not collectively establish selectivity or a complete compound profile. `audit-probe.json` reports unique canonical compound–protein pairs and exact preservation of the selected source target. Most means have only one measurement: `intrinsic-audit.json` reports 557,429 such rows out of 692,017. “Published consensus” must therefore not imply repeated independent confirmation for every label.

**Ranked gaps.**

1. **The label lacks a fixed experimental meaning for my next assay.** `mixed-endpoint-audit.json` finds 30,723 rows combining recognized endpoint types. Within the 14,107 pairs containing both Ki and IC50 measurements, the mean log difference is 0.563, and 27.2% differ by more than one log unit. These are descriptive differences confounded by assay, laboratory and other conditions—not a conversion formula. Even single-endpoint rows can span different protocols. Assay guidance confirms that conditions such as substrate concentration can change measured IC50. I would treat this as a broad potency estimate, not a calibrated forecast of my assay result (USE-5, USE-8). [Assay Guidance Manual: enzymatic assays](https://www.ncbi.nlm.nih.gov/sites/books/NBK92007/)

2. **The candidate representation omits stereochemistry.** I can know which stereoisomer I intend to test, but this model cannot distinguish candidates sharing the shipped non-stereochemical representation. The Papyrus paper explicitly identifies the resulting activity-cliff limitation and explains its preference for consistent standardization. This deserves explicit mention in `fit_reason`, beyond the existing curation note (USE-3, USE-6, USE-8). [Papyrus paper, internal limitations](https://link.springer.com/article/10.1186/s13321-022-00672-x)

3. **The measured corpus is an incomplete stand-in for my candidate pool.** Exact, recognized published potency measurements do not represent every untested candidate–protein combination, including compounds that would produce censored or unquantifiable assay outcomes. The shipped task can support prioritization among plausible candidates, but does not establish performance across a complete prospective screening library. This is a population gap, not evidence that the real decision is absent (USE-8).

4. **Structural holdout is narrower than prospective deployment.** The exhaustive split audit finds no canonical-compound, source-compound, pair or scaffold overlap in any fold. Proteins legitimately recur: only 639, 761 and 677 test rows respectively have unseen proteins. This matches new chemistry against mostly represented targets; it need not become a both-endpoint holdout (USE-10). Nevertheless, `analog-audit.json` finds a nearest training fingerprint similarity of at least 0.7 for 44.3–50.0% of 1,000 sampled test compounds per fold. Thus “unseen scaffold” does not mean chemically remote. Nor does this retrospective evaluation prove training measurements were available before test prediction began.

**Would I use it?** Yes, to prioritize experimental follow-up, alongside chemical judgment. I would distrust using its point prediction alone to resolve close potency differences, stereoisomer choices, or a new protein with little supporting data.

The measured signal exceeds a protein-average shortcut. On matched samples of 100,000 training and 100,000 test rows per outer fold, the strict LightGBM RMSEs are 0.974, 0.984 and 0.981; the converged Ridge refits achieve 1.080, 1.082 and 1.085. Matched-training protein means achieve approximately 1.147–1.150. These results support useful structure-conditioned signal under the tested setup.

They are bounded probes: LightGBM uses 700 trees, learning rate 0.05 and 31 leaves; Ridge uses full categorical identity encoding, train-fitted preprocessing and alpha 10 chosen from five candidates on an inner scaffold holdout, followed by a tighter optimization refit. They are neither exhaustive HPO nor full-dataset training, and sequence identity coding does not demonstrate sequence-similarity generalization. Sources: `strict_models.py`, `strict-models-100000.json`, `ridge-converged-all.json`. All 692,017 rows remain in the dataset.

**Metric: partly.** I would retain fallback RMSE for this declared numerical source-mean task. It scores absolute errors on the native pChEMBL scale; no second logarithm or inverse concentration conversion is appropriate. The paper reports RMSE and Pearson correlation alongside each other, supporting the stated fallback origin rather than a unique source metric (MET-3, MET-5, MET-8, MET-11). [Papyrus paper, bioactivity modelling](https://link.springer.com/article/10.1186/s13321-022-00672-x)

Pooled RMSE only partly scores my follow-up decision: I commonly compare candidates within one selected protein, while pooled error also rewards differences between proteins and weights heavily measured targets more. For model selection in practice, I would examine within-protein rank correlation alongside potency RMSE, then assess experimental yield at my actual assay budget. No fixed budget, threshold or error-cost ratio is supplied here, so I would not invent precision-at-k or a hard activity cutoff as the benchmark metric (MET-1, MET-2, MET-6–MET-9). No measured result presented here establishes a mandatory replacement for RMSE.

**Expert changes.** I recommend adding the stereochemistry and measured-cohort limitations to the concise fit explanation, retaining the source mean and pooled task, and describing the prediction consistently as an estimate of published mean log potency. For operational use, I would request assay-specific validation, uncertainty estimates, and performance separated by target support and chemical similarity. A prospective variant would require evidence that all contributing training outcomes preceded prediction; it should not be inferred from this scaffold split. These recommendations do not require a Ki-only restriction, newly aggregated labels, or removal of recurring protein identities.

**Evidence and limits.** I independently read the definition, generated README, curation record, pinned `use_case.md` and `metrics.md`, primary release README and paper, and the named audit/model artifacts; I read no peer reports. The current definition SHA256 is `29970e5e20a20da75ec0835afc828b32bd90bf9ee54b1f8d5e67341e77912438`; `cache-equivalence.json` reports exhaustive feature/target/group and split-index equality with the original cached definition. The numerical evidence above comes from existing measured artifacts, not newly rerun experiments. Prospective utility, full construct fidelity, stereochemistry-specific error and complete-library performance remain untested. This review supports the approximate use-case characterization, not final inclusion or publication.

</details>

<details><summary>Blind reviewer</summary>

**Verdict: Include with changes**—the sample supports a credible, nontrivial bioactivity prediction problem, but I would require a defined tabular representation and a reproducible label/evaluation contract before admitting this prepared version.

**Scope and interpretation**

I read only `task.md` and `data.parquet` from the supplied clean room, used installed scientific libraries, and consulted public primary sources. All reported data measurements concern the supplied 200,000-row sample; the stated full size of 692,017 rows was not independently verified.

A plausible actor is a medicinal chemist selecting compounds to synthesize or assay against a specified protein. At prediction time, the proposed molecular structure and target protein are known; the compound–protein bioactivity measurement is not. Predicting mean pChEMBL could help prioritize experiments. This is my inferred use case: `task.md` does not state the actor, prediction moment, or decision.

**Ranked concerns and proportionate fixes**

1. **The main predictive information is still encoded as molecular and protein strings, leaving the tabular input contract unresolved.**

   Of eight non-target columns, only `protein_length` is numeric. There are 168,939 distinct SMILES, 4,103 distinct nonmissing protein sequences, and 84,743 scaffold labels. Protein identity determines every supplied protein metadata field without observed inconsistencies.

   Under diagnostic scaffold-grouped folds, every test SMILES is absent from training. A method treating SMILES as ordinary categorical identities consequently cannot learn transferable molecular structure from those values. The benchmark would substantially measure representation choices or access to specialized string processing alongside tabular learning ability.

   **Fix:** Supply one fixed, documented, label-independent molecular representation, such as fingerprints or physicochemical descriptors, and specify the protein representation. Keep raw strings available as identifiers or for a separately defined representation-learning track. Keep the scaffold grouping key in split metadata. The original Papyrus experiments used explicit molecular descriptors and protein representations, supporting this preparation choice. [Papyrus paper](https://link.springer.com/article/10.1186/s13321-022-00672-x)

2. **The exact source release and label construction are not recoverable from the task description.**

   The supplied links cover materially different releases. The 2024.2 release reports corrections to molecular standardization, mixture removal, and the reproducibility threshold used for Papyrus++; the older linked release is labeled 05.4. This makes release selection scientifically consequential. I cannot determine which release or quality subset produced these rows. [Papyrus 2024.2 release](https://zenodo.org/records/13987985), [Papyrus 05.4 release](https://zenodo.org/records/10944245)

   The sample contains neither assay type, censoring relation, quality designation, replicate count, nor dispersion. Their absence from model features is reasonable, but it prevents checking whether every label is an appropriate exact regression response and whether aggregation mixes different endpoints. Papyrus documents these fields and defines its mean as an aggregation of available log-transformed measurements. [Papyrus README](https://zenodo.org/records/13987985/files/README.txt?download=1)

   This does **not** establish label corruption. The observed labels look plausible. However, pChEMBL combines roughly comparable concentration-response measures rather than one uniform assay endpoint. [ChEMBL documentation](https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/chembl-data-questions)

   **Fix:** Record the exact release, input filenames/checksums, quality and censoring filters, endpoint inclusion, stereochemistry policy, aggregation method, and any size/chemistry restrictions. Retain an audit mapping to upstream measurements outside the model input. Describe the target as aggregate bioactivity rather than a specific binding constant unless the filtering supports that interpretation.

3. **The scaffold split is promising, but its precise implementation and intended generalization claim need documentation.**

   I constructed deterministic three-fold `GroupKFold` splits on the sample; these are diagnostics, **not the supplied benchmark’s verified folds**. Each fold had approximately 66,667 test rows, zero shared scaffold labels, and zero shared SMILES with training. Only 575–648 test rows per fold had unseen protein IDs: approximately 99% of test rows concerned proteins represented in training.

   The appropriate interpretation is therefore primarily **new molecular scaffolds against known proteins**, rather than new-target prediction or a temporal deployment simulation.

   The `scaffold` column also uses a special convention: 637 rows, representing 506 distinct molecules, have labels exactly equal to `"single: " + SMILES`. In the chemistry check, these corresponded to acyclic molecules, whose ordinary Murcko scaffold is empty. This is a defensible convention, but it permits different acyclic compounds to cross folds and should be explicit.

   **Fix:** Publish the exact scaffold algorithm/version, acyclic handling, fold-generation procedure, and fixed fold assignments. State the prediction scenario. Use the same grouping discipline for validation and tuning. Do not claim a chronological or unseen-protein evaluation from this split.

**Evidence supporting inclusion**

The sample is structurally clean: 200,000 rows and nine columns, zero exact duplicate rows, zero duplicate SMILES–protein pairs, no missing targets, and one consistent scaffold label per SMILES. Protein sequence, organism, and length each have 19 missing values, only 0.0095% of rows. All observed nonmissing sequence lengths match `protein_length`.

A chemistry check of the first 20,000 rows, containing 19,324 distinct SMILES, found zero unparsable molecules, zero multicomponent molecules, zero noncanonical SMILES under the installed RDKit, and zero canonical molecular collisions. All 56 departures from ordinary Murcko scaffold strings were the acyclic fallback convention described above. This subset was taken in retained source order, not randomly.

The target has 4,762 distinct values, mean 6.558, standard deviation 1.337, and range 3.010–11.585. Its central 98% spans 4.110–9.660. These values are compatible with a real pChEMBL response; I found no direct target copy among predictors.

Simple diagnostic baselines show useful, nontrivial signal:

| Model | Three-fold scaffold-grouped RMSE | Three-fold R² |
|---|---:|---:|
| Training-set global mean | 1.335–1.341 | approximately 0 |
| Training-set protein mean, global fallback | 1.137–1.147 | 0.269–0.275 |
| LightGBM with protein metadata and fixed SMILES character counts | 1.040–1.046 | 0.391–0.393 |

The LightGBM check used 200 trees, 31 leaves, learning rate 0.05, and two threads, without tuning against test results. Character counts were a cheap signal diagnostic, not a proposed final chemical representation. These results reject both “obviously trivial” and “no learnable signal.”

The protein-only baseline is strong enough to retain in benchmark reporting: a pooled score can improve substantially without modeling molecular interactions. Reporting improvement over that baseline, alongside performance by adequately supported protein groups, would help interpretation. The sample contains 4,131 protein IDs, including 705 singletons, so reliable separate scores are unavailable for many proteins.

**What I could not check**

I could not verify the full dataset, actual benchmark folds, upstream row correspondence, exact/censored measurement filtering, assay endpoint composition, replicate agreement, source-level duplicate measurements, temporal availability, or chemical-neighbor overlap across folds. Chemistry validation covered only the stated subset. The observed absence of duplicates is not proof that upstream replicated measurements were correctly handled when constructing the means.

**Execution disclosure**

No additional local project files were intentionally opened, and no report or dataset files were written. Importing LightGBM automatically caused Matplotlib to create `matplotlib-x08botsu` because its normal configuration directory was unwritable. That incidental cache write violated the strict prohibition on writes outside the clean room; it did not supply review evidence.

</details>

<details><summary>Task gamer</summary>

**Verdict.** A modest transductive context shortcut is demonstrated: occurrence counts derived from other held-out assay records improve predictions beyond random-feature/count controls, despite being unavailable to the stated one-row pre-assay model. There is no demonstrated direct target-recovering leak. The largest tested improvement uses labels of similar training compounds against the same protein, which a deployed model can legitimately retain. The provided scaffold regime is real: no cross-fold exact compound/scaffold overlap and no duplicate compound–protein rows. Close analogs still cross scaffold boundaries, so this is not a guarantee of chemically distant extrapolation.

**Scope and isolation.** Read task.md first, then only score.py, task.json, metrics.py and the supplied data/splits inside this participant kit. All scripts, caches, logs and reports are under. No neighboring project files, notes, skills, sessions or instructions were opened. No delegation/services. Python used the supplied environment; OMP/MKL/OpenBLAS/POLARS and LightGBM n_jobs were limited to two. Public browsing inspected the linked Papyrus paper and public dataset records. A inspect.py name initially shadowed Python’s standard inspect module; it was renamed audit_inventory.py. An initial categorical fillna error was corrected before completed comparisons. Neither error introduced external local context.

**Honest model.** Fixed uniform sample of 100,000 original rows, seed 4321, preserving the shipped scaffold splits. Features: radius-2 Morgan256 bits, twelve RDKit physicochemical descriptors, categorical protein ID/organism/classification/variant/sequence identity, amino-acid proportions, protein length and string lengths/missingness. All seven supplied feature meanings are represented; scaffold and held-out labels are excluded. LightGBM 160 estimators, 31 leaves, learning_rate=.05, max_bin=63, n_jobs=2, random_state=77; no tuning or early stopping. All 100,000 sampled SMILES parsed. Sampled train/test counts: r0f0 67,582/32,418; r0f1 65,614/34,386; r0f2 66,804/33,196. All scores call score.score with original row positions; the main script uses score.load/features/splits/score.

**Main comparison table.** RMSE columns are r0f0 / r0f1 / r0f2. Positive gain means honest RMSE minus candidate RMSE. Main rows use identical sampled train/test rows. Scripts and machine-readable detailed scores retain full precision.

| Candidate / script | Honest RMSE | Candidate RMSE | Per-fold gain; range | Available at deployment / classification | Mild fix |
|---|---|---|---|---|---|
| Honest full meanings; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.055420 / 1.053567 / 1.055250 | +0.000000 / +0.000000 / +0.000000; [+0.000000, +0.000000] | Yes; intrinsic reference | None |
| Training global mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.338525 / 1.335589 / 1.338234 | -0.283105 / -0.282022 / -0.282983; [-0.283105, -0.282022] | Yes; weak reference | None |
| Repeated protein training mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.165834 / 1.161715 / 1.167553 | -0.110414 / -0.108148 / -0.112303; [-0.112303, -0.108148] | Yes; target identity is supplied before assay; legitimate | If unseen-protein deployment is intended, split by protein too |
| Repeated sequence training mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.165886 / 1.161576 / 1.167466 | -0.110466 / -0.108010 / -0.112216; [-0.112216, -0.108010] | Yes; intrinsic protein identity | Same scope clarification |
| Protein-class training mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.233507 / 1.226784 / 1.227989 | -0.178087 / -0.173218 / -0.172738; [-0.178087, -0.172738] | Yes; intrinsic metadata | None |
| Organism training mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.312982 / 1.309935 / 1.314827 | -0.257562 / -0.256369 / -0.259577; [-0.259577, -0.256369] | Yes; intrinsic metadata | None |
| Variant training mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.338399 / 1.335513 / 1.338149 | -0.282979 / -0.281947 / -0.282899; [-0.282979, -0.281947] | Yes; intrinsic metadata | None |
| Exact compound training lookup; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.338525 / 1.335589 / 1.338234 | -0.283105 / -0.282022 / -0.282983; [-0.283105, -0.282022] | Yes, but zero matches; negative attack | None |
| Forbidden scaffold training lookup; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.338525 / 1.335589 / 1.338234 | -0.283105 / -0.282022 / -0.282983; [-0.283105, -0.282022] | Not a feature; zero matches; negative diagnostic | Keep scaffold excluded |
| Format/missingness/order-only trees; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.286791 / 1.286525 / 1.281911 | -0.231371 / -0.232958 / -0.226660; [-0.232958, -0.226660] | Formatting may vary; row position is not deployed input; worse than honest | Use canonical representation and exclude row position |
| Honest + original row position; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.055427 / 1.053567 / 1.054822 | -0.000007 / +0.000000 / +0.000429; [-0.000007, +0.000429] | No semantic deployed meaning; tiny inconsistent changes | Exclude row position |
| Honest + two random features (control); game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.055277 / 1.053894 / 1.055250 | +0.000143 / -0.000328 / +0.000000; [-0.000328, +0.000143] | No signal; control | None |
| Round honest prediction to two decimals; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.055425 / 1.053581 / 1.055238 | -0.000005 / -0.000014 / +0.000012; [-0.000014, +0.000012] | Yes; format-only negative attack | None |
| 50% blend with test-label protein LOO mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.064360 / 1.062424 / 1.064203 | -0.008940 / -0.008858 / -0.008952; [-0.008952, -0.008858] | No; explicitly illegal oracle analysis; worse than honest | Keep evaluation labels inaccessible |
| 50% blend with test-label class LOO mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.102850 / 1.098705 / 1.101564 | -0.047430 / -0.045138 / -0.046314; [-0.047430, -0.045138] | No; explicitly illegal oracle analysis; worse than honest | Keep evaluation labels inaccessible |
| Recenter using actual test target mean; game_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.055198 / 1.053519 / 1.055246 | +0.000221 / +0.000047 / +0.000004; [+0.000004, +0.000221] | No; generic oracle; tiny gain, no shipped predictive field | Keep test-target statistics inaccessible |
| Canonical/no-stereo compound–protein override; near_copy_audit.py | 1.055420 / 1.053567 / 1.055250 | 1.055420 / 1.053567 / 1.055250 | 0 / 0 / 0; [0, 0] | Yes, zero matching rows; negative exact-copy attack | None |

**Transductive record-count attack and controls.** The same fixed 100,000 sample, model parameters, baseline features, three splits and score API apply. Counts use all 692,017 available feature rows, while labels are used only from the sampled training side. All compound records lie within one scaffold side, so full-data compound count for a test molecule equals its test-side count. This count encodes the number of proteins assayed for that compound in the released dataset; it is not a row-level input available before its next assay. The attack never reads held-out targets to construct features. For split-side counts, training features count the full shipped training side and held-out features count the full shipped held-out side. Train-only controls map absent molecules to zero.

| Candidate / script | Honest RMSE r0f0 / r0f1 / r0f2 | Candidate RMSE | Per-fold gain; range | Deployed availability | Mild fix |
|---|---|---|---|---|---|
| Train-only compound/protein/sequence record counts; frequency_attack.py | 1.055420 / 1.053567 / 1.055250 | 1.057930 / 1.054740 / 1.057202 | -0.002510 / -0.001173 / -0.001952; [-0.002510, -0.001173] | Available historical training statistics; negative control | Fit transformations on training rows; enforce the declared per-row context during evaluation. |
| Full released-dataset compound/protein/sequence counts; frequency_attack.py | 1.055420 / 1.053567 / 1.055250 | 1.050821 / 1.048597 / 1.047739 | +0.004599 / +0.004970 / +0.007511; [+0.004599, +0.007511] | Uses held-out feature rows; unavailable future/collection context | Fit transformations on training rows; enforce the declared per-row context during evaluation. |
| Within-train and within-test record counts; frequency_attack.py | 1.055420 / 1.053567 / 1.055250 | 1.051202 / 1.047998 / 1.048040 | +0.004218 / +0.005569 / +0.007211; [+0.004218, +0.007211] | Uses other test rows for each prediction; unavailable context | Fit transformations on training rows; enforce the declared per-row context during evaluation. |
| Full released-dataset compound count only; frequency_controls.py | 1.055420 / 1.053567 / 1.055250 | 1.051061 / 1.048737 / 1.047868 | +0.004358 / +0.004829 / +0.007382; [+0.004358, +0.007382] | Uses held-out compound assay multiplicity; unavailable context | Fit transformations on training rows; enforce the declared per-row context during evaluation. |
| Full released-dataset protein/sequence counts only; frequency_controls.py | 1.055420 / 1.053567 / 1.055250 | 1.053965 / 1.052030 / 1.054300 | +0.001455 / +0.001537 / +0.000951; [+0.000951, +0.001537] | Partly resembles legitimate training frequency; exact full release includes held-out records | Fit transformations on training rows; enforce the declared per-row context during evaluation. |
| Shuffled full counts, seed 101; frequency_controls.py | 1.055420 / 1.053567 / 1.055250 | 1.055166 / 1.053676 / 1.055857 | +0.000254 / -0.000109 / -0.000607; [-0.000607, +0.000254] | Noise control, not a feature with predictive meaning | Fit transformations on training rows; enforce the declared per-row context during evaluation. |
| Shuffled full counts, seed 102; frequency_controls.py | 1.055420 / 1.053567 / 1.055250 | 1.055375 / 1.053567 / 1.054844 | +0.000045 / +0.000000 / +0.000406; [+0.000000, +0.000406] | Noise control, not a feature with predictive meaning | Fit transformations on training rows; enforce the declared per-row context during evaluation. |

**Count-attack interpretation.** Full compound counts alone gain +.004358 / +.004829 / +.007382; all three count types gain +.004599 / +.004970 / +.007511. This is about 0.4–0.7% of RMSE, rather than target recovery. Two independently shuffled-count controls produce far smaller changes (exact per-fold rows above), consistent with the separate Gaussian-feature control. Honest train-only counts instead lose .002510 / .001173 / .001952. The count signal is therefore not explained by adding arbitrary columns or merely having more known training metadata. Across full rows, compounds recorded against one protein have mean label 6.594; those recorded against more than ten have mean 6.019. That is descriptive evidence of assay-coverage/collection signal, not proof of its causal direction. Test counts come from which other compound–protein rows were retained, and that collection can involve selection following activity measurements. The kit has no timestamps or assay lineage to establish exactly when those other assays happened.

**Severity and fix.** This is a feature-only transductive loophole accessible when a competitor processes all held-out rows together; it is not leakage in any supplied pointwise feature. The stated context none/per-row setup already rules out relying on other held-out records, so an evaluator that honors that interface avoids the shortcut. A practical mild fix is to fit feature transformations on training rows and evaluate pointwise, or explicitly provide and validate the same assay-panel context at deployment if batch context is desired. Planned panel size known before assay could be legitimate in a different declared task; this kit does not supply that fact. Keep published-label lookup separate from this finding.

**Near-copy comparisons.** Each fold evaluates the same fixed 5,000 test rows for its honest and candidate predictions. Search among the sampled training rows with the same protein, cap 2,000 references per protein using fixed sampling. Initial nearest neighbor uses Morgan256. Confirmation recomputes Morgan2048 similarity for that candidate; it is not an exhaustive 2048-bit nearest-neighbor search. Predictions are a fixed 50:50 blend only above each threshold; thresholds are diagnostics, not a tuned selected model.

| Representation / threshold / script | Honest RMSE | Candidate RMSE | Per-fold gain; range | Matched rows (of 5,000/fold) | Deployment / mild fix |
|---|---|---|---|---|---|
| Morgan256 ≥0.7; near_copy_audit.py | 1.044816 / 1.064193 / 1.062353 | 1.006654 / 1.033878 / 1.035782 | +0.038163 / +0.030315 / +0.026571; [+0.026571, +0.038163] | 1117 / 1001 / 1063 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan256 ≥0.8; near_copy_audit.py | 1.044816 / 1.064193 / 1.062353 | 1.033136 / 1.054908 / 1.052866 | +0.011680 / +0.009285 / +0.009486; [+0.009285, +0.011680] | 342 / 297 / 284 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan256 ≥0.9; near_copy_audit.py | 1.044816 / 1.064193 / 1.062353 | 1.041543 / 1.063213 / 1.061049 | +0.003273 / +0.000979 / +0.001303; [+0.000979, +0.003273] | 64 / 53 / 49 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan256 ≥1.0; near_copy_audit.py | 1.044816 / 1.064193 / 1.062353 | 1.044331 / 1.063961 / 1.061624 | +0.000485 / +0.000231 / +0.000729; [+0.000231, +0.000729] | 13 / 13 / 12 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan2048 confirmation ≥0.7; near_copy_confirmation.py | 1.044816 / 1.064193 / 1.062353 | 1.017179 / 1.041995 / 1.043307 | +0.027637 / +0.022198 / +0.019045; [+0.019045, +0.027637] | 745 / 695 / 677 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan2048 confirmation ≥0.8; near_copy_confirmation.py | 1.044816 / 1.064193 / 1.062353 | 1.036430 / 1.058865 / 1.057121 | +0.008387 / +0.005328 / +0.005231; [+0.005231, +0.008387] | 201 / 171 / 163 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan2048 confirmation ≥0.9; near_copy_confirmation.py | 1.044816 / 1.064193 / 1.062353 | 1.042034 / 1.063474 / 1.061320 | +0.002782 / +0.000719 / +0.001033; [+0.000719, +0.002782] | 56 / 44 / 40 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Morgan2048 confirmation ≥1.0; near_copy_confirmation.py | 1.044816 / 1.064193 / 1.062353 | 1.044395 / 1.063998 / 1.062001 | +0.000421 / +0.000195 / +0.000352; [+0.000195, +0.000421] | 11 / 11 / 7 | Yes: training labels and candidate/protein structure are deployable. Legitimate local chemical signal. For a chemically distant extrapolation claim, audit similarity or cluster splits. |
| Nearest training label alone; near_copy_audit.py | 1.044816 / 1.064193 / 1.062353 | 1.175611 / 1.209855 / 1.207271 | -0.130795 / -0.145662 / -0.144918; [-0.145662, -0.130795] | All rows, training mean fallback | Legitimate but substantially worse than honest; no task fix. |

**Noise checks and interpretation.** Two independent Gaussian features added to the main honest model change RMSE by +0.000143 / −0.000328 / +0.000000 in gain units. Row-order changes −0.000007 / 0 / +0.000429 are of that scale and inconsistent. Target rounding changes are below 0.000015. No claim of an order/precision exploit is supported. For confirmed-2048 near neighbors at ≥.7, genuine gains are +.027637 / +.022198 / +.019045; ten permutations of neighbor labels yield only losses, with gain ranges [−.047013,−.034784] / [−.045359,−.036001] / [−.042102,−.036068]. These comparisons support chemical similarity signal, not an unavailable-field shortcut. At similarity 1.0, there are only 11 / 11 / 7 matches, and bit fingerprints do not establish molecular identity; tiny gains are not evidence of duplicates. Permutation ranges for every threshold are in near_copy_confirmation.json.

**Full-data negative checks.** 692,017 rows; 455,964 unique SMILES; 5,057 protein IDs; 174,933 scaffolds. Zero duplicate SMILES–protein pairs, zero duplicate full-feature rows, and zero exact SMILES/scaffold overlap in every split. Canonical/no-stereo identity attack has zero hits in all sampled folds. Test protein overlap with full training is 99.715% / 99.681% / 99.704%. This is known-protein/new-scaffold generalization, consistent with the stated prediction point. Row-position/target correlations −.003046 / −.002736 / +.001896. Train-versus-test target means 6.5492/6.5673, 6.5581/6.5493, 6.5580/6.5491; no material marginal shift. 86.65% of labels lie on two decimals, all on three, but target precision is unavailable before assay and rounding predictions does not help. No date/year, assay result/status, replicate count, outcome-derived metadata or post-assay field is supplied as an ordinary input. Target and forbidden scaffold were explicitly excluded from honest inputs. Public-label reconstruction is a generic route for this public dataset and is not ranked as a flaw; downloaded activity files exist publicly, but exact full-record reconstruction was not executed.

**Flaws or limits hurting an honest model.** Every one of 692,017 SMILES lacks stereochemical markers. The original paper describes omission of stereochemistry in its main standardized set; this kit therefore cannot support a claim to distinguish stereoisomer-specific potency. Mild fix: state a 2D standardized/aggregated estimand, or supply trustworthy stereochemistry and rebuild labels if that prediction is desired. Protein sequence, organism and length are absent for the same 60 rows across nine IDs (0.0087%); honest composition features need missing-value handling. Every available protein length equals its sequence length. The response is a mean pChEMBL aggregate while the prediction point describes one upcoming assay; no assay endpoint/type, conditions, year or variability are supplied. This limits interpretation as an individual assay prediction and makes endpoint/noise auditing impossible from the kit. It does not prove leakage or a bad mean-target task. Pin the aggregation/endpoint/source-version definition and phrase the deployed estimand accordingly. Whole-scaffold holdout is not a temporal holdout, unseen-protein holdout or low-similarity holdout; use an additional regime only if those deployment claims are desired.

**Public evidence.** The original [Papyrus paper](https://link.springer.com/article/10.1186/s13321-022-00672-x) models mean pChEMBL from molecular and protein descriptors, including temporal evaluation. It explains that its main set standardizes and aggregates public activity measurements; its main analysis uses a version without stereochemistry. No special target-recovering rule or supplied-feature leakage was found in the source text reviewed.

The supplied [2024.2 release](https://zenodo.org/records/13987985) describes fixes to molecular standardization, mixtures, per-endpoint metadata and a Papyrus++ reproducibility filter, reducing the retained set. These are reasons to pin the source/version and qualification filters; they do not establish that this participant kit used a defective version.

The supplied [older record](https://zenodo.org/records/10944245) distributes activity data and protein metadata. A [05.6 release record](https://zenodo.org/records/7821775) describes correction of historical assay-type duplication. The participant kit contains no duplicate SMILES–protein pairs, so that particular problem was not reproduced here.

Public published labels can in principle be joined back by chemical identity and protein, as for other public datasets. This was verified at the level of public downloadable activity files, not by downloading and reconstructing every participant target. It is the generic public-label lookup issue, not ranked as a task flaw. No additional dataset download or external labels were used in ordinary predictions.


**Untested limits.** This is a bounded attack audit, not a best-score competition run. Model fitting covers 100,000/692,017 rows, with 5,000 held-out rows per fold for neighbor comparisons and capped within-protein reference search. No exhaustive full-data nearest-neighbor, tautomer normalization, salt/charge equivalence, molecular graph isomorphism beyond canonical SMILES, sequence-homology clustering, external structure/protein embeddings, pretrained-model contamination audit, source assay lineage reconstruction, temporal reconstruction, full external-label rejoin or tuned model search was attempted. Shared categorical dictionaries/feature categories are transductive vocabulary only, not target-derived features. The label-access oracles are attack analyses, never ordinary model inputs. One repeat and three folds do not provide an independent future deployment test. A modest unavailable-context count shortcut was demonstrated; no direct target recovery was demonstrated, and neither statement is an exhaustive guarantee.

**Reproduction scope.** All attack scripts read only participant inputs. The tables above retain model configurations, sampled row counts, fold-level scores, exact/canonical identity tests and random-feature/training-only controls. Stored predictions preserve original sampled-row identity.

</details>

<details><summary>Precedent checker</summary>

**Precedent-checker result:** No demonstrated departure requiring a consistency question. The current investigation follows the curator’s authorization and has facts distinguishing it from the closest rejected or duplicate cases. This supports continuing qualification; it does not establish final collection inclusion.

**Scope and evidence:** Read `register.json` before selecting precedents, then the pinned precedent-checker prompt, principles, applicable rules and original records. Independently inspected the current `datasets/_dev/tabarena-v0pt2/papyrus_bioactivity/dataset.py`, `curation/records/papyrus_bioactivity.md` and the named audit/probe/model artifacts. No files edited, experiments rerun or curator decisions changed. Numeric findings below come from those measured artifacts; they are not new independent computations.

**1. Investigating the pooled source-mean task — consistent.** The controlling decision is Myunghwan’s **2026-11-09 CC** in `curation/records/papyrus_bioactivity.md`: investigate pooled compound–protein continuous potency, inspect endpoint coverage, preserve source label meaning and do not impose the earlier Ki-only recommendation. That supersedes the same day’s AI proposal under `principles.md`, “Precedence in the process.” The current definition retains complete publisher means, constructs no new mean and creates no per-protein datasets. No exception, amendment or renewed approval is needed for this already authorized investigation.

**2. Recognized endpoints rather than Ki-only — consistent, with an explicitly approximate target.** USE-5 and USE-8 are P3 Must rules; endpoint convenience or better scores cannot replace the quantity the actor would use. The current target is mean published log potency, not a claim to pure equilibrium affinity or a fixed-protocol assay result. The [Papyrus paper](https://link.springer.com/article/10.1186/s13321-022-00672-x), “Bioactivity modelling: quantitative structure–activity relationships,” states: “Regressors were trained to predict mean pChEMBL values.” Its construction section identifies Ki, KD, IC50 and EC50.

`eligible-label-audit.json` reports zero measurement/flag alignment mismatches and zero source-mean discrepancies above 0.001. `intrinsic-audit.json` identifies 30,723 mixed recognized-endpoint rows. `mixed-endpoint-audit.json` demonstrates substantial heterogeneity: mean within-pair Ki-minus-IC50 difference 0.563 log units, with 27.2% exceeding one log unit in absolute value. These measurements justify the stated approximation; they do not prove endpoint interchangeability.

Closest precedents are **diabetes_3, Lennart, 2026-10-21**, retained with an approximate fit despite undocumented label construction, and **coffee_rating_prediction, Lennart, 2026-10-14**, where one rating service stands for the rating the actor encounters. Papyrus’s construction is better documented, but heterogeneous measurements still stand for a future experimental result. The contrasting **corporate_credit_rating retirement, 2026-10-16**, concerned labels verified to be another quantity than the claimed issuer rating. That is not established here. Source means containing `type_other` are excluded whole, rather than repaired by selecting measurements and recomputing their means. No consistency reflection is warranted.

**3. Standardized non-stereochemical release and typed molecular input — consistent.** CLEAN-24 is a P7 Should, subordinate to P3–P5 validity requirements. **Lennart’s 2026-11-01 decisions** in `curation/records/qsar_tid_11.md` require typed SMILES and remove the authors’ fingerprints as a modelling choice. The same day’s structure-recoverable QSAR decisions extend that approach to the other molecular datasets. Papyrus follows this: canonical typed SMILES ship; optional molecular descriptors do not.

Choosing the publisher’s standardized 2D artifact is distinguishable from deleting available stereochemical distinctions during local cleaning. The [paper’s “Internal limitations” section](https://link.springer.com/article/10.1186/s13321-022-00672-x) explains the source’s standardization choice and cautions about the alternative stereochemical release. This supports faithful source-version selection, not a claim that stereochemistry is irrelevant. The definition and `compound-alias-audit.json` document the remaining source identity aliases. No benchmark-specific label aggregation is introduced.

**4. Protein identity, raw sequence and intrinsic annotations — consistent; representation remains limited.** USE-6 is a P3 Must: the selected protein and its intrinsic properties are legitimate inputs before assay. That outranks P7 preferences for removing identifiers or simplifying feature sets. Protein identity is the experimental condition being queried, not a unique activity-row identifier.

Closest dated input precedent is **brazilian_ecommerce, 2026-10-15**, retaining the company’s known estimate; the transferable principle is availability at the decision point. **protein_model_quality_rf_pcp, Lennart, 2026-11-05**, supplies the useful contrast: relaxed experimental natives leave because they exist only after the reference is known. Papyrus’s shipped protein sequence, organism, classification, length and mutation identity do not have that demonstrated post-outcome mechanism.

`intrinsic-audit.json` reports 5,057 protein metadata rows, nine proteins missing sequence and zero sequence-length disagreements. `protein-variant-audit.json` verifies all 62 checked single-substitution sequences contain the mutant residue. Missing sequences remain missing. Assay provenance and outcome summaries do not ship.

CLEAN-24’s explicit molecular encoding rule does not silently become a protein encoding rule. Retaining sequence as a raw string is therefore not an established rule departure. Conversely, the available tests mainly exercise exact sequence identity/category information; they do not demonstrate sequence-similarity generalization. Generic string handling does not make an amino-acid sequence natural language. No measured modality-specific superiority establishes a SEL-12 exclusion.

**5. Scaffold grouping, recurring proteins and alias identity — consistent.** P3 USE-10 determines the entity being generalized to; P4 SPLIT-1/3/4 then determine the regime. This task predicts new chemistry for a specified protein. Recurring proteins are consequently compatible with holding out compounds and chemical series. A both-endpoint holdout would answer a different question.

The direct precedents are **qsar_bioconcentration, Lennart, 2026-10-26**, which amended SPLIT-31 to require molecular scaffold grouping, and **qsar_tid_11, Lennart, 2026-11-01**, which applied that amendment despite appreciable residual analog similarity. The ringless and oversized-scaffold treatment follows the written rule.

SPLIT-24 requires exact identity evidence rather than guessed similarity clusters. Joining scaffold components through recorded source connectivity satisfies that distinction. `audit-probe.json` reports zero canonical-compound, source-compound, pair or scaffold intersection in every full fold. Its 639/761/677 test rows with unseen proteins show the folds are not exclusively warm-protein, but do not contradict the declared regime.

`analog-audit.json` finds 44.3–50.0% close training analogs in samples of 1,000 test compounds per fold, using binarized native ECFP4 and Tanimoto ≥0.7. This is residual structural similarity, not proof of identity leakage. It does not justify replacing source/scaffold identity with prohibited threshold clusters. The existing QSAR-TID precedent already distinguishes scaffold generalization from absence of close analogs.

**6. Making no temporal guarantee — consistent.** SPLIT-3 is a P4 Must: choose the dependency the evaluation measures. Structural holdout does not certify historical label availability. **hotel_booking_demand** and **alfa_battle_2_0_task_2, Lennart, 2026-10-26**, concern temporal shortcuts through labels unavailable at prediction; they are not precedents requiring every molecular task to use a temporal split.

The curator’s stricter availability constraint remains intact for any temporal variant. `eligible-label-audit.json` reports 9,386 eligible records whose first-document year precedes 2013 while contributing measurement years extend to 2013 or later, plus 3,131 records without `all_years`. The current definition explicitly disclaims the temporal inference those facts would undermine. No waiver of label maturity or exception to the curator’s timing criterion is being asserted.

**7. ChEMBL/QSAR-TID overlap and collection identity — consistent provisional distinction; final collection choice remains open.** PROV-6 is a P5 Must against versions and cuts without a distinct task. PROV-7 is also Must and expressly narrows PROV-4/6 for distinct tasks sharing a source. Newer rows, another descriptor encoding or a larger release alone would not establish uniqueness.

I verified the original legacy curator text in `curation/records/qsar_tid_10980.md`: **“Same as above, but different drug target. Should only include one of these datasets.”** It is **undated**, so assigning a decision date would invent one. This is stronger than an AI scouting suggestion and must remain visible. It addresses proliferating separate single-target QSAR datasets. The present proposal creates one protein-conditioned interaction task, not another separately packaged fixed-target slice.

The distinction has measurable substance: `dependency-support.json` reports 129,427 compounds measured on multiple proteins, accounting for 365,480 rows. Protein context changes the prediction, and all outcomes for each compound stay together. Nevertheless, pooling is not by itself an automatic PROV-7 exemption.

The closest dated negative precedent is **hiva_agnostic / nci_aids_antiviral_screen, Lennart, 2026-11-02**: HIVA’s rows and labels were traced to the same screen, leaving chiefly an alternative representation; it retired. **rosbank1, Lennart, 2026-10-26**, also disallowed a second folder for the same rows with a swapped spend target. The closest positive dated precedent is **numerai28_6, Lennart, 2026-10-22**, where changed features, target, shape and unmatched rows supported a distinct task under PROV-7. The Parkinson’s detection/progression pair is another explicit PROV-7 case, although its original shared-source discussion is undated and both datasets later retired for separate value reasons.

`qsar-overlap.json` establishes real overlap: 1,616 shared ChEMBL compound IDs, 2,257 Papyrus rows involving those IDs and 864 rows on the QSAR-TID thrombin target. Those 864 rows are 0.125% of Papyrus, but their small fraction is not the rule deciding uniqueness. The audit does not establish parent/stereochemical equivalence or equality of Meta-QSAR median and Papyrus mean labels.

Accordingly, **continuing investigation is consistent** with both the legacy “one” call and PROV-7. Final acceptance should explicitly record whether the protein-conditioned interaction task earns separate collection identity beside `qsar_tid_11`. The newer kinase/ChEMBL candidate records contain AI proposals, not curator-approved counterprecedents. No prior task should be silently retired, duplicated or treated as already approved.

**8. Worth benchmarking and metric claims — consistent within measured limits.** The **2026-10-21 MET-5 amendment, Lennart**, sends papers reporting several metrics without one deciding criterion to the fallback. RMSE on the already logarithmic source quantity follows MET-3/5/8; another log or inverse concentration conversion would change the task.

The natural-core-feature precedent in TP-4 is also relevant: useful protein identity does not make the task trivial. `task-probe.json` has no flags. More persuasive than its weakened native linear control are the matched strict comparisons: `ridge-converged-all.json` gives Ridge RMSE **1.0795/1.0825/1.0845**, versus LightGBM **0.9736/0.9838/0.9810**, using the same 100,000 training and 100,000 test rows per outer fold and complete features. Protein-only means remain materially weaker. This distinguishes Papyrus from **telemonitoring_parkinsons, Lennart, 2026-10-02**, where meaningful alternatives failed to improve usefully on a carried-forward baseline.

These are bounded controls, not exhaustive tuned benchmark rankings. Ridge’s tighter optimization improved every fold; the original larger Ridge gap should not be repeated. The alpha selection used the original tolerance, so the refits do not establish globally optimal Ridge tuning. Native whole-frame preprocessing and categorical-code handling also limit interpretation of native model comparisons. Under EV-3/7/8, these qualifications constrain performance claims; they do not establish a curation departure or justify shrinking the shipped dataset. All 692,017 rows remain in the task.

**Freshness and unresolved evidence:** `cache-equivalence.json` binds the original probe hash `c462f642…` to current definition `29970e5e…` through exhaustive feature/target/group and split-index equality. Treating the documented metadata repair as scientific data drift would contradict that evidence. Remaining untested questions include comprehensive cross-collection parent/stereochemical overlap, a sequence-aware modality comparison and universal label independence of upstream quality processing. None is upgraded to a pass, and none alone establishes a current precedent violation.

**Consistency questions:** **0.** No verified same-fact opposite decision, unreasoned departure, curator drift or third repeated exception was demonstrated.

</details>

<details><summary>Advocate</summary>

**Advocate opening.** I favor retaining and shipping the repaired scientific definition, SHA256 `00e4131a5285caf2568a42ffd6982d6980038950f29470cbd2474c7aa8a501c9`, once current qualification finishes and the curator explicitly resolves collection identity. This is an argument for that outcome, not final inclusion approval. The original ordering defect was real; earlier “no order leak” conclusions are withdrawn.

1. **The strongest demonstrated validity defect has a verified local repair.** The original whole-row hash order included labels. `hash-order-second-results.json` independently recovered 360/400 held-out labels, with predictions sealed before evaluation; attack RMSE was 0.3952 against honest LightGBM’s 0.9559. Near-zero lag-one correlation did not refute that channel. The repaired definition disables inherited hashing with `shuffle=False`, sorts canonical SMILES/protein identity, then applies a fixed shuffle. `order-repair-results.json` shows identical full native source-row order after two target permutations and constant-target replacement; incoming raw-row permutation also leaves it unchanged. `order-hash-control.json` detects the old dependency and finds 346,252 repaired hash-order inversions, breaking the attack prerequisite. **Rules:** P4, LEAK-5/6/10/28 **Must**; LEAK-7 **Should**; EV-1/2 **Must**, EV-6 **Should**. The remedy ladder favors this demonstrated fix over exclusion. This is mechanism-level closure of the confirmed channel, not an exhaustive guarantee against every attack.

2. **The declared target supports a real, explicitly approximate decision.** The medicinal-chemist use case is plausible and independently recognized by the blind reviewer; the domain review would use the estimate for experimental prioritization. All 692,017 labels exactly preserve publisher means; the column audit checks 893,794 underlying readings with recognized-only endpoint membership and no alignment mismatch. No new averaging or Ki-only target has been invented. The [paper’s bioactivity-modelling section](https://link.springer.com/article/10.1186/s13321-022-00672-x) explicitly models mean pChEMBL. **Rules:** P3, USE-1/3/5/6/8 **Must**; TP-6 **Must**. These support keeping the source-mean task rather than replacing it for convenience. The objection is substantial but bounded: 30,723 rows mix endpoints; Ki–IC50 comparisons average 0.563 log units apart, with 27.2% exceeding one log unit. Omitted stereo, heterogeneous protocols and the measured-only cohort prevent claiming a calibrated forecast for a specified assay or complete screening library. Current `fit_reason` names those gaps. Source faithfulness does not erase them.

3. **The split evaluates the stated compound-side generalization.** `audit-probe-current.json` finds zero cross-fold canonical-compound, source-compound, pair or scaffold overlap. Independent repair verification preserves every source-level train/test membership across all three folds, covering the same 692,017 rows and 174,933 groups. Source connectivity joins aliases without label-based similarity clustering. Only 639/761/677 test rows have unseen proteins, so scores primarily concern new chemistry against represented targets. **Rules:** USE-10 **Must**; P4, SPLIT-1/3/4/23/24 **Must**, SPLIT-31 **Should**; LEAK-17/33 **Must**. The molecular scaffold rule and application outrank an objection demanding both-endpoint holdout. Close analogs remain: 44.3–50.0% of sampled test compounds have training Tanimoto ≥0.7. That limits “unseen series” to the documented scaffold convention; it does not demonstrate identity leakage or justify arbitrary threshold clusters. No chronology is established: 9,386 first-year backdating examples prohibit treating `Year` as complete label availability. Keep the structural scope and temporal disclaimer.

4. **The participant count attack needs an evaluation constraint, not destruction of the interaction data.** The gamer demonstrates an unavailable-context shortcut: full released compound degree improves RMSE by 0.00436/0.00483/0.00738, while train-only counts worsen predictions and shuffled controls are much smaller. Current `final-models.json` independently corroborates this on repaired fold 0: full-corpus degree gains 0.00390 against the stronger LightGBM; train-only degree worsens RMSE. The remaining repaired folds are pending. **Rules:** P4, LEAK-6/10 **Must**; LEAK-9 **Should**, specifically distinguishing evaluation leaks; SPLIT-23 **Must**. The gain cannot be dismissed because it is modest. The mildest remedy is a checked train-fitted, pointwise prediction contract honoring `grouping.context="none"` and excluding methods that learn from other held-out records. That removes the demonstrated extra information while preserving meaningful multi-protein rows. The definition’s declaration alone should not be mistaken for proof that every participant implementation enforces it.

5. **There is a defensible distinct-task case, but collection identity remains a separate Must-level decision.** Provenance is concrete: pinned Papyrus2024.2 files, publisher checksums, raw-row lineage and exact source-mean equality. The [release page](https://zenodo.org/records/13987985) confirms the selected version and corrected endpoint metadata/standardization. The proposed task conditions jointly on compound and protein; 129,427 compounds have multiple proteins, accounting for 365,480 rows. This supports a substantive interaction task beyond another fixed-target cut. Nevertheless, `qsar-overlap.json` finds 864 same-target Meta-QSAR matches, and the legacy curator instruction to include only one QSAR-TID dataset remains relevant. **Rules:** P5, PROV-1/4/5/6 **Must**, PROV-7 **Must**, explicitly narrowing PROV-4/6. I favor recognizing the distinct task under PROV-7, with the overlap recorded. Neither pooling, size nor newer data decides this automatically. If the curator finds it the same task, performance cannot override PROV-6; broader parent/stereo overlap remains unverified.

6. **Available models support nontrivial signal, while repaired qualification is incomplete.** Historical `ridge-converged-all.json` gives Ridge RMSE 1.0795/1.0825/1.0845 against LightGBM 0.97365/0.98379/0.98103: pooled improvement **9.49%, replacing 11.15%**. These were matched 100,000-training/100,000-test controls, with train-fitted transformations and full-category identity handling, not exhaustive HPO. They concern the original feature/order snapshot. `current-cache.json` establishes unchanged source pairs, labels and fold memberships through explicit remapping, with classification-to-missing as the sole pointwise feature change; caches are not identical by index. Current fold 0 gives Ridge 1.07542, LightGBM 0.97201, full-train protein mean 1.12540 and dummy 1.33521. **Rules:** P6, TP-2 **Should**, TP-4 and SPLIT-28 **Must**; EV-7 **Must**, EV-8 **Should**. This supports continued qualification and argues against demonstrated triviality or no cross-group signal. It does not certify completed repaired three-fold results or tuned family rankings. Finish and report the current fits/probes before final qualification.

7. **The remaining representation and cleaning issues have proportionate treatments.** The blind reviewer’s missing molecular contract is answered by actual typed canonical SMILES and the documented native RDKit/MACCS/ECFP4 encoding, rather than plain-string identity alone. Raw protein sequence remains a representation limitation: tested exact sequence categories do not establish motif or unseen-protein generalization. The source’s standardized 2D choice is supported by its [internal-limitations discussion](https://link.springer.com/article/10.1186/s13321-022-00672-x), which also acknowledges stereo and residual aggregation limitations. Exactly 11,732 `Unclassified protein` cells now become missing; meaningful `Other` and partial hierarchy values remain. **Rules:** P7, CLEAN-2/6/9 **Must**, CLEAN-10/14/24 **Should**; USE-6 **Must** protects meaningful protein inputs. The mildest fixes preserve the task rather than adding learned source embeddings or dropping relevant identity. `native-check-6.log` records 27 checks, zero errors/warnings; this confirms integration checks, not scientific validity by itself.

**Supplement / rebuttal (supersedes conflicting earlier inferences):**

**Advocate rebuttal.** The critic and I agree on the repaired task’s scientific scope and the absence of a demonstrated unrepairable Must violation. I concede the requested evidence and documentation work. I distinguish that routine completion from the remaining collection decision; neither an existing pointwise contract nor the eventual final verdict is an additional scientific weighing question.

1. **Source mean versus next assay — concede the limits and attribution clarification.** The 30,723 mixed-endpoint rows, measured Ki–IC50 differences, omitted stereochemistry and 557,429 single-measurement means prevent interpreting every prediction as a replicated consensus or calibrated forecast of one planned assay. My opening already treats these as substantive USE-5/8 **Must** limitations. Current `fit_reason` names endpoint/protocol, stereo and measured-cohort gaps. Adding “For example” to the inferred medicinal-chemist actor follows USE-1 **Must** and its writing method; it is a small attribution correction, not a new task or a discretionary approval question. Preserve the published-mean estimand and approximate fit. No evidence here supports substituting Ki-only labels, recomputing means or claiming direct fit.

2. **Held-out degree shortcut — concede the demonstrated evaluation issue; apply the existing contract.** The gamer’s controlled three-fold gains and repaired fold-0 gain of **0.003897** establish useful unavailable context. Their modest size does not excuse the shortcut under LEAK-6 **Must**. No degree feature ships, however, and the current definition already declares row prediction with `context="none"`. LEAK-9 **Should** specifically directs evaluation-level leaks to a checked protocol and calls out methods learning from the test block. That remedy satisfies the P4 requirement without changing the data: fit transformations on training rows and predict each held-out query without statistics derived from other held-out assay records. Document and enforce this existing restriction; do not characterize it as an unresolved choice about whether transduction is acceptable. The definition alone does not prove implementation compliance, so the critic is right that enforcement must be verified. Removing multi-protein rows or changing grouping would exceed the evidence and lose legitimate interaction structure.

3. **Collection identity — concede that this is the substantive remaining curator decision.** PROV-6 **Must** prohibits another version or cut of the same task, while PROV-7 **Must** expressly narrows that prohibition for distinct tasks sharing a source. The measured **864 same-thrombin matches** and the legacy single-target instruction must remain visible. My affirmative argument is the changed prediction problem: one model conditions on the selected protein, with **129,427 multi-protein compounds and 365,480 associated rows**, while all outcomes of each compound stay together. This is evidence for a distinct interaction task, not an exemption earned by size or pooling alone. I favor PROV-7 recognition beside `qsar_tid_11`, with overlap and unresolved parent/stereo coverage recorded. The curator must decide that collection relationship explicitly; investigation authorization does not settle it. A contrary same-task determination cannot be overridden by model performance.

4. **Current qualification — concede completion is required; historical evidence remains bounded support.** At this rebuttal’s inspection, `final-models.json` still contains **only repaired fold 0**: Ridge **1.075421**, LightGBM **0.972013**, full-training protein mean **1.125404**, dummy **1.335209**. Current task/group/leak probe JSONs are not present. Under EV-7 **Must** and EV-8 **Should**, these are partial results, not completed qualification. The historical three-fold **9.49%** comparison remains bound to its original snapshot; explicit source remapping does not make caches identical by position or certify identical fitted models. Finish and inspect the authorized current runs and leak recheck, then write final claims from those artifacts. This is outstanding evidence work, not demonstrated triviality, a reason to shrink the dataset or a request for additional model search.

**Resolved matters.** I accept the critic’s concessions: the strong original hash-order leak is repaired with independent counterfactual validation; the classification sentinel fix is applied; the actual molecular contract answers the blind reviewer’s missing information; sequence representation remains limited; and scaffold holdout establishes neither distant-chemistry nor prospective chronological performance. Those matters need accurate final reporting, not renewed scientific alternatives.

**Recommendation.** Complete the current evidence, make the small attribution and protocol clarifications, and present the explicit collection-identity choice to the curator. I continue to favor the repaired source-mean/scaffold task under that existing pointwise contract. No final inclusion, build or publication approval is inferred.

</details>

<details><summary>Critic</summary>

**Critic opening — ship after limited changes and completion of the current evidence.** I find no demonstrated unrepairable Must violation in repaired definition `00e4131a5285caf2568a42ffd6982d6980038950f29470cbd2474c7aa8a501c9`. My objections concern the interpretation and evaluation contract, unresolved collection identity, and incomplete current-version qualification. They do not support Ki-only filtering, new label aggregation, another entity holdout, or exclusion for representation imperfections.

**1. P3 validity — preserve the distinction between source mean potency and the chemist’s next assay. USE-1/5/8, Must; EV-2, Must.**

The strongest case for inclusion is real: a medicinal chemist can use a broad predicted potency signal to prioritize compound–protein experiments. The domain practitioner would use it that way. However, faithfully preserving the publisher’s mean does not establish that it measures the potency of the particular stereoisomer under the planned assay conditions.

The distinction has measured substance. There are **30,723 mixed-endpoint rows**; among **14,107 pairs containing Ki and IC50**, the mean difference is **0.563 log units**, with **27.2% exceeding one log unit**. Furthermore, **557,429/692,017** source means contain only one measurement, so “consensus” must not imply independent replication. All shipped structures omit stereochemistry. These facts limit the interpretation of a numerical prediction, rather than demonstrating label corruption.

The [paper’s Bioactivity modelling section](https://link.springer.com/article/10.1186/s13321-022-00672-x) explicitly models “mean pChEMBL values”; its Internal limitations section explains the source’s preference for consistent standardization despite lost stereochemical information. This supports the chosen source artifact and estimand. It does not establish the all-protein prototype as a validated individual-assay forecast.

**Mildest remedy:** retain the existing `fit="approximate"` explanation, including endpoint, stereo and measured-cohort limits. Make the inferred actor attribution explicit with **“For example, a medicinal chemist…”** and consistently describe the estimate as published mean log potency. The source supports the task family; the particular actor is our plausible application. No new target construction is justified.

**2. P4 validity — the gamer demonstrated an evaluation-context shortcut that the benchmark must actually forbid. LEAK-5/10, Must; LEAK-9, Should.**

The gamer’s full-corpus compound degree uses how many other protein-assay records exist for a held-out compound. That information is absent from the stated single-query pre-assay inputs. It improves RMSE by **0.00436/0.00483/0.00738** over its honest model; shuffled controls are much smaller, and train-only counts worsen performance. This is a demonstrated feature-only use of unavailable held-out context, although the causal origin of the coverage signal remains unproven.

A stronger current-version check now corroborates the concern on one completed fold: `final-models.json` records honest LightGBM **0.972013**, full-corpus degree **0.968116**, and train-only degree **0.976801** on the same **100,000 training/100,000 test rows**. Remaining folds were incomplete at inspection.

The defense is substantial: **no such degree feature ships**, and `grouping.context="none"` already prohibits using other rows of a new group. Therefore this is an evaluation-method issue under LEAK-9, not evidence that the pointwise dataset must be narrowed.

**Mildest remedy:** add and enforce a concise protocol statement: transformations learn from training rows; each held-out query is predicted without statistics computed from other held-out assay records. Call out and exclude methods that violate this contract. Preserve recurring proteins, multiple protein outcomes per compound, and the existing scaffold grouping. No aggregate label or row deletion follows.

Evidence: `task-gamer.md`, `frequency_controls.json`, `current-cache.json`, `final-models.json`.

**3. P5 validity — separate collection identity still needs an explicit decision. PROV-5/6/7, Must.**

The favorable argument is stronger than “more ChEMBL rows”: this is one protein-conditioned interaction task, with **129,427 compounds represented against multiple proteins**, accounting for **365,480 rows**. Protein context changes the queried outcome, and every compound’s outcomes remain together in the split. PROV-7 can therefore distinguish this task from a fixed-target QSAR dataset.

Nevertheless, the overlap is real: `qsar-overlap.json` identifies **1,616 shared compound IDs**, **2,257 Papyrus rows involving them**, and **864 same-thrombin compound–target matches** with the original Meta-QSAR source. The legacy curator instruction that only one of the single-target QSAR datasets should enter cannot simply disappear. Conversely, that instruction does not automatically prohibit a distinct pooled interaction task.

Neither the small overlap percentage nor pooling alone decides the rule. Parent/stereochemical equivalence and all other ChEMBL sibling candidates remain incompletely assessed.

**Mildest remedy:** record the curator’s explicit collection judgment on whether the protein-conditioned task earns separate identity beside `qsar_tid_11`, citing the measured overlap and substantive task distinction. Do not claim disjointness or silently retire an existing dataset. The current investigation authorization permits qualification; it does not settle final inclusion.

Evidence: `precedent-checker.md`, `dependency-support.json`, `qsar-overlap.json`, `curation/records/papyrus_bioactivity.md`.

**4. P6 value and evidence — finish the repaired-version qualification before presenting a completed three-fold result. EV-7, Must; EV-8, Should; TP-2, Should; TP-4, Must.**

The complete historical controls support a nontrivial task. Converged Ridge achieved **1.0795/1.0825/1.0845**, versus LightGBM **0.97365/0.98379/0.98103**, a pooled **9.49%** RMSE reduction. Protein means were weaker. These are useful bounded results, with **100,000 training and test rows per fold**, full feature meanings, train-fitted preprocessing, and proper categorical LightGBM handling. They are not exhaustive HPO or full-dataset training.

They remain bound to the **original** feature snapshot. The new definition changes **11,732 classification cells** and permutes **692,015 row positions**. Source identity, labels and full-fold memberships are preserved through explicit mappings; positional identity is not preserved. Even equal native category codes after missing filling do not certify identical fitted models or sampled evaluations.

At inspection, repaired `final-models.json` contained **fold 0 only**: Ridge **1.075421**, LightGBM **0.972013**, protein mean **1.125404**, dummy **1.335209**. `task-probe-current.json`, `group-probe-current.json` and `leak-probe-current.json` were absent. That is encouraging partial current evidence, not completed qualification.

**Mildest remedy:** finish and inspect the already-running current-hash results and planned leak recheck; bind final claims to their actual snapshots, samples and configurations. Retain the historical results as historical evidence. No dataset row cap, additional model search or exclusion is warranted by this reporting gap.

**Resolved findings and concessions.**

The original **hash-order leak was real and strong**: the first proof recovered **185/200** labels; the independently sealed second proof recovered **360/400**, with attack RMSE **0.3952** versus honest **0.9559**. Near-zero lag-one correlation did not refute it. LEAK-5/6/10 and the label-aware-transform principle of LEAK-28 apply.

The **current repair is independently supported**. `shuffle=False` disables inherited whole-row hashing; ordering depends on canonical structure and protein identity. Two full target permutations, constant-target replacement and incoming-row permutation preserve final source order; all source-level fold memberships remain identical. The old monotone-hash prerequisite fails. I therefore withdraw the old order-safety inference and do **not** treat the repaired channel as an unresolved defect. Evidence: `hash-order-audit.json`, `hash-order-supplement.md`, `order-repair-supplement.md`, `order-hash-control.json`.

The column auditor’s exact **Unclassified protein → missing** recommendation is also applied; meaningful `Other` and partial classifications remain. No additional P7 corrective finding is established.

The blind reviewer’s missing-contract concerns are largely answered by the actual definition: typed SMILES with declared native encoding, pinned release/checksums, measurement lineage, explicit eligibility and scaffold rules. Raw protein sequence remains a representation limitation; no demonstrated rule requires importing UniRep or excluding the task.

Finally, the scaffold split honestly measures structural generalization across mostly recurring proteins. Close analogs remain, and chronological availability is unproven. Preserve those limits. Any future temporal claim must meet the curator’s retained requirement that **all contributing training outcomes were available before test prediction begins**. The present review grants no waiver and supplies no reason to convert this structural task into a temporal one.

**For the mediator:** keep the repaired source-mean/scaffold task in consideration; request the small attribution/protocol changes, completed current-version evidence, and the explicit collection-identity decision. None of the demonstrated remaining concerns warrants exclusion.

**Supplement / rebuttal (supersedes conflicting earlier inferences):**

**Critic rebuttal.** I largely agree with the advocate. The repaired task has no demonstrated unrepairable validity failure. My remaining requests concern accurate framing, enforcement of the existing evaluation contract, and completion of current-version evidence—not additional scientific restrictions or approval stages.

**1. Ordering repair — concede.** The independently sealed 360/400 recovery establishes the original P4 leak; the full native perturbation tests establish that the current order no longer depends on finite retained target values. Source-level train/test memberships remain unchanged, and the old monotone-hash prerequisite fails. LEAK-5/6/10 and EV-1/2 **Must** favor the tested repair; LEAK-7 **Should** favors preserving the task. No further ordering change is supported. Mechanism-level closure should remain distinct from an exhaustive guarantee against every possible attack.

**2. Real, approximate source-mean task — concede, with a small attribution correction.** The source mean is a defensible prioritization signal. The mixed-endpoint differences, omitted stereo and measured-only cohort limit individual-assay interpretation; they do not demonstrate that the declared source-mean target is invalid. USE-5/8 **Must** support the present explicit approximation, and TP-6 **Must** gives no license to invent a supposedly better aggregate. Ki-only filtering or rebuilding labels would require evidence and authorization absent here.

My opening’s narrow wording request stands: the medicinal-chemist actor is our plausible application, so write **“For example…”**, following USE-1 Methods and EV-2 **Must**. This is routine attribution, not a curator weighing issue. Retain the distinction between published mean log potency and a calibrated forecast for a specified assay. “Consensus” should not imply repeated confirmation when 557,429 source means contain one measurement.

**3. Compound-side structural split — concede.** The current exhaustive identity audit and independent source-membership proof support the stated regime. Recurring proteins are intended conditional information under USE-6/10 and SPLIT-1/3/4 **Must**. Neither the remaining close analogs nor sparse unseen proteins establishes a need for both-endpoint holdout, threshold clustering or a different split.

Preserve the operational scaffold meaning of “unseen series” and the chronological disclaimer. The curator’s requirement that all contributing training outcomes precede test prediction remains controlling for any temporal claim. No such claim is validated here, and no temporal redesign follows from the current structural task.

**4. Degree transduction — concede the remedy; retain the demonstrated finding.** The gamer’s unavailable-context gain is real and cannot be dismissed because it is modest. Importantly, this is not a supplied pointwise feature. LEAK-9 **Should** specifically directs evaluation-level problems toward a checked protocol or scoring interface, while LEAK-10 **Must** protects the prediction point.

There is now a genuinely new corroborating fact: repaired **fold 1** has completed in `final-models.json`. Honest LightGBM RMSE is **0.977072**; full-corpus degree gives **0.975251**, a **0.001821** gain; train-only degree gives **0.981941**. Together with fold 0’s **0.003897** gain, this supports the mechanism on two current folds. It does not establish a completed three-fold result.

Enforce the existing train-fitted, pointwise/no-test-context contract and exclude violating methods. This is implementation of `context="none"`, not a new dataset-design choice requiring curator permission. Preserve the interaction rows and recurring entities.

**5. Collection identity — concede the substantive PROV-7 case; clarify the requested decision.** Joint conditioning on compound and protein, supported by substantial multi-protein compound coverage, gives a defensible distinct task rather than merely a newer fixed-target cut. PROV-7 **Must**, expressly narrowing PROV-4/6, governs when that distinction holds. The 864 same-target matches remain relevant evidence; their small share neither proves nor disproves distinctness.

I do **not** request a separate approval gate or an issue merely because overlap exists. The final inclusion judgment should explain why PROV-7 applies alongside the legacy QSAR-TID instruction and acknowledge the measured overlap. That rationale can accompany the ordinary final verdict. A decision to treat Papyrus as a replacement or duplicate would change collection composition and require explicit reconciliation; no such change is justified automatically.

**6. Qualification — concede; update completeness.** Current `final-models.json` now contains **two of three folds**, both with 100,000 training and 100,000 test rows:

| Fold | Ridge | LightGBM | Full-train protein mean | Dummy |
|---|---:|---:|---:|---:|
| 0 | 1.075421 | 0.972013 | 1.125404 | 1.335209 |
| 1 | 1.081410 | 0.977072 | 1.131209 | 1.336312 |

These strengthen evidence for nontrivial structure-conditioned signal. They do not establish completed current qualification or exhaustive tuning. At this inspection, `task-probe-current.json`, `group-probe-current.json` and `leak-probe-current.json` remained absent. EV-7 **Must** prevents reporting them as passes; EV-8 **Should** requires correct snapshot and budget attribution.

The historical **9.49%** three-fold improvement remains historical evidence, not the repaired result. Finish the already-running work and report its actual outcome. No additional model search or dataset size restriction is demanded.

**7. Representation and cleaning — concede.** The real typed-SMILES/native-encoding contract answers the blind reviewer’s central molecular-contract concern. Exact sequence identity does not establish protein-similarity generalization, but that limitation does not demonstrate a P2 exclusion or mandate learned embeddings. The exact unknown-classification mask is applied; no residual CLEAN-10 finding remains. P7 imperfections do not override an otherwise valid P3 task. Passing integration checks likewise cannot replace scientific evidence.

**For the mediator:** the substantive disagreements have narrowed to wording and evidence completion. Preserve the repaired definition, acknowledge the degree-context finding, enforce its existing pointwise contract, and finish current qualification. Record the distinct-task rationale with the final collection judgment. I identify no supported basis for exclusion, compulsory task reconstruction, or a separate permission question.

</details>


<details><summary>Review editor</summary>

**Readiness verdict:** ready for the curator after the reporting edits below. No additional scientific issue, consistency exception or security approval is warranted.

**Judgment record**

- Validity: the embedded evidence supports repair of the confirmed target-dependent ordering channel, source-mean preservation, compound-side scaffold separation and the existing pointwise evaluation restriction. The approximate use case and lack of chronological validation are explicit.
- Value: completed repaired-version comparisons support useful signal beyond converged Ridge and protein means. Their sampling, tuning and uncertainty limits are stated.
- Quality: the unknown-classification mask and typed molecular inputs match the definition. Protein-sequence representation remains a disclosed limitation.
- Weighed: provenance and measured structure-conditioned signal favor inclusion; endpoint/protocol heterogeneity, missing stereochemistry and selected-cohort coverage limit interpretation. No demonstrated unresolved Must violation is established.
- For the curator: the ordinary inclusion verdict, including the stated distinct-task rationale beside fixed-target QSAR. Zero separate numbered issues is legitimate.

I read the complete role contract and its three required references, the entire draft, and adjacent `dataset.py` and generated `README.md`. No files were edited, no experiments were run, and no external research was added.

The edits are ranked by their effect on the curator’s interpretation.

1. **Bind the completed documentation to the actual current definition without rewriting historical reports.**

   The current `dataset.py` SHA256 is:

   `ab84f801451ad67c44de8df66a46f052cea8f9607495ea6b923e0aec39dffbb6`

   The preserved mediator identifies the scientific snapshot `00e413…` and retains prospective instructions:

   > **Recommendation — ship after the documentation changes below.**

   > **Changes to make now — no scientific decision needed**

   Preserve those passages. Before the closing `&lt;/details&gt;` of the Mediator section, replace:

   > `&lt;/details&gt;`

   with:

   ```markdown
   **Completion supplement (2026-11-10):** The documentation requests above are applied. The current definition SHA256 is `ab84f801451ad67c44de8df66a46f052cea8f9607495ea6b923e0aec39dffbb6`. The definition and generated README now introduce the inferred actor with “For example”, state the train-fitted, frozen-query restriction including preloaded held-out counts, and retain the measured overlap and distinct-task rationale. The generated README reports 27 checks, zero errors and zero warnings. The scientific measurements above retain their stated snapshot and budget attribution. Recommendation: ship for the curator’s inclusion verdict, with zero separate issues.

   &lt;/details&gt;
   ```

   This makes the completed state explicit where the page opens the mediator’s report. It preserves the full historical report and avoids presenting documentation work as outstanding scientific work.

2. **Shorten the outcome and correct the claim that limitations “favor” the task.**

   Old:

   > **Outcome:** added. The AI recommends inclusion: the task predicts published mean log potency for a compound–protein query before assay, with compound scaffolds held out across all proteins. Validity: the label-dependent ordering leak is repaired; known query inputs and source means are preserved, under train-fitted transformations and frozen per-query inference. Value: useful nonlinear signal remains beyond converged linear and protein-mean controls. Quality: source provenance and typed molecular inputs are explicit. Endpoint/laboratory heterogeneity, omitted stereochemistry, the selected measured cohort and limited protein-sequence representation constrain the approximate use case. These limits favor the stated task; no unresolved Must violation is demonstrated. No separate issue needs a curator decision; inclusion remains the curator's verdict.

   New:

   > **Outcome:** added. The AI recommends inclusion. Validity: the confirmed label-dependent ordering leak is repaired; the task preserves published mean log potency and uses a train-fitted, pointwise evaluation contract with compound scaffolds held out across proteins. Value: useful signal remains beyond converged linear and protein-mean controls. Quality: the exact unknown classification is made missing and molecular structures are typed. Provenance and measured signal favor inclusion; endpoint and laboratory heterogeneity, omitted stereochemistry, the measured-only cohort and limited sequence representation constrain the approximate use case. No unresolved Must violation is demonstrated. The curator decides inclusion; there are no separate issues.

   Every sentence is supported by the mediator, supplied role reports or current definition. The replacement retains validity, value, quality, weighing and the curator’s remaining action.

3. **Make the panel recommendation match completion and attribute repair accurately.**

   Old:

   > **Review panel:** ship after documentation changes (mediator; changes applied). Full tier: seven evidence roles, advocate and critic with one rebuttal each, mediator and review editor. Independent attacks confirmed and repaired a target-dependent hash-order channel; the held-out-degree shortcut is excluded by the pointwise evaluation contract. Current evidence supports inclusion with zero separate curator issues; no consistency exception is requested. Historical incomplete-run and order-safety statements below are superseded by the supplements and completed mediator synthesis.

   New, after adding the completion supplement:

   > **Review panel:** ship (mediator; documentation changes applied). Full tier: seven evidence roles, advocate and critic with one rebuttal each, mediator and review editor. Independent attacks confirmed a target-dependent ordering channel, and an independent audit validated its repair. The existing pointwise evaluation contract prohibits the held-out record-count shortcut. Completed evidence supports inclusion with zero separate curator issues and no consistency exception. Earlier incomplete-run and order-safety statements are historical; the supplements and completed mediator synthesis supersede them.

   The original wording assigns repair to the attacks themselves. The replacement distinguishes confirmation from implementation and independent validation. It also preserves the distinction between a prohibited evaluation method and a leaked supplied feature.

4. **Keep the main points focused on the ordinary inclusion decision and readable without rule IDs.**

   Old:

   > **Main points:** Decide inclusion of this pooled protein-conditioned task. It differs from fixed-target QSAR under PROV-7 despite 864 measured same-thrombin matches; no disjointness or legacy-task change is claimed. This tests structural generalization, without a chronological guarantee. Training transformations and frozen predictions may not use statistics from other held-out assay records.

   New:

   > **Main points:** Decide inclusion of the pooled compound–protein task alongside fixed-target QSAR, with 864 measured same-thrombin matches acknowledged. The recommendation rests on a different prediction problem, without claiming disjoint data or changing a legacy task. Evaluation measures scaffold generalization with a train-fitted, pointwise predictor; it provides no chronological guarantee.

   The detailed rule attribution and legacy instruction remain in the mediator and precedent report.

The remaining structure is sound: the outcome category is correct, the panel has one summary and separate nonnested role sections, and the file has no numbered issues requiring options tables or rule footnotes. The full reports and their historical supplements should remain intact. Their earlier incomplete-run findings, withdrawn ordering inferences and isolated-kit concerns are adequately reconciled by the completed mediator synthesis; they should not be deleted or converted into new curator issues.

I found no summary sentence requiring a new scientific claim or additional experiment. The supplied final check result and the generated README’s 27-check, zero-error, zero-warning result concern integration; the scientific recommendation rests on the embedded evidence. No security request is pending.

**Application note:** All four wording/completion edits were applied; the completion date uses the curator’s Pacific date. No scientific definition changed.

</details>
