---
unique_name: raman_ecoli_fermentation
name: E. coli Fermentation
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 2
decision_markers: []
tags:
- AI-Filled (Verify)
- Multi-target
- Many features
- Non-IID (Grouped)
- Spectral Data
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Entities: Recur'
- Experimental Results
collections:
- RamanBench
original_source: Other
year: '2025'
collection_period: Unknown
required_split:
- Grouped (NON-IID)
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1002/bit.70006
- https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation
- https://arxiv.org/abs/2605.02003
- https://git.tu-berlin.de/bvt-htbd/kiwi/tf3/raman-kiwi-experiments
v2_path: datasets/_dev/tabarena-v0pt2/raman_ecoli_fermentation/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

CC (2026-12-01, Andrej): Review issue 4 `change` C, applied: the group is the cultivation. The 24 are rebuilt in
`_clean` from the published order of each file, by the fed-batch trajectory (a new run is the first sample whose
glucose rises back to a fresh-medium level), and the definition stops the build unless they come out nine, seven and
eight per file, which is the division the paper states. The task now ships 20 repeats of three folds over them, eight
cultivations per test fold, 60 distinct training sides where the released files gave three. Two of the four accepted
warnings cleared; the released file leaves the inputs, since the cultivation id names it. One caveat worth your eye:
the "spectral seam at the block boundaries" that the panel offered as the target-independent check does not
reproduce on any of four scalings (0.65x to 2.09x, not the claimed 13x), and it never squared with the panel's own
finding that the cultivation is invisible to a clustering of the spectra. The recovery stands on the reference values
and the paper's counts instead, and the definition says so.
CC (2026-12-01, Andrej): the full review panel ran, after the fact, on the three definitions that ship. On this one its finding is that the 24 cultivations are recoverable from the published row order, which the definition denied, so issue 2 was decided on a false premise and is reopened as issue 4. Made without a decision: eight factual corrections (the groups are 9/7/8, the time fact becomes `Time: Within Entity`, the provenance rests on the normalisation and not the axis, six rows is three samples, the floor rests on the analyser kit's 0.020 g/L limit and not on a gap, the dummy for MAE is the median at 1.0433 so the gain is 69%, the tiny-table citation is TP-5); the four accepted warnings rewritten on facts that hold; a `splits_comment` saying that the 20 repeats of three folds score three distinct training sides and no more; the preprocessed numbers in the notes (a ridge reaches MAE 0.276, the paper's own 0.27, where the record carried 0.3202 on raw columns); the lookup into the public release named with its 33%; the twin-averaging gain and the two detector bands named. Nothing blocks the dataset; issue 4 is the one decision for you.
CC (2026-11-27, Andrej): verdict `ship`, with the metric and the split marked `ok`: MAE as the paper reports it, and the source's own three random groups of eight cultivations as the split. The record is `Yes` and nothing is open.
CC (2026-11-27, Andrej): Review issues 1, 2 and 3 all `ok`, so nothing is open. Glucose ships with its floor; the three group warnings and the dominant-value warning are accepted in `dataset.py` with the group probe's numbers; the Hugging Face release is confirmed as the data.
CC (2026-11-27, Andrej): Review issue 1 stays open, with the question answered. The benchmark makes one task per target and runs both of this release's: glucose (TabPFN v2 at R2 0.971) and acetate (0.491), so the shipped target is its first and its stronger one. The `Multi-target` tag stays on the record although the folder ships one target, to keep the second visible until the benchmark can take a two-target regression.

**Assessment (AI, 2026-12-01):** review panel (full): ship after changes, made; one question goes to you. The panel's own finding is that the cultivation ships after all, in the row order, so the split has a finer honest key than the one the definition argued was the only one available (issue 4). Settled inside the panel: the scored unit is the source's own, the two detector bands stay because they vary, and both hold-out ladders were withdrawn as rankings, leaving the near-twin fact, which is the application rather than a defect.

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 2: at-line Raman spectra of cell-free supernatant from 24 high-throughput E. coli fed-batch cultivations with analyzer reference values, built to feed glucose and acetate predictions into the feeding control; the open points are the spectra (SEL-15) and the cultivation id, which does not ship.
- Source: Lange, Seidel, Altmann, Stors, Kemmer, Cai, Born, Neubauer and Cruz Bournazou, "A Setup for Automatic Raman Measurements in High-Throughput Experimentation", Biotechnology and Bioengineering 122(10):2751-2769, online 2025-07-11 (https://doi.org/10.1002/bit.70006, CC BY 4.0, PMC12417782), with the data in the paper's repository "Raman Kiwi Experiments" (https://git.tu-berlin.de/bvt-htbd/kiwi/tf3/raman-kiwi-experiments, public, created 2025-04-09, named in the Data Availability Statement), so 2025. As published: folders `train/`, `val/`, `test/` with one `data.csv` each (the test file: 122 rows, 838 spectral columns from 300.78 cm-1, then `Glucose`, `Acetate`; header read by a range request). The Hugging Face copy chlange/RamanSpectraEcoliFermentation (created 2025-10-07, CC BY 4.0) has 379 rows (139/118/122) x 1,870 bins (391-3385 cm-1) + 2 targets, glucose missing in 6 rows. "We measured Raman spectra in 24 E. coli fermentations"; samples about hourly over a 4 h batch and a 4 h glucose-limited feed phase, two 10 s spectra per sample; reference glucose and acetate by a Cedex Bio HT analyzer.
- Use case: in a high-throughput bioprocess facility the platform predicts glucose and acetate for each at-line sample, and "the predictions are written to the database to allow other models to use them for adjusting feeding strategies" (Sec. 2.3); fit direct. Regime grouped by cultivation: "we divided the experiments into three groups at random" of 8 cultivations for training, validation and test (Sec. 2.6.4), and the three folders are those groups, so three folds over whole cultivations can be built exactly from the source (SPLIT-19, SPLIT-24); the two spectra of a sample share their target values.
- Siblings and duplicates: no duplicate (grep for the DOI and the HF id). Same platform and lab: `raman_ecoli_metabolites` (pipetted mixtures), `raman_bioprocess_analytes_anton_532` (the eight-instrument set the paper adds to its training data), `raman_bioprocess_substrates`. The same task on other runs: `raman_kaiser_ecoli_fermentation` (Kögler 2018, 14 samples of one run), `raman_yeast_fermentation` (screened `TBD -> 2nd Tier`, 2), `raman_ralstonia_fermentations`. External collections: RamanBench (arXiv 2605.02003, A.18.2 and Table 36, an existing dataset [97]).
- Better data: a candidate of the benchmark RamanBench; no new search (run brief).
- Papers and pages: the paper (a 1-D CNN tuned by Bayesian optimisation with Hyperband, 2,261 extra spectra from eight spectrometers in training; Sec. 2.6, 3.3); the HF card; RamanBench A.18.2.
- Metric: `mae` per analyte: "the mean absolute error of 0.27 g L-1 for glucose and 0.06 g L-1 for the acetate predictions" (Sec. 3.3) is the one error the paper reports on its test cultivations, so the source's metric (MET-5), on glucose or per target; inputs none.
- Risks for /add-dataset: no cultivation id in either copy: build the folds from the source's three groups (SPLIT-19) or ask the authors for the run ids (SPLIT-25 if neither works); the two copies differ in their spectral axis (838 columns from 300.78 cm-1 against 1,870 from 391 cm-1): take the repository's files and check which is raw (PROV-8, PROV-13); two targets: glucose, or both declared (CLEAN-18); raw spectral bins (SEL-15, weighed against), though calibrating on spectra is exactly the use case.
- Priority: gap 0 (regression, grouped not thin; domain unset), use case + (the source names the feeding decision), source + (paper, repository and card by the authors), shape 0 (about 190 samples in 24 cultivations, one feature type), risk - (no cultivation id, spectral bins).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the benchmark RamanBench (https://arxiv.org/abs/2605.02003).
- as published: 379 spectra x 1,870 wavenumber features; 2 target(s) (raman-data id: ecoli_fermentation); target: glucose, acetate concentrations (2 targets).
- Why: Predict glucose and acetate in E. coli fed-batch supernatant from at-line Raman spectra
- Notes: Raw Raman spectral bins (1,870 wavenumber points, 391-3385 cm-1) as features; SEL-15 judges such signals case by case. Multi-target. HF mirror: https://huggingface.co/datasets/HTW-KI-Werkstatt/RamanBench/tree/main/ecoli_fermentation

## Review

**Outcome:** added. Lange et al. (2025): glucose in a fed-batch E. coli culture from an at-line Raman spectrum of its supernatant, the reading the facility's feeding strategy acts on. 373 spectra of 187 samples from 24 cultivations, held out as whole cultivations recovered from the published row order (issue 4). `dataset check` gives 0 errors; two warnings are accepted with their reasons (eight test cultivations per fold, half the target at the analyser's floor). The probes find no exact copy across the split and the task probe raises no flag: a selected linear model on the raw bands scores MAE 0.336 against the median dummy's 1.046, better on every probed split, a ridge on preprocessed bands 0.256, and the hour of the run alone, which the facility knows, 0.24 to 0.26.
Validity: USE-1, USE-5 hold, the paper's own feeding decision. USE-8: the fit reads direct although the definition names a gap (issue 6). LEAK-10 holds, the spectrum is the only input; LEAK-30, the lookup into the public release is kept with a note. SPLIT-24 applied: the 24 cultivations, confirmed by the paper's repository, which stores the same spectra in sampling rounds of 18, 14 and 16 rows. PROV-8 decided which copy is the data.
Value: real signal, and real across cultivations: holding one out costs 0.023 of R2 against a random split, and across held-out cultivations ridge reaches 0.778 (baseline 0). The spectrum reads glucose beyond the clock: MAE 0.295 against the hour's 0.694 on rows more than 0.3 g/L off the hour's mean. What the hold-out does not test: 82.1% of held-out runs keep a run of the same setup in training.
Quality: the spectrum ships as published, state `raw`; two detector artefacts ship as ordinary bands, named in the notes.
Splits: 20 repeats of three folds over the 24 cultivations, eight held out per fold, 60 distinct training sides.
Weighed: source + (paper, the authors' release), use case + (the feeding decision is named), gap + (the only bioprocess Raman regression in the working copy), shape - (373 rows, 24 cultivations), risk - (half the target on its floor; probably one campaign).
For the curator: the metric's origin (issue 5), the fit (issue 6) and the agreed text corrections (issue 7).

**Main points:** Issues 1 to 4 are settled; issue 4 put the split on the 24 recovered cultivations, which is what ships. Second round (2026-12-11, for Lennart): issues 5 to 7 (the metric's origin, the fit `direct` to `approximate`, the agreed corrections).

**Record judgment:** valid. The screening said 379 spectra, 24 cultivations and two targets, and the data confirms
each; its fourth point, that no cultivation id ships, is true of the columns but not of the row order, which is issue
4. Its open point, which copy to read, is settled in issue 3.

**Issues for Andrej and Lennart:**

1. **Glucose, acetate, or both, when half the glucose values are the analyser's floor?**

   * **Problem:**
     - 192 of the 373 glucose values are exactly 0.0, which is 51.5%, spread evenly over the three groups (49.1%, 50.8%, 54.0%).
     - Above the floor the values rise in steps of 0.0279, 0.0381, 0.0081, 0.0360 and 0.0174 g/L, a tail and not a gap, so the floor is argued from the method and not from the shape of the values.
     - The paper states no limit of quantification, but the glucose kit it names (Cedex Bio HT, GLC3B) has a lower limit of 0.020 g/L on its method sheet and no release value falls between 0 and that, and a glucose-limited fed-batch spends half its samples at the floor by design[^e1].
   * **Effect on the task:** a regression whose target is at its floor half the time is partly a classification, "has the culture run out of glucose yet", and the error measure rewards getting the floor right over reading the concentration. Acetate has 2 zeros in 373 rows and runs to 1.592 g/L, so it is the continuous reference of the same samples.
   * **Experiments:** on the shipped splits a selected linear model reaches MAE 0.3202 against the median dummy's 1.0433, beating it on 30 of 30 probed splits; the paper reports MAE 0.27 for glucose and 0.06 for acetate on its own test cultivations. The bands the single-feature probe picks sit at 2877 to 2934 cm-1, the C-H stretch region, on 30 of 30 splits. **Corrected by the review panel (2026-12-01):** this bullet and the two problem bullets above carried the mean predictor's 1.1903 as the dummy, where MAE's is the median, and argued the floor from a gap in the values that is not there. Both are rebuilt above on facts that hold; the decision does not rest on either.
   * **Consistency:** the records treat a censored target case by case rather than by a rule; nothing here has a precedent that decides it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Glucose (implemented) | one target, 373 rows | the quantity the feeding strategy acts on, and the source's first reported number; the floor is a real state of the culture | half the target is one value, so part of the score is a detection problem |
     | B | Acetate instead | one target, 373 rows | continuous over its whole range, so the score reads concentration throughout | not the quantity the feeding decision acts on; the paper's smaller number |
     | C | Both, as a multi-target | two targets on the same rows | keeps the use case and the continuous reference | a multi-target task is rarer in the benchmark and the metric must say which target it averages |

   * **Recommendation:** C if the benchmark takes a two-target regression, otherwise A with the floor named in the notes, as it is. The use case is glucose, and dropping it to escape a censored target would ship a task the source does not have. **Decision:** A, B or C?

   **Andrej (2026-11-27, discuss):** "We currently don't have multi-target in the benchmark, but you could add
   the appropriate tag for that. What target did RamanBench use?"

   **Answer (AI, 2026-11-27):** both, and glucose first. The benchmark does not choose between the targets of a release: it makes one prediction
   task per target, 163 of them over its 53 regression datasets, and this dataset gives it two. Its own table reports
   "E. Coli Fermentation - Glucose" with TabPFN v2 at R2 0.971 and "- Acetate" with the same model at 0.491. So the
   target we ship is its first one, and the one it reads best; acetate is the weaker of the two there, which is an
   argument against option B that was not in the table above.

   The tag is already on this record: it carries `Multi-target` from the screening, and it stays, by your decision,
   although the folder ships one target and the rule would otherwise strip it[^e18]. That keeps the second target
   visible for a round where the benchmark can take one. The floor is a separate matter and earns no tag: the
   two-regime marker is for a lowest value independent of the rest of the distribution, and a reporting floor was
   ruled out as a second regime when the tag was written.

   **Resolved (2026-11-27, Andrej):** `ok`, A as implemented: glucose ships, with the floor named in the notes and
   now in the accepted warnings. The `Multi-target` tag stays on the record so the second target is not lost.


   **Notes for the AI:** on B, `target = "acetate_g_per_l"`, keep acetate in `_clean` and drop glucose, rewrite `task_summary` and the first notes bullet, re-run the checks and the probes. On C, declare both and say in `metric` which target the score averages.

   [^e1]: **CLEAN-11**: a value that is unusual but not shown impossible stays; the zeros are the analyser's floor, a real state of the culture, not missing data.
   [^e18]: **CLEAN-18**: a release with several targets ships one and names the rest; the tag goes when the dataset predicts one target.

2. **Accept three groups, on the group probe's evidence?**

   * **Problem:**
     - The split has three groups, so a test fold holds one, and the largest holds 37% of the rows.
     - No cultivation id ships in either copy, so 24 cultivations cannot be the groups; the file a sample comes from is the finest cut the release allows.
     - The check raises `task_group_count_low`, `groups_test_groups_few` and `groups_largest_share_high`, each a consequence of that.
   * **Effect on the task:** scores rest on three held-out sets rather than 24, so the standard error across folds understates how much a new cultivation could differ.
   * **Experiments:** holding a group out costs little: LightGBM scores R2 0.696 (SE 0.040) grouped against 0.738 (SE 0.069) on a random split, a gap of 0.042 over 3 repeats of 3 folds. Across held-out groups ridge reaches 0.780, LightGBM 0.696 and a 5-nearest-neighbour 0.585, against a baseline of 0, so the signal is not a property of one group.
   * **Consistency:** heart_disease ships with three hospitals as groups on the same reasoning, and micro_mass and sarcoma were kept at few units per class inside large folds.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept the three warnings with the probe's reason (implemented) | the reasons go into `accepted_check_warnings` | the signal across groups is measured and real; three hospitals carry heart_disease | three is few, and one group carries 37% of the rows |
     | B | Ask the authors for the cultivation ids | the split waits for 24 groups | the honest split the data was collected for | an open ask with no date; the record stays `TBD` |

   * **Recommendation:** A, and B as a note worth sending anyway. **Decision:** A or B?

   **Resolved (2026-11-27, Andrej):** `ok`, A as implemented: the three warnings are accepted in `dataset.py`,
   each with the group probe's numbers. The ask to the authors for the cultivation ids is worth sending and does
   not hold the record.

   **Notes for the AI:** on A, add `accepted_check_warnings` for `task_group_count_low`, `groups_test_groups_few` and `groups_largest_share_high`, each citing the group probe's numbers; re-run `dataset check`.

3. **Confirm that the release, not the paper's repository, is the data.**

   * **Problem:**
     - The paper's repository and the authors' release hold the same validation and test samples but differ in the training file and the axis.
     - The repository's training file has 2,400 rows against the release's 139, and its axis is 838 bands from 300.78 to 1,941.12 cm-1 against 1,870 from 390.63 to 3,384.7.
     - The difference of 2,261 rows is exactly the extra spectra from eight spectrometers the paper adds to its training set, which our records carry as their own dataset.
   * **Effect on the task:** reading the repository file would train the task on another dataset's spectra without saying so and would put every spectrum on a grid shared across instruments rather than the one the fermentation was measured on.
   * **Experiments:** the two copies' validation and test targets are the same multisets, row order aside (118 and 122 rows); the training counts are 2,400 against 139, and 2,400 - 139 = 2,261.
   * **Consistency:** the provenance rule prefers the copy that is the measurement[^e8b]; the same reading sent raman_mlrod to its deposit and raman_adenine_interlaboratory to its study's own table.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | The Hugging Face release (implemented) | the fermentation samples on the measuring instrument's grid | the measurement, and no second dataset mixed in | the training side is 139 rows, as the source measured it |
     | B | The repository file | the paper's training matrix | reproduces the paper's own model exactly | mixes in 2,261 spectra of another record and a cross-instrument grid |

   * **Recommendation:** A. **Decision:** confirm A, or B?

   **Resolved (2026-11-27, Andrej):** `ok`, A confirmed: the Hugging Face release is the data, and the paper's
   repository file stays declared as what it is, the model-training matrix of another record's spectra.

   [^e8b]: **PROV-8**: the copy that is the measurement is the data.

   **Notes for the AI:** on B, read the repository CSVs, declare the eight-instrument spectra as a part source, and say in the notes which record they also belong to.

4. **The 24 cultivations are recoverable from the published row order. Group on them, or keep the three files?**

   * **Problem:**
     - Issue 2 was decided on the premise that no cultivation key ships, which is wrong: the published row order is the acquisition order, and it recovers all 24 cultivations as consecutive blocks, nine in the training file, seven in the validation file and eight in the test file.
     - The blocks are not a guess: the two spectra of a sample are adjacent in all 186 samples that have two, the 187th shipping a single spectrum; each block opens at a fresh-medium glucose maximum and falls to the floor, the shape of a fed-batch run; the spectrum steps 0.0053 at a block boundary against 0.0004 inside a block; and each block's first sample sits on the fresh-medium centroid.
     - The shipped split scores three distinct training sides rather than the 60 the repeat rule asks for at this size[^e33]: three groups, one held out per fold, so the 20 repeats reproduce the same three partitions.
   * **Effect on the task:** with 24 groups a test fold holds about eight cultivations, the repeats draw different training sides, and the standard error means what it usually means. With three, every entrant is scored on the same three partitions and the spread across folds is the spread of three.
   * **Experiments:** the recovery was verified three ways, each independent of the others.

     | Check | What was measured | Result |
     |---|---|---|
     | Replicate adjacency | whether a sample's two spectra are consecutive rows | 186 of 186 pairs |
     | Block counts | blocks per file, against the paper's division | nine, seven and eight; the test file's eight are the paper's eight test cultivations |
     | Boundary step, off the target | the spectrum's step at a block boundary against inside a block | 0.0053 against 0.0004, a factor of 13 |

     Separately, what neither grouping fixes: for 21 of the 24 cultivations the nearest run in another file tracks it hour by hour to a median 0.044 g/L (minimum 0.008, maximum 0.284), below the error an honestly preprocessed model makes, so a held-out run is mostly another run of a setup training already holds.
   * **Consistency:** grouping on a key constructed from the raw file order is what the grouping rule names as an exact construction[^e24]; the source's own split is preferred where it is valid[^e19b], and the two pull opposite ways here. Whether the evidence is certain enough is the curator's call, case by case, by that same rule.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the three files, 20 repeats of 3 folds (implemented) | nothing changes | the source's own division, and the held-out eight are the paper's own test cultivations, so our number is comparable with its 0.27 | three scored partitions, and 20 repeats that re-draw nothing |
     | B | Keep the three files, repeats to 1 | the declared count matches what is scored | honest: 3 splits declared, 3 scored | still three partitions; a task of this size would otherwise get 60 |
     | C | Group on the 24 recovered cultivations, 20 repeats of 3 folds | about eight cultivations per test fold | the honest split the data was collected for, the repeats vary the training side, and the count reaches the repeat target for a task this size | the key is ours, not the source's; the comparison with the paper's 0.27 goes, since its test set is no longer held out whole; one warning stays |

   * **Recommendation:** C. The block recovery is not a similarity cluster or a feature hash but the recording order, checked three ways, and it is what the grouping rule asks for when a true id is missing. B and C are alternatives and must never both be applied: with 24 groups the repeats vary the training side, so the repeat count stays where the rule puts it for this size. **Decision:** A, B or C?

   **Resolved (2026-12-01, Andrej):** `change`, C: the group is the cultivation. The 24 are built in `_clean`
   from the published order of each file and the task ships 20 repeats of three folds over them, eight held out
   per fold, which is the count the repeat rule asks for and 60 distinct training sides where the files gave 3.
   Measured on the new grouping: holding a cultivation out costs 0.023 of R2 against a random split of the same
   rows, across held-out cultivations ridge reaches 0.778 and LightGBM 0.741 against a baseline of 0, and a
   selected linear model reaches MAE 0.336 on 100% of the splits with no probe flag. Two of the four accepted
   warnings cleared with the change; the few-test-groups one is re-accepted on these numbers, since 24 is every
   cultivation the study ran. The released file leaves the inputs with the old key.

   One piece of the evidence this issue cited did not survive the build, and it is the one that was supposed to
   be independent of the target. The claim that "the spectrum steps 0.0053 at a block boundary against 0.0004
   within a block" does not reproduce: measured on four scalings of the shipped bands, the mean step between
   consecutive rows at a boundary against within a block is 0.72x on raw counts, 0.85x at a constant row sum,
   0.65x scaled to a maximum of one and 2.09x after a standard normal variate. That is consistent with the
   panel's other finding, that the cultivation is not recoverable from the spectra at all (clustering index 0.039
   against the 24 runs), and the two claims were never consistent with each other. What the recovery rests on is
   therefore the reference values and the paper: replicate adjacency in all 186 pairs, the fed-batch trajectory,
   and nine, seven and eight blocks per file matching the division the paper states with the test file's eight
   being its own test cultivations. The cut-off is not delicate either, the lowest run start being 2.732 g/L
   against the largest within-run rise of 0.477. The definition says all of this and stops the build if the
   counts ever disagree.

   **Notes for the AI:** on C, build the cultivation from the row order inside each file (a new block at the first sample of a run, by the glucose maximum and the spectrum step), group on it, keep `labels="per_sample"` and `prediction_unit="row"`, rewrite the `grouping.definition`, the split summary, the accepted warnings and `splits_comment`, and re-run `dataset check` and the group probes. Three folds, not leave-one-cultivation-out: a one-run test fold holds 14 to 18 rows against the floor of 33, and the floor's share runs 0.22 to 0.71 per cultivation against 0.49 to 0.54 per file. Two of the three group warnings then clear (24 groups against the floor of 10; the largest group 4.8% of the rows), but `groups_test_groups_few` compares the test groups per fold against a floor of 20, so it fires at 8 and must be re-accepted on the group probe's numbers. On B, set the repeats to 1 and say why in `splits_comment`.

   [^e24]: **SPLIT-24**: group on a true group id, or on one constructed from the data exactly, among them "consecutive blocks of identical person-level answers in the raw file order"; never on a similarity-threshold cluster or a hash of the feature vector, and whether a link holds is the curator's call, case by case, by how certain the evidence is.
   [^e19b]: **SPLIT-19**: the source's own split is preferred where it is valid.
   [^e33]: **SPLIT-33**: an IID or grouped task gets repeated 3-fold cross-validation, with 20 repeats when its training side holds fewer than 500 scored units.

5. **Keep the mean absolute error as the source's metric, or take the RMSE fallback?**

   * **Problem:**
     - The definition declares the mean absolute error (MAE) as the source's metric with no reason written, and the paper reports it as its one error ("the mean absolute error of 0.27 g L-1" for glucose, Sec. 3.3 and the abstract) without naming the criterion it tunes or ranks models by.
     - A paper's metric counts as the source's only when the paper ranks, tunes or selects by it or argues why it fits the decision, and a headline number is not by itself such a choice[^m5-5].
     - Half the glucose values are exactly 0 (the analyser's lower limit), and there MAE and the regression fallback, the root mean squared error (RMSE), rank the same models differently, so the choice moves the leaderboard.
   * **Reopens:** the metric, marked `ok` by Andrej in his ship verdict on 2026-11-27[^a5-5]; no review issue argued it.
   * **Background:** The paper tunes by Bayesian optimisation and Hyperband on its validation set with no named criterion (Sec. 2.6.4) and compares with earlier work as "a similar error rate" with no metric named (Sec. 4.2); the claim audit read the full text. A regression without a source metric falls back to the root mean squared error (RMSE)[^m8-5]. Lennart's latest metric call, astrazeneca_chembl_logd74 (2026-11-30), sent MAE to the fallback, but there no source reported a metric and two later benchmarks each named theirs by convention; here the source paper itself reports MAE as its one error, a case no precedent has decided[^p5-5]. The comparison with the paper's 0.27 went already with issue 4, since the paper's test cultivations are no longer held out together.
   * **Effect on the task:** 51.5% of the target is exactly 0. MAE rewards setting low predictions to 0 far more than RMSE does, and RMSE weighs the large misses of the high-glucose batch phase more, so under MAE a model that is right at the floor wins and under RMSE one that is right early in the run.
   * **Experiments:** untuned models on the first 10 repeats of the shipped splits (30 folds), ranked by each metric, lower is better for both (precedent check). Predicting 0 everywhere scores about the median dummy under MAE, so MAE pays a model for being right at the floor, not one that only predicts the floor (claim audit).

     | Model | MAE | RMSE | Rank by MAE | Rank by RMSE |
     |---|---|---|---|---|
     | ridge, SNV + Savitzky-Golay first derivative, predictions below 0.3 set to 0 | 0.1888 | 0.3275 | 1 | 1 |
     | PLS, 10 components, SNV | 0.1908 | 0.4427 | 2 | 3 |
     | ridge, SNV + Savitzky-Golay first derivative | 0.2576 | 0.3556 | 3 | 2 |
     | ridge, raw counts | 0.3075 | 0.4483 | 4 | 4 |
     | random forest, SNV + first derivative | 0.3419 | 0.4811 | 5 | 5 |
     | 5-nearest-neighbour, SNV + first derivative | 0.4242 | 0.6817 | 6 | 6 |
     | training median | 1.0473 | 1.6644 | 7 | 7 |

     | Measure | Recorded | This round | Source |
     |---|---|---|---|
     | gain from setting low predictions to 0, MAE / RMSE | not measured | 27% / 8% | precedent check |
     | per-fold Kendall tau between the MAE and RMSE rankings, mean / minimum | not measured | 0.841 / 0.429 | precedent check |
     | median dummy MAE | 1.0433 (the released files as folds) | 1.046 (60 shipped splits; the mean dummy 1.191) | claim audit |
     | predicting 0 everywhere, MAE | not measured | about 1.0 | claim audit |

   * **Consistency:** raman_fuel_handheld, in the same PR, took the fallback; raman_adenine_interlaboratory and aquatic_toxicity_lunghini_consensus kept the source's metric on a criterion their papers name, which is absent here; gallstone_disease and astrazeneca_chembl_logd74 took the fallback[^p5-5]. A metric from context (option C) needs a uniform field practice, and Raman calibration mostly reports the RMSE of prediction rather than MAE (precedent check). The weighing rule for a borderline call counts a paper that reports one metric for the source's metric, above one that reports several[^m10-5].
   * **Panel:** For MAE: the devil's advocate, the advocate, the precedent check and the domain practitioner, who would pick MAE on its own as the error in g/L an estimator's input is judged by[^m1-5]; their reason is that the paper reports one error, not several side by side. The critic concedes that setting floor predictions to 0 is good modelling, reads a sole reported error as a headline number, and asks for your call: an exception you sign (A) or the fallback (B), not a reason written without you. The mediator alone recommends the fallback.
   * **Reflection:** the screening read "the one error the paper reports" as a deliberate choice, and Andrej's `ok` (2026-11-27) kept that reading with no reason written; the facts were read right, but no curator weighed the departure from the rule's text.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Source MAE (implemented), the reason written down | MAE stays; an exception line names the fact: the paper's only reported error, for both analytes, in the units of the feeding decision | the source paper's own number; the unit the actor works in | departs from the rule's text, which says a headline number is not by itself a choice |
     | B | RMSE fallback | the regression fallback, with MAE named as the paper's number | follows the rule's text; the same outcome as raman_fuel_handheld and astrazeneca_chembl_logd74; pays less for setting predictions to the floor | not the number the paper reports; neither precedent is a paper with one reported error |
     | C | MAE from context | MAE declared as the obvious metric for the task | keeps MAE | Raman calibration mostly reports the RMSE of prediction, so no uniform MAE practice is shown |
     | D | Amend the rule | a paper whose only reported error is X has chosen X; then as A | settles a class that recurs; astrazeneca_chembl_logd74 stays on the fallback under it | counts a sole reported error as a choice even where the paper never argues it fits the decision |

     Effort: B needs a re-run of the task probe and the MAE figures in the notes restated.
   * **Recommendation:** B, by the rule's text (the mediator; the rest of the panel leans to MAE). No precedent has decided a paper with one reported error, so if you read a sole reported error as a deliberate choice, take D rather than A, since the pattern recurs. **Decision:** A, B, C or D?

   **Notes for the AI:** On A: keep `Metric.source("mae", ...)` and add `definition=`: "Lange et al. 2025 report one error for both analytes, the mean absolute error in g/L (0.27 for glucose, 0.06 for acetate; Sec. 3.3 and the abstract), the units of the feeding decision, and compare with earlier work by it (Sec. 4.2)." Write `**Exception to MET-5 (<date>, Lennart):**` with the same fact into `## Comments` through the store API, and one notes bullet. No rescoring. On B: `metric = Metric.fallback(reason=("Lange et al. 2025 report one error, the mean absolute error (0.27 g/L for glucose, 0.06 for acetate; Sec. 3.3 and the abstract), and tune by Bayesian optimisation and Hyperband on the validation set without naming a criterion (Sec. 2.6.4). A single reported error is not a deliberate choice (MET-5; Lennart, 2026-11-30, astrazeneca_chembl_logd74), so the regression fallback (MET-8); the original is MAE (MET-11). The comparison with the paper's 0.27 went with the cultivation grouping (review issue 4)."))`; re-run `dataset check` and `data-foundry probe task raman_ecoli_fermentation --splits 30`, restate in RMSE the scores the notes give as the task's score (the task-probe bullet, the representation bullet), keep MAE only where a number is compared with the paper's, and regenerate README.md. On C: `Metric.from_context("mae", reason=...)` only with a cited uniform practice of reporting MAE for Raman glucose calibration; none is in hand, so search first. On D: draft the amendment under MET-5 in `metrics.md` for the curator ("a paper whose only reported error is X, for every target it reports, has chosen X; a metric named by convention by a later definer has not"), then apply A citing the amendment in place of the exception line; astrazeneca_chembl_logd74 stays on the fallback under that text.

   [^m5-5]: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice: the paper names it as the criterion it ranks, tunes or selects models by, or argues why it fits the decision; "A headline number in the abstract is not by itself a deliberate choice."
   [^m8-5]: **MET-8** (Should): when the source has no unique metric (MET-5), the fallback is `rmse` for regression.
   [^m1-5]: **MET-1** (Must): the declared metric scores the real task: the decision of the use case, at the unit the actor acts on.
   [^p5-5]: raman_fuel_handheld (fallback: two criteria reported, neither named as deciding); raman_adenine_interlaboratory (RMSEP named as the acceptability criterion: source); aquatic_toxicity_lunghini_consensus (a named model-selection criterion: source; Andrej, 2026-11-26); gallstone_disease (several metrics side by side: fallback); astrazeneca_chembl_logd74 (Lennart, 2026-11-30, issue 9 C, "rmse, the fallback": both later definers name their metric by convention).
   [^m10-5]: **MET-10** (Weigh): factors on a borderline call between the source's metric and the fallback, among them the source's track record: "a competition > a paper that argues its metric > a paper that reports one metric > a paper that reports several".
   [^a5-5]: Andrej, CC 2026-11-27: "verdict `ship`, with the metric and the split marked `ok`: MAE as the paper reports it".

6. **Fit `direct` or `approximate`, now that the cost of the twin runs is measured?**

   * **Problem:**
     - The definition writes the fit (how closely the task mirrors the real use) as direct, though its own `fit_reason` names a gap: most held-out runs have a near-twin in training, a run whose hourly glucose follows it closely, so the hold-out mostly tests another run of a known setup.
     - The paper's procedure trains the model a few days before a run and applies it to that new run (Appendix C, Table C2), while a held-out cultivation here is mostly a parallel replicate of a setup already in training, probably from the same campaign.
     - A stand-in with a known gap, named as such, is written approximate[^u8-6], and this round measured the gap for the first time.
   * **Reopens:** the fit `direct`, written at the screening (AI, 2026-10-31) and shipped with Andrej's ship verdict of 2026-11-27; no review issue argued it.
   * **Background:** A twin is the run whose hourly glucose trajectory is nearest; a setup is a group of runs with the same start glucose and drawdown (about five setups, found from the glucose trajectory, which is the label, so a diagnostic only and never a split key[^s24-6]). Identical starts (three training runs at 3.06 g/L) and a platform described as running "24 parallel experiments" (Kim, Krausch et al., arXiv 2203.07211) point to one campaign; the paper does not say. The cultivation key costs a linear model nothing over a random split of samples (first table).
   * **Effect on the task:** the score tells how well a model reads glucose on another run of a setup it has seen, measured in the same campaign on the same instrument, not on the new run the facility deploys it on; the flexible models gain most from the twins, though no ranking the split audit ran flips. The split cannot change: a key for the setup would be built from the label.
   * **Experiments:** the twin share recorded against this round's, then what losing the twins costs. The split audit held out each of the 20 runs whose setup has siblings and trained on the other setups only, against a random draw of the same number of runs; the devil's advocate held out whole start-glucose levels (an experiment only). MAE, lower is better.

     | Measure | Recorded | This round | Source |
     |---|---|---|---|
     | runs with a near-twin in another file | 21 of 24, median 0.044 g/L | 21 of 24, median 0.041 g/L | devil's advocate, precedent check |
     | held-out runs with a same-setup run in training (480 test runs over the 60 folds) | not measured | 82.1% | split audit |
     | held-out runs with a run within 0.044 g/L in training | not measured | 67.5% | split audit |
     | held-out runs with a twin within 0.1 g/L in training, per fold, mean / minimum | not measured | 84% / 50% | precedent check |
     | folds that hold out a whole multi-run setup | not measured | 3.3% | split audit |
     | ridge MAE, cultivation folds / random samples | not measured | 0.218 / 0.219 | split audit |

     | Model | Cost of losing the twins | 95% interval, MAE | Source |
     |---|---|---|---|
     | ridge, SNV + first derivative, 390-1800 cm-1 | +7.9% | +0.006 to +0.029 | split audit |
     | PLS, 10 components, same input | +1.0% | -0.006 to +0.010 | split audit |
     | LightGBM, raw counts | +11.6% | +0.020 to +0.073 | split audit |
     | ridge, raw counts, start level held out | +13% | not given | devil's advocate |
     | ridge, SNV + first derivative, start level held out | +8% | not given | devil's advocate |
     | ridge, SNV + first derivative, 390-1800 cm-1, start level held out | +10% | not given | devil's advocate |

   * **Consistency:** qsar_oral_toxicity reads approximate with 16.3% of held-out chemicals holding a close training analog, and qsar_bioconcentration stays direct at 6.4%; a selection the setting shares keeps a fit direct (infrared_thermography_temperature), but no fact shows that the facility's next run has a labelled twin in its history[^q6-6]. No precedent supports direct with a named gap.
   * **Panel:** The domain practitioner, the precedent check and the critic argued approximate on the paper's procedure. The advocate first defended direct as a weighing call on the source's random hold-out of cultivations, then withdrew it in its rebuttal, since the definition's own `fit_reason` names the gap[^a6-6], disputing only that 84% here against 16.3% there is like for like (a match on the label trajectory against a structural analog on the features). The mediator lists approximate as a change both sides agree on.
   * **Reflection:** the fit was read off the source's evaluation design (a random hold-out of cultivations, Sec. 2.6.4) rather than its procedure for use (train before the run, apply to a new run), and the twin cost was not measured, so the first round called the twins "the application rather than a defect"[^s1-6] on no number.
   * **Unknown:** whether the 24 runs are one campaign; the authors could say, and if the runs span several campaigns a split by campaign would test the deployment.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Direct (implemented) | `fit_reason` as now, naming the gap | none found | a named gap under a direct fit; the paper deploys on a new run |
     | B | Approximate, the gap named | `fit` becomes approximate; `fit_reason` names the replicate runs, the twin share and the measured costs | follows the rule and qsar_oral_toxicity; the score is read as what it tests | the source's own task on its own data reads approximate |
     | C | Direct, with the fact recorded | ask the authors whether the facility trains on earlier replicate runs of the setups it runs; if so, the word "gap" goes and `fit_reason` states that fact | keeps the source's question direct | waits on the authors' answer; the advocate withdrew it |

     Text only, either way: the rows, the split and the score do not change.
   * **Recommendation:** B (the mediator; both sides agree): the gap is in the definition's own words, the paper deploys on a new run, and the cost is now measured. It comes to you, though agreed, because it changes the fit the dataset shipped with. **Decision:** A, B or C?

   **Notes for the AI:** On B, in `task_summary`: `fit="approximate"`, `fit_reason=("The source's own question on the source's own samples: an at-line spectrum in, the analyser's glucose out, for the feeding decision the paper names. The gap: the paper's procedure trains the model before a run and applies it to that new run (Appendix C, Table C2), while a held-out cultivation here is mostly a parallel replicate of a setup the training side holds, probably from the same campaign (not confirmed). 82.1% of held-out runs keep a run of the same setup in training and 67.5% one within 0.044 g/L; removing those runs costs ridge 7.9% of MAE, PLS 1.0% and LightGBM 11.6%, and no ranking changed (curation notes).")`; `split` adds "probably in the same campaign". In the notes bullet "What the hold-out does not test" and the last paragraph of `splits_comment`, replace "this is the application rather than a defect (SPLIT-1)" with "the paper's procedure deploys on a new run, so the fit is approximate (review issue 6)". Issue 7's row 5 (the measured costs in the notes) holds either way. Add the case to the USE-8 cases in `use_case.md` as a draft for the curator (approximate: parallel replicate runs of one probable campaign standing in for a new run). Regenerate README.md. On C: first ask the authors whether the facility trains on earlier replicate runs of the setups it runs; only with that fact drop "The gap is ..." and write the fact into `fit_reason` as what sets the case apart from qsar_oral_toxicity.

   [^u8-6]: **USE-8** (Must): direct when the rows, the features, the label's timing and the split mirror the use case; approximate for "a stand-in with a known gap, named as such".
   [^s24-6]: **SPLIT-24** (Must): group on a true group id or on one constructed from the data exactly or by a calibrated link whose rule comes from how the data were recorded, never from the score; **SPLIT-25** (Must): never group on a guess.
   [^q6-6]: USE-8 cases: qsar_oral_toxicity approximate (Lennart, 2026-10-21 and 2026-10-26: 16.3% of held-out chemicals with a close training analog); qsar_bioconcentration direct (6.4%); infrared_thermography_temperature direct (a selection its setting shares; Lennart, 2026-10-27).
   [^s1-6]: **SPLIT-1** (Must): the split is the one that most closely mirrors the real-world application.
   [^a6-6]: Advocate rebuttal (2026-12-11): "A definition whose own `fit_reason` names 'the gap' cannot read `direct` under a Must."

7. **Apply the nine text corrections both sides of the panel agreed on?**

   * **Problem:**
     - Both sides of the debate and the mediator agree on nine changes that need no decision: the wrong reasons of two notes the first round kept, a check described as the paper's that is the build's own, the hour-only baseline the notes leave out, the measured twin cost, stale or wrong numbers, two citation fixes and a note on the dropped samples.
     - None changes the rows, the target, the split or the metric, and row 5 holds whichever fit issue 6 takes.
     - The edits are text in `dataset.py` and the record, then a regenerated README; no data is rebuilt.
   * **Background:** the changes, with the reports that found them; the rule each rests on is in the footnotes.

     | # | Change | Where | Source |
     |---|---|---|---|
     | 1 | Rewrite the kept-leak note's reason: the shipped table carries `cultivation`, all 373 rows join exactly to the public release, which gives the hour, and the lookup reaches MAE 0.117 against an honest ridge's 0.256 (54% better, not "a third"); from the shipped table alone 0.228, and only by reading the group column at test time, which the task forbids; the keep stands[^c1-7] | `curation_comments` | devil's advocate, claim audit, task gamer; advocate and critic agree |
     | 2 | Drop "an ensemble any entrant can build": pairs found from the shipped table pick the partner for only 10-41% of rows and make PLS worse (0.177 to 0.186-0.245); give the true-pair gain (10-18%) and the within-pair share of squared error (33%, not 58%); state that the score is per spectrum without pairing, the source's unit, and that the facility knows the pairs[^c2-7] | `curation_comments`, `grouping.definition` | task gamer, claim audit, domain practitioner; critic, advocate rebuttal |
     | 3 | The paper says 8/8/8: the `[9, 7, 8]` guard pins the recovered counts and is no check against the source; the independent checks are the repository's sampling rounds (18, 14 and 16 rows, twice 9, 7 and 8 runs) and the test file's reference values; "acquisition order" becomes "grouped by run, hour by hour"[^c3-7] | code comment, `_cultivations` docstring, `curation_comments`, `splits_comment`, `time_basis`, PR body | devil's advocate, precedent check, split audit, claim audit |
     | 4 | Put the hour-only baseline beside the dummy (MAE 0.24-0.26 in four reports) with the error by phase (batch: spectrum 0.285, hour 0.468; feed: 0.208 against 0.019); name the time signal, which the mediator's floor-row test finds spread over the spectrum, and that a split cannot test a changed cleaning protocol; `known` says the hour is known at the bench and left out, as in the source's estimator, instead of "no time"[^c4-7] | `curation_comments`, `task_summary.known` | devil's advocate, claim audit, column audit, domain practitioner, mediator |
     | 5 | Replace "a score here should be read as such" with the measured twin costs of issue 6[^c5-7] | `curation_comments`, `splits_comment` | split audit, devil's advocate |
     | 6 | Numbers: 7-9 samples and 13-18 rows per run; random forest 0.724, not 0.707; MAE's dummy is the median at 1.046 (the mean scores 1.191); on the shipped folds raw ridge RMSE 0.608 and fingerprint ridge RMSE 0.332, MAE 0.256 (0.597, 0.388, 0.288, 0.276, 0.3202 and 1.0433 are figures of the released files as folds); "six samples" becomes three samples (six rows)[^c6-7] | `grouping.definition`, accepted warning, `curation_comments`, `task_summary.changes` | claim audit, devil's advocate, column audit, critic |
     | 7 | Bibtex authors: Madeline Altmann and Daniel Stors, not Jonas and Lucas | `sources` | column audit, claim audit, devil's advocate |
     | 8 | Declare the paper's repository in `sources` as a copy (the paper's model-training matrix), or reword "declares the repository as a copy"[^c8-7] | `sources` or `curation_comments` | precedent check; advocate and critic agree |
     | 9 | One line that the three dropped samples sit at the switch from the batch to the feed phase[^c9-7] | `curation_comments` | column audit |

   * **Panel:** The advocate concedes every row in its opening brief or its rebuttal, and the critic asks for each. The advocate's one reservation was row 4's reach ("raw-count models partly read the disinfectant clock", not every score); the mediator's floor-row test found the drift in every model, preprocessed ones less, and outside the C-H region too. The mediator lists all nine as changes to make now.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave (implemented) | the definition and the record as now | none found | two kept notes with refuted reasons, a check the paper does not state and stale numbers stay |
     | B | Apply all | the nine rows | the text matches the shipped task and the sources | none found |
     | C | Apply all but named rows | the note names the rows left out | keeps out a row you disagree with | the rows left out stay wrong |

   * **Recommendation:** B: both sides agree on every row, and none needs a decision. **Decision:** A, B or C?

   **Notes for the AI:** Never edit a closed issue; the CC lines are dated records and stay. Then re-run `dataset check` and regenerate README.md.
   - Row 1: in the `Potential leak, kept on purpose:` bullet, replace from "Measured against an honestly preprocessed model" to "removes it." with: "The shipped table carries the cultivation as its group column, and all 373 rows join exactly to the public release, whose order gives the hour. With that, the lookup reaches a mean absolute error of 0.117 against an honest ridge's 0.256 (SNV, first derivative, 390-1800 cm-1), 54% better, without reading a test label; from the shipped table alone it reaches 0.228, and only by reading the group column at test time, which `context="none"` forbids. Random cultivation ids would gain nothing while the spectra join exactly to the release. It stays as a route through public labels (LEAK-30)."
   - Row 2: in the scored-unit bullet, replace from "Two consequences worth knowing" to "not a leak." with: "The facility knows which two spectra belong to one sample, and averaging a sample's two predictions with the true pairs gains 10 to 18% (13.3 to 17.8% on a preprocessed ridge); about 33% of the squared error lies between the two spectra of a sample. A participant cannot recover the pairs: a nearest-neighbour match finds the partner for only 10 to 41% of rows, and averaging over those pairs makes PLS worse (0.177 to 0.186-0.245). The score is per spectrum, without pairing, the source's unit (SPLIT-23)." In `grouping.definition`, end with "Each spectrum is predicted on its own, without pairing, ...".
   - Row 3: the comment above `EXPERIMENT_GROUPS`: "the release ships 9, 7 and 8 (the paper says eight per group), and the test file matches the paper's test set by its reference values". `_cultivations` docstring: "The release ships its rows in acquisition order" becomes "The release ships its rows grouped by run, hour by hour"; "The result is checked against the paper's own division before it is used." becomes "The guard pins the recovered counts (9, 7 and 8, where the paper says eight per group); the independent check is the paper's repository, which stores the same spectra in sampling rounds of 18, 14 and 16 rows, twice 9, 7 and 8 runs." The same in the notes bullet "The group is the cultivation" (drop "which is the division the paper states"), in `splits_comment` ("matching the division the paper states" becomes "confirmed by the paper's repository, which stores the same spectra in sampling rounds of 18, 14 and 16 rows; the paper itself says eight per group") and in `time_basis` ("the published row order is the acquisition order" becomes "the published rows are grouped by run, hour by hour"). The PR body is the main session's.
   - Row 4: a notes bullet after the task-worth bullet: "The hour in the run is a baseline the facility has without the spectrum: the training runs' glucose at the same hour predicts a held-out row at MAE 0.24 to 0.26 (four measurements, the shipped splits among them), about what a preprocessed spectrum model reaches and better than every raw-band model the probes ran. The spectrum still reads glucose beyond the clock: on rows more than 0.3 g/L off the hour's mean it reaches 0.295 against the clock's 0.694, and it explains 52% of the variance the hour leaves. By phase (20 repeats of three cultivation folds): batch, spectrum 0.285 against hour 0.468; feed, 0.208 against 0.019. The spectrum also carries the hour: on the 192 floor rows, where glucose is constant, every model's prediction falls with the hour, raw-band models most, and removing the C-H region (2800-3050 cm-1) does not remove the drift; the paper names one source, ethanol from the needle disinfectant fading over the run (Sec. 3.3). A split cannot test a change of the cleaning protocol." `known`: "The spectrum. The hour in the run is known at the bench and left out, as in the source's estimator, which reads the spectrum alone; no cultivation id and no setup."
   - Row 5: in the notes bullet "What the hold-out does not test" and the last paragraph of `splits_comment`, replace the near-twin sentence and "a score ... should be read as such" with: "82.1% of held-out runs keep a run of the same setup in training and 67.5% one within 0.044 g/L. Removing those runs from training costs ridge 7.9% of MAE, PLS 1.0% and LightGBM 11.6%, and holding out whole start levels costs 8 to 13%; no ranking changed." (SPLIT-36)
   - Row 6: `grouping.definition` "of 7 to 10 hourly samples each" becomes "of 7 to 9 hourly samples (13 to 18 rows) each"; the `groups_test_groups_few` warning "14 to 18" becomes "13 to 18"; "a random forest 0.707" becomes "0.724" in the notes and the warning; the task-worth bullet's "the probe's mean-predictor dummy at 1.191" becomes "the median dummy at 1.046 (MAE's best constant; the mean scores 1.191)"; the representation bullet gives the shipped-fold figures (raw ridge RMSE 0.608; SNV, first derivative, 390-1800 cm-1 RMSE 0.332, MAE 0.256), drops 0.388 or re-measures it on the shipped folds, and replaces "MAE 0.3202 against the median dummy's 1.0433" with "0.336 against 1.046"; `task_summary.changes` "The six samples" becomes "The three samples (six rows)".
   - Row 7: `author={Lange, Christoph and Seidel, Simon and Altmann, Madeline and Stors, Daniel and Kemmer, Annina and Cai, Linda and Born, Stefan and Neubauer, Peter and Cruz Bournazou, Mariano Nicolas}`.
   - Row 8: add `Source(role="copy", platform="Other", url="https://git.tu-berlin.de/bvt-htbd/kiwi/tf3/raman-kiwi-experiments", license=<as the repository states it>, year="2025", name="the paper's model-training matrix: the same validation and test samples SNV-normalised on a narrower grid, with 2,261 spectra from eight other instruments in training; not read")` (PROV-8).
   - Row 9: in the "One target ships" bullet, after "three samples with both of their spectra": "; all three sit at the switch from the batch to the feed phase, each between a sample at 1.59 to 1.62 g/L and the next at 0, with acetate present, so they are probably a reading out of range left blank" (CLEAN-15).

   [^c1-7]: **LEAK-30** (Should when weak): a weak leak is kept with a `Potential leak, kept on purpose:` note.
   [^c2-7]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is (a row, or a whole group, such as replicates averaged).
   [^c3-7]: **SPLIT-24** (Must): a group id constructed from the data (consecutive blocks in the raw file order among the examples) holds by how certain the evidence is, the curator's call; **EV-7** (Must): never claim a check you did not run.
   [^c4-7]: **USE-1** (Must): the use case names the actor, the moment and the decision, and every column choice is checked against it; **TP-2** (Should): a signal is judged against a baseline, the best constant under the declared metric.
   [^c5-7]: **SPLIT-36** (Should): the split comment explains the shipped split; **SPLIT-1** (Must): the split mirrors the application.
   [^c6-7]: **EV-7** (Must): never claim a check you did not run, and each check carries its evidence; **TP-2** (Should): the constant to beat is the best one under the declared metric, the median for MAE.
   [^c8-7]: **PROV-8** (Must): the source is where the data was first published, and the copies read or not are declared as what they are.
   [^c9-7]: **CLEAN-15** (Must): drop rows with a missing target.

**Review panel:** ship after changes (second-round mediator, 2026-12-11). Second round: glucose as the target, the release as the data and the 24 cultivations as the groups stand; the metric's origin is reopened (issue 5); both sides agree the fit becomes approximate (issue 6) and on the text corrections (issue 7); the new finding, that the hour of the run alone predicts glucose about as well as the best spectral model, goes into the notes. First round (2026-12-01): ship after changes (mediator). Nothing changes in the target, the features or the rows, and one
question on the split goes to you (issue 4). The finding the claim audit and the split audit reached by separate
routes, and the critic with them: the 24 cultivations are recoverable from the published row order, so the
definition's "no cultivation id ships" and "the file is the finest cut the release allows" were false, and issue 2
was settled on that premise. Claims: 8
refuted, all corrected here; the counts, the probe numbers, the metric and every `task_summary` quote hold. Blind
review: would benchmark it, and reads it with the preprocessing the spectrum rule registers rather than on raw
columns. Task gamer: six exploits, the largest a lookup into the public release worth 33% with no test label read,
which no grouping we can ship removes. Agreed: the target, the metric, the source reading, the spectrum
state, the drops. Disputed and sent to you: the grouping (issue 4).

<details><summary>Mediator</summary>

Verdict: ship after changes. One question goes to you, the grouping; everything else is settled in the definition.

Settled for the critic: the cultivation is recoverable and the definition must stop saying it is not. The
construction is the one the grouping rule names, consecutive blocks in the raw file order, and it is checked three
ways that do not lean on each other (the two spectra of a sample adjacent in all 186 pairs; nine, seven and eight
blocks in the three files, the test file's eight matching the paper's eight test cultivations; the spectrum
stepping 0.0053 at a boundary against 0.0004 within a block). The eight accepted facts the claim audit refuted are corrected in the text.

Settled for the advocate: nothing here is a leak and no Must is broken by the shipped split. The file is strictly
coarser than the cultivation, so it over-contains rather than under-contains; the group is not an input and is not
predictable from a spectrum; and the score is honest as it stands. The remedy ladder therefore starts at the text,
not at the data.

Settled against both ladders: neither the task gamer's nor the split auditor's ranking of hold-out units measures
hold-out strictness, so "the shipped split is the easiest design available" is withdrawn. The split auditor's
varies the training size with the rung (66%, 87.5%, 96% of the rows); the task gamer's calibrates by quantile
mapping onto the training labels, which is nearly exact for a file hold-out and wrong for any finer unit, and its
ordering violates containment (a cultivation hold-out cannot be easier than a sample hold-out). What survives both
is the clustering-free fact: for 21 of 24 runs the nearest run in another file tracks it to a median 0.044 g/L.
That is the application, not a defect, and it belongs in the notes.

Settled against the critic on the scored unit: `prediction_unit="row"` is the source's own. The paper evaluates on
unseen spectra, its test matrix is 122 rows, one per spectrum, and the deployed service writes one prediction per
collected spectrum; how many spectra a sample gets is a setting the paper puts at two. The twin-averaging gain of
6.3% and the 58% of squared error that is re-measurement noise are real and are now in the notes, where an entrant
can act on them: the ensemble is one any entrant can build, not a leak.

Settled against the critic on the detector bands: the spectrum rule drops an edge position only when it holds a
fill, an exact 0 or a repeated constant. Both bands vary with the sample (334 and 338 distinct values), so they
stay, named in the notes with their ratios and the fact that dropping them changes nothing.

Not settled, and yours: the grouping. The leaf does not decide it, because the leaf names the item and both the
file and the cultivation hold whole items; the entity rule does not force it, because nothing straddles the
shipped key; and it is not an AI change, because it swaps the source's own division for a key we reconstructed and
gives up the comparison with the paper's reported 0.27. Recommendation: group on the 24. The repeats-to-1 option
and the cultivation grouping are alternatives and must never both be applied, since 24 groups make the 20 repeats
genuinely different partitions.

</details>

<details><summary>Advocate</summary>

Position: it ships as defined; the one true finding costs three sentences and at most one argument in the
grouping. No Must is broken, the containment the entity rule exists to secure is over-met by a key holding seven
to nine whole cultivations, and the remedy ladder takes the mildest fix that resolves a text error. Conceded: the
error bar. Twenty repeats over a three-valued key give three distinct training sides and an across-repeat spread
measured at exactly 0, so a reader of a standard error over 60 numbers gets a precision about sqrt(20) too good;
either the grouping gets more units or the repeats drop to 1. Its strongest surviving point is the second: the two
ladders disagree on direction, one of them is non-monotone where the constraints are nested, and the condition key
that produced the hardest rung is a threshold clustering of the target, which the grouping rule bars outright.

</details>

<details><summary>Critic</summary>

Verdict: ship, but not as defined. Seven points: group on the recovered cultivation; the four accepted warnings and
two settled issues quote facts that do not hold; the error bar is manufactured; what the hold-out tests is a repeat
of a known setup, not a new process; the leaderboard is winnable by a lookup into the public release; the facility
writes one reading per sample where we score a spectrum; and two detector artefacts ship as ordinary bands. Its own
read-only verification: 24 blocks of 9/7/8, band 1712.93 at 1.657x its neighbours in every spectrum, the last band
at 2.688x, the MAE-optimal constant the median at 1.0423 pooled, and 21 of 24 runs with a near-twin in another file.
Points 1 and 3 became issue 4; 2, 4, 5 and 7 are applied as text; 6 was settled against it on the paper's own
evaluation.

</details>

<details><summary>Claim audit</summary>

Refuted, all eight corrected here: the cultivation is recoverable and the files hold 9/7/8, not eight each, so the
release does not implement the division the paper states; the time basis's "no timestamp, run id or order ships"
is wrong about the order, and `Time: Lost` becomes `Time: Within Entity`; the repository copy is not on a coarser
axis (799 of its 838 bands sit exactly on the release's grid) and the decisive provenance fact is that it is
normalised where the release is raw counts; "six samples without a glucose value" is six rows and three samples;
the floor's "a gap rather than a tail" fails on its own numbers and the conclusion is rebuilt on the analyser kit's
lower test limit of 0.020 g/L; the quoted dummy was the mean predictor, where MAE's is the median, so 73.1% of the
dummy's loss becomes 69%; and the tiny-table citation is TP-5. With 24 groups two of the three group warnings
clear, not all three: the test-groups floor is 20, so it fires at 8 test groups and at 3 alike.

Holds: the row and band counts, the six missing values, the 186 reference pairs, the 192 zeros and their per-group
shares, the provenance row counts and the 2,261 difference, `state="raw"`, all four accepted-warning numbers
reproducing exactly, the metric declaration, every `task_summary` quote, and that the group is neither an input nor
predictable from a spectrum.

</details>

<details><summary>Split audit</summary>

Confirmed the block boundaries without using the target: the spectrum steps 0.0053 at the 23 boundaries against
0.0004 within a block, and each block's first sample sits on the fresh-medium centroid. Measured the spread the
shipped split hides: the per-fold standard deviation of ridge MAE is 0.040 over the three files against 0.150 over
the 24 cultivations, part of which is the smaller test fold. Its own hold-out ladder puts the shipped split
hardest, the opposite direction to the task gamer's, which is why both were withdrawn as rankings.

</details>

<details><summary>Blind review (no notes, no rules, the data and its public sources only)</summary>

Would benchmark it. On the shipped grouped folds, ridge RMSE: raw counts 0.597, a standard normal variate with a
Savitzky-Golay first derivative 0.388, the same restricted to the fingerprint region 390-1800 cm-1 0.288; on the
second a ridge reaches MAE 0.276, which is the paper's own 0.27 from a network trained on 2,261 extra spectra. The
spread between the three groups is RMSE 0.333, 0.357 and 0.521.

</details>

<details><summary>Task gamer (the participant's kit and the web only)</summary>

Six exploits against its own honest baseline of MAE 0.1442 (noise floor 0.0016). That baseline is not comparable
with the 0.276 a ridge reaches above: the gamer's stack ends by quantile-mapping its predictions onto the training
label distribution, which is nearly exact for a file hold-out, because the floor's share is 0.49, 0.51 and 0.54
across the three files. Read the gains as shares of its own number. A lookup that matches a held-out run to the
training run whose trajectory is closest and reads off its glucose at the same hour, 0.0959 (33%); mapping
predictions onto the test rows' label distribution, 0.1069 (26%); three of them stacked without reading a test
label, 0.1139 (21%); fitting the decomposition on train and test together, 0.1323 (8%); averaging a sample's two
spectra inside the test side, 0.1351 (6%); choosing the model on the shipped splits, 0.1391 (4%). With test labels,
0.0646. The lookup and the twin averaging need the public release's row order, which the kit does not carry: from
the spectra alone the cultivation structure is not recoverable (clustering index 0.039 against the 24 runs).

Found nothing: formats and sentinels, the kit's row order, copies across the split, snapping to the label grid, a
zero floor read off the test zero rate, self-training, recovering the runs from spectra alone, a train-versus-test
discriminator, and anything after the prediction point.

</details>

<details><summary>Second round 2026-12-11: Mediator</summary>

**Mediator ruling: raman_ecoli_fermentation (second round, PR #134, 2026-12-11, for Lennart)**

I read every report (fresh panel, devil's advocate, both briefs, both rebuttals), the decisions on trial, the record with its full review, and `dataset.py`. I ran one decisive experiment, on the clock dispute.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-15 weighed, holds (calibrating on the spectrum is the use case); USE-1, USE-5 hold (glucose, the feeding
input); USE-8 triggered, fixed: fit direct -> approximate (the gap the definition itself names; the SOP deploys on a
new run); LEAK-10 holds (acetate dropped); LEAK-30 keep stands, its stated reason rewritten; SPLIT-1, SPLIT-24 hold
(24 cultivations, now confirmed without glucose); SPLIT-23 holds (per spectrum, the source's unit); SPLIT-33 holds
(20x3, 60 distinct training sides); PROV-8 holds (the HF release is the data).
Value: TP-2, a real signal (selected linear MAE 0.336 vs median dummy 1.046 on 100% of splits; best honest 0.157);
TP-5 tiny but real. A clock baseline (MAE 0.24-0.26) goes in the notes.
Metric: MET-5 departure with no recorded fact -> issue 5 for the curator.
Quality: CLEAN-26 holds (raw counts, detector bands kept); CLEAN-18 tag departure -> cross-dataset amendment.
Weighed: source +, use case +, gap + (the only bioprocess Raman regression in the working copy), shape - (373 rows,
24 runs), risk - (half the target at the floor; probably one campaign).
For the curator: issue 5, the metric origin (MAE as the source's, or the RMSE fallback).
```

**Past decisions**

| Decision | Ruling | What was tried / the fact |
|---|---|---|
| D1, glucose only, floor kept (Andrej 2026-11-27) | **stands** | Acetate on raw ridge MAE 0.157 vs its dummy 0.148, worse than a constant (DA, 30 splits). Glucose is what the feeding estimator consumes. The smallest value above 0 is 0.0279, above the kit's 0.020 limit. The critic concedes. |
| D2, accept three file groups (2026-11-27) | **falls** (already superseded by D4) | Its premise ("no cultivation id ships") is false: the row order recovers 24 runs. *Reflection:* evidence was missing, since nobody looked at the file order before the warnings were accepted. |
| D3, HF release, not the repository (2026-11-27) | **stands** | Paper Sec. 2.6.4 (read): the repository is the SNV-harmonised training matrix plus 2,261 spectra from eight spectrometers. Text fix: `sources` does not declare the repository, although the notes say it does. |
| D4, group on the 24 cultivations (`change`, 2026-12-01) | **stands** | Trajectory gap reproduced: lowest run start 2.732 vs largest rise inside a run 0.477 (DA, precedent checker). There is now a check independent of glucose: the authors' repository stores the spectra in sampling rounds of 18, 14 and 16 rows, twice 9, 7 and 8 runs (claim auditor). Ridge scores 0.213 on the files vs 0.218 on the cultivations (split auditor). The 13x seam evidence fell (DA 0.59x raw), as Andrej's resolution already records. The "division the paper states" text is wrong: the paper says 8/8/8. |
| Unargued choices (6 rows dropped, zeros kept, `experiment_group` dropped, 1,870 bands raw, row unit, 20x3, `Timeless`, accepted warnings) | **stand** | Each was re-checked by at least one auditor (see the DA's Part 2 table). The six rows are three samples at the switch from batch to feed (column auditor): a note. |
| First panel: twin averaging is "an ensemble any entrant can build" | **reason falls, unit stands** | Pairs found from the kit pick the right partner for only 10-41% of rows and make PLS worse (0.177 -> 0.186-0.245, task gamer). With the true pairs the gain is 10-18% (task gamer 10.2%, claim auditor 13.3-17.8%, practitioner 18%), and the within-pair share of squared error is 33%, not 58%. SPLIT-23 (Must) still holds on the source's per-spectrum evaluation (Sec. 2.6.4) and per-spectrum service (Sec. 2.3). The schema cannot give a sub-group context under the cultivation group anyway (`context` is none/all_rows/past_rows of the split group). |
| First panel: public-release lookup kept | **keep stands, reason falls** | The kit does carry `cultivation`. All 373 rows join exactly to the release (DA, task gamer). The lookup gains 54% (0.117 vs 0.256, claim auditor), not "a third". It is a known exploit whose gain differs from the note. I rule it a text change, not an issue, because the route is reading the published release, which no shipped option closes (random ids gain nothing while the join is exact). Both sides agree. |
| First panel: near-twins are "the application rather than a defect" | **weakened** | It holds under SPLIT-1, since no shippable key removes the twins (SPLIT-24/25 bar a key built from the label). Under USE-8 it is a named gap, measured at ridge +7.9% (CI +0.006 to +0.029), PLS +1.0% (CI crosses 0) and LightGBM +11.6% (split auditor), and +8-13% for start-level hold-outs (DA). *Reflection:* the cost was not measured, and the fit was read off the source's evaluation design rather than its SOP (Appendix C, Table C2: train before the run, apply to a new run). |
| `Multi-target` tag kept with one target (Andrej 2026-11-27) | **weakened** -> cross-dataset | There is no `Exception to CLEAN-18` line. This is the third definition doing it (with raman_fuel_handheld and electric_motor_temperature_prediction). *Reflection:* the rule and practice have drifted apart; principles.md calls for an amendment on the third case. |
| Metric `Metric.source("mae")` (Andrej `ok` in the CC of 2026-11-27) | **reopen** | Issue 5 below. |

**Decisive experiment: does a model read the run's clock?**

The sides disagreed on a fact. The critic says the clock sits in the C-H region (2800-3050 cm-1); the advocate says "a good model does not lean on it" (its ethanol-band test used a fingerprint-only ridge that never sees C-H). Test: on the 192 rows whose glucose is exactly 0, a model's prediction should not change with the hour of the run. I used 5 repeats of 3 random cultivation folds over the definition's 24 cultivations (373 rows), not the shipped splits.

| Model | MAE all | MAE floor rows | Spearman(pred, hour), floor rows | mean pred on floor rows, hours 4-8 |
|---|---|---|---|---|
| ridge raw | 0.465 | 0.383 | -0.41 | 0.404, 0.337, 0.086, 0.078, -0.169 |
| ridge raw, minus 2800-3050 | 0.520 | 0.429 | -0.56 | 0.507, 0.401, 0.086, -0.032, -0.248 |
| LightGBM raw | 0.465 | 0.325 | -0.22 | 0.436, 0.324, 0.212, 0.216, 0.083 |
| LightGBM raw, minus 2800-3050 | 0.597 | 0.465 | -0.33 | 0.662, 0.465, 0.321, 0.284, 0.091 |
| ridge SNV+SG1 | 0.320 | 0.259 | -0.13 | 0.176, 0.150, 0.160, 0.086, 0.064 |
| ridge SNV+SG1, minus 2800-3050 | 0.315 | 0.254 | -0.20 | 0.202, 0.138, 0.138, 0.034, 0.035 |
| ridge SNV+SG1, 390-1800 | 0.266 | 0.229 | -0.21 | 0.134, 0.104, 0.101, -0.036, -0.039 |

Ruling: neither side's wording holds.
- Every model's prediction drifts down with the hour where the truth is constant.
- Removing the C-H region does not remove the drift; it strengthens it for raw models.
- So the time signal is spread over the spectrum and is not confined to C-H. Preprocessed models drift less, but they do drift.
- The paper names one source of the signal (needle-disinfectant ethanol, Sec. 3.3). My test does not isolate it.
- Both sides already agree the remedy is a note.

**(1) Changes to make now, no decision needed**

1. **USE-8 (Must):** set `fit="approximate"`. The `fit_reason` names the gap: held-out runs are mostly parallel replicates of setups already in training, probably from one campaign (unconfirmed), while the SOP deploys a model trained before the run on a new run. Give the twin share (82.1% of held-out runs have a same-setup run in training, 67.5% one within 0.044 g/L) and the measured costs above. This follows qsar_oral_toxicity. The advocate withdrew `direct` in its rebuttal, and option a needs a fact nobody has (that the facility trains on earlier replicate runs). Tell Lennart in the summary.
2. **LEAK-30 note:** rewrite the reason. The kit carries `cultivation`; all 373 rows join exactly to the release, which gives the hour; the lookup reaches 0.117 vs an honest ridge's 0.256 (54%). From the kit alone it reaches 0.228, and only by reading the group column at test time, which `context="none"` forbids. Keep the note.
3. **SPLIT-23 reason (notes, `grouping.definition`):** drop "an ensemble any entrant can build". Give the true-pair gain (10-18%) and the within-pair share (33%). State that the score is per spectrum without pairing, the source's unit, and that the facility knows the pairs.
4. **SPLIT-24 "checked" text** (code comment, `_cultivations` docstring, curation notes, `splits_comment`, `time_basis`, PR body):
   - The paper says 8/8/8.
   - The `[9, 7, 8]` guard pins the recovered counts and is not a check against the source.
   - The independent checks are the repository's sampling rounds (18/14/16 rows) and the test file's reference multiset.
   - "Acquisition order" becomes "grouped by run, hour by hour".
5. **Clock note and `known`** (USE-1 reading, TP-2):
   - Put the hour-only baseline beside the dummy: MAE 0.24-0.26 across four reports.
   - Give the phase split: batch phase, spectrum 0.285 vs clock 0.468; feed phase, 0.208 vs 0.019 (practitioner).
   - Name the time signal, using the floor-row drift above, and say a split cannot test a changed cleaning protocol.
   - Rewrite `known`: the hour is known at the bench and left out, as in the source's estimator. Remove "no time".
6. **Twin cost in the notes and `splits_comment` (SPLIT-36):** replace "a score here should be read as such" with the measured numbers above.
7. **Numbers:**
   - 7-9 samples and 13-18 rows per run (`grouping.definition` says 7-10; the accepted warning and notes say 14-18).
   - Random forest 0.724 (`probes/group/stdout.txt`), not 0.707.
   - MAE's dummy is the median at 1.046 (the mean is 1.191).
   - Shipped-fold numbers: raw ridge RMSE 0.608; SNV+SG1 390-1800 ridge RMSE 0.332, MAE 0.256. The 0.597 / 0.388 / 0.288 / 0.276 / 0.3202 / 1.0433 figures are file-fold numbers.
   - `task_summary.changes` "six samples" becomes three samples (six rows).
   - RamanBench v4 has 169 tasks over 77 datasets, if cited.
8. **Bibtex (PROV):** the authors are Madeline Altmann and Daniel Stors (Crossref, HF card).
9. **PROV-8:** declare the GitLab repository in `sources` as a copy (the paper's model-training matrix), or reword "declares the repository as a copy".
10. **CLEAN-15:** one note line saying the three dropped samples sit at the switch from batch to feed.
11. **Record:**
    - Rewrite the stale `**Outcome:**` body: SPLIT-19 with three files, "four warnings accepted", gap 0.042, ridge 0.780, 0.3202 vs 1.0433, "3 groups". Keep its first sentence.
    - Record the seam correction (0.59x raw, 1.80x SNV) in the second-round panel block, not in closed issue 4, whose resolution already records it.
    - Regenerate README.md after the edits.

**(2) Issues for Lennart, ranked**

**Issue 5 (P6, MET-5 Should): MAE as the source's metric, or the RMSE fallback?**
- **Problem:** the definition declares `Metric.source("mae")` with no reason.
  - Lange et al. report one number, "This is confirmed by the mean absolute error of 0.27 g L-1" (Sec. 3.3, also in the abstract). They tune by Bayesian optimisation and Hyperband on the validation set with no named criterion (Sec. 2.6.4).
  - The field comparison (Sec. 4.2, "a similar error rate") names no metric. I read this in the claim auditor's full text.
  - MET-5: "A headline number in the abstract is not by itself a deliberate choice."
- **Effect:** with 51.5% of the target at the floor, the metric moves the leaderboard. Setting low predictions to 0 gains 27% under MAE and 8% under RMSE. PLS and ridge swap places. The per-fold Kendall tau between the two rankings averages 0.841, minimum 0.429 (precedent checker, 30 folds).
- **Panel:**
  - For A: DA, advocate, domain practitioner (MAE in g/L is the tolerance an estimator input is judged by, MET-1) and precedent checker (recommends a). Their argument: the paper reports a single error, not several side by side.
  - For a decision by Lennart: the critic. MET-5's text, and Lennart's astrazeneca_chembl_logd74 call (2026-11-30: a convention, not a choice, goes to the fallback).
  - Siblings: raman_fuel_handheld in the same PR took the fallback (two unnamed criteria). raman_adenine_interlaboratory (RMSEP named as the acceptability criterion) and aquatic_toxicity_lunghini_consensus (GA fitness named) took the source's metric on a named criterion, which is absent here. Option C has no uniform field practice (Raman calibration mostly reports RMSEP).
- **Reflection:** the screening read "the one error the paper reports" as MET-5's deliberate choice. Andrej's `ok` (2026-11-27) came before Lennart's stricter astrazeneca call (2026-11-30). This is a rule reading that has tightened since, not a misread fact.

| | Option | Effect |
|---|---|---|
| A | Source MAE (implemented), with the reason written as an `Exception to MET-5` (fact: the only error reported, for both analytes, in the decision's units) | no rescoring; departs from the MET-5 text and the 2026-11-30 precedent |
| B | `Metric.fallback` -> `rmse`, MAE named as the paper's number | follows MET-5 and astrazeneca; rerun the task probe; comparability with the 0.27 is already gone with D4's split |
| C | `Metric.from_context("mae")` | keeps MAE; needs a field practice that is not shown |
| D | Amend MET-5: "a paper whose only reported error is X has chosen X" | settles a recurring class; loosens the 2026-11-30 bar |

**Recommendation:** B, by MET-5's text and the latest precedent. If Lennart reads a sole reported error as a choice, take D rather than A, since the pattern recurs. **Decision:** A, B, C or D?

There are no other issues. D1, D3 and D4 stand. Both sides agree on the fit change and every text fix.

**(3) Cross-dataset points (knowledge skills, not issues)**

1. **CLEAN-18 amendment** (third case): the `Multi-target` tag records the source's targets, kept when one ships, with the others named in the notes. Apply it to raman_fuel_handheld, electric_motor_temperature_prediction and this record, and fix the paraphrased citation in both Raman definitions.
2. **task_probes.md draft rule** (DA, critic): for a task where a model stands in for a measurement instrument, also score the baseline the actor has without the instrument (the expected value at the sample's time or setting) and state it beside the dummy.
3. **Split tree gap** (split auditor): "a new condition" with no computable kind key while items repeat leads to `L-EXP.no-kind-key` (random rows), which is weaker than the item grouping the data allows.
4. **SPLIT-24 guidance:** a guard that re-checks a segmentation's own counts is not the independent check "checked" asks for. Say what counts.
5. **Schema / README:** no way to declare a replicate sub-group (the sample) as context under a coarser split group. The README lists the grouping key under feature types (`cultivation` categorical) although it is no input.
6. **Process** (DA): after a `change` decision, nothing regenerates the Review `**Outcome:**`. Here it stayed on the file key for ten days.

**Agreed facts**
- 373 rows, 187 samples, 24 cultivations (9/7/8 per file), 1,870 raw integer bands.
- 192 zeros (51.5%), smallest value above 0 is 0.0279.
- No exact copy across any of the 60 splits; the kit is shuffled.
- The cultivation is no input.
- Group probe: gap 0.023, ridge 0.778, LightGBM 0.741, random forest 0.724.
- Task probe: selected linear 0.336, median dummy 1.046.
- Hour-only baseline 0.24-0.26; the spectrum still reads glucose beyond the clock (0.295 vs 0.694 on rows more than 0.3 g/L off the hour prior; 52% of the residual variance explained).
- TP-11 does not fire: RamanBench's R2 0.971 comes from random 80/20 splits.
- The three-group floor does not apply.

**Consistency with precedent**

Per the precedent checker, nine choices are consistent: leaf, key, fold shape, the move off the files, the warnings, the scored unit, the bands, the drops, the kept lookup. Register flag 53 (paired with raman_mlrod) is not a real pair. The fit change aligns this dataset with qsar_oral_toxicity, and no precedent supports `direct`. The metric is issue 5, where the recommended option follows astrazeneca_chembl_logd74 and raman_fuel_handheld. The tag goes to the CLEAN-18 amendment.

</details>

<details><summary>Second round 2026-12-11: Devil's advocate</summary>

**Devil's advocate: raman_ecoli_fermentation (second round, 2026-12-11)**

Verdict: no decision on rows, split, target or metric falls, and the dataset should ship. One problem nobody asked about changes how its score should be read: the hour of the run alone predicts glucose about as well as the best spectral model. The other findings are wrong facts in the shipped definition and in the record.

All numbers are from the shipped 60 splits (the participant kit's splits) unless a line says otherwise. The models are untuned ridge (RidgeCV, 30 alphas, standardised columns). `snv_sg1` means a standard normal variate followed by a Savitzky-Golay first derivative (11 points, order 2); `_fp` restricts it to 390-1800 cm-1.

**Part 1: what everybody overlooked**

**1. The spectrum reads the clock as well as the glucose (P6 value and P3 meaning; Should-level note, no change to the data).**

*Problem.* Nobody asked what the facility already knows without the spectrum: which hour of the run a sample comes from.
- I gave every row its sample index within its cultivation, built the same way `_clean` builds the cultivation.
- Hour alone explains 89% of glucose variance in-sample.
- A "trajectory prior" predicts a test row as the training runs' mean glucose at the same hour.

| Model (60 shipped splits) | MAE | R2 |
|---|---|---|
| hour prior (training runs' mean at the same hour) | 0.261 | 0.883 |
| hour prior, median | 0.244 | 0.877 |
| ridge, raw counts | 0.468 | 0.788 |
| probe's selected linear, raw (30 splits) | 0.336 | 0.843 |
| probe's LightGBM, raw | 0.451 | 0.733 |
| ridge, snv_sg1 | 0.310 | 0.894 |
| ridge, snv_sg1_fp | 0.260 | 0.932 |

*The spectrum carries the hour.*
- A ridge on snv_sg1 predicts the sample index at grouped R2 0.739.
- The paper names the mechanism (Sec. 3.3): ethanol, the needle disinfectant, leaves peaks whose "intensity ... decreases" over time.
- On the 192 floor rows, where glucose is constant at 0, the ethanol band at 882.85 cm-1 falls with the hour (r = -0.52). Within an hour it follows glucose only weakly (+0.14).
- The glucose band at 1125.80 cm-1 has almost no time trend on the floor rows (-0.10) and the strongest within-hour correlation with glucose (+0.32).
- The probe's best single bands, 2877 to 2937 cm-1, are C-H stretches that ethanol and glucose share.

*The spectrum still reads glucose beyond the clock*, so the task stays valid:
- The snv_sg1_fp ridge explains 52% of the variance of each row's departure from the hour prior (snv_sg1 36%, raw 15%).
- On rows more than 0.3 g/L from the prior it reaches MAE 0.295, where the hour prior reaches 0.694.
- With whole start levels held out (finding 3) it beats the hour prior, 0.287 against 0.319.

*Effect on the task.*
- The probe's "71.8% of the dummy's loss" compares the spectrum with a constant. The baseline the facility actually has is about MAE 0.26.
- Every raw-column model the probes ran is worse than that baseline.
- Part of every score is the disinfectant carry-over, which only works while the cleaning protocol stays the same. The split cannot test a change to it.

*Options.*
- **A, note it (recommended):** add the hour prior's MAE 0.26 to the notes as the reference, and name the ethanol band as a time proxy the split cannot test.
- **B, add the hour index as a feature:** the facility knows when it sampled. Against it: the index is our reconstruction, sampling is only "approximately every hour", and the paper's estimator reads the spectrum alone.
- **C, nothing:** the dummy comparison keeps overstating what the spectrum adds.

*Reflection:* nobody asked the question.
- The review compared models with a constant dummy.
- The task gamer found the trajectory but framed it as a lookup into the public release, not as something the actor knows at the prediction point.
- No rule asks for that baseline: TP-11 only checks against scores the field reports, and only when ours are above them.
- Draft rule for task_probes.md: "for a measurement-substitution task, also score the baseline the actor has without the instrument (the expected value at the sample's time or setting), and state it beside the dummy."

**2. Wrong facts in the shipped definition, the PR body and the record (P5; text fixes only).**

- **"Nine, seven and eight ... which is the division the paper states"** (curation notes, `splits_comment`, PR body), and the `_cultivations` docstring saying the result is "checked against the paper's own division".
  - The paper says otherwise (Sec. 2.6.4): "a training set consisting of 8 experiments, a validation set with another 8 experiments, and a testing set containing the remaining eight".
  - The build guard (`!= [9, 7, 8]`) checks the recovery against its own count, not against the source.
  - The recovery itself is sound. I printed all 24 blocks: each opens at 2.73 to 4.14 g/L and falls to the floor, with no merges and no splits. The lowest start is 2.73213 and the largest rise inside a run is 0.4769, as recorded.
  - The test file is the paper's test set (same reference multiset as the paper's repository, and the paper shows 8 test cultivations). The 9/7 split between train and val departs from the paper's text.
- **The potential-leak note says "It needs the cultivation and the hour, which the shipped table does not carry".** Both halves are false.
  - The kit's table carries `cultivation` (values like "train 07").
  - All 373 shipped rows match exactly one row of the public release (373 of 373, none ambiguous), so one join gives the hour. The kit's row order is shuffled (Spearman 0.026), but the join does not need it.
  - Since the release also holds the labels, this lookup is just a variant of reading public labels. Keeping the note stands; its reason should say this.
- **Bibtex:** the authors are "Altmann, Madeline" and "Stors, Daniel" (from the paper's author list), not "Jonas" and "Lucas".
- **The record is stale.**
  - The Review `**Outcome:**` still describes the file key: SPLIT-19 with three files, gap 0.042 and ridge 0.780, "four warnings accepted", MAE 0.3202 against 1.0433 ("69%"), and "3 groups".
  - The shipped facts are: selected linear MAE 0.336, median dummy 1.0463 (mine; the PR says 1.046), mean dummy 1.1912, two warnings accepted, gap 0.023, ridge 0.778.
  - The "13x spectral seam" is still printed without a correction in three places: issue 4's Experiments table, the Mediator block and the Split audit block. I measured 0.59x on raw counts, 0.54x scaled to a maximum of one, and 1.80x after SNV, which agrees with Andrej's correction.
  - Fix: rewrite the Outcome, and add a dated correction under each of the three blocks rather than deleting them.
- *Reflection:* evidence was misread, and nobody owned the rewrite after the `change`.
  - The "paper's division" sentence was written when the files were thought to hold eight runs each. It was patched by appending the 9/7/8 counts, not rewritten.
  - Nobody joined the kit's rows to the release.
  - No step regenerates the Review Outcome after a `change` decision.

**3. The near-twin cost, measured for the first time (it confirms the "application" reading).**

As an experiment only (SPLIT-24 bars this as a split), I held out whole start-glucose levels: about 2.75 g/L (6 runs), 3.0 (12), 3.8 (2) and 4.1 (4). That removes every near-twin from the training side.

| Model | Shipped splits | Start level held out |
|---|---|---|
| raw ridge | 0.468 | 0.528 (+13%) |
| snv_sg1 ridge | 0.310 | 0.336 (+8%) |
| snv_sg1_fp ridge | 0.260 | 0.287 (+10%) |
| hour prior | 0.261 | 0.319 (+22%) |

The twins account for about a tenth of the spectral models' error, so the task does not stand on them. The notes should quote these numbers instead of the vague "a score here should be read as such".

**Gaps I looked at and found sound**

- **The release's version:** the HF CSVs are unchanged since 2025-10-07. The commits since then touch only the README, and the file sizes match the local copies.
- **The target's measurement:** the Cedex analyser measures the same supernatant independently of the spectrum. The lowest value above 0 is 0.0279, above the kit's 0.020 limit.
- **The six dropped rows:** they are 3 samples (each pair shares its acetate), all at hours 3 to 4. Negligible.
- **Purpose:** this is the only bioprocess Raman regression in the working copy; its siblings are 2nd Tier or `No`. It fills a gap.
- **TP-11:** RamanBench's R2 0.971 comes from random 80/20 splits (its Sec. A.5). Our grouped score is below it, so TP-11 does not fire.
- **The time probe's `sorted_by_target` flag:** expected, since glucose falls inside each run. The kit's order is shuffled.
- **Folds:** 60 distinct partitions, 116 to 134 test rows per fold, floor share 0.42 to 0.60 per fold.
- **Near-twins:** median distance to the nearest run in another file is 0.041 g/L (recorded 0.044). 21 of 24 runs fall under any threshold from 0.15 to 0.25 g/L.
- **Three-group floor:** with 24 groups it does not apply.
- **Question for the mediator (not a finding):** identical starts (train 05/06/07 all at 3.06 g/L) suggest parallel reactors run in one or a few campaigns. The paper does not say so, and the time basis already says the split cannot test a later campaign.

**Part 2: the decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| D1 glucose only, floor kept | Andrej 2026-11-27 | B acetate, C both | ridge on both targets, 30 splits | glucose raw 0.472 vs median dummy 1.047, snv_sg1_fp 0.256 (R2 0.935); acetate raw 0.157 vs 0.148 (worse than the dummy), snv_sg1_fp 0.121 (R2 -0.58) | stands | CLEAN-18, USE-5 |
| D2 accept three file groups | Andrej 2026-11-27 | its premise is false | row order | 24 runs recoverable | falls (already superseded by D4) | SPLIT-24 |
| D3 HF release, not the repository | Andrej 2026-11-27 | B reproduces the paper's matrix | read Sec. 2.6.4 | paper: 2,261 spectra from 8 spectrometers, SNV-normalised | stands | PROV-8 |
| D4 group on the 24 cultivations | Andrej 2026-12-01 | A, keep the source's files (SPLIT-19); the key is a threshold on the target | trajectories, threshold gap, seam, start-level hold-out | gap 2.732 vs 0.477 confirmed; seam 13x vs my 0.59x; twin cost +10% | stands (the seam evidence falls) | SPLIT-24, SPLIT-19, SPLIT-33 |
| Drop 6 no-glucose rows | definition | | pairs and hours | 3 samples, hours 3-4 | stands | CLEAN-11 |
| Keep the 192 zeros | D1 | | lowest value above the floor | 0.0279 > 0.020 | stands | CLEAN-11 |
| Drop `experiment_group` | definition | | | carried in the group id | stands | LEAK-10 |
| Keep all 1,870 bands, artefacts included | first panel | drop the two artefacts | | they vary | stands | CLEAN-26 |
| State `raw`, no preprocessing | definition | raw ridge loses to the hour prior | finding 1 | 0.468 vs 0.261 | stands | CLEAN-26 |
| Known: the spectrum only | definition | the facility knows the hour | finding 1 | | stands (the source's estimator reads the spectrum alone) | USE-1 |
| Scored unit: the row | first panel | the sample | | the paper scores spectra | stands | SPLIT-23 |
| 20 x 3 folds, not leave-one-run-out | definition | leave-one-run-out | fold sizes | 116-134 test rows; one run holds 13-18 rows (recorded 14-18) | stands | SPLIT-33 |
| Time basis `Timeless` | definition | | | whole runs held out | stands | SPLIT-32 |
| Metric MAE | screening | RMSE/R2; half the target is 0 | | the paper reports MAE | stands | MET-5 |
| Two accepted warnings | D1, D4 | | | 24 runs; 51.5% zeros | stand | |
| Near-twins read as the application | first panel | | start-level hold-out | +10% | stands, now measured | SPLIT-1 |
| Public-release lookup kept | first panel | | exact join of kit to release | 373/373 rows matched | the keep stands; its stated reason falls | LEAK-30 |
| Twin averaging as an ensemble | first panel | | | | stands | |
| `Multi-target` tag kept | Andrej 2026-11-27 | CLEAN-18 says remove it | rule text, records | no exception line; 10 `DF: Yes` records carry the tag | weakened | CLEAN-18 |

**The decisions that fall or are weakened**

- **D2 falls, but issue 4 already superseded it.** *Reflection:* evidence was missing. Nobody looked at the file order before accepting the warnings.
- **D4's seam evidence falls; the decision stands.** The trajectory gap is exact and is the kind of construction SPLIT-24 names. The case for keeping the source's files (SPLIT-19) does not hold:
  - the files are one train/val/test partition, not cross-validation folds;
  - three groups give only three distinct partitions;
  - the paper's 0.27 came from a network trained with 2,261 extra spectra, so it is not comparable anyway.

  *Reflection:* evidence was misread and not re-run before the issue was written. Andrej's application caught it, but the record still prints 13x in three places.
- **The lookup note's reason falls.** Options: (a) correct the reason, recommended; (b) give the cultivations random ids, which gains nothing while the spectra join exactly to the release. *Reflection:* nobody asked; the gamer only had the kit.
- **The `Multi-target` tag is weakened.** Keeping it departs from a Should rule, but there is no `Exception to CLEAN-18` line.
  - Options: (a) write the exception line (the source reports two targets, and the benchmark cannot take a two-target regression yet); (b) drop the tag; (c) amend CLEAN-18 so the tag marks a source with several published targets.
  - Recommendation: (c) if the other nine `DF: Yes` records with the tag also ship one target (I did not check), otherwise (a).
  - *Reflection:* the rule misled, or practice has moved past it. CLEAN-18 reads "Remove a `Multi-target` tag when the dataset predicts one target", while the curator uses the tag as a fact about the source.

**Fixes I recommend, in rank order**

1. Correct the "paper's division" sentences (notes, `splits_comment`, docstring, PR body), the lookup note's reason, and the bibtex names.
2. Rewrite the Review Outcome on the shipped facts, and add dated corrections under issue 4's seam row, the Mediator block and the Split audit block.
3. Add a notes bullet for the hour prior (MAE 0.26) and the ethanol time proxy, and one for the twin cost (+10%).
4. Write the CLEAN-18 exception line, or amend the rule.

None of these changes the rows, the split, the target or the metric.

</details>

<details><summary>Second round 2026-12-11: Claim audit</summary>

**Claim auditor: raman_ecoli_fermentation (second round, phase A, 2026-12-11)**

**Summary.** Most of the definition's facts hold, many to the third digit: rows, replicate pairs, the cultivation recovery, the target floor, the repository copy, and the metric.

The cultivation recovery now has a check that does not use glucose. The authors' repository holds the same spectra in sampling rounds: every run of a file at hour 0, then hour 1, and so on. Its round sizes (18, 14 and 16 rows, twice 9, 7 and 8 runs) confirm the 24 runs. The same comparison refutes the claim that the Hugging Face release is in acquisition order: the release is re-sorted by run.

The refutations below change how the score reads and what the notes say. None of them breaks validity.

**Ranked refutations**

1. **Kept-leak note (claims 55-56, LEAK-30).**
   * The premise is false: `cultivation` ships in the data as the group column.
   * The hour can be read from the spectrum inside a run, within one hour for 86% of rows.
   * With the public release's order, the trajectory lookup reaches MAE 0.117 against an honest ridge at 0.256. That is 54% better, not the "third" the note states.
   * From the shipped table alone it reaches 0.228 (11% better), and only by reading the group column at test time, which `context="none"` forbids.
   * The decision to keep the leak with a note stands. Mildest remedy: rewrite the note with these facts and numbers.
2. **Claim 5, "only the spectrum is known" (USE, known at the prediction point; TP-2).**
   * The lab records the hour of every sample, and the hour can be recovered from the release order the same way the cultivation was.
   * Hour alone predicts glucose to MAE 0.243. The best spectral ridge reaches 0.256 and the probe's selected linear 0.336.
   * The spectrum does read glucose within an hour (correlation 0.75 to 0.95 in hours 0 to 3). Its error sits on the floor rows, which the hour gets for free.
   * Mildest remedy: keep the task, which is the source's own framing. Say in `known` that the hour is known at the bench but left out, and add the hour-only baseline (0.243) to the notes next to the dummy.
3. **Claim 53, twin averaging (MET-2, Weigh).** Averaging a sample's two predictions gains 13.3% to 17.8% on preprocessed ridge, not 6.3%. The within-pair share of squared error is 33%, not 58%. Scoring each spectrum (the source's unit) still holds; correct the numbers.
4. **Claim 18, acquisition order (PROV-8).** Reword the docstring, the curation notes and the time basis to say the release is grouped by run, hour by hour. Cite the repository's sampling rounds as the independent check of the cultivation recovery.
5. **Claims 22 and 73.** The paper says 8/8/8 (Sec. 2.6.4). 9/7/8 is the division in the release and the repository, not "the division the paper states".
6. **Claim 48.** The numbers labelled "on the shipped grouped folds" match the three released files used as folds: raw ridge RMSE is 0.5973 there and 0.608 on the shipped folds. On the shipped folds, ridge on the 390-1800 cm-1 region after SNV and a first derivative reaches RMSE 0.332 and MAE 0.256, still close to the paper's 0.27.
7. **Minor.**
   * Cultivations have 7 to 9 real samples, not 7 to 10, and 13 to 18 rows, not 14 to 18.
   * "Six samples" without glucose are three.
   * Random forest scores 0.724 in today's group probe, not 0.707.
   * RamanBench v4 counts 169 tasks over 77 datasets; 163 was v1.
   * The bibtex gives two wrong first names: the paper's authors are Madeline Altmann and Daniel Stors, not Jonas and Lucas.
   * The best single bands (2877 to 2937 cm-1) also act as a clock: they track the hour even where glucose is constantly 0 (Spearman 0.91), matching the ethanol decay over time the paper describes (Sec. 3.3).

**Metric.** MAE holds on every check. The source names it (Sec. 3.3: "the mean absolute error of 0.27 g L-1 for glucose"), with no parameters, in g/L. `data_foundry.metrics.scorer` scores a dummy on all 60 folds: the mean dummy averages 1.191 and the median dummy 1.046. Each test fold has 116 to 134 rows and 8 cultivations. There are no metric inputs and no weight. Predicting 0 everywhere scores about 1.0, so MAE does not reward the floor.

**Untested.** Claim 35 (the floor is a real culture state, by design), claim 44 (numbers on the old file key), the starting-medium figure in claim 56, the row floor of 33 in claim 62, and the record-history claims 67-71, 74 and 76-79.

One experiment was inconclusive: dropping the training rows from the test row's own sampling round raises MAE from 0.259 to 0.290. That also removes the glucose range of that hour, so it does not isolate a same-round leak.

Sources: [Lange et al. 2025 (PMC12417782)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12417782/), [HF release](https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation), [Raman Kiwi Experiments](https://git.tu-berlin.de/bvt-htbd/kiwi/tf3/raman-kiwi-experiments), [RamanBench arXiv 2605.02003](https://arxiv.org/abs/2605.02003), [Roche Cedex Bio test details](https://custombiotech.roche.com/content/dam/acadia/productcatalog/189/407/Cedex%20Bio%20Test%20Details_Mar-2023.pdf)

</details>

<details><summary>Second round 2026-12-11: Column audit</summary>

**Column auditor, fresh panel (phase A), `raman_ecoli_fermentation`, 2026-12-11**

**What I read.** Today's `dataset.py` and README, plus the record's front matter and `## Comments`. I did not read `## Review` or `decisions.md`. I also read the probe outputs and the cleaned frame, loaded with `from_definition(..., encode_special=False, raw=True)`. That frame is 373 rows x 1,872 columns: 1,870 bands (int64), `glucose_g_per_l` (float64) and `cultivation` (category). Only the 1,870 bands are model inputs.

**Verdict: no leak and no cleaning problem that blocks shipping.** There are three small items:
- two author first names in the citation are wrong (fix them);
- the notes should say where the six dropped rows sit;
- the notes could add one fact: the hour in the run alone scores about as well as the spectrum.

**Files of the release**

| Source | Files | Read by `_load_raw` | Finding |
|---|---|---|---|
| Hugging Face `chlange/RamanSpectraEcoliFermentation` (API listing, last modified 2026-03-17) | `train.csv` 1,322,484 B, `val.csv` 1,124,401 B, `test.csv` 1,162,607 B, `README.md`, `.gitattributes` | all three CSVs; the local sizes match byte for byte | nothing left out |
| TU Berlin GitLab `raman-kiwi-experiments` (API tree, one commit on 2025-04-10) | only `train/data.csv`, `val/data.csv`, `test/data.csv` | declared as a copy | there is no metadata, run id or time file. The note on why it is not the data (SNV-harmonised, 2,261 extra spectra) stands |
| RamanBench mirror `HTW-KI-Werkstatt/RamanBench/ecoli_fermentation` | one parquet (379 x 1,872, float32) and `metadata.json` | not read | I downloaded and compared it: the same 379 spectra and both targets. The files come in the order train, test, val, and the row order inside each file is kept. No extra column. It is a copy and nothing is missed |

**Column table**

| Column | Meaning | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| 1,870 bands `raman_390.63` ... `raman_3384.7` | Raw detector counts of a 10 s Raman spectrum of the cell-free supernatant, per cm-1 (card; paper Sec. 2.6) | yes: measured at line before the Cedex result arrives | int64, 1,379 to 13,690. No NaN, negative or zero values. No constant column (fewest distinct values: 107, `raman_3382.51`). No duplicate column or duplicate spectrum. The axis increases strictly in steps of 1.09 to 2.29. Only the names change (the prefix). The dtype probe flags 0 of 1,870 | fine | CLEAN-26, CLEAN-14 |
| `raman_390.63` (first edge) | first position of the grid | yes | its ratio to the next position is 1.005: a reading, not a fill | fine | spectra.md, edge pitfall |
| `raman_1712.93` | a hot detector pixel: above 1.5x its two neighbours on 284 of 373 spectra. It is the only position that does this on 10 or more spectra, and no spectrum has a one-off spike anywhere else | yes | kept and documented; it varies and is not a fill | fine | CLEAN-26 |
| `raman_3384.7` (last edge) | 3.23x its neighbour at the median; low (about 1,750 to 2,600) on the low-intensity spectra | yes | kept and documented; it varies from 1,747 to 6,768 and is not a fill | fine | spectra.md, edge pitfall (covers fills only) |
| `cultivation` | the run, rebuilt from the row order (24 levels, e.g. "train 07") | not an input: it is the grouping key only, excluded by `non_feature_columns` | category | fine | SPLIT-24 |
| `glucose_g_per_l` (target) | Cedex Bio HT glucose of the same supernatant, in g/L | no, it is the outcome | float64, 0 to 4.1411. 192 values are exactly 0 (51.5%); the smallest non-zero is 0.0279 | fine | CLEAN-15 |
| `Acetate` (raw, dropped) | the analyser's second reference | no: it is an analyser output and would leak as an input | dropped | fine | CLEAN-18 |
| `experiment_group` (built in `_load_raw`, dropped) | which released file a row comes from, i.e. the paper's random group | it is not a property of the sample | dropped; it lives on only inside the `cultivation` label | fine | CLEAN-3 |
| 6 raw rows with `Glucose` NaN (dropped) | three samples, raw positions 127-128, 209-210, 227-228 | n/a | dropped after the cultivations are built | fine; see problem 2 | CLEAN-15 |

I checked each SPLIT-32 arrival pattern and none applies:
- no window and no overwrite at the end of a period;
- no length or exposure, and no stand-in recorded at the end of the event;
- no figure looked up later for every row of an entity;
- no lag or counter of another row's target;
- no value fitted over the whole release: the HF bands are integer counts, not the repository's SNV matrix.

Step 4 has nothing to measure: the task is `Timeless` and no band has a missing value. There is no training weight.

**Problems, ranked by `principles.md`**

1. **P4/P3, a question for the curator (Weigh), not a leak: the spectrum against the hour in the run.** The hour is not shipped. It can be recovered from the raw order the same way the cultivation is, and the facility knows it when the sample is drawn. I compared predictors on GroupKFold(3) by cultivation (ridge on SNV plus a Savitzky-Golay first derivative, 11 points, order 2).

   | Predictor | MAE g/L |
   |---|---|
   | median dummy | 1.042 |
   | hour alone (per-hour mean from the training side) | 0.256 |
   | spectrum alone | 0.249 |
   | spectrum plus hour one-hot | 0.254 |

   - **Glucose by hour:** 3.20, 2.63, 1.75 and 0.47 g/L at hours 0 to 3, then 0.000 to 0.031 at hours 4 to 8. The spectrum predicts the hour at r 0.892.
   - **The spectrum is more than a clock.** Within a single hour it still tracks glucose: r 0.728, 0.478, 0.920 and 0.877 at hours 0 to 3, and r 0.716 pooled within hours.
   - **The hour wins in the feed phase.** At hours 5 to 8 the spectrum's MAE is 0.18 to 0.22, against 0.04 to 0.06 for the hour. On the 192 floor rows the spectrum's MAE is 0.206.
   - **Remedy:** no change to the definition. Using the spectrum alone is the source's soft-sensor task. The mildest remedy is one sentence in the notes that the hour, which the facility knows but the release does not carry, alone reaches about the spectrum's MAE.

2. **P4, missingness tied to the outcome; minor, needs a note.** All three samples without glucose sit at the switch from the batch phase to the feed phase. Each falls between a sample at 1.59 to 1.62 g/L and the next one at 0.0, and their acetate is present (0.26 to 0.30). So they are likely an out-of-range reading left blank rather than a random failure. CLEAN-15 (Must) drops them, and they are 3 of 190 samples, so the effect is negligible. **Remedy:** say in the notes where they sit.

3. **P5/P7, the citation.** Crossref for 10.1002/bit.70006 lists Madeline Altmann and Daniel Stors, and the HF card agrees. The `bibtex` has "Altmann, Jonas" and "Stors, Lucas". Volume, issue, pages and licence are right. **Remedy:** correct the two first names.

4. **P7, fine, recorded for completeness: overall intensity.**
   - The total intensity of a spectrum varies by up to 2.2x: row sums run from 3.23M to 7.23M, median 6.61M, and 62 rows are below 5.5M.
   - The two spectra of one sample can differ too: `test 00` has 3.23M and 4.73M at the same glucose.
   - The row sum barely tracks glucose (r 0.156), and the hidden-groups probe found no batch key (top candidate gap +0.059).
   - This is variation of the raw state that SNV removes, and CLEAN-26 ships it as is. The documented figures for the two detector artefacts reproduce.

**What I checked and found nothing.**
- No band is a copy, a constant, a fill or missing, and none is a code typed as a number.
- The best single bands are 2877 to 2937 cm-1 (R2 up to 0.623), then 1448 to 1459, 872 to 881 and 1048 cm-1. These are C-H stretch and CH2 deformation bands of the organics in the sample, measured at the prediction point.
- On none of the 60 splits does a test row have an exact copy in training.
- `cultivation` never enters the inputs, and acetate, the only post-outcome column, is dropped.
- The shipped frame is shuffled (CLEAN-23). The time probe's `sorted_by_target` flag is about the raw order only.

</details>

<details><summary>Second round 2026-12-11: Split audit</summary>

**Split auditor, raman_ecoli_fermentation (second round, fresh panel, 2026-12-11)**

**Verdict: right with notes.** Grouping by the cultivation, 20 repeats of 3 folds, `Timeless`, leaf `L-EXP.item`, is the split I reach. Nothing here needs a re-split. One weighing for the curator: the cultivation hold-out mostly tests another run of a setup the training side already holds. I measured what that is worth: removing a held-out run's same-setup runs from training costs ridge +7.9% MAE and LightGBM +11.6%. No key that may be shipped can remove this (SPLIT-24), so the remedy is a note with the numbers. There are also two wording fixes in the split text.

Everything was loaded through `from_definition(raw=True)`. I could not reach the paper's full text: Wiley returned 403, PMC returned a browser check and Europe PMC returned 503. The arXiv preprint 2504.11234v1 does not contain the 24-run experiment. It does say the platform runs "up to 48 mini bioreactors in parallel". The paper's account of how the runs were scheduled is therefore unread.

**The tree (SPLIT-36), walked from `Experimental Results`**

| question | answer, from what it reads | next |
|---|---|---|
| `[EXP.meets]` | The use case (TS, from Sec. 2.3 as quoted) is the facility's at-line samples in cultivations it runs next. A new cultivation is a new item of the kinds the data contains. The source's own division is random by cultivation. | `[EXP.repeated]` |
| `[EXP.repeated]` | Yes. 7 to 9 hourly samples per cultivation, two spectra per sample. The 24 runs are recovered exactly as consecutive blocks of the raw order (SPLIT-24's block pattern). | `[EXP.item-count]` |
| `[EXP.item-count]` | 24 cultivations, at least 3. Every test fold holds 8. | **`L-EXP.item`**, Grouped · `Timeless` |

This is the same leaf as `split_leaf`, and the definition ships its split and tag. Two other readings would leave this leaf. I would raise them, but neither should change the split:

* Read the use case as "later samples, one after another" and you reach `[ORDER.order]`. No order across cultivations can be checked: the files are random groups, and within a file the runs sit sorted by setup, with nothing dated to check the order against. So the walk ends at the forced step, and with the agent's "no" at every person question it reaches `L-FORCED.groups`. That leaf gives the same cultivation split under the tag `ForcedGroupedFromTemporal`.
  - I keep `Timeless`. Glucose is a property of the drawn sample, and spectrum to concentration is a calibration.
  - The open risk is drift across campaigns (instrument, medium lot), and the time basis already names it as untested.
* Read the use case as "a new process condition", which is what high-throughput bioprocess development does. Then `[EXP.meets]` takes "a kind the data does not contain".
  - At `[EXP.kind-key]` the only way to compute the setup is from the glucose trajectory, which is the label, so the answer is no.
  - That leads to `L-EXP.no-kind-key`, which prescribes random rows. Random rows would be a weaker split than the item grouping the data does allow.
  - **No leaf fits when the kind cannot be computed but the items repeat.** That is a tree gap for a reviewer, not a reason to move this dataset.

**How the data was collected, against the record**

* **Collection facts.** `Samples: Over Time`, `Time: Within Entity`, `Entities: Recur` and `Experimental Results` agree with the raw files. Each file is in acquisition order, and every run opens at 2.73 to 4.14 g/L and is drawn down to 0.
* **Time probe.** No calendar: Spearman of target against raw position 0.026, lag-1 autocorrelation 0.75, flag `sorted_by_target` (p 0.028). The within-run drawdown explains all three.
  - There is no time column and no label delay at issue.
  - No labels are in flight: every label is a same-sample analyser reading, final in the release, and whole runs are held out.
* **Segmentation.** It holds on the raw sequences, which I printed per file.
  - Each block starts at a fresh-medium level and falls monotonically, apart from one rise to 0.48 in `val 03`. Runs hold 7 to 9 samples.
  - `test 01` (2.75, 1.23, 0, ...) looks like a setup-A run missing its hour-1 sample, and `train 00` against `test 00` like an offset by one sample. That explains most of the "3 of 24 without a twin".
* **Recurring entities across the split.** Replicate spectra of a sample stay together, since the cultivation is coarser. The cultivation is not a model input: `ProbeInput.feature_cols` excludes it, although the README lists it under the feature types as categorical.
* **Hidden groups and group probe.**
  - The hidden-groups probe finds no hits. Its top band candidate `raman_2990.87` has a gap of +0.059 against a fold SD of 0.082, and the bands are smooth values rather than ids.
  - Near copies make up 4.0% of rows, with a gap of +0.039.
  - The group probe gives LightGBM R2 0.758 IID against 0.735 grouped (+0.023).

**Problems, ranked (all P4)**

1. **The cultivation hold-out keeps the held-out run's setup in training. The size is now measured, and it is a weighing for the curator.** Rules: SPLIT-1, SPLIT-24, SPLIT-25 (Weigh/Should, not a Must breach).

   I clustered the 24 glucose trajectories (diagnostic only, built from the label). They fall into about five setups by starting glucose and drawdown: ~2.75 (5 runs), ~3.05 (6), ~3.0 (6), ~4.1 (3), and singletons. Runs of one setup sit adjacent within each file and are spread across the files.

   | measure, over the shipped 60 folds (480 test runs) | value |
   |---|---|
   | test runs with a same-setup run in training | 82.1% |
   | test runs with a run tracking them within 0.044 g/L in training | 67.5% |
   | folds that hold out a whole multi-run setup | 3.3% |

   I tested whether those siblings help, on the 20 runs whose setup has siblings. Each run is held out and scored three ways: trained on all other runs, trained on the other setups only, and trained on a random draw of the other runs of that same count. The last two differ only in whether siblings are present.

   | model | all other runs | other setups only | random runs, same count | cost of losing the siblings (95% bootstrap over runs) |
   |---|---|---|---|---|
   | ridge, SNV + SG1, 390-1800 cm-1 | 0.208 | 0.234 | 0.216 | +0.017 MAE, +7.9% (+0.006 to +0.029) |
   | PLS 10 comps, same input | 0.216 | 0.230 | 0.228 | +0.002, +1.0% (-0.006 to +0.010) |
   | LightGBM, raw counts | 0.373 | 0.430 | 0.386 | +0.045, +11.6% (+0.020 to +0.073) |

   A second view of the same thing, from ridge MAE across splits:

   | split | ridge MAE |
   |---|---|
   | shipped cultivation folds | 0.218 (SD 0.019) |
   | random samples, replicate spectra kept together | 0.219 |
   | random rows | 0.212 |

   - **What the split tests.** The cultivation key costs a linear model nothing over a random-sample split. It mostly tests another run of a known setup, and flexible models on raw counts gain the most from that. The definition already says this in words (TS.split, fit_reason, splits_comment); what is new is the size, and that the benefit grows with model flexibility.
   - **Why it cannot be fixed by a key.** A setup key is a similarity cluster on the label (SPLIT-24), and SPLIT-25 forbids grouping on a guess.
   - **Is it a reason to retire?** SPLIT-25 asks whether the split "still rewards recognising an unrecorded group". For ridge and PLS it hardly does; for LightGBM it does modestly. My answer is no: the source's own random split by cultivation keeps the same siblings, the effect is under an eighth of the error, and it changes no ranking I ran (ridge stays ahead of LightGBM under both).
   - **Mildest remedy:** a note with these numbers in the notes and the `splits_comment`.

2. **The split text checks the segmentation against itself and calls it the paper's division.** Rule: SPLIT-24's "checked" (a key built from the data is checked against something independent).
   - The code comment, CN-3 and the docstring say nine, seven and eight "is the division the paper states (Sec. 2.6.4, ... three random groups of eight)". 9/7/8 is not 8/8/8.
   - The build guard `[9, 7, 8]` only re-checks the segmentation's own output.
   - The blocks themselves are unambiguous, so the split stands.
   - **Remedy:** say that the guard pins the recovered counts, that they differ from the paper's "eight" per group, and that the release's val and test files match the repository's by reference values.

3. **The near-twin figure in the `splits_comment` is framed for the old key.** Rule: SPLIT-36 (the comment explains the shipped split).
   - "the nearest run in another file tracks it ... for 21 of the 24" made sense when the file was the group.
   - Under the cultivation key, a sibling in the same file can also sit in training. The relevant numbers are 82.1% and 67.5% of test runs (problem 1).
   - **Remedy:** reword with those numbers.

**Checks that hold**

* **Repeats and fold shape (SPLIT-33).**
  - The scored unit is the row (per-spectrum predictions, the source's own; SPLIT-23), and the training sides hold 239 to 257 rows, under 500, so 20 repeats of 3 folds is right.
  - There are 60 distinct training sides. Test folds hold 116 to 134 rows, at least 33.
  - 24 groups clears the three-group floor, so `groups_below_floor` does not apply.
  - The accepted `groups_test_groups_few` (8 test groups where 20 are asked for) is reasoned: 24 runs is the whole study.
* **Cold start (USE-10).** A running cultivation's earlier analyser readings would arrive later, but the source's estimator reads only the spectrum, so `context="none"` matches the source.
* **The paper's split as a reference (ridge MAE).**
  - Trained on the train file and scored on the test file: 0.275, close to the paper's 0.27 from its CNN with 2,261 extra spectra. Train plus val: 0.236.
  - The released files as 3 folds give 0.213 (SD 0.024), against 0.218 on the cultivation folds.
  - Moving from the files to cultivations gave up a fixed comparison and gained 60 training sides, and the two scores agree.
* **Temporal checks: not applicable.** There is no time column, and nothing is issued ahead of the sample.

**For the main session:** I reach the same leaf, `L-EXP.item`. The tree gap ("new condition" with no computable kind key while items repeat) goes to a reviewer as a question no answer fits. Problem 1 is a weighing call for the curator, with the numbers above. Problems 2 and 3 are wording.

</details>

<details><summary>Second round 2026-12-11: Domain practitioner</summary>

**Domain practitioner: raman_ecoli_fermentation (second round, fresh panel, phase A)**

**Verdict.** I would put the fit at **approximate**, not the declared `direct`. The definition is right that the actor and the decision are real: a spectrum-only glucose sensor for an at-line feeding controller. But the paper's own SOP trains the model before a run and applies it to that new run. The hold-out here is mostly a parallel replicate of a run that is already in training (21 of 24 have a near-twin), so the split does not mirror that deployment. USE-8's qsar_oral_toxicity precedent treats this kind of gap as approximate. The metric scores the decision: **yes**, MAE in g/L.

**Who I am and the decision.** I run fed-batch E. coli cultivations, in parallel, on a 48-reactor mini-bioreactor robot (bioREACTOR 48 on a Tecan EVO). Hourly samples are centrifuged. The supernatant goes to the Cedex Bio HT analyser, whose results arrive "on the order of tens of minutes" later (Kim/Krausch et al., arXiv 2203.07211). A model-based estimator and MPC decide the glucose feed pulses from these readings. The Raman setup returns a glucose estimate within 45 s per sample (Lange et al. 2025, abstract and Sec. 3.2), and the estimate is "written to the database to allow other models to use them for adjusting feeding strategies" (Sec. 2.3). The SOP in the paper's appendix (Table C2) says to train the model a few days before the experiment, store it in the database, and apply it during the run.

**1. Inputs at the prediction point**
- **The spectrum:** yes. In the field (PAT soft sensors, PLS/CNN calibrations), a calibration model reads the spectrum alone. The time, the feed history and DOT are fused downstream by the estimator. So shipping the spectrum alone is right for the sensor component (USE-3, USE-6).
- **What I would always have and the table withholds:**
  - **Which two spectra come from one sample.** They are recorded in one measurement call under one sample label. This is the most consequential omission (gap 3 below).
  - **The sample's place in the run** (hour since inoculation, batch or feed phase).
  - **The reactor's earlier analyser values.**

  The last two belong to the estimator, not to the calibration model, so leaving them out is defensible. They still matter as a yardstick: a "clock" that knows only the sample's ordinal in its run predicts glucose as well as the spectrum does (table below).
- **Inputs I would not have:** none. No column ships that postdates the spectrum.

**2. Target**
- The Cedex glucose in g/L is the number my estimator consumes, so it is what I act on, not a proxy (USE-5). A number is the right form.
- The analyser's floor (192 of 373 rows at exactly 0, kit limit 0.020 g/L) is a real state of a glucose-limited culture, not a placeholder.
- In the feed phase, the controller's real question is "is glucose accumulating?", and **acetate** (overflow) answers it at least as well. Dropping acetate removes the analyte the estimator leans on once glucose sits at the floor. This is a choice to note, not an error. The record says the benchmark runs acetate separately.

**3. One row vs one decision; test data**
- One row is one 10-s spectrum, but my decision unit is one sample: one reactor at hour t, two spectra. All samples but one have exactly two spectra, so per-row MAE weighs samples equally (MET-17 is not triggered). The gap lies in the inputs: I would average the two predictions, and the table does not let a model know which rows pair up (`context="none"`, no sample id).
- The test data are held-out cultivations of the same campaign, platform and instrument. Kim/Krausch et al. describe "24 parallel experiments" on this platform. That strongly suggests, though I could not confirm it, that the 24 cultivations are one or a few parallel campaigns measured on the same days. Then the hold-out never meets a new day, a re-cleaned cuvette, a new campaign's conditions or instrument drift, which is exactly what the SOP's deployment meets. The definition says "the split cannot test a later campaign" and names the near-twins. Under USE-8, a split that stands in for the deployment with a known gap is approximate: qsar_oral_toxicity was set approximate with 16.3% close analogues; here 21 of 24 held-out runs have a near-twin.

**4. Would I use it / trust it**
- I would use a model at the measured level as a fast read of the **batch phase**. There it clearly beats the schedule: MAE 0.285 vs 0.468.
- I would not use it in the **feed phase**. There every spectrum model sits near 0.21 g/L MAE against a truth of about 0 to 0.07 g/L, and it detects accumulation poorly (ROC AUC 0.65 for glucose > 0.05 on feed rows; only 14 such rows).
- Distrust 1: the C-H stretch region (2800-3050 cm-1) carries a **clock**. The paper (Sec. 3.3, Fig. 4) says ethanol from the needle disinfectant shows in the spectra and fades over the run as cells grow. Across feed-phase samples, where glucose is flat at the floor, a ridge on 2800-3050 cm-1 alone predicts 0.485, 0.456, 0.327, 0.291, 0.128 and 0.038 g/L for sample numbers 4 to 9. The notes say the probe's best single band sits at 2877-2937 cm-1 on every split; that is likely partly this artefact. A model reading it would break when the washing protocol changes.
- Reassurance: a preprocessed fingerprint model does not lean on it. Removing the ethanol band at 860-900 cm-1 moves MAE from 0.248 to 0.253, and in the feed phase the glucose band at 1120-1130 cm-1 has r = +0.002 with the sample number.

**Measured.** These are my own 20 repeats × 3 random folds over the 24 cultivations, not the shipped splits. The cultivations and sample ordinals are rebuilt with the definition's `_cultivations` and the published row order, on 373 rows. The spectrum model is a ridge on SNV plus a Savitzky-Golay first derivative (11 points, order 2) over 390-1800 cm-1. "Clock" is the training median glucose at the same sample number.

| model | MAE (SD over repeats) | MAE batch rows, samples 0-3 (n=185) | MAE feed rows, samples 4+ (n=188) | ROC AUC glucose > 0.1 |
|---|---|---|---|---|
| clock (sample number only) | 0.242 (0.009) | 0.468 | 0.019 | 0.950 |
| spectrum ridge | 0.246 (0.007) | 0.285 | 0.208 | 0.968 |
| spectrum + sample number | 0.233 (0.011) | 0.294 | 0.173 | 0.972 |
| spectrum, two spectra of a sample averaged | 0.202 (0.008) | 0.245 | 0.159 | 0.973 |
| training median | 1.044 (0.002) | 2.075 | 0.029 | 0.485 |

Two of these numbers differ from the definition's notes:
- **Pair averaging:** I measured 18% (0.246 to 0.202), where the notes say "6.3%". The model and folds differ, so the size of the gain should be re-measured on the shipped splits.
- **Ridge MAE:** I got 0.246 against the notes' 0.276 on the shipped folds, the same order.

**Gaps, ranked by how much they change the task**
1. **The hold-out is not the deployment** (split, USE-8, USE-10). The SOP deploys a model trained before the run onto a new run. Here a held-out run usually has a parallel twin in training (21 of 24, median 0.044 g/L apart per the notes), and probably shares its campaign and days. Nothing in this release can test a new campaign. This is the reason I would set the fit to approximate.
2. **Half the score comes from a regime where the spectrum adds nothing over the schedule.** Overall, a spectrum-only model (0.246) ties the clock (0.242). The spectrum's value is all in the batch phase. A benchmark score here mostly measures batch-phase calibration, diluted by about 190 floor rows, and a method that learns to predict 0 for "late-looking" spectra (via the ethanol clock) gains on them. This is honest difficulty, not a defect, but `fit_reason` and the notes should say so with the clock baseline beside the spectrum models (TP-11: the field's 0.27 g/L).
3. **The sample identity is withheld.** I always know which spectra are replicates, and averaging them is worth 18% here. Either declare the sample as scoring context or say plainly that the score is per spectrum without pairing. The notes call the twin "findable from spectra" (42-51%); in practice it is known, not found.
4. **The C-H stretch ethanol clock.** This is a process artefact (needle disinfectant carry-over) that correlates with glucose through time (r = -0.55 with sample number on feed rows). Name it in the notes beside the two detector bands, since it explains the single-band probe's pick.
5. **Acetate dropped.** This is fine under CLEAN-18. In the glucose-limited phase, acetate is the more control-relevant reading.

**What an expert would change**
- Set `fit="approximate"` and name the gap: same-campaign parallel replicates, not a later campaign or day.
- Add the clock baseline and the batch/feed split of the error to the notes, so a score near 0.25 is read correctly.
- Let the model see the replicate pair: a sample id as context, or score the sample's mean prediction.
- Note the ethanol C-H artefact.
- Ask the authors (or check the GitLab repository's metadata) how many campaigns and days the 24 cultivations span; if they span several, a by-campaign split would test the real deployment.

**Metric (yes): MAE in g/L, the source's metric**
- It is the paper's single reported error: 0.27 g/L glucose, 0.06 g/L acetate (Sec. 3.3). Under MET-5 that is "a paper that reports one metric", so the source's metric, with nothing better argued.
- MET-1: an absolute error in g/L is the tolerance I think in for an estimator's measurement input, and since every sample has two rows, per-row scoring is per-sample scoring.
- MET-6 to MET-9 do not apply: this is a continuous concentration with no threshold, cost or k fixed by the source. The MET-8 regression fallback (`rmse`) would weigh batch-phase misses more but has no claim over the source's MAE.
- I would choose MAE too, reported additionally by phase.

**Sources**
- Lange et al. 2025, Biotechnol. Bioeng. 122(10), https://doi.org/10.1002/bit.70006. Full text read via PMC BioC (PMC12417782): Sec. 2.3, 2.6.1, 2.6.4, 3.2, 3.3, Appendix C (SOP, Table C2).
- Kim, Krausch et al., "Model predictive control and moving horizon estimation for adaptive optimal bolus feeding in high-throughput cultivation of E. coli", https://arxiv.org/abs/2203.07211 (ar5iv HTML): hourly sampling, delays of tens of minutes, 24 parallel experiments, glucose pulses as the MPC decision.
- Krausch et al. 2022, "High-throughput screening of optimal process conditions using model predictive control", https://publications.ait.ac.at/de/publications/highthroughput-screening-of-optimal-process-conditions-using-mode/ (abstract only).
- The definition, its README, the record's front matter and `## Comments`, and the raw files of the Hugging Face release.
- Rules cited: USE-3, USE-5, USE-6, USE-8 (qsar_oral_toxicity case), USE-10, MET-1, MET-5, MET-6 to MET-9, MET-17, CLEAN-18, TP-11.

</details>

<details><summary>Second round 2026-12-11: Blind review</summary>

**Verdict:** Include with small changes. This is a real at-line bioprocess monitoring task. The grouped split by cultivation is honest, I found no leaking column and no copies across groups, and the signal is real but not trivial. The changes: keep `cultivation` out of the features, document the two spectra per sample and the half-zero target, and accept that this is wide spectral data, not typical tabular data.

**What the task is.** It predicts supernatant glucose (g/L) in *E. coli* fed-batch mini-bioreactors from a Raman spectrum (1,870 wavenumbers, 390–3385 cm⁻¹). The use is at-line monitoring: the spectrum would replace or speed up the Cedex HT analyzer reading that drives feeding and process decisions in a high-throughput lab. The HF card says: "Samples were automatically collected hourly, centrifuged … the latter was used for both metabolite analysis and Raman measurements. Two Raman spectra of ten seconds each were recorded per sample." The paper (Lange et al. 2025, Biotechnol. Bioeng.) reports glucose MAE 0.27 g/L. My grouped ridge baseline gets MAE 0.256, which is consistent.

**What I checked**

| Check | Result |
|---|---|
| Shape | 373 × 1872: 1,870 integer `raman_*` count columns, float target, categorical `cultivation`; no NaN |
| Raw HF source (train/val/test CSVs) | 379 rows, columns = wavenumbers + Glucose + Acetate. **No cultivation ID in the source.** The 6 rows with NaN glucose were dropped (2 train, 4 val) |
| `cultivation` reconstruction | 24 groups (train 00–08, val 00–06, test 00–07), 13–18 rows each. I rebuilt them from raw row order, where glucose resets about every 14–18 rows. Every group I checked matches a contiguous raw block with a sensible batch-then-feed glucose curve and a sensible acetate curve |
| Exact duplicate spectra | 0. Highest raw correlation between rows of different groups is 0.99987; no pair is above 0.99999 |
| Target | 192 of 373 (51%) are exactly 0; the rest run 0.03–4.14 g/L. 90 non-zero values occur exactly twice (the two spectra of one sample) and one occurs once |
| Nearest neighbour in another group (SG-derivative space) | 63% of rows have their nearest neighbour in another group. But predicting from that neighbour's target gives RMSE 0.71, so there are no copies carrying labels |

Grouped CV, 5 repeats × 3 folds by cultivation:

| Model | RMSE | R² | MAE |
|---|---|---|---|
| Predict train mean | 1.315 ± 0.046 | −0.005 | 1.190 |
| Ridge, raw counts | 0.595 ± 0.043 | 0.793 | 0.466 |
| Ridge, SNV + Savitzky-Golay 1st derivative | 0.342 ± 0.028 | 0.931 | 0.256 |
| PLS(10), same preprocessing | 0.345 ± 0.024 | 0.930 | 0.259 |
| PLS(5), SNV only | 0.630 ± 0.239 | 0.733 | 0.359 |
| LightGBM, raw | 0.662 ± 0.064 | 0.742 | 0.434 |
| ExtraTrees, raw | 0.653 ± 0.083 | 0.747 | 0.417 |
| Original HF split (train+val → test), ridge on derivative | 0.356 | 0.934 | – |
| Original HF split, LightGBM raw | 0.772 | 0.692 | – |

Ridge on the derivative, scored only on non-zero-glucose rows, still gets R² 0.91 (RMSE 0.33). So the score is not just telling the batch phase from the feed phase.

**Concerns, most to least serious**

1. **Held-out cultivations probably come from the same campaign.** The platform is a 48-reactor bioREACTOR 48 run by one liquid-handling robot. The 24 curves are very alike: start glucose near 2.75, 3.0 or 4.1 g/L, depletion after about 4 h, then the feed phase. I could not find whether these 24 cultivations ran in one experiment or several; the source has no run or date column. If it was one run, holding out a cultivation means "new reactor, same day, same medium batch, same instrument state," which is optimistic compared with deploying on a new campaign. Change: if the authors or the GitLab repo give a run ID, group by run or report it. Otherwise state the limitation in the task metadata. I would not exclude over this.

2. **`cultivation` must be a group column only, not a feature.** Its levels encode the original HF split ("train 00", "test 03"). Every held-out level is unseen in training, so as a feature it is useless at best, and it differs from all other rows in type. task.md says only that the split is grouped by it. Change: drop it from the feature set explicitly, or rename it to neutral IDs.

3. **The group IDs are reconstructed, not given by the source.** The HF CSVs have no cultivation column, so the preparer must have inferred the boundaries from row order and glucose resets. My checks agree with that reconstruction: contiguous blocks of 7–9 hourly samples × 2 spectra, matching the stated batch (~4 h) plus feed (~3–4 h), with monotone acetate and glucose within each block. If a boundary were wrong, two cultivations would merge, which is harmless for leakage. Change: document how the IDs were derived.

4. **Two spectra per sample, same label.** 90 of 91 non-zero samples appear as exact label pairs, and most zero rows are presumably pairs too. The grouped split keeps both spectra of a sample on the same side, so there is no leak. But the effective sample size is about 186, not 373. Change: document it. Averaging the pairs is optional; I would keep both, since replicate spectra are realistic input.

5. **The target is half zeros.** 51% of rows are exactly 0, and values such as 0.028 and 0.066 also occur. These zeros are the glucose-limited feed phase, and probably also readings below the analyzer's quantification limit set to 0; I could not confirm the Cedex limit. This is physically right, not an error, but RMSE and R² are partly driven by getting the phase right. Change: document it. No transformation needed.

6. **Fit for a tabular benchmark.** There are 1,870 highly collinear, ordered spectral features and only 373 rows. Tree ensembles on raw counts (R² about 0.74) lose badly to linear models on derivative-preprocessed spectra (R² about 0.93). That makes the dataset discriminative, but mostly about whether a method handles spectral structure or scaling. If the benchmark is meant to be about heterogeneous tabular data, this is out of scope. It is also already part of RamanBench (arXiv 2605.02003), which uses random 80/20 splits; spectrum pairs would leak there, and the grouped split here is better. Overlap with RamanBench, which reports TabPFN results, might matter for keeping the benchmark free of contamination.

7. **Minor items.**
   - One unpaired spectrum (0.737 g/L in train 05).
   - Glucose rises again in the late feed phase in a few cultivations (for example 0.477 g/L, and 0.304 after zeros); this is plausible accumulation.
   - The spectra are integer counts with no baseline correction, which is fine to leave to the models.
   - task.md names no training-weight column, so there is nothing to judge there.

**What I could not check**
- The full Lange et al. 2025 paper: Wiley returned 403 and PMC showed a browser check. Only the abstract's MAE 0.27 g/L for glucose and 0.06 g/L for acetate was reachable through search.
- The TU Berlin GitLab repo: it also showed a browser check.
- So I could not confirm the number of runs or campaigns, the conditions varied per reactor, the Cedex detection limit or how values below it were coded, or how the authors split the data.
- The RamanBench HTML did not show its section on this dataset in the part I read.

Sources: [HF dataset card](https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation), [RamanBench arXiv 2605.02003](https://arxiv.org/abs/2605.02003), [Lange et al. preprint arXiv 2504.11234](https://arxiv.org/html/2504.11234v1), [Paper DOI 10.1002/bit.70006](https://doi.org/10.1002/bit.70006), [PMC12417782](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12417782/).

</details>

<details><summary>Second round 2026-12-11: Task gamer</summary>

**Verdict:** I could not find a way to game this task that a participant can use. No exploit built from the kit beat the honest models by more than noise. The only real structural weakness is that all 24 cultivations seem to come from one parallel run, so training and test rows share measurement sessions. I measured that at 0.027 MAE, but I could not separate it from ordinary loss of coverage.

Metric is MAE, lower is better. All scores are the mean over the 60 shipped splits unless marked otherwise.

**Honest models**
- Untuned LightGBM on the raw counts: **0.4690** (per-split range 0.398–0.550).
- Better honest model, PLS with 15 components on SNV plus a Savitzky–Golay first derivative, clipped at 0: **0.1772** (0.135–0.222).
- Best honest model, a LightGBM fitted on the out-of-fold PLS predictions: **0.1566**. It gains −0.021 per split on average (range −0.061 to +0.025) because it learns the floor at zero.
- Predicting the training median scores 1.046. For comparison, the paper's CNN reports 0.27 on its own train/val/test split.

**Exploits, ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Average each test row with its replicate spectrum (same sample, same label), using the true pairs | 0.1772 (PLS) | 0.1591 | −0.018 [−0.032, −0.007] | Yes: both 10 s spectra exist before the analyser reading | None needed. Optionally ship a sample id or the averaged spectrum. |
| 1b | Same, but finding the partner in the test set by mutual nearest neighbour | 0.1772 | 0.1856 to 0.2453 | worse | n/a | none |
| 2 | Detector-edge "session fingerprint" (raw counts at 3370–3385 cm⁻¹ plus the row minimum) stacked on PLS | 0.1566 (stack control) | 0.1691 | +0.0125 [−0.013, +0.033] (worse). Random-column control: +0.025 | Partly: a model trained on a past run would not have this mapping | none |
| 3 | True sampling hour (from the source file's row order) stacked on PLS, as an upper bound for any time proxy | 0.1566 | 0.1551 | −0.0015 [−0.030, +0.065] | Yes: process time is known when the sample is drawn | none |

**Flaws that hurt (or flatter) an honest model**

| What is wrong | Honest choice | Benchmark score | Restricted score | Fix |
|---|---|---|---|---|
| Training rows come from sibling reactors sampled in the same hour and measured in the same Raman session. A deployed model would not yet have those labels if run in parallel, or would come from another run. | Drop training rows from the test row's hour | 0.1772 | 0.2042 (+0.027). Dropping a different hour instead: 0.1761 | Group the split by experimental run (needs more runs), or say plainly that results are within-run |

This flaw flatters every model rather than hurting the honest one. Part of the +0.027 is lost coverage, not lost session information: the hour-0 rows are the only ones with glucose up to 4.1. Data with the same protocol from a second run would decide how much is which.

**Findings**

1. **Replicate pairs.**
   - The source records two spectra per sample, and every non-zero label appears exactly twice.
   - The grouped split keeps each pair on the same side, so the pairs do not leak across the split.
   - Averaging a pair's PLS predictions gives −0.018, but only with the true pairing, which I took from the source row order.
   - The two spectra are noisy, so the nearest neighbour is the partner in only 10–41% of rows. Averaging with the pairs that can be found from the kit makes the score worse (0.186–0.245).
   - This is information a deployed system has, so it is signal, not an exploit.

2. **Measurement-session fingerprint.**
   - The row minimum, which sits at 3380 cm⁻¹ at the detector edge, is explained 50% by sampling hour and only 4% by cultivation. It also separates the batches of 8 reactors sampled together; hour 0 is about 1400 in one batch and about 1460 in the others.
   - Edge columns alone predict glucose at 0.84 (versus 1.05 for the median), because hour sets glucose: hours 0–2 are high and hour 4 onward is 0.
   - Added to PLS they bring nothing, because the chemistry already carries the hour.
   - A model applied to a new run would not have this mapping. Here it carries no gain, so no fix is needed.

3. **Single parallel run.**
   - The paper describes 24 E. coli fermentations with hourly sampling on one 48-reactor liquid handler, randomly split 8/8/8. The HF file actually yields 9/7/8 cultivations when split where glucose jumps back up.
   - Every test row therefore has same-hour siblings in training: the +0.027 above.
   - The mildest fix is to state that the score is within-run. A real fix needs cultivations from several runs.

**Attacks that found nothing**
- **Row order:** correlation of target with row position is −0.05. The next row is from the same cultivation 4% of the time (chance 4%). Rows are shuffled.
- **Formats:** every spectral value is an integer, last digits are uniform (each about 0.100), and there are no missing values. A LightGBM on format-only features (spike count, odd share, trailing-zero share) scores 1.044, the same as the median at 1.046.
- **Row summary stats:** min, max, argmax, SD and diff SD give 0.694. That is chemistry and intensity, weaker than PLS.
- **Copies across the split:** there are no duplicate spectra. The label of the nearest training row from another cultivation (SNV distance) scores 0.308, worse than PLS.
- **Reconstructing test cultivations to use their trajectory:** the nearest neighbour, excluding the replicate, is in the same cultivation only 6–10% of the time (chance 4%). The trajectory attack is not feasible.
- **Columns from after the prediction point:** acetate, also measured by the analyser, is correctly dropped. Spectra are taken before the glucose reading.
- **Not applicable:** there is no weight, no time column and no whole-table scaling (the counts are raw).
- **Noise check:** adding a random column to the LightGBM baseline moves its score by 0.468–0.471 across 5 seeds (first 30 splits). Adding random columns to the stack costs +0.025.

**Kit compared with the published file**
- Looking the rows up works: all 373 kit spectra match the HF CSVs exactly, labels included.
- The preparation dropped 6 rows (3 samples) with missing glucose and dropped Acetate.
- It added `cultivation` by cutting the file order where glucose resets (train 00–08, val 00–06, test 00–07). Each segment starts with high glucose and low acetate, so the cuts look right.
- The GitLab copy holds SNV-preprocessed spectra (838 points) plus about 2,260 extra calibration spectra. It has no timestamps or reactor ids.

**What I could not check**
- Whether the cultivations really span only one run, and the actual reactor layout or feed design. The paper does not publish this.
- Cross-run transfer, which would show how optimistic the same-session training is.
- The RamanBench paper's own split for this dataset.
- The full PMC page was blocked by a captcha; I read the Europe PMC full text instead.

The sampling hour and sample ids come from the source file's row order. I used them only for analysis and oracles, never as a participant feature.

Sources:
- [HF dataset](https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation)
- [Lange et al. 2025, Europe PMC full text of PMC12417782](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12417782/)
- [arXiv 2504.11234](https://arxiv.org/html/2504.11234v1)
- [RamanBench arXiv 2605.02003](https://arxiv.org/abs/2605.02003)
- [GitLab raman-kiwi-experiments](https://git.tu-berlin.de/bvt-htbd/kiwi/tf3/raman-kiwi-experiments)

</details>

<details><summary>Second round 2026-12-11: Precedents</summary>

**Precedent check, raman_ecoli_fermentation (fresh panel, phase A, 2026-12-11)**

**Summary.** I checked twelve choices in today's definition against the closest precedents and the register. I did not read the record's `## Review` or `decisions.md`.

- **Consistent: nine.** The split leaf, the group key, the fold shape, the move off the files, the accepted warnings, the scored unit, the spectrum and its bands, the dropped rows and columns, and the kept outside-lookup note.
- **Three departures need the curator:**
  1. Fit `direct` despite a twin overlap that the definition itself calls "the gap" (USE-8; qsar_oral_toxicity reads approximate for a smaller overlap).
  2. MAE declared as the source's metric with no MET-5 argument, while Lennart's latest MET-5 call went the strict way. The choice moves the ranking here.
  3. The `Multi-target` tag is kept on a record whose folder ships one target, against CLEAN-18. This is the third definition doing so, so an amendment is due.
- **Two wording errors, no decision needed:** the cultivation check is described as "the division the paper states" when the paper says 8/8/8, and the notes say the repository is declared as a copy when it is not.

**Choices against precedent**

| Choice | Verdict | Closest precedents |
|---|---|---|
| Split leaf L-EXP.item, group = cultivation, `Timeless` | consistent | concrete_compressive_strength, micro_mass, musk (the leaf's examples); time probe shows no order effect (raw order p 0.028, size 0.026) |
| Cultivation rebuilt from row order plus the glucose rise to fresh medium (SPLIT-24) | consistent | in_vehicle_coupon_recommendation (consecutive blocks in file order); santander_transaction_value (2026-11-06, Andrej: links confirmed through the target). The rule comes from how the data were recorded (fed-batch starts on fresh medium), with a wide margin (lowest start 2.732 g/L, largest rise inside a run 0.477). My per-run listing shows every block opening at 2.73-4.14 g/L. |
| Not grouping twin runs together | consistent | SPLIT-24 bars similarity clusters (emscad); boreal_postfire_lichen_biomass (2026-11-10, Andrej) kept plot over burn and noted the effect |
| 20x3 folds over 24 groups, 8 test groups, `groups_test_groups_few` accepted | consistent | maize_nam_flowering_time (25 families, 8-9 per fold, 3x20, accepted, signal measured). SPLIT-33: train side 239-257 rows, under 500, so 20 repeats. The three-group floor passes. |
| Leaving the source's three files | consistent, reason stated | raman_mlrod (2026-11-27, Andrej) kept the source's split, but that split was a designed transfer (reference maps against slabs). Here the paper says "three groups at random", and the files give 3 training sides against 60. Andrej's change from issue 2 to issue 4 followed a new fact, so it is not drift. |
| Scored unit is the spectrum (prediction_unit row, replicates grouped) | consistent | raman_fuel_handheld (group = sample, unit row); pancreatic_cancer_mouse_detection (group = mouse, unit row); spectra.md under SPLIT-23. Paper Sec. 2.6.4 scores "unseen spectra". |
| Floor at 0 kept, `task_target_value_dominant` accepted | consistent | sat11_hand_algo_runtime and asp_potassco_classification keep censored values. houses drops a top cap (true value unbounded); the NCI screen is "no regression target" (97% not reached, unbounded). What sets ecoli apart is documented: the floor interval is 0 to 0.020 g/L, about a tenth of the best MAE. |
| Spectrum `raw`; detector bands 1712.93 and 3384.7 kept | consistent | CLEAN-26 drops only constant, copy or fill bins (open_soil_spectral_library's 600 cm-1 fill, Lennart 2026-11-05). Both bands vary (334 and 338 distinct values). |
| Acetate and the 6 unlabelled rows dropped; `experiment_group` out of the inputs | consistent | raman_fuel_handheld names its second analyte as a companion (2026-11-27, Andrej); the file column is a random assignment, not a property of the sample |
| "Potential leak, kept on purpose" (trajectory lookup through the public release) | consistent | gse40279_methylation_age (published clocks) and nci_aids_antiviral_screen (NSC order) keep outside-the-table routes with a note |
| TP-5, tiny table | consistent | Register flag 53 pairs this keep with raman_mlrod's exclusion (2026-12-01). That is not a real pair: 24 cultivations with 8 per test fold here, against 2 slabs there. musk is kept. |
| Fit `direct` | departs, reason partly stated | prompt 1 |
| Metric `Metric.source("mae")` | departs, no MET-5 argument in the definition | prompt 2 |
| `Multi-target` tag kept | departs with a reason that is not specific to this dataset; third such definition | prompt 3 |

Register flags 41 and 42 (SPLIT-24 drift and opposite outcomes) do not involve this dataset.

**What I measured**

A twin is the nearest other run by the mean absolute difference of their hourly glucose trajectories.

| Twin threshold (mean abs glucose difference) | Runs with a twin, of 24 | Share of held-out cultivations with their twin in training, 60 shipped folds (mean / min / max) |
|---|---|---|
| < 0.05 g/L | 16 | 0.58 / 0.25 / 0.88 |
| < 0.10 g/L | 21 | 0.84 / 0.50 / 1.00 |
| < 0.20 g/L | 21 | 0.88 / 0.62 / 1.00 |

The nearest-twin distances run from 0.008 to 0.284 g/L. The 21 twins all sit at 0.089 or less, and the 3 runs without one are at 0.252-0.284. This reproduces the definition's "21 of 24, max 0.284".

| Model (untuned, first 10 repeats = 30 folds) | MAE | RMSE | Rank by MAE | Rank by RMSE |
|---|---|---|---|---|
| ridge on SNV + SG first derivative, predictions < 0.3 set to 0 | 0.1888 | 0.3275 | 1 | 1 |
| PLS, 10 components, SNV | 0.1908 | 0.4427 | 2 | 3 |
| ridge on SNV + SG first derivative | 0.2576 | 0.3556 | 3 | 2 |
| ridge on raw counts | 0.3075 | 0.4483 | 4 | 4 |
| random forest, SNV + SG first derivative | 0.3419 | 0.4811 | 5 | 5 |
| kNN-5, SNV + SG first derivative | 0.4242 | 0.6817 | 6 | 6 |
| median | 1.0473 | 1.6644 | 7 | 7 |

The per-fold Kendall tau between the MAE and RMSE rankings averages 0.841 (minimum 0.429). Setting low predictions to the floor gains 27% under MAE and 8% under RMSE.

**Wording errors (for the claim auditor, no decision needed)**

- The notes say the 9/7/8 cultivations per file is "the division the paper states". The paper says 8/8/8: "a training set consisting of 8 experiments, a validation set with another 8 experiments, and a testing set containing the remaining eight" (Sec. 2.6.4).
  - The `[9, 7, 8]` check in `_cultivations` comes from the segmentation itself.
  - Only the total of 24 and the test file's 8 check the recovery against the source.
- `curation_comments` says the definition "declares the repository as a copy". `sources` lists only the DOI and the Hugging Face release (role `copy`). The git.tu-berlin.de repository, the first publication under PROV-8, is not declared anywhere.

**Consistency prompts**

1. **Consistency check (AI, 2026-12-11):** Keep the fit `direct`, although most held-out cultivations have a twin run in training and qsar_oral_toxicity reads approximate for a smaller overlap?

   * **Problem:**
     - The definition's own `fit_reason` calls it "the gap". In the shipped folds, 84% of held-out cultivations (minimum 50%) have a twin run within 0.1 g/L in training (table above).
     - USE-8 makes a known gap approximate. qsar_oral_toxicity reads approximate with 16.3% of test chemicals holding a close training analog (Lennart, 2026-10-21 and 2026-10-26); qsar_bioconcentration stays direct at 6.4%.
     - The definition's defence ("the application rather than a defect") is the "the setting shares it" argument USE-8 accepts for selection bias (infrared_thermography_temperature, Lennart 2026-10-27). But no fact shows that a new run at the facility has a labelled twin in its history: the twins here look like replicates of one parallel campaign, and the time basis says the split "cannot test a later campaign".
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Direct, with the fact recorded | `fit_reason` drops "gap" and says the overlap is the facility's own (it re-runs setups) and that the twin is not visible to a model (spectra cluster at ARI 0.039 against the runs); recorded as what sets it apart from qsar_oral_toxicity | keeps the source's own question on its own samples as direct | rests on an unmeasured claim about the facility's later runs; replicates run side by side would not be labelled in training |
     | b | Approximate, with the twin share named | `fit = "approximate"`; `fit_reason` gives 21 of 24 runs and the 84% per fold | reads like qsar_oral_toxicity; the score is read as "another run of a known setup" | the source's own task on its own data reads approximate |
     | c | Reopen qsar_oral_toxicity as direct | aligns the precedent with this case | one reading for both | Lennart measured that gap against the screening population (11.2% against 15.1%), and it stands |
     | d | Amend USE-8 | a held-out/training overlap that the use case's setting shares keeps the fit direct, as selection bias does | also settles the open qsar_fish_toxicity and qsar_aquatic_toxicity row | a rule change for what may be a wording question |

   * **Recommendation:** b, unless you know the facility trains on earlier replicate runs of the setups it later runs (then a). **Decision:** a, b, c or d?

   Rule: **USE-8** (Must): write the fit: direct when the rows, features, label timing and split mirror the use case; approximate for a stand-in with a known gap, named as such.
   Rule: **SPLIT-1**: the split mirrors the application (cited by the definition for "the application rather than a defect").

2. **Consistency check (AI, 2026-12-11):** Keep MAE as the source's metric when the paper reports it as its only error but never names it as the criterion it tunes or ranks by?

   * **Problem:**
     - The definition has `Metric.source("mae")` with no `definition=` saying why. Lange et al. 2025 report only MAE (abstract; Sec. 3.3) and compare it with Rowland-Jones et al. 2021 ("a similar error rate", Sec. 4.2). Their tuning on the validation set (Sec. 2.6.4) names no criterion.
     - The siblings argue the choice: raman_adenine_interlaboratory (RMSEP named as the acceptability criterion) and aquatic_toxicity_lunghini_consensus (models compared by RMSE; Andrej, 2026-11-26). Lennart's latest MET-5 call, astrazeneca_chembl_logd74 (2026-11-30), took MAE back to the RMSE fallback where it was a convention, not a choice.
     - The choice moves the leaderboard here. With 51.5% of targets at the floor, MAE pays 27% for setting low predictions to 0 (RMSE 8%) and swaps PLS and ridge (table above).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Source MAE, with the reason written | `definition=` cites the only reported error and the field comparison of Sec. 4.2, and names the floor effect; filed as a MET-5 case: one reported error, compared by | follows the source; stays comparable with its 0.27 | MET-5's "a headline number is not by itself a deliberate choice" reads against it |
     | b | RMSE fallback | `Metric.fallback`, with MAE named in the reason | treated like astrazeneca_chembl_logd74 and raman_fuel_handheld; pays less for setting predictions to the floor | loses the comparison with the paper's 0.27 |
     | c | MAE from context | `Metric.from_context("mae")`, as gse40279_methylation_age | keeps MAE | needs a uniform field practice, which is not shown (Raman calibration mostly reports RMSEP) |
     | d | Amend MET-5 | a paper whose only reported error is X has chosen X | settles a recurring class | loosens the bar you set on 2026-11-30 |

   * **Recommendation:** a. A paper that reports nothing else and compares with the field by that number is closer to aquatic_toxicity_lunghini_consensus than to gallstone_disease's several metrics side by side. **Decision:** a, b, c or d?

   Rule: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice (the criterion it ranks, tunes or selects by, or argued to fit the decision); a headline number is not by itself one.
   Rule: **MET-4** (tension row): the source's metric is kept when it is one deliberate choice; otherwise the metric from context, else the fallback.

3. **Consistency check (AI, 2026-12-11):** Keep the `Multi-target` tag on a record whose folder ships one target, against CLEAN-18 and your call on caracas_cervical_cancer?

   * **Problem:**
     - CLEAN-18 (unchanged since 2026-10-20) says to remove the tag when the dataset predicts one target. caracas_cervical_cancer removed it (Lennart, 2026-10-15).
     - The reason given here (Andrej, 2026-11-27: keep acetate visible until the benchmark takes a two-target regression) is not a fact of this dataset. raman_fuel_handheld and electric_motor_temperature_prediction also keep the tag with one target and no stated reason, so this is the third such definition (sat11_hand_algo_runtime keeps it for a different reason: runtimes stacked as rows).
     - The definition cites CLEAN-18 for "one target ships", which the rule does not say. raman_fuel_handheld's footnote paraphrases it the same way.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep, as an exception | an `Exception to CLEAN-18` line; fact: the source predicts both analytes of the same samples at once | no data change | the fact is shared by fuel and electric motor, so it is not a one-off |
     | b | Remove the tag | as caracas_cervical_cancer; acetate stays named in the notes | follows the rule | the second target drops out of the record's tags |
     | c | Amend CLEAN-18 | the tag records the source's distinct targets: kept when the folder ships one, with the others named in the notes; applied to all three; the citation fixed | matches what three definitions already do; this is the third occurrence | a rule change |

   * **Recommendation:** c. If you would rather keep the rule, then b for all three. **Decision:** a, b or c?

   Rule: **CLEAN-18** (Should): remove a `Multi-target` tag when the dataset predicts one target (selection.md, "Reading decision markers").

</details>

<details><summary>Second round 2026-12-11: Advocate</summary>

**Advocate, raman_ecoli_fermentation (second round, 2026-12-11): opening brief**

**Position.** Ship the dataset as defined. No report attacks the rows, the split, the target or the metric hard enough to change them. Every finding against the dataset is fixed by text, except two weighing calls (fit, metric origin). I concede a list of factual errors at the end. Each one is fixed by text and none touches the data.

**1. D4 (group on the 24 recovered cultivations) stands. It now has an independent check that does not use glucose.**
- Evidence:
  - The claim auditor matched the authors' repository files to the release. The repository holds the spectra in sampling rounds of 18, 14 and 16 rows, which is twice 9, 7 and 8 runs. That is the same 24 runs, found without the glucose threshold.
  - Devil's advocate: lowest run start 2.732 g/L against the largest rise inside a run 0.477 (reproduced to the third digit). All 24 blocks open at 2.73 to 4.14 g/L, with no merges and no splits.
  - Split auditor: walking the tree independently reaches the same leaf, `L-EXP.item`, Grouped, `Timeless`. Test folds hold 116 to 134 rows. There are 60 distinct training sides, and SPLIT-33's 20x3 holds.
  - Blind reviewer and task gamer: each rebuilt the cuts and found them right.
  - Precedent checker: consistent with in_vehicle_coupon_recommendation (blocks in file order) and maize_nam_flowering_time (25 groups, 8 per fold, `groups_test_groups_few` accepted).
- Rules: SPLIT-24 (rebuild a repeated entity exactly) and SPLIT-1 (Must).
- Concession: the 13x spectral-seam evidence falls (devil's advocate 0.59x raw and 1.80x SNV; Andrej had already measured 0.65x to 2.09x). It is still printed in three places in the record, which need a dated correction. The decision never rested on the seam after Andrej applied it.
- Against the alternative (keep the three files, SPLIT-19): the files are one random partition, not folds. On them, ridge scores 0.213 against 0.218 on the cultivation folds (split auditor). So the change cost nothing in difficulty and gained 57 training sides.

**2. Rows and target (D1, the floor, the drops) stand.**
- Acetate as a target fails on the shipped splits. Raw ridge MAE is 0.157 against the median dummy's 0.148, worse than a constant. snv_sg1_fp ridge reaches R2 -0.58 (devil's advocate, 30 splits). Glucose reaches 0.256 to 0.472 against the dummy's 1.047.
- Glucose is what the feeding estimator consumes (domain practitioner, USE-5). Acetate is dropped under CLEAN-18; the domain practitioner calls that "a choice to note, not an error".
- The 192 floor zeros (51.5%) are a real culture state, not missing values. The smallest non-zero value is 0.0279, above the kit limit of 0.020 (column auditor, devil's advocate). Precedents keep censored values: sat11_hand_algo_runtime, asp_potassco_classification (precedent checker).
- The six dropped rows are three samples (CLEAN-15, Must). The column auditor places them at the batch-to-feed switch. That is a note, not a fix.
- Rules: USE-5, CLEAN-15, CLEAN-11. A weaker target cannot outrank the target the actor acts on.

**3. Nothing a participant can use from the kit games it. The kept public-release lookup stays.**
- Task gamer, over 60 splits:
  - No kit-only exploit beats honest models by more than noise.
  - The trajectory attack is not feasible: the nearest non-replicate neighbour is in the same cultivation only 6 to 10% of the time, against 4% by chance.
  - The detector-edge session fingerprint makes stacking worse (+0.0125).
  - Format-only features score 1.044, the same as the dummy.
- Column auditor: no leak, no copy, no post-outcome column (acetate dropped). No test row has an exact copy in training on any of the 60 splits.
- Precedent: outside-the-table routes kept with a note in gse40279_methylation_age and nci_aids_antiviral_screen. Rule: LEAK-30 (a weak transductive leak is kept with a note).
- Concession: the note's stated reason is false. The kit carries `cultivation` as the group column, and all 373 rows join exactly to the release (devil's advocate). From the release, the lookup gains 54%, not "a third" (claim auditor 0.117 vs 0.256). Using it means reading public labels, which every public dataset allows, or reading the group column at test time, which `context="none"` forbids.
- Mildest remedy: rewrite the note's reason with these numbers. Renaming the cultivations gains nothing while the spectra join exactly.

**4. The task is worth benchmarking. The "hour clock" finding is a note, not a value failure.**
- Spread between methods: median dummy 1.046; LightGBM on raw counts 0.45 to 0.47; selected linear 0.336 (better than the dummy on 100% of splits); PLS on SNV+SG1 0.177; stacked 0.157 (task gamer, probes). The blind reviewer calls the dataset discriminative.
- Concession: four reports find that the sample's hour alone predicts about as well as a good spectral model (0.242 to 0.261 against 0.246 to 0.260). I accept these numbers.
- Why it does not change the task:
  - The hour is not an input of the source's sensor. The paper's estimator reads the spectrum alone, and the domain practitioner says time and feed history are fused downstream, so "leaving them out is defensible" (USE-1, USE-3).
  - The spectrum reads glucose beyond the clock:
    - correlation within an hour 0.716 pooled (column auditor);
    - MAE 0.295 against the clock's 0.694 on rows more than 0.3 g/L off it;
    - 0.287 against 0.319 with whole start levels held out (devil's advocate);
    - stacking the true hour on PLS gains only -0.0015, inside noise (task gamer). The spectrum already carries the hour.
  - The ethanol band is not what a good model leans on: removing 860 to 900 cm-1 moves MAE from 0.248 to 0.253 (domain practitioner).
- Rule: no TP rule compares against a baseline the task's inputs do not contain. Under TP-11, our grouped scores sit below RamanBench's random-split R2 of 0.971, so it does not fire.
- Mildest remedy: notes give the clock baseline (about 0.25) beside the dummy, name the ethanol C-H band as a time proxy, and give the error split by phase.
- Same tier: the twin-averaging gain is 10 to 18%, not 6.3% (task gamer 10.2%, claim auditor 13 to 18%, domain practitioner 18%). Correct the number.
- The scored unit stays the spectrum. The paper scores unseen spectra (Sec. 2.6.4) and the service writes one prediction per spectrum (Sec. 2.3) (SPLIT-23; precedents raman_fuel_handheld, pancreatic_cancer_mouse_detection).

**5. D3 (the Hugging Face release is the data) stands.**
- The repository is the paper's model-training matrix: SNV-normalised, with 2,261 extra spectra from eight spectrometers. The release has the raw counts on the instrument's own grid.
- Confirmed by the claim auditor, the column auditor (no metadata, run or time file in the repository) and the devil's advocate (Sec. 2.6.4).
- Rule: PROV-8, plus CLEAN-26 (the spectrum ships as published).
- Concession (precedent checker): `sources` does not declare the repository, although the notes say it does. Fix: add the repository as a `copy` source, or reword the notes.

**6. The metric, MAE, should stay.**
- Lange et al. report one error, MAE (0.27 g/L glucose, 0.06 acetate), and compare against the field with it ("a similar error rate", Sec. 4.2).
- The domain practitioner, independently: MAE in g/L is the tolerance the estimator works in (MET-1), and "I would choose MAE too".
- The precedent checker recommends option a (source MAE, with the reason written). The siblings this is set against differ: gallstone_disease reports several metrics side by side, and astrazeneca_chembl_logd74 used MAE as a convention.
- The rankings barely move with the metric: per-fold Kendall tau between the MAE and RMSE rankings is 0.84.
- MAE rewards clipping low predictions to 0 (+27%). That is the right answer on the floor, not a trick: predicting 0 everywhere scores about 1.0, so MAE does not reward the floor itself (claim auditor).
- Rule: MET-5 (Should), read with MET-1. Mildest remedy: write the MET-5 reason into `definition=`. Option c (MAE from context) would also keep MAE.

**7. Fit `direct` is defensible. This one is a weighing call, and I do not claim more.**
- For `direct`:
  - The source's own evaluation is a random hold-out of cultivations from the same campaign (Sec. 2.6.4), so the twin structure is the source's own design (SPLIT-1).
  - The measured cost of the twins is small and model-dependent (split auditor; devil's advocate's start-level hold-out costs about +10%):

    | Model | Cost of removing the twins |
    |---|---|
    | ridge | +7.9% |
    | PLS | +1.0% (CI -0.006 to +0.010) |
    | LightGBM | +11.6% |

  - It changes no ranking the split auditor ran.
  - qsar_oral_toxicity went approximate on a gap measured against a distinct screening population (11.2% vs 15.1%). Here no such deployment population exists in any release.
- Conceded: `fit_reason` itself says "The gap is ...", and under USE-8 (Must) that wording reads as approximate. The domain practitioner and the precedent checker both argue for approximate: the SOP deploys a model trained before the run onto a new run, and the 24 runs look like one parallel campaign.
- Either way the remedy is text only: option a, direct with the fact recorded and "gap" removed, or b, approximate. Neither touches the data.
- My recommendation: a, with the measured costs above written into `fit_reason`. If Lennart reads deployment as "a later campaign", b is consistent with qsar_oral_toxicity, and I would not contest it.

**Conceded outright: text fixes, no decision needed**
- "Nine, seven and eight ... the division the paper states" is wrong; the paper states 8/8/8. Correct it in the notes, `splits_comment`, the docstring and the PR body. Say that the guard pins the recovered counts, and cite the repository's sampling rounds as the independent check.
- "Acquisition order" should read "grouped by run, hour by hour" (claim auditor).
- Bibtex: Madeline Altmann and Daniel Stors, not Jonas and Lucas.
- Reword the `splits_comment` near-twin figure for the cultivation key: 82.1% of test runs have a same-setup run in training, and 67.5% one within 0.044 g/L.
- The blind-review numbers labelled "shipped grouped folds" are file-fold numbers. On the shipped folds: RMSE 0.332, MAE 0.256.
- Smaller numbers: 13 to 18 rows per run, 7 to 9 samples, RF 0.724, RamanBench v4 at 169 tasks over 77 datasets, "six samples" corrected to three.
- Record: rewrite the Review `**Outcome:**` on the shipped facts (MAE 0.336, median dummy 1.046, two accepted warnings, gap 0.023, ridge 0.778). Add dated corrections under the three 13x blocks.
- `Multi-target` tag: the decision is weakened. CLEAN-18 is a Should, and no exception line exists. This is the third definition to keep the tag, so the rules call for an amendment (precedent checker option c). Otherwise add an exception line. It is record-level only.

**Judgment record**
- Verdict: ship after text changes.
- Validity: SPLIT-1 and SPLIT-24 hold (D4); LEAK-30 keep stands, reason corrected; PROV-8 holds (D3); USE-5 holds (D1); USE-8 is a weighing call on the wording (direct or approximate).
- Value: TP-2, a real, discriminative signal; the clock baseline goes in a note; TP-5 tiny but real.
- Metric: MET-5 with the reason written.
- Quality: CLEAN-18 departure, amend or add an exception.

</details>

<details><summary>Second round 2026-12-11: Critic</summary>

**Critic, opening brief: raman_ecoli_fermentation (second round, PR #134, 2026-12-11)**

**My position:** ship after changes. No validity problem is serious enough to justify exclusion, and every report reaches a real task with an honest grouped split. But one Must is misapplied (the fit). Two notes that carry decisions rest on facts the panel refuted (the kept leak and the twin ensemble). The split's independent check is not actually independent. And the score is presented against the wrong baseline. Every remedy below is a definition fix or a note.

**1. The fit is written `direct` while the definition names a gap. USE-8 (Must), P3, with SPLIT-1 (P4) behind it.**
- *Problem.* `fit_reason` itself says "The gap is that most held-out runs have a near-twin in training". USE-8 calls "a stand-in with a known gap, named as such" approximate.
- *Effect on the task.* The paper's SOP (Appendix C, Table C2, domain practitioner) trains the model before a run and applies it to a new run. The split instead holds out a parallel replicate of a setup that is already in training. The 24 runs probably come from one parallel campaign: identical starts at 3.06 g/L (train 05/06/07); "24 parallel experiments" on this platform (Kim/Krausch, arXiv 2203.07211); an edge-band minimum that separates the batches of 8 reactors sampled together (task gamer). None of this is confirmed.
- *Evidence.*
  - 82.1% of held-out runs have a same-setup run in training (split auditor, 480 test runs over the 60 shipped folds).
  - Removing those siblings costs ridge +7.9% MAE (CI +0.006 to +0.029) and LightGBM +11.6% (CI +0.020 to +0.073).
  - The cultivation key costs ridge nothing over a random-sample split: 0.218 against 0.219.
  - Holding out the start level costs +10% (devil's advocate).
  - The flexible models gain most from the twins, so the leaderboard tilts toward them.
- *Precedent.* qsar_oral_toxicity reads approximate with 16.3% close analogues (USE-8 Cases). Here 84% of held-out runs per fold have a twin within 0.1 g/L (precedent checker; minimum 50%).
- *Remedy.* `fit="approximate"`, with `fit_reason` naming the gap: same-campaign parallel replicates, not a later campaign. Add the measured twin cost (+7.9% / +11.6% / +10%) to the notes and `splits_comment`, in place of "a score here should be read as such". The split itself stays: SPLIT-24/25 bar a setup key built from the label.

**2. The kept-leak note rests on a false premise and understates the leak. LEAK-30 note (P4).**
- *Problem.* The note says the lookup "needs the cultivation and the hour, which the shipped table does not carry", and calls it "a third better".
- *Evidence.*
  - The kit ships `cultivation`.
  - All 373 kit rows join exactly to the public release (373/373, devil's advocate; task gamer agrees), and the release gives the hour.
  - With the release's order the trajectory lookup reaches MAE 0.117 against an honest ridge's 0.256, 54% better (claim auditor). From the kit alone it reaches 0.228, and only by reading the group column at test time, which `context="none"` forbids.
- *Effect.* A reader of the notes underrates how far a lookup outside the table can beat honest models.
- *Remedy.* Keep the leak (gse40279 and nci_aids precedents), but rewrite the note with the true route (exact join to the public release) and the true size (0.117 against 0.256). I do not ask for random cultivation ids: they gain nothing while the join is exact.

**3. "An ensemble any entrant can build" is refuted, and the twin numbers are wrong. SPLIT-23 (Must) via its stated reason (P4).**
- *Problem.* The first panel kept the spectrum as the scored unit partly because twin averaging was "an ensemble any entrant can build" (6.3%, 58% of squared error).
- *Evidence.*
  - The pairs found from the kit are wrong too often: nearest neighbour picks the partner in only 10 to 41% of rows, and averaging with those pairs makes PLS worse (0.177 to 0.186 to 0.245) (task gamer).
  - True pairing gains 13.3 to 17.8% (claim auditor) or 18% (domain practitioner). The within-pair share of squared error is 33%, not 58%.
  - The facility does know which two spectra belong to one sample, since they are recorded under one sample label (domain practitioner).
- *Effect.* A deployed system has information that no entrant can recover. The current note tells readers the opposite.
- *Remedy.* Mildest: correct the numbers and drop "any entrant can build". The unit stays a row under SPLIT-23, because the paper scores per spectrum. Lennart gets one question: ship a sample id as scoring context, or state that the score is per spectrum without pairing.

**4. The cultivation recovery is checked against itself, not against the source. SPLIT-24 (Must), "checked" (P4).**
- *Problem.* The code comment, the curation notes, `splits_comment`, the docstring and the PR body all say 9/7/8 "is the division the paper states". The paper says 8/8/8 (Sec. 2.6.4). The `[9, 7, 8]` guard only re-checks the segmentation's own output. The docstring's "the release ships its rows in acquisition order" is also false: the release is re-sorted by run (claim auditor, against the repository's sampling rounds).
- *Effect.* The split is right. All 24 blocks are clean (lowest start 2.732 g/L, largest rise inside a run 0.477). But the record cites an independent check that does not exist, while a real one does.
- *Remedy.* Reword these texts. Cite the repository's sampling-round sizes (18, 14, 16 rows: 9, 7 and 8 runs) as the independent confirmation, plus the test file matching the paper's eight by reference values. No code change beyond the comment.

**5. The score is set against a constant dummy, but the lab already has a clock baseline. P6 value and P3 meaning; TP-11 (Must) in spirit, USE-1 for `known`.**
- *Problem.* The hour in the run alone predicts glucose about as well as the spectrum.

  | Predictor | Spectrum model | MAE (hour) | MAE (spectrum) | Source |
  |---|---|---|---|---|
  | Hour prior, mean | ridge snv_sg1_fp | 0.261 | 0.260 | devil's advocate, 60 shipped splits |
  | Hour, per-hour mean | spectrum | 0.256 | 0.249 | column auditor |
  | Hour | spectrum | 0.243 | 0.256 | claim auditor |
  | Clock | spectrum | 0.242 | 0.246 | domain practitioner |

- *More evidence.*
  - Every raw-column model the probes ran is worse than the clock: selected linear 0.336, LightGBM 0.451.
  - The C-H bands the probe picks (2877 to 2937 cm-1) partly act as a clock. The paper (Sec. 3.3) describes the ethanol disinfectant signal decaying over the run. On floor rows the 882.85 band falls with the hour (r = -0.52), and the C-H bands track the hour at Spearman 0.91.
  - In the feed phase, the spectrum's MAE is about 0.21 against the clock's 0.02 to 0.06.
- *Effect.* "71.8% of the dummy's loss" overstates what the spectrum adds. Part of every score rests on a cleaning-protocol artefact that the split cannot test.
- *What I do not dispute.* The spectrum still reads glucose beyond the clock: it explains 52% of the residual, and gives 0.295 against 0.694 on rows far from the prior. The task stays valid.
- *Remedy.* Notes:
  - put the clock baseline beside the dummy;
  - give the error split into batch and feed phases;
  - name the ethanol time proxy.
  
  In `known`, say the hour is known at the bench but left out, as in the source's estimator. A draft rule for task_probes.md is a separate item (score the baseline the actor has without the instrument).

**6. MAE is declared the source's metric with no MET-5 argument. MET-5 (Should), P6.**
- *Problem.* `Metric.source("mae")` has no `definition=`. The paper reports MAE as its only error but names no criterion it tunes or ranks by. MET-5 says "a headline number in the abstract is not by itself a deliberate choice". Lennart's latest call, astrazeneca_chembl_logd74 (2026-11-30), sent a conventional MAE to the fallback.
- *Effect.* With 51.5% of targets at the floor, the metric moves the ranking:
  - clipping low predictions to 0 gains 27% under MAE against 8% under RMSE;
  - PLS and ridge swap places;
  - per-fold Kendall tau between the two rankings averages 0.841, minimum 0.429 (precedent checker).
- *Remedy.* A consistency check for Lennart. The mildest option that satisfies the rule is an `Exception to MET-5` line naming the fact: the only reported error, in the decision's units, compared with the field in Sec. 4.2. Otherwise the `rmse` fallback with MAE named as the original. The present state, a Should departure with no recorded fact, does not hold.

**7. Wrong text, stale record, and an unrecorded CLEAN-18 departure. P5/P7, quality; text only.**
- *Wrong facts in the definition.*
  - Bibtex first names: Madeline Altmann and Daniel Stors, not Jonas and Lucas (Crossref, column auditor).
  - "Declares the repository as a copy": `sources` does not list the repository at all (precedent checker). Add it with its role.
  - Runs hold 7 to 9 samples (13 to 18 rows), not 7 to 10 (14 to 18).
  - Random forest scores 0.724 in today's probe, not 0.707.
  - The notes' raw-ridge numbers "on the shipped grouped folds" (0.597) are the file folds' figures. On the shipped folds raw ridge gives 0.608, and the fingerprint ridge gives RMSE 0.332, MAE 0.256.
- *Stale record.* The record's `**Outcome:**` still describes the file key: gap 0.042, MAE 0.3202 against 1.0433, "four warnings". The 13x seam is still printed uncorrected in three places (devil's advocate).
- *README.* It lists `cultivation` under the categorical feature types (split auditor).
- *`Multi-target` tag.* It is kept with one target shipped and no `Exception to CLEAN-18` line. This is the third such definition (with raman_fuel_handheld and electric_motor_temperature_prediction). Per principles.md, the third exception calls for an amendment.
- *Remedy.* Fix the text. Rewrite the Outcome and add dated corrections under the three seam blocks, without deleting them. For the tag, either write the exception line or send a CLEAN-18 amendment to the knowledge skills as a cross-dataset item.

**What I do not argue.**
- D1 (glucose only), D3 (HF release), D4 (cultivation grouping), dropping the 6 rows and keeping the 192 zeros all stand on the reports.
- D2 has already fallen and been superseded.
- The detector bands stay under CLEAN-26.
- The three-group floor does not apply (24 groups).
- TP-11 does not fire against RamanBench's R2 0.971: that comes from random 80/20 splits, and our grouped score is below it.

</details>

<details><summary>Second round 2026-12-11: Advocate rebuttal</summary>

**Advocate, rebuttal: raman_ecoli_fermentation (second round, 2026-12-11)**

The critic and I agree on the verdict: ship after changes, with rows, target, split, D1, D3 and D4 left as they are. Below is each of the critic's points: I concede five in full and dispute only parts of three (1, 3, 5), plus the remedy in 6.

**1. Fit `direct` against USE-8: conceded. Set `approximate`. I dispute only the claim that the leaderboard tilts.**
- My opening defence rested on the source's evaluation design: a random hold-out of cultivations (Sec. 2.6.4). SPLIT-1 asks for the application, not the paper's evaluation. The domain practitioner quotes the deployment from the SOP (Appendix C, Table C2): train before the run, apply it to a new run.
- A definition whose own `fit_reason` names "the gap" cannot read `direct` under a Must. The precedent checker, the domain practitioner and the critic all reach option b. I withdraw option a.
- What follows: `fit="approximate"`, with the gap named (held-out runs are mostly parallel replicates of setups already in training, not a later campaign), and the measured costs in the notes. Text only.
- What I dispute: "the flexible models gain most from the twins, so the leaderboard tilts toward them." The split auditor reports that the twins "change no ranking I ran (ridge stays ahead of LightGBM under both)". PLS loses only +1.0% without them, and its CI (-0.006 to +0.010) crosses zero.
- I also dispute that 84% against qsar_oral_toxicity's 16.3% is a like-for-like comparison. Here a twin is a trajectory match on the label; there it was a Tanimoto analogue on the features, measured against a screening population. Neither point changes the remedy. They only keep the note from overstating the effect.
- The one-campaign reading is still unconfirmed, as the critic says. The task gamer's same-hour removal (+0.027) is confounded with lost coverage. The notes should say "probably one campaign", not state it as a fact.

**2. Kept-leak note: conceded in full.**
- The note's reason is false. The kit ships `cultivation`, and all 373 rows join to the release (373/373). The lookup's gain is 54% (0.117 against 0.256), not "a third".
- The keep stands under LEAK-30 (gse40279, nci_aids). The route is reading public labels, and from the kit alone the trajectory attack fails: a test row's nearest neighbour (replicate excluded) is in its own cultivation only 6 to 10% of the time, against 4% by chance (task gamer).
- Remedy as the critic states it.

**3. Twin ensemble: the numbers and the phrase "any entrant can build" are conceded. The scored unit's reason is disputed.**
- Kit-found pairs make PLS worse (0.186 to 0.245 against 0.177; task gamer). The true gain is 10 to 18%, and the within-pair share of squared error is 33%, not 58%. Correct both and drop the phrase.
- The ensemble line was never the reason for SPLIT-23. The first panel kept the spectrum as the unit because the paper scores unseen spectra (Sec. 2.6.4) and the service writes one prediction per spectrum (Sec. 2.3). Both facts still hold.
- MET-17 is not triggered: every sample but one has two spectra, so per-row scoring weighs samples equally (domain practitioner).
- On the question for Lennart I recommend "per spectrum, without pairing, stated plainly". A sample id as scoring context would make the task the per-sample estimator, which is not the source's unit. The blind reviewer also keeps both spectra as "realistic input". I agree it is a fair question to ask.

**4. Cultivation recovery checked against itself: conceded. This is agreement, not a dispute.**
- SPLIT-24's "checked" is met, by the repository's sampling rounds (18, 14 and 16 rows, twice 9, 7 and 8 runs) and by the test file matching the paper's eight by reference values. It is not met by the sentence the definition prints.
- Reword the texts (including "acquisition order", which should read "grouped by run, hour by hour") and cite the real check. The Must holds; the text was wrong.

**5. Clock baseline: the note is conceded. "TP-11 in spirit" and "part of every score rests on an artefact" are disputed.**
- Conceded: the clock baseline (about 0.25) goes beside the dummy, with the error split by batch and feed phase and the ethanol time proxy named. The feed-phase numbers stand (spectrum about 0.21, clock 0.02 to 0.06). Adding the `known` sentence costs nothing.
- Disputed, the rule: TP-11 checks our scores against scores the field reports, and RamanBench's 0.971 comes from random splits. No rule requires a baseline built from an input the task does not ship. The critic files the draft rule as a separate item, and that is where it belongs (cross-dataset, task_probes.md), not a Must here.
- Disputed, "part of every score": it holds for raw-count models that read the C-H region. A good model does not lean on the artefact:
  - removing the ethanol band 860 to 900 cm-1 moves the fingerprint ridge only from 0.248 to 0.253 (domain practitioner);
  - stacking the true hour on PLS gains -0.0015, inside noise (task gamer).
- The note should say "raw-count models partly read the disinfectant clock", not "every score".

**6. MAE without a MET-5 argument: the gap is conceded. The remedy is a recorded reason, not the fallback.**
- `Metric.source("mae")` with no `definition=` is a Should departure with no recorded fact. That does not hold as it stands.
- The fact exists:
  - MAE is the paper's only reported error, for both analytes, in g/L.
  - The paper compares with the field by it (Sec. 4.2).
  - The domain practitioner would pick MAE independently: it is the tolerance an estimator's input is judged by.
- That makes this "one deliberate choice" closer to aquatic_toxicity_lunghini_consensus than to astrazeneca_chembl_logd74's convention. It is also the precedent checker's recommendation (option a).
- On the ranking effect: clipping predictions at the floor to 0 is the right answer for glucose at the floor, not a gaming route. Predicting 0 everywhere still scores about 1.0 (claim auditor).
- The PLS/ridge swap is real. Lennart should see it when choosing between a recorded reason and the rmse fallback. I recommend the recorded reason (an exception line or `definition=`).

**7. Text, stale record, `Multi-target` tag: conceded in full.**
- This matches my opening concessions, plus the README listing `cultivation` as a categorical feature. The column is excluded from the inputs (split auditor), so this is a wording fix in the generated README or its source.
- For the tag I agree with the CLEAN-18 amendment as a cross-dataset item. This is the third such definition, which is the rules' trigger for an amendment.

**Net**
- Moved from my opening: point 1, from `direct` (a weighing call) to `approximate`.
- Still open for Lennart: the scored unit (point 3: per spectrum stated, or a sample id as context) and the metric's form (point 6: a recorded MAE reason, or the rmse fallback).
- Everything else is text the main session can apply without a decision.
- Cross-dataset items: the clock-baseline draft rule for task_probes.md and the CLEAN-18 amendment.

</details>

<details><summary>Second round 2026-12-11: Critic rebuttal</summary>

**Critic, rebuttal: raman_ecoli_fermentation (second round, 2026-12-11)**

We now agree on most of it. Three points stay open: the fit (USE-8), the metric (MET-5), and how far the clock baseline reaches. The advocate concedes all the text fixes in my point 7, the SPLIT-24 wording in my point 4, and the reason given in the leak note. I rebut its seven points in order.

**1. D4, group on the 24 cultivations: I concede it.** The repository's sampling rounds (18, 14 and 16 rows, which is twice 9, 7 and 8 runs) give a check that does not use glucose. That makes the recovery checked as SPLIT-24 asks. I never argued for the three files. The 13x seam still needs dated corrections in its three places, and both sides agree on that.

**2. D1, the floor and the drops: I concede them.** Acetate does worse than the dummy on raw ridge (0.157 against 0.148, devil's advocate). The zeros are the analyser's range: the smallest value above zero is 0.0279, against the kit's limit of 0.020.

**3. The kept lookup: I concede the keep and agree on the remedy, but one point is missing.** Rewriting the note with the exact join (373 of 373 rows) and 0.117 against 0.256 is what I asked for.
- The advocate leaves out a second refuted reason that sits in the same notes: twin averaging as "an ensemble any entrant can build".
- The task gamer shows an entrant cannot build it. Pairs found from the kit are wrong too often (nearest neighbour picks the partner for only 10 to 41% of rows), and averaging with them makes PLS worse: 0.186 to 0.245 against 0.177.
- The facility does know the pairs, because both spectra are recorded under one sample label (domain practitioner). So the information the deployed system has is not recoverable from the kit.
- I accept that the scored unit stays the spectrum (SPLIT-23, the paper's per-spectrum evaluation). The remedy is text: drop "any entrant can build" and give the correct gains, 13 to 18% from averaging and 33% of the squared error between the two spectra. Lennart should get one line: ship a sample id as context, or state that the score is per spectrum without pairing.

**4. The clock: I concede the remedy. I dispute the claim that "a good model does not lean on it".**
- I agree it is a note and not a value failure. I agree that no TP rule requires this baseline. The notes should give the clock baseline (about 0.25), the error split by phase, and the time proxy.
- The advocate's test does not show what it claims. Removing 860 to 900 cm-1 (0.248 to 0.253) was run on a ridge limited to 390-1800 cm-1, which never sees the C-H stretch region.
- The clock sits in 2800-3050 cm-1:
  - a ridge on that region alone predicts falling glucose on the floor rows, 0.485 down to 0.038 over samples 4 to 9, where the true glucose is about 0 (domain practitioner);
  - Spearman 0.91 against the hour (claim auditor);
  - those are the bands the probe's single-feature pick lands on, 2877 to 2937 cm-1, on every split.
- So the fingerprint models do not lean on the clock, but the raw-band models a tabular benchmark runs (LightGBM, RF, single band) can.
- The advocate's stacking result (true hour adds -0.0015) cuts the same way: the spectrum already carries the hour. Its finding that the spectrum still reads glucose beyond the clock (0.295 against 0.694 on rows more than 0.3 g/L off the clock's estimate) is right, and I never disputed the task's validity.
- The note should say the clock lives in the C-H region, not only at 882 cm-1. The `known` text should also stop saying "no time" as if the lab lacked it: the hour is known at the bench and left out, as in the source's estimator (USE-1).

**5. D3, the Hugging Face release: I concede it.** Declaring the repository under `sources` is agreed.

**6. The metric: I dispute that writing a reason is enough. This is a MET-5 consistency question for Lennart, not a text fix.**
- *"The ranking barely moves".* The mean per-fold tau is 0.841, but the minimum is 0.429. PLS and ridge swap places. Clipping to 0 is worth 27% under MAE and 8% under RMSE (precedent checker).
- *"Clipping is the right answer on the floor".* I concede this. It is a good model behaviour, not a trick, and predicting 0 everywhere scores about 1.0. But it shows that the metric choice decides the leaderboard here, which is why MET-5 matters.
- *"One reported error, compared with the field"* is still a headline number. MET-5 says "a headline number in the abstract is not by itself a deliberate choice". The paper names no tuning or ranking criterion (Sec. 2.6.4, precedent checker), and comparing against the field with the number it happens to report is not the "argues why it fits the decision" that MET-5 needs.
- *Astrazeneca.* Its MAE was also a convention. That is exactly what sets the precedent here: Lennart's latest call (2026-11-30) sent a convention to the fallback.
- *Option c (from context)* fails on the precedent checker's evidence: Raman calibration mostly reports RMSEP, not MAE.
- *What I ask.* An `Exception to MET-5` line recorded by Lennart, naming the fact. The domain practitioner's MET-1 point (an absolute error in g/L is what the estimator works in) is the best candidate. Otherwise the rmse fallback with MAE named. A reason written without that call keeps a Should departure off Lennart's desk.

**7. The fit: I dispute option a. USE-8 (Must) decides it, and option a removes the word without removing the gap.**
- The advocate concedes that "the gap is ..." reads as approximate under USE-8. Option a deletes that sentence. The fact it describes stays: 82.1% of held-out runs keep a same-setup run in training, and 84% a twin within 0.1 g/L, with a minimum of 50% per fold (split auditor, precedent checker).
- *"The source's own evaluation is a random hold-out of cultivations".* USE-8 compares the split with the use case, not with the source's evaluation. The use case is the SOP: train a few days before the run, then apply to that new run (Appendix C, Table C2, domain practitioner).
- *"No deployment population exists in any release, unlike qsar_oral_toxicity".* That argues the gap cannot be measured, but here it has been measured directly: +7.9% for ridge, +11.6% for LightGBM, +10% for the start-level hold-out.
- *"The cost is small and model-dependent".* PLS +1.0% is fair, and I concede that no ranking flips. But the cost rising with model flexibility is precisely the known gap USE-8 asks us to name.
- The precedent checker notes that option a rests on an unmeasured claim that the facility trains on earlier replicate runs. Nothing in the reports supports that claim.
- I keep option b: `approximate`, with the twin share and the measured costs in `fit_reason`. The advocate says it would not contest b if Lennart reads deployment as a new run. The SOP is the only evidence on how the model is deployed, and it says a new run.

**Still open for the mediator**
1. **USE-8 fit, direct or approximate.** I hold approximate (Must, measured gap, SOP).
2. **MET-5.** Lennart's call: an exception line or the fallback.
3. **Notes.** The clock note should name the C-H region, and the twin-ensemble note's "any entrant can build" goes.

**Agreed by both sides:** D1, D3, D4, the leak keep with its reason rewritten, the scored unit, every text and number fix, and CLEAN-18 (amend or add an exception line).

</details>

