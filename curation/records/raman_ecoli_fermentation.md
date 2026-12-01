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

**Outcome:** added. Lange et al. (2025): glucose in a fed-batch E. coli culture from an at-line Raman spectrum of its
supernatant, the reading the facility's feeding strategy acts on. 373 spectra of 187 samples from 24 cultivations, held
held out as whole cultivations, 24 of them recovered from the published row order. `dataset check` gives 0 errors and no open
warnings: four are raised and all four are accepted with their reasons, each a consequence of the design. The probes find no exact copy, no dominant band, and no flag at all: a selected linear
model on the raw bands scores MAE 0.3202 against the median dummy's 1.0433, which is the mean of the three folds'
scores (1.0423 pooled over all rows), a gain of 69% on every split; with the
representations the spectrum rule registers for this technique a ridge reaches 0.276, which is the paper's own 0.27
from a tuned network trained on 2,261 extra spectra.
Nothing is open: the grouping was settled on 2026-12-01 and the glucose floor on 2026-11-27.
Validity: USE-1, USE-5 hold, fit direct, the paper's own feeding decision. LEAK-10 holds, the spectrum is the only
input. SPLIT-19 applied: the three files are the source's own groups of cultivations, nine, seven and eight of them.
PROV-8 decided which copy is the data.
Value: real signal, and real across groups: holding a group out costs 0.042 of R2 against a random split, and across
held-out groups ridge reaches 0.780 (baseline 0). What the task is worth depends on the representation: on the
shipped grouped folds, raw counts give ridge RMSE 0.597, a standard normal variate with a Savitzky-Golay first
derivative 0.388, and that restricted to the fingerprint region 390-1800 cm-1 0.288. What the hold-out does not test:
for 21 of the 24 cultivations
the nearest run in another group tracks it to a median 0.044 g/L, so a held-out run is in most cases another run of a
setup training already holds.
Quality: the spectrum ships as published and is declared, state `raw`. Two detector artefacts ship as ordinary bands,
named in the notes; dropping them leaves the score unchanged.
Splits: 20 repeats of three folds over the 24 cultivations, eight held out per fold and 60 distinct training sides,
which is the count the repeat rule asks for at this size. The released files, the earlier key, gave three.
Weighed: source + (paper, the authors' release), use case + (the feeding decision is named), gap 0, shape - (373 rows,
24 cultivations, 3 groups), risk - (half the target on its floor).
For the curator: nothing. Issues 1 to 4 are settled.

**Main points:** Nothing is open. Issue 4 went to the 24 recovered cultivations, which is what ships.

**Record judgment:** valid. The screening said 379 spectra, 24 cultivations and two targets, and the data confirms
each; its fourth point, that no cultivation id ships, is true of the columns but not of the row order, which is issue
4. Its open point, which copy to read, is settled in issue 3.

**Issues for Andrej:**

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

**Review panel:** ship after changes (mediator). Nothing changes in the target, the features or the rows, and one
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

