---
unique_name: raman_fuel_handheld
name: Gasoline Properties (Handheld)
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
- Tiny Data
- Multi-target
- Many features
- Spectral Data
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- RamanBench
original_source: Other
year: '2025'
collection_period: Unknown
problem_type: Regression
original_data_state: One Table
source_links:
- https://arxiv.org/abs/2605.02003
- https://huggingface.co/datasets/chlange/FuelRamanSpectraBenchtop
- https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld
- https://doi.org/10.1016/j.fuel.2018.09.006
- https://doi.org/10.1021/acs.energyfuels.9b02944
v2_path: datasets/_dev/tabarena-v0pt2/raman_fuel_handheld/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

CC (2026-12-01, Andrej): Review issues 3 and 4 applied, so nothing is open. Issue 4 `change` D: the task is the
handheld instrument alone, "since it is the more realistic use case". The benchtop block, its source and its
`Spectrum` leave; the record, the folder and the warehouse directory are renamed to `raman_fuel_handheld` and the
handheld release becomes the publication source, carrying the two papers both cards require. The benchtop release is
a separate dataset now, which is how the source's own benchmark keeps the pair, and it is not added here. Issue 3
`change` B: `sort=False` on the grouping, so the ids are numbered by first appearance; the Spearman correlation with
the octane number falls from 0.9995 to 0.0393 and 86 of 178 steps run the wrong way. Both changes moved every fold,
since the build orders rows by a hash over every column. What D costs is in the notes: the handheld is the weaker
instrument wherever the spectra are preprocessed and the stronger one untuned on raw bands. `dataset check` gives 0
errors and 0 warnings; the probes are re-running on the new task and their numbers go into the review when they land.
CC (2026-12-01, Andrej): the full review panel ran, after the fact, on the three definitions that ship. On this one it found a grouping key that is the target's rank, which goes back to you as issue 3, and the two-instrument merge, which goes back as issue 4. Made without a decision: the handheld spectrum declared `processed` rather than `raw`, established from the values (16.3% of its cells read exactly 100.0 and every row's 10th percentile is exactly 100.0, a flat baseline with a clip), which decides which published preprocessing the benchmark runs on it; the benchtop block and the sibling adenine release checked the same way and both genuinely raw; a `splits_comment` with the real reason for leaving the releases' folders (the source does prescribe a design, and its test side is the easier one, which is measured) and with the near-duplicate share and its cost; both citations corrected against Crossref, since the cards require citing those papers; and the review's band claim and family gap corrected in place (no band reaches r2 0.645, the best is 522.55 cm-1 at 0.612; the families sit 0.008 apart, not 0.028). Your decision on issue 1 is unaffected: it did not rest on the size of the gap. One line of your CC of 2026-11-27 does not hold on re-reading the source benchmark: it has 169 dataset-and-target keys, not 171, the word "trivial" does not appear in it, and it excludes 13 datasets for size or access rather than for triviality, scoring a regression target below its threshold as a draw. The conclusion survives, since neither gasoline key is excluded and this task's best score there is R2 0.926.
CC (2026-11-27, Andrej): verdict `ship`, with the split now marked `ok` after the uniqueness check and the metric `ok`. The record is `Yes` and nothing is open.
CC (2026-11-27, Andrej): the metric mark is `ok`: the regression fallback stands, since the source names two criteria and neither as the one that decides. The split mark asks "Are all splits unique?" - yes. The plan is 20 repeats of 3 folds over the 178 sample groups, 60 folds in all; all 60 test sets are distinct and so are all 60 training sides, each repeat partitions the 179 rows, and the folds hold 59 to 61 rows. Two folds of different repeats overlap on at most 30 of about 61 test rows, so the repeats re-use rows and their scores are correlated: 60 folds are not 60 independent measurements, which is why the review reads the spread rather than the count.
CC (2026-11-27, Andrej): Review issue 1, `ok`: ships as defined. Untuned families sitting 0.028 apart is a question for a tuned run, not a reason to drop a dataset and not a `Trivial` verdict ("variance is normal ... this does not mean at all that the task is trivial"); the option that offered one should not have been written, and the source's own benchmark, which applies TabArena's trivial rule to its 171 keys, does not exclude either gasoline key.
CC (2026-11-27, Andrej): Review issue 2, `change` B: the ethanol content, measured on 164 of the 179 samples, is named in the definition's notes as a companion task for a later round. Nothing in the data changes.

**Assessment (AI, 2026-12-01):** review panel (full): ship after changes, made; two questions go to you. The panel's own finding is that the grouping key encodes the target, so the shipped frame carries a shortcut the documented recipe does not see but a reader of the column does: isotonic in the id reaches RMSE 0.178 against an honest 0.529. Removing it changes every fold, so it is a re-split and yours (issue 3). The second question is older than the panel: each row carries a benchtop and a handheld spectrum, which describes no actor in the use case and scores worse than the benchtop alone wherever the spectra are preprocessed (issue 4).

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 2: 179 commercial gasolines with engine-measured octane numbers and additive contents and Raman spectra from a benchtop and a handheld spectrometer, for octane testing without the CFR engine; small, raw spectral bins.
- Source: the spectra were first released by the data owners on Hugging Face (chlange/FuelRamanSpectraBenchtop, created 2025-12-12; HTW-KI-Werkstatt/FuelRamanSpectraHandheld, 2025-12-16; CC BY 4.0; RamanBench Table 16 marks both new), from the studies Voigt, Legner, Haefner, Friesen, Wirtz and Jaeger, Fuel 236:829-835, 2019 (https://doi.org/10.1016/j.fuel.2018.09.006), and Legner et al., Energy & Fuels 34(1), online 2019-12-04 (https://doi.org/10.1021/acs.energyfuels.9b02944); year 2025 (PROV-9). As published (parquet schemas by range request): 179 rows x 961 bins (98-3801 cm-1; NXR FT-Raman, 1,064 nm) and 179 x 1,901 bins (400-2300 cm-1; IDRaman mini 2.0, 785 nm), 12 targets: RON for all 179, MON for 22, the other ten (ethanol, ETBE, MTBE, density, water, oxygenates, oxygen, olefins, aromatics, benzene) for 164. The samples: "130 refinery samples spanning RON 95-102.2 ... together with additional samples from petrol stations" (RamanBench A.17.7); RON by CFR engine (ASTM D2699), MON by ASTM D2885.
- Use case: a fuel inspector or laboratory rates a gasoline's octane near the pump with a fieldable spectrometer instead of an engine test (Voigt 2019 abstract: "the feasibility of fast and simple near-pump RON determination"); fit direct for RON. Regime IID over fuel samples; the refinery or station origin, the paper's train-then-apply design, does not ship, and raman-data finds repeated target tuples that may be repeat measurements (check, SPLIT-24).
- Siblings and duplicates: no duplicate (grep for the DOIs, "octane", "gasoline"). The record merges the benchtop and handheld spectra of the same 179 samples (PROV-6: one dataset, one instrument or both as columns). External collections: RamanBench (Tables 25, 26).
- Better data: a candidate of the benchmark RamanBench; no new search (run brief).
- Papers and pages: Voigt et al. 2019 (PCA, support vector regression; handheld Raman and 1H NMR at 80 MHz against benchtop NIR); Legner et al. 2019 (data fusion, additives; abstract only); the HF cards; RamanBench A.17.7.
- Metric: Voigt 2019: "The goodness of the method is expressed both in terms of computational residual mean squared errors and the common experimental reproducibility and repeatability limits", "40-50% of the samples are predicted within 0.2 and 80-90% with 0.7 RON" (abstract): two criteria, so the fallback `rmse` on RON, which is the paper's computational one (MET-5); the share within the ASTM limits would be a custom metric the source does not name as its one criterion; inputs none.
- Risks for /add-dataset: the sample origin (refinery or station) and a sample id are missing (PROV-2; ask the owners); MON for 22 of 179: ship RON (CLEAN-18); two instruments on the same samples (PROV-6); raw spectral bins (SEL-15, weighed against); 179 rows (Tiny Data).
- Priority: gap 0 (regression, IID not thin; domain unset), use case + (the source names near-pump testing against the CFR engine), source + (two papers and the owners' release), shape 0 (179 samples, one feature type), risk - (origin missing, spectral bins).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the benchmark RamanBench (https://arxiv.org/abs/2605.02003).
- as published: 179 spectra x 961 wavenumber features; 12 target(s) (raman-data id: fuel_benchtop); target: RON, MON, ethanol, oxygenates (MTBE, ETBE), benzene and other properties (12 targets).
- Why: Predict octane numbers and additive contents of commercial gasoline from Raman spectra (Benchtop FT-Raman, 1064 nm) | Predict octane numbers and additive contents of commercial gasoline from Raman spectra (Handheld Raman, 785 nm)
- Notes: Raw Raman spectral bins (961 wavenumber points, 98-3801 cm-1) as features; SEL-15 judges such signals case by case. New with RamanBench; studies Voigt et al. 2019 (https://doi.org/10.1016/j.fuel.2018.09.006) and Legner et al. 2019 (https://doi.org/10.1021/acs.energyfuels.9b02944). Same 179 samples as the other ...

## Review

**Outcome:** added. Voigt et al. (2019) and Legner et al. (2019) commercial gasolines: the research octane number from
a handheld Raman spectrum, which is the source's own near-pump question. 179 samples, 1,900 bands of the one
instrument, the eleven other laboratory properties dropped because none is known when the spectrum is taken. The
probes find real signal, no flag and no exact copy across a split. Nothing is open: the four issues are settled, the
last two on 2026-12-01.
Validity: USE-1 and USE-5 hold, fit direct: the source's own question on the source's own samples. LEAK-10 holds, the
spectrum is the only input. SPLIT-24 triggered and fixed: rows 42 and 96 agree on all twelve laboratory properties, the motor octane number
among them, so they are one fuel measured twice and share a group. LEAK-42 weighed and the split kept: look-alike gasolines on both sides of a fold are distinct samples of
one commercial grade, which is the application; the share and its cost are in `splits_comment`.
Value: real signal, re-measured on the handheld task. Untuned, on the 60 shipped splits: a random forest reaches
RMSE 0.911 against the mean predictor's 2.478, on 100% of the splits, LightGBM 1.015, a linear model 1.464 and the
best single band 1.437, with no probe flag. The families separate by 0.449 (paired SE 0.039), where the merged task
had them 0.008 apart and raised the `no_spread` flag issue 1 was written about; that question does not arise here.
The first review's claim that the octane signal sits around 1,050 to 1,070 cm-1 and that a single band reaches r2
0.645 is restored: the panel refuted it on the benchtop axis, and on this instrument the single-feature probe reaches
0.650 with its picks at 868 to 883 and 1,052 to 1,070 cm-1 on all 30 probed splits.
Quality: the spectrum ships as published and is declared `processed`, which the panel established from the values
(16.3% of its cells read exactly 100.0, every row's 10th percentile exactly 100.0, a flat baseline with a clip), and
the state governs which published preprocessing the benchmark runs on it. One constant band dropped, for being
constant (CLEAN-26).
Splits: 20 repeats of three folds over the 178 groups, 60 distinct training sides. The repeats re-use rows, so the
60 folds are not 60 independent measurements; the departure from the release's folders rests on the leaf and on the
folders' test side being the easier one, not on the source stating no design, which it does state. The sample ids are
numbered by first appearance, so the key carries nothing about the target (issue 3).
Weighed: source + (two papers, the owners' release), use case + (near-pump octane against the engine test, on the
instrument the question names), gap 0, shape - (179 samples, TP-5), risk - (look-alike grades, and a spectrum the
source has already processed).
For the curator: nothing. Issues 1 to 4 are settled.

**Main points:** Nothing is open. The task is now the handheld instrument alone, on a grouping key that carries
nothing about the target.

**Record judgment:** valid. The record's screening said 179 samples, two instruments on the same samples, and RON for
all of them against MON for 22; the data confirms each. The screening's SPLIT-24 risk ("raman-data finds repeated
target tuples that may be repeat measurements") is confirmed and fixed.

**Issues for Andrej:**

1. **Does a dataset whose model families sit within 0.028 of each other belong in the benchmark?**

   * **Problem:**
     - The task probe raises `no_spread`: the best family and the next are too close to tell apart[^f3].
     - A random forest scores skill 0.861, LightGBM 0.853, a linear model 0.837, and the paired standard error of the gap is 0.016.
     - The signal itself is not in doubt: every family beats the dummy on 100% of the splits.
   * **Effect on the task:** a benchmark that cannot order methods adds rows without adding information; the dataset would measure that Raman predicts octane, which the source already showed, rather than which model reads a spectrum best.
   * **Experiments:** 30 of 60 splits, untuned. Dummy RMSE 2.471; linear 0.991, selected linear 0.996, random forest 0.904, LightGBM 0.937, the best single band 1.449. Spread random forest minus selected linear +0.028 (paired SE 0.016). A single band alone reaches r2 0.645, so most of the octane signal sits in a few bands around 1,050 to 1,070 cm-1. **Corrected by the review panel (2026-12-01):** re-run on the same 30 splits, dummy 2.4706, linear 0.9935, LightGBM 0.9333, random forest 0.9251, every family above the dummy on 30 of 30, so the families sit 0.008 apart and not 0.028; the spread this bullet reported is between the random forest and a "selected linear model" the review never defines, and it cannot be reproduced. The band claim is wrong: the best benchtop band is 522.55 cm-1 at r2 0.612, then 1213.0 at 0.610, and the best band in 1,040 to 1,080 ranks tenth at 0.522; no band reaches 0.645. Selecting the band honestly inside each fold gives RMSE 1.61 against the 1.449 above, which is what picking it on all 179 rows buys. None of this changes the decision below, which did not rest on the size of the gap.
   * **Consistency:** a `no_spread` flag is a weighing call, not a Must; the rules ask for a reason either way.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship as defined (implemented) | 179 samples, both spectra, RON | a real use case with real signal; spectra are thin in the benchmark; tuning may separate what untuned models do not | the untuned families are 0.028 apart, so it may not rank methods |
     | B | Ship only if a tuned run separates the families | the decision waits for a tuned comparison on the shipped splits | decides on the evidence the flag asks for | a run to schedule; the answer may still be no |
     | C | Don't ship, marker `Trivial` | the record returns to `2nd Tier` | the strictest reading of the flag | the task is not trivial, only narrow: no model is near perfect, RMSE 0.904 on a 15-point range |

   * **Recommendation:** B, and A if the tuned run separates them. The flag is about ranking methods, and only a tuned run answers it; C misreads a narrow task as a trivial one. **Decision:** A, B or C?

   **Resolved (2026-11-27, Andrej):** `ok`, A as implemented: it ships as defined, and the question itself was
   wrongly put. "Why is methods not separating even a criterion? This shouldn't be the case since variance is normal.
   Also this does not mean at all that the task is trivial."

   The objection holds and the options table should not have offered C. The rules say the same three things: a probe
   flag is a question and not a verdict, and is checked against tuned methods before anything follows from it[^f1];
   the rule the flag cites keeps a dataset when tuned methods spread and asks for nothing when they do not[^f3];
   and a `Trivial` verdict needs proof, which is a raw feature or a rule the field publishes matching the methods,
   never a small gap between two fitted models[^f4]. Every record where this flag has come up was kept on that
   reading: gallstone_disease, indian_liver_patient_dataset, naticusdroid_android_permissions_dataset, amex_non_iid,
   acquire_valued_shoppers_challenge, hr_analytics and 2024_lusaka_mobility_prediction_hackathon.

   The source's own benchmark says it too. It applies TabArena's trivial rule post hoc to its 171 dataset-and-target
   keys, as one model perfect on every seed or two or more tied to four decimals on every seed, and excludes eight;
   neither gasoline key is among them, nor among the seventeen it drops for not beating a mean predictor. Its own
   result on this dataset is a real score, not a tie.

   What the untuned numbers do say stays in the review's Value line: 0.028 between the random forest and the
   selected linear model with a paired standard error of 0.016, and every family far above the dummy. A tuned
   comparison is still the thing that would settle how well the dataset ranks methods, and it is worth running when
   the collection is next scored, but it decides nothing about shipping.

   **Corrected by the review panel (2026-12-01):** the untuned spread above is 0.008 on the same 30 splits, not
   0.028, which is what the Value line now says. The source benchmark, re-read: 169 dataset-and-target keys, not
   171; it does not use the word "trivial", and the 13 datasets it leaves out go for size or access, a regression
   target below its threshold being scored as a draw. Neither gasoline key is left out and this task's best score
   there is R2 0.926, so the conclusion and the decision stand.

   **Notes for the AI:** on B, run the tuned comparison on the shipped splits and record the spread in the review before the verdict; on C, `suggestion` `No`, marker and a CC line.

   [^f1]: **TP-1** (Must): a flag is a question, not a verdict; check it against tuned methods before acting on it.
   [^f3]: **TP-3** (Must): if tuned methods spread, keep the dataset; the rule asks for nothing when they do not.
   [^f4]: **TP-4** (Must): `Trivial` needs proof, in two steps of which only the first is a test.


2. **Do the ten properties measured on 164 samples ship as a companion view?**

   * **Problem:**
     - The release carries ethanol, ETBE, MTBE, density, water, oxygenates, oxygen, olefins, aromatics and benzene on 164 of the 179 samples, and the motor octane number on 22.
     - None of them is an input, because each is a laboratory measurement of the same sample; the question is whether any is a second target.
     - The definition ships the research octane number alone, which is measured on all 179.
   * **Effect on the task:** none on what ships today. A companion view would name a second task on the same rows for a later round, not change this one.
   * **Experiments:** none run; the counts are from the release (179 / 164 / 22).
   * **Consistency:** the rule on several targets ships one and names the others[^f18]; a companion view is how other records keep a second task visible.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Name none (implemented) | the notes list the dropped columns | the simplest record | a second real task stays invisible |
     | B | Name ethanol content as a companion | one line in the notes | ethanol is the property a field instrument is most often asked for, on 164 samples | a promise nobody may pick up |

   * **Recommendation:** B, as a note only. **Decision:** A or B?

   **Resolved (2026-11-27, Andrej):** `change`, B: the ethanol content is named as a companion in the notes, on 164
   of the 179 samples. Nothing in the data changes.

   **Notes for the AI:** on B, one bullet in `curation_comments` naming the companion and its row count; no change to the data.

   [^f18]: **CLEAN-18** (Should): a release with several targets ships one and names the rest.

3. **The sample id is the octane number's rank. Renumber it, which re-splits the dataset, or leave it?**

   * **Problem:**
     - `sample` is built by grouping on the twelve property columns, whose first column is the target, and the grouping numbers its keys in sorted order, so the id is the octane number's rank: Spearman 0.9995, non-decreasing with no exception over the 179 rows, ids 0 to 177 with one repeated.
     - The container's feature list drops the group column, so a participant following the documented recipe never sees it, but the column ships in the frame and the inner-validation helper hands it over (the definition's note, now corrected, called it "a running number over the joined frame").
     - Neighbouring ids differ by a median of 0.10 octane against a target spread of 2.47, so the bracket around an id is tight, and tighter than that: there are 58 distinct octane values over 179 samples, and 121 of the 178 neighbouring id pairs share the same octane number exactly.
   * **Effect on the task:** a method that reads the column interpolates the training labels against it instead of reading a spectrum, and wins: RMSE 0.178 against an honest 0.529, on 60 of 60 splits.
   * **Experiments:** RMSE on the shipped splits, lower is better.

     | Method | Input | RMSE | Splits |
     |---|---|---|---|
     | Isotonic in the id, clipped to the bracket of the two nearest training labels | `sample` | 0.178 | 60 |
     | Interpolation of the training labels, no model | `sample` | 0.360 | 60 |
     | Honest baseline (standard normal variate, PLS, components by inner cross-validation) | the spectra | 0.529 | 60 |
     | Random forest, untuned | `sample` | 0.384 | 30 |
     | Random forest, untuned | the spectra | 0.925 | 30 |

     Verified on the shipped frame: 0 violations of monotonicity over 179 rows; id 165 the only repeat, which is the known repeat pair[^f24]. Renumbering by first appearance (`sort=False`) was tested against the real pipeline, which orders rows by a content hash over every column before assigning folds: **0 of the 179 rows land in the same position**, and the factorize codes differ, so the folds change. It is a re-split, not a relabelling.
   * **Consistency:** the rule that a group id is never a model input holds as implemented, since the container's feature list drops the column[^f33]; what remains is the weaker rule on where a key comes from, the source's own data at the resolution the features see[^f26], and a key whose value encodes the target is not that. No precedent decides it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave the ids, with the note corrected (implemented) | no change to the data or the folds | the shipped feature list already drops the column, and the note now says what the id is | a shortcut sits in the frame, and anyone who reads the column directly finds it |
     | B | Number by first appearance | `sort=False` in the grouping; the ids become meaningless | removes the shortcut at its root, and the note becomes true as first written | changes every fold assignment, so the task is re-split; issue 4 B or C re-splits it anyway, since the fold order is a hash over every column |

   * **Recommendation:** B. The folder has never shipped, so the re-split costs nothing but the rebuild, and leaving a target-ranked id in a shipped frame is a worse bargain than changing folds that no one has scored yet, and issue 4 B would change them in any case. **Decision:** A or B?

   **Andrej (2026-12-01, discuss):** "Is this just a sorting artifact or would there be real usable structure
   in a real use case?"

   **Answer (AI, 2026-12-01):** a sorting artifact, with nothing behind it. Neither release carries a sample id:
   the six source parquet files hold the twelve laboratory properties and the bands, and nothing else, so every
   id in the shipped frame is made by our own `_clean`. It is made by `groupby(properties).ngroup()`, which
   numbers its keys in sorted order, and the first property is the research octane number, so the id is that
   number's rank by construction and for no other reason.

   There is no real structure for it to stand in for. A fuel laboratory numbers samples as they arrive, which
   has nothing to do with their octane, and the released row order carries no drift either: the panel found the
   file position uncorrelated with the target (Spearman 0.049) and the folder membership invisible to a model
   (ROC AUC 0.532 and 0.431). The one real link between rows, that look-alike gasolines of a commercial grade
   repeat, is in the spectra and the properties, not in any ordering.

   So the only thing the column would teach a model is an artifact of how we built it, and renumbering costs
   nothing but the folds, which nobody has scored. That is an argument for B; the decision stays yours.

   **Resolved (2026-12-01, Andrej):** `change`, B: the ids are numbered by first appearance. `sort=False` on
   the groupby in `_clean` does it, and the shortcut is gone: the Spearman correlation between the id and the
   octane number falls from 0.9995 to 0.0393, and 86 of the 178 steps now run the wrong way, which is what an id
   that means nothing looks like. The folds all moved with it, as predicted.

   **Notes for the AI:** on B, pass `sort=False` to the groupby in `_clean`, rewrite the sample bullet in the notes, re-run `dataset check`, the leak probes and the group probes, and say in the review that the folds changed.

   [^f24]: **SPLIT-24** (Must): a unit measured twice is one group. Rows 42 and 96 agree on all twelve properties, the motor octane number among them, which is measured on only 22 of the 179 samples; that is what identifies them. Their benchtop spectra are the closest of all 15,931 pairs (0.125 against a median of 6.55), but only 1.26 times closer than the next pair, and on the handheld axis 32 pairs are closer, so the spectra do not settle it on their own.
   [^f26]: **SPLIT-26** (Should): take the group key from the source's own data, at the resolution the features see.
   [^f33]: **LEAK-33** (Must): a group id column is split metadata, never a feature.

4. **One instrument or two? The row carries both spectrometers, and the use case has one.**

   * **Problem:**
     - Each row holds a benchtop spectrum (961 bands, 1,064 nm) and a handheld one (1,900 bands, 785 nm) of the same sample, so 2,861 columns over 179 rows describe a bench that has both instruments on the same sample.
     - The record's use case is a fieldable device, a gasoline rated from one spectrum instead of an engine test, and nobody in it holds both instruments; the shipped `task_summary` was written around the merge instead, as a laboratory that has measured the sample on both.
     - The benchmark the releases come from keeps them as two datasets on purpose, so cross-instrument transfer can be studied, and the folder is named `raman_fuel_benchtop` while two thirds of its columns are handheld.
   * **Effect on the task:** the merge costs accuracy in two of the three independent measurements: both pipelines that preprocess the spectra before fitting score worse on the union than on the benchtop alone, while the untuned random forest on raw bands does better on the union (1.045 against 0.925).
   * **Experiments:** RMSE on the shipped splits, lower is better; three panel agents, each with its own model and preprocessing.

     | Agent (model) | Benchtop | Handheld | Both |
     |---|---|---|---|
     | Blind review (PLS on a standard normal variate) | 0.660 | 1.027 | 0.762 |
     | Task gamer (its honest stack) | 0.529 | 0.906 | 0.761 |
     | Claim audit (random forest, raw bands) | 1.045 | 0.934 | 0.925 |

     The 2,861 columns carry about 18 independent directions: 8 components explain 99% of the handheld variance, 10 of the benchtop's.
   * **Consistency:** two records on the same 179 samples with the same target would be duplicates[^f6] unless the pair is a task of its own, cross-instrument transfer[^f7]; the screening merged the two releases before any of this was measured.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Both spectra on one row (implemented) | 2,861 columns | one record for one sample set; a method may still find the handheld useful | describes an actor that does not exist; scores worse than the benchtop alone wherever the spectra are preprocessed |
     | B | Benchtop only | 961 columns, the folder's own name | one instrument is the use case; the better side in both measurements that preprocess the spectra | the handheld release is then unused |
     | C | Two datasets, benchtop and handheld | two folders on the same 179 samples | matches the source benchmark, and makes the cross-instrument comparison available | a second record and a second folder on the same 179 samples; the pair has to be a distinct task, not two cuts of one |

   * **Recommendation:** B now, C if the collection wants the pair. The handheld costs accuracy wherever the spectra are preprocessed, and the record is already named for the benchtop. **Decision:** A, B or C?

   **Andrej (2026-12-01, discuss):** "Why benchtop only not handheld only?"

   **Answer (AI, 2026-12-01):** because I let the score pick, which it should not. The recommendation above rests
   on the benchtop winning the two measurements that preprocess the spectra (0.660 against 1.027 and 0.529
   against 0.906), and the folder being named for it. Neither is a reason to prefer one instrument, and the
   rules say a score does not decide what the task is.

   Read from the actor instead, the handheld is the better answer. The use case this record was screened and
   written on is near-pump testing with a fieldable device, quoting the source's own "the feasibility of fast and
   simple near-pump RON determination"; the benchtop is a laboratory FT-Raman at 1,064 nm that nobody takes to a
   filling station. The handheld is the instrument the use case names, and shipping it alone is the only option
   that keeps the record's original use case intact. Shipping the benchtop alone is also coherent, but it is a
   different task, a fuel laboratory deciding which samples are worth an engine test, and the shipped
   `task_summary` already had to be rewritten into that laboratory framing to fit the merge.

   Two things worth weighing beside that. The handheld scores worse everywhere the spectra are preprocessed, and
   part of that is what the panel found in the values: the block is already baseline-corrected and clipped,
   quantised to 0.05, and a three-acquisition mean, so a registered preprocessing candidate is working on a
   spectrum that has been processed once already. And the source's own benchmark keeps the two releases as two
   datasets, which is option C.

   So the choice is which actor the benchmark should carry, and I no longer recommend B over a handheld-only
   task. An option D is added below.

   * **Option D (added 2026-12-01):** handheld only. 1,900 columns, the instrument the cited use case names, and
     the record's original framing restored; against it, the weaker of the two instruments on every preprocessed
     measurement, and a spectrum the source has already processed. **Decision:** A, B, C or D?

   **Resolved (2026-12-01, Andrej):** `change`, D: the handheld, "since it is the more realistic use case". The
   benchtop block, its source and its `Spectrum` leave, so the task is 1,900 bands of one instrument over 179
   gasolines; the record, the folder and the warehouse directory are renamed from `raman_fuel_benchtop` to
   `raman_fuel_handheld` and the name becomes "Gasoline Properties (Handheld)". The handheld release becomes the
   publication source and carries the two papers' citations, which both cards require. The benchtop release of
   the same 179 samples is now a separate dataset rather than a second block of columns, which is how the
   benchmark these releases come from keeps them; it is not added here.

   What the decision costs, recorded so nobody re-derives it: the handheld is the weaker instrument wherever the
   spectra are preprocessed (PLS on a standard normal variate 1.027 against the benchtop's 0.660, an honest
   stack 0.906 against 0.529), and it is the stronger one untuned on raw bands (a random forest 0.934 against
   1.045). It is also a spectrum the source has already baselined, clipped and averaged, which is why it is
   declared `processed`. The folds moved again with the columns, for the same reason as issue 3.

   **Notes for the AI:** on B, drop the handheld source, the handheld block and its `Spectrum`, rewrite the notes, the task summary and `splits_comment`, and re-run the checks and probes; the repeat pair's identification does not change, since it rests on the properties. On D, the same with the benchtop dropped instead, and the record and folder renamed off `benchtop`. On C, split the record and the folder, keeping the sample ids aligned so the two can be joined. On B, C and D the folds change too: the splitter orders rows by a hash over every column, so dropping a block re-splits the task as issue 3 B would.

   [^f6]: **PROV-6** (Must): different versions or cuts of one underlying dataset are duplicates when neither adds a distinct task, among them another slice of the same cohort or added and dropped columns.
   [^f7]: **PROV-7** (Must; narrows PROV-6): records that share a source but give different tasks are not duplicates, and the comments say why they are distinct.

**Review panel:** ship after changes (mediator), with no change to the target, the rows or the metric, and two
questions sent to you (issues 3 and 4). The panel's own finding, reached by three agents independently: the
grouping key is the octane number's rank, and a method that reads it beats an honest spectral model three times
over. Claims: the group key, the handheld state, the folder-departure reason, the band claim, both citations and
the family gap all refuted and corrected; the counts, the join, the repeat pair, `Timeless` and the metric
reasoning hold. Blind review: would benchmark it, and found the handheld pedestal from the other side. Task gamer:
the id exploit at 0.178 against an honest 0.529, and four ids closer to each other than the known repeat pair is
to itself. Agreed: the target, the drops, the repeat pair, the random split. Disputed and sent to you: the
grouping key (issue 3), one instrument or two (issue 4).

<details><summary>Mediator</summary>

Verdict: ship after changes. Two questions go to you; the rest is settled in the definition.

Settled for the critic: the handheld block is `processed`, not `raw`. The values say so without the cards: 16.3% of
the block's cells read exactly 100.0, every row's 10th percentile is exactly 100.0, 169 of the 179 rows have their
minimum there and only 45 cells fall below, which is a flat baseline with a clip; every value times three lands on
a 0.01 grid, so each row is a three-acquisition mean. The state is not cosmetic, because it decides which published
preprocessing the benchmark runs: an already-baselined spectrum must not enter the raw pool. The benchtop block is
genuinely raw, and so is the sibling adenine release, checked the same way (no pedestal, a minimum of -3,609 and no
pinned modal value).

Settled for the critic: the departure from the releases' folders was right for the wrong reason. The source does
state a design, a group-aware 80/20 split over three seeds, so "the source states no held-out design" had to go.
The ground that survives is measured: the folders are one draw of three, they are not group-aware, and their test
side is the easier one, because all 15 samples without the additive panel sit in train and validation and they hold
both octane extremes, so the test folder spans 95.1 to 102.2, which a random draw would give with probability
0.029.

Settled for the advocate: the near-duplicate gasolines are not a leak. The look-alikes are distinct samples of one
commercial grade that differ in water content, density and aromatics, all of which the reference methods resolve,
and a laboratory meets the same grades again and again, so the overlap is the application. What the rule asks for
is the share and the cost, and both are now in `splits_comment`.

Settled against the advocate: its first point, that renumbering the ids leaves the shipped folds byte-identical,
is wrong. The pipeline orders rows by a content hash over every column before assigning folds, and that hash reads
the sample column; re-tested against the real pipeline, 0 of the 179 rows land in the same position. So the repair
is a re-split and the decision is yours (issue 3), not a correction the panel can make on its own.

Not settled, and yours: the grouping key (issue 3) and whether a row should carry both spectrometers (issue 4). On
the second the panel is unanimous that the merge describes nobody and costs accuracy, but which of the three ways
out to take is a question about the collection, not about this dataset.

</details>

<details><summary>Advocate</summary>

Position: it ships; every finding sits at the "fix the definition" or "keep with a note" rung, and the total cost
is a few corrected sentences and a rebuild that was due. It concedes the group key in full and calls it a leak by
the rule, arguing only that nothing breaks today because the container's feature list excludes the group column.
Its claim that the repair leaves the folds byte-identical was tested and refuted.

</details>

<details><summary>Critic</summary>

Verdict: ship only changed. Ranked by principle: the row carries two instruments where the use case has one; the
group key ships an answer key in the parquet; the handheld block is declared raw and is not; the folder-departure
reason is false; and several numbers in the review do not reproduce. Its own read-only verification: the pedestal,
the group key's 0 violations and Spearman 0.99952, and the target's neighbour structure (58 distinct octane values
over 179 samples, 121 of 178 neighbouring id pairs sharing one value). Points 1 and 2 became issues 4 and 3; the
rest are applied as text.

</details>

<details><summary>Claim audit</summary>

Refuted and corrected here: both citations were invented titles with a wrong first name for each lead author, two
authors dropped and the pages missing, on papers both cards require citing; the handheld block is not raw; the
sample column is not a running number; "most of the octane signal sits in a few bands around 1,050 to 1,070 cm-1"
and "a single band reaches r2 0.645" do not hold (the best band is 522.55 cm-1 at 0.612, and the best in that
window ranks tenth at 0.522); the review's selected-linear spread cannot be reproduced and the families sit 0.008
apart, not 0.028; the repeat pair's "fifty times as much" is a 2.6th-percentile draw, where the nearest
non-duplicate pair is 1.26 times away.

Holds: the two releases are the same 179 samples in the same order, all twelve property columns agreeing value for
value; shuffling the handheld rows destroys the signal, so the position join carries real information;
`handheld_702.0` is the only constant band; the eleven other properties are each a laboratory measurement unknown
when the spectrum is taken; `Timeless` holds on four independent tests; and the metric reasoning's quotes are
verbatim.

</details>

<details><summary>Split audit</summary>

Measured the near-duplicate structure over the 60 shipped folds, binning each test row by its distance to its
nearest training row: 6.2% of test rows within 1.5 times the true repeat pair's distance score RMSE 0.372, rising
to 1.385 for the 37.1% beyond five times. Holding the near-identical clusters out whole would move a random forest
from 0.909 to 0.930. Its verdict is that the link is natural and the random split stays, with the share stated,
which is what the definition now does.

</details>

<details><summary>Blind review (no notes, no rules, the data and its public sources only)</summary>

Would benchmark it. Found the handheld pedestal independently (16.3% of cells at exactly 100.0, 211 channels with
more than half their rows pinned). On PLS with a standard normal variate: benchtop alone RMSE 0.660, handheld
alone 1.027, both 0.762.

</details>

<details><summary>Task gamer (the participant's kit and the web only)</summary>

Against its own honest baseline (a standard normal variate with PLS, components chosen by inner cross-validation,
RMSE 0.529): isotonic in the sample id, clipped into the bracket of the two training labels nearest in id, reaches
0.178, better on 60 of 60 splits; interpolating the training labels against the id with no model at all gives
0.360. Separately, four ids and one pair are closer to each other than the known repeat pair is to itself, and
regrouping them moves the honest score to 0.536 and LightGBM from 0.932 to 0.951.

</details>

