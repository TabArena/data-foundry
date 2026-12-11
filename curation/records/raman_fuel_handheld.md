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
probes find real signal, no flag and no exact copy across a split. Issues 1 to 4 are settled, the
last two on 2026-12-01; the second round of 2026-12-11 puts three more to Lennart (issues 5 to 7).
Validity: USE-1 holds: the source's own question on the source's own samples; USE-5 and the fit direct are disputed
for 15 octane numbers of undocumented rating (issue 5). LEAK-10 holds, the
spectrum is the only input. SPLIT-24 triggered and fixed: rows 42 and 96 agree on all twelve laboratory properties, the motor octane number
among them, so they are one fuel measured twice and share a group; a second repeat, rows 57 and 151, differs only in the motor
octane number and is not grouped (issue 6). LEAK-42 weighed and the split kept: look-alike gasolines on both sides of a fold are distinct samples of
one commercial grade, which is the application; the share and its cost are in `splits_comment`, measured on the removed two-instrument frame
(issue 7, row 1).
Value: real signal, re-measured on the handheld task. Untuned, on the 60 shipped splits: a random forest reaches
RMSE 0.911 against the mean predictor's 2.478, on 100% of the splits, LightGBM 1.015, a linear model 1.464 and the
best single band 1.437, with no probe flag. The families separate by 0.449 (paired SE 0.039), where the merged task
had them 0.008 apart and raised the `no_spread` flag issue 1 was written about; that question does not arise here.
The first review's claim that the octane signal sits around 1,050 to 1,070 cm-1 and that a single band reaches r2
0.645 is restored: the panel refuted it on the benchtop axis, and on this instrument the single-feature probe reaches
0.650 with its picks at 868 to 883 and 1,052 to 1,070 cm-1 on 28 of the 30 probed splits (the other two pick 1,110 and 1,117 cm-1).
Quality: the spectrum ships as published and is declared `processed`, which the panel established from the values
(16.3% of its cells read exactly 100.0, every row's 10th percentile exactly 100.0, a flat baseline with a clip), and
the state governs which published preprocessing the benchmark runs on it. One constant band dropped, for being
constant (CLEAN-26).
Splits: 20 repeats of three folds over the 178 groups, 60 distinct training sides. The repeats re-use rows, so the
60 folds are not 60 independent measurements; the departure from the release's folders rests on the leaf and on the
folders' test side being the easier one, not on the source stating no design, which it does state. The sample ids are
numbered by first appearance, so the key carries nothing about the target (issue 3).
Weighed: source + (two papers, the owners' release), use case + (near-pump octane against the engine test, on the
instrument the question names), gap 0, shape - (179 samples, TP-5), risk - (look-alike grades, a spectrum the
source has already processed, and 15 rows of undocumented rating that carry 61% of an untuned random forest's squared
error).
For the curator: issue 5 (the fit, direct or approximate, a weighing), issue 6 (group rows 57 and 151, a re-split) and
issue 7 (the agreed text and record corrections).

**Main points:** Issues 1 to 4 are settled: the task is the handheld instrument alone, on a grouping key that carries
nothing about the target. Second round (2026-12-11, for Lennart): issues 5 to 7 (the fit `direct` or `approximate`,
the second repeat pair 57/151, the agreed corrections).

**Record judgment:** valid. The record's screening said 179 samples, two instruments on the same samples, and RON for
all of them against MON for 22; the data confirms each. The screening's SPLIT-24 risk ("raman-data finds repeated
target tuples that may be repeat measurements") is confirmed and fixed for rows 42 and 96; a second pair is issue 6.

**Issues for Andrej and Lennart:**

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

5. **Fit `direct` or `approximate`, now that 15 octane numbers have no documented rating?**

   * **Problem:**
     - The definition writes the fit, how closely the data mirrors the real use (direct when the rows, the inputs, the label and the split mirror it, approximate for a stand-in with a known gap named as such), as direct, although its own `fit_reason` already names a gap: a sample set "narrower than the fuels an inspector meets".
     - 15 of the 179 gasolines have no laboratory panel (the ten other properties the laboratory measured on the remaining 164 samples), 11 of them carry an octane number to two decimals where the engine test reports to one decimal, and they hold both extremes, 89.4 and 104.8, so how their octane number was rated is not documented.
     - The inspector the use case names also knows the grade posted on the pump (95, 98, 100 or 102), which the data does not carry[^u6-5].
   * **Reopens:** the fit `direct`, written at the screening (AI, 2026-10-31: "fit direct for RON"), kept in the definition and shipped with Andrej's ship verdict of 2026-11-27; no review issue argued it.
   * **Background:** The card and the papers give the research octane number by CFR engine under ASTM D2699, which reports to 0.1. RamanBench, the benchmark the release came through, describes "130 refinery samples spanning RON 95 to 102.2" plus samples from filling stations; the release does not mark which rows are which, and the screening already put the origin to the owners as an open question[^p2-5]. Every intensity value of a row is a multiple of 0.1, of 0.05 or of a third of 0.05 (the last possibly a mean of three readings), which sorts the rows into three recording routes, probably different acquisition settings. The route is visible from the spectrum (ROC AUC 0.99) and does not carry the octane number (the 49 rows on the finest grid against the other 130: Mann-Whitney p 0.24), though the 15 rows without a panel spread wider (standard deviation 3.40 against 2.33, split audit). State inspectors screen at the pump against the posted grade (Maryland's procedure passes a reading within 0.5 below it, domain practitioner); the analyser reads the number from the spectrum alone and the grade enters the pass or fail afterwards, which is the mediator's reading of practice, not measured. The routes (mediator, from the release):

     | Grid of every value in the row | Rows | Octane numbers to two decimals | Rows without a laboratory panel | Octane range |
     |---|---|---|---|---|
     | 0.1 | 81 | 0 | 2 | 89.4 to 104.8 |
     | 0.05 | 49 | 0 | 0 | 95.6 to 102.2 |
     | thirds of 0.05 | 49 | 11 | 13 | 92.34 to 102.0 |

   * **Effect on the task:** if the 15 values are not engine ratings of the same kind, the score leans on rows whose label means something else, because they carry most of the error (first table below). And much of the score is telling the grades apart, since the bands that carry the signal are those of the additives that mark a grade: within a grade the untuned models do no better than the grade's own mean (second table), though the spread within a grade is below the source's 0.7 reproducibility limit, so little is left to read there (advocate).
   * **Experiments:** The facts recorded in the definition against this round's; the random forest is untuned, on the shipped splits.

     | Fact | Recorded | This round | Source |
     |---|---|---|---|
     | Octane numbers to two decimals | not mentioned | 11 of 179, all among the 15 rows without a laboratory panel | split audit, devil's advocate, blind review |
     | Origin of the samples | "130 refinery samples spanning RON 95 to 102.2" (`fit_reason`) | not marked in the release; 8 rows lie outside 95 to 102.2, among them 89.4 and 104.8, both in the 0.1-grid route | claim audit, mediator |
     | Random forest RMSE, all rows / without the 15 rows (30 splits) | not measured | 0.942 / 0.615 | devil's advocate |
     | Share of the random forest's squared error in the 15 rows | not measured | 61% | devil's advocate, split audit |
     | Share in the two rows at 89.4 and 104.8, random forest / PLS on normalised spectra | not measured | about 46% / 13% | devil's advocate |

     What the posted grade is worth, with the grade rebuilt from the octane number itself (cut at 97.75 and 100.75), so an upper bound and not a measurement. RMSE, lower is better; grouped 3-fold, 5 repeats, untuned (domain practitioner).

     | Predictor | All 179 rows | 176 rows at 95 or above, within their grade |
     |---|---|---|
     | Global mean | 2.482 | not run |
     | Training mean of the grade | 0.871 | 0.575 |
     | Random forest on the spectrum | 0.939 | 0.707 |
     | Random forest on the spectrum and the grade | 0.904 | not run |
     | Ridge on normalised spectra | not run | 0.754 |

   * **Consistency:** differentiated_thyroid_cancer_recurrence went approximate because what counted as its label was not verified, and raman_ecoli_fermentation is recommended approximate in this round on a gap its own definition names, following qsar_oral_toxicity[^q-5]. A selection the setting shares keeps a fit direct (infrared_thermography_temperature), which covers the rarity of off-spec fuel here (3 of the 179 gasolines rate below 95, the lowest grade sold), not the undocumented ratings. Keeping A needs a recorded fact that sets this case apart from the thyroid case.
   * **Panel:** The review panel (this round a fresh set of auditors, a devil's advocate who argues against every past decision, then an advocate and a critic who debate and a mediator who rules) split on this one point. The domain practitioner and the critic argue approximate: the rule's clause for an unverified label[^u8-5], a `fit_reason` that already names a gap, and the grade the inspector holds. The advocate argues direct: the rule on undocumented labels says such a label "may" ship approximate, case by case[^u5-5], the source documents the engine method for the release, the doubt covers 15 of 179 rows, and "an inspector or a laboratory" has been the use case from the start, so the laboratory reading is no rephrasing[^u9-5]. In its rebuttal the critic conceded that the grade baseline is an oracle and that the laboratory actor is not a rephrasing; the rows' undocumented ratings stayed unanswered. The mediator calls it a weighing, finds the missing grade weak support for approximate, and names the 15 rows' label as the deciding fact.
   * **Reflection:** a question nobody asked: nobody looked at the decimals of the target, and the gap sentence was written beside a direct fit without checking it against the rule on the fit. Evidence was missing; no rule misled.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Direct (implemented) | `fit` stays; `fit_reason` drops the word "gap", names the 15 rows and that the release marks no origin, and records what sets the case apart: the card and the papers document the engine method for the release and the doubt is 15 rows | the source's own question, on its own samples and instrument; the doubt covers 8.4% of the rows | departs from the thyroid case, where an unverified label made the fit approximate; the owners may say the 15 values are not engine ratings |
     | B | Approximate, the gap named | `fit` becomes approximate; `fit_reason` names the 15 rows' undocumented ratings and the posted grade; back to direct if the owners confirm engine ratings | follows the rule's clause for an unverified label and the ecoli recommendation; one answer from the owners reverses it | the source's own question reads approximate on a doubt nobody has confirmed |

     Text only, either way: the rows, the split and the score do not change.
   * **Recommendation:** B (the mediator): a label whose construction the source does not settle for a subset of the rows is the gap the rule names, `fit_reason` already states a gap, and the owners' answer can reverse it. **Decision:** A or B?

   **Notes for the AI:** Issue 7, row 7 holds either way (its text is the one below). Regenerate README.md after the edit.
   - On B: in `task_summary`, `fit="approximate"` and `fit_reason=("The source's own question, on the source's own samples and on the instrument it asks about: a handheld Raman spectrum in, the engine octane number out. Two gaps. The label: the card and the papers give the research octane number by CFR engine (ASTM D2699, reported to 0.1), but 15 samples carry no laboratory panel, 11 of them an octane number to two decimals, and they hold both extremes, 89.4 and 104.8; the source does not say how these were rated (asked of the owners). The setting: an inspector at the pump knows the posted grade, which the release does not carry. RamanBench describes 130 refinery samples spanning RON 95 to 102.2 with the rest from filling stations; the release does not mark which rows are which, and 89.4 and 104.8 lie outside that range. If the owners confirm the 15 values as engine ratings, the fit returns to direct.")`. Add the case to the USE-8 cases table in `use_case.md` as a draft for the curator (approximate: a label whose rating the source does not document for a subset of the rows).
   - On A: `fit_reason=("The source's own question, on the source's own samples and on the instrument it asks about: a handheld Raman spectrum in, the engine octane number out. The card and the papers give the research octane number by CFR engine (ASTM D2699) for the release. RamanBench describes 130 refinery samples spanning RON 95 to 102.2 with the rest from filling stations; the release does not mark which rows are which, and 89.4 and 104.8 lie outside that range. 15 samples carry no laboratory panel, 11 of them an octane number to two decimals; how they were rated is asked of the owners, and the curator kept the fit direct because the source documents the engine method for the release and the doubt is 15 rows (review issue 5, A). A field analyser reads the octane from the spectrum alone and compares it with the posted grade afterwards, so the grade is no input of this step.")`, and add the case to the USE-8 cases table as a draft (direct: the fact above).
   - Either way, the owner question goes into the curation notes (issue 7, row 6).

   [^u6-5]: **USE-6** (Must): anything known at the prediction point is a legitimate input.
   [^p2-5]: **PROV-2** (Should): a source that is plausible but unclear in a detail stays, with a note of what to clarify. (Its clause that the gap is written as an approximate fit covers an upload whose first platform cannot be traced, not this case.)
   [^q-5]: USE-8 cases: differentiated_thyroid_cancer_recurrence approximate, what counts as recurrence not verified (Lennart, 2026-10-21); qsar_oral_toxicity approximate (Lennart, 2026-10-21 and 2026-10-26); infrared_thermography_temperature direct, a selection its setting shares (Lennart, 2026-10-27); raman_ecoli_fermentation, issue 6 of the same round, approximate recommended and open.
   [^u8-5]: **USE-8** (Must): direct when the rows, the features, the label's timing and the split mirror the use case; approximate for "a stand-in with a known gap, named as such". "An unverified label definition is a known gap and makes the fit approximate (Lennart, 2026-10-21, differentiated_thyroid_cancer_recurrence)."
   [^u5-5]: **USE-5** (Must): "A label from a named publication whose construction is undocumented (the quantity, its scale or the rule that sets it) and cannot be checked may ship with `fit="approximate"` and a note naming the gap; decide the details case by case."
   [^u9-5]: **USE-9** (Should; narrows USE-8): before settling on approximate, ask whether the data as shipped mirrors another well-defined use case; weighed against a use case rephrased only to excuse a gap.

6. **Group the second repeated gasoline, rows 57 and 151, as one sample?**

   * **Problem:**
     - Rows 57 and 151 agree on the octane number (102.1) and on all ten properties of the laboratory panel (the other measurements the laboratory made on 164 of the 179 samples), and differ only in the motor octane number (89.8 against 89.1), a second engine rating measured on 22 samples.
     - The grouping key, the rule that decides which rows are one gasoline so that no split trains on one measurement and tests the other, asks all twelve properties to agree, so it misses this repeat pair (two rows that are one gasoline measured twice), and the shipped splits put the two rows on opposite sides in 30 of 60 folds.
     - A key without the motor octane number groups them and re-splits the dataset; rows 41 and 100 are a weaker third candidate.
   * **Reopens:** the grouping key "all twelve properties equal", written by the AI when the dataset was added, kept by the first review panel (2026-12-01) and shipped with Andrej's decisions on issues 3 and 4; no review issue argued the match rule (issue 3's footnote on rows 42 and 96 rests on it).
   * **Background:** The key groups rows 42 and 96, which agree on all twelve properties, the motor octane number among them; that is the one pair it finds. Compared over all pairs of the 164 rows with a laboratory panel, on the octane number and the ten panel values, the match counts jump from 9 to 11 with nothing at 10, and with every column shuffled no pair reaches 9[^l43-6] (Experiments). On the spectra 57/151 is about as close as the grouped pair (the 73rd and 64th closest of 15,931 pairs on raw and normalised spectra, against the 33rd and 75th for 42/96), and the four rows of this grade are each other's nearest neighbours: 42's is 151 and 96's is 57. A difference of 0.7 in the motor octane number is about one engine re-rating's reproducibility (column audit). Rows 41 and 100 (octane 102.0) agree on 9 of the 11 values and differ in density (748.7 against 748.3) and water (130 against 110), two values measured separately, which is how the notes tell distinct samples of one grade apart. The pair, value by value (column audit):

     | Property | Row 57 | Row 151 |
     |---|---|---|
     | Research octane number | 102.1 | 102.1 |
     | ETBE | 12.5 | 12.5 |
     | Density | 750.2 | 750.2 |
     | Water | 44 | 44 |
     | Oxygenates | 13.1 | 13.1 |
     | Olefins | 13.4 | 13.4 |
     | Aromatics | 33.6 | 33.6 |
     | Benzene | 0.11 | 0.11 |
     | Ethanol, MTBE, oxygen | 0.3, 0.2, 2.1 | 0.3, 0.2, 2.1 |
     | Motor octane number | 89.8 | 89.1 |

   * **Effect on the task:** in half the splits one gasoline's twin sits in training when the other is tested; copying its label lowers the fold RMSE by 0.0006 on average and by at most 0.0055 on one split, so the fix is about correctness, not the score. Re-keying moves the folds: 1,340 of 3,580 row-and-repeat test assignments stay, about what a fresh split gives.
   * **Experiments:** The recorded facts against this round's:

     | Fact | Recorded | This round | Source |
     |---|---|---|---|
     | Pairs agreeing on every property | "the only pair of 15,931 agreeing on every one of the twelve" (curation notes) | holds as worded; on the eleven properties measured on 164 rows, 2 pairs agree on all (42/96, 57/151) | claim audit, column audit, devil's advocate |
     | Chance rate | not run | 0 pairs at 9 or more of 11 with every column shuffled (20 runs, column audit; 5, devil's advocate) | column audit, devil's advocate |
     | 57/151 on opposite sides | not measured | 30 of 60 folds | column audit, mediator |
     | Score gain from copying the partner's label | not measured | fold RMSE 0.0006 lower on average, at most 0.0055 on one split | claim audit, task gamer |

     Pairs of the 164 rows with a laboratory panel (13,366 pairs) by how many of the 11 values agree (column audit):

     | Values agreeing | 7 | 8 | 9 | 10 | 11 |
     |---|---|---|---|---|---|
     | Pairs | 1 | 1 | 1 (41/100) | 0 | 2 (42/96, 57/151) |

     The mediator's re-key on a scratch copy of the definition (the key without the motor octane number, ids by first appearance):

     | | Today | Key without the motor octane number |
     |---|---|---|
     | Groups | 178 | 177 |
     | Merged pairs (raw rows) | 42/96 | 42/96 and 57/151, nothing else |
     | 57/151 on opposite sides | 30 of 60 | 0 of 60 |
     | 41/100 on opposite sides | 26 of 60 | 30 of 60 |
     | `dataset check` | 0 errors, 0 warnings, info `groups_not_clustered` (0.6% against 0.0%; 1.00 against 0.99) | 0 errors, 0 warnings, the same info (1.1% against 0.0%; 1.00 against 0.96) |
     | Row-and-repeat test assignments unchanged | | 1,340 of 3,580 |

   * **Consistency:** B follows the evidence that grouped 42/96 and fiat_500, a pair grouped on a key built from the data[^s24-6]. Leaving 41/100 apart, as two distinct samples of one grade that a random split may separate, follows the notes' own test for distinct samples of one grade, the reading forensic_glass_identification kept for look-alikes[^l42-6].
   * **Panel:** The review panel (this round a fresh set of auditors, a devil's advocate who argues against every past decision, then an advocate and a critic who debate and a mediator who rules) found the pair four times independently: the claim audit, the column audit, the task gamer and the devil's advocate. The advocate conceded it in full, the critic asked for it, and both agree on B with 41/100 kept apart; the mediator ran B on a scratch copy.
   * **Reflection:** evidence missing: the match rule was chosen so that 42/96 came out as the only pair, and no near-match count with a chance rate was run, which the grouping rule already asks for[^s24-6]. The rule did not mislead.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | All twelve properties (implemented) | 178 groups; 57/151 apart in 30 of 60 folds | no rebuild | one gasoline on both sides of half the splits, on evidence as strong as what grouped 42/96 |
     | B | Key without the motor octane number; 41/100 kept apart as distinct samples | 177 groups, merging exactly 42/96 and 57/151; a re-split | applies the evidence that grouped 42/96 evenly; merges no row without a laboratory panel | the folds move, though nobody has scored them |
     | C | B, and group 41/100 too | 176 groups; an explicit merge of the 9-of-11 pair | also covers the one near match | groups a pair that differs in two separately measured values, likely two samples of one grade |

     Effort: B and C re-split, so the README is regenerated and a rebuild follows, made only on your ask.
   * **Recommendation:** B (the mediator; the advocate and the critic agree): the pair matches on everything but a re-rated engine value at a chance rate of zero, and 41/100 differs in two values measured separately. **Decision:** A, B or C?

   **Notes for the AI:**
   - On B, in `_clean`: `key = [column for column in properties if column != "Motor Octane Number"]` and `df["sample"] = df.groupby(key, dropna=False, sort=False).ngroup()`; the comment above it: "The repeated samples: rows that agree on the research octane number and on every one of the ten panel properties are one gasoline measured twice, and share a group (SPLIT-24, curation notes). The motor octane number stays out of the key: it is measured on 22 samples and was re-rated on one of the two pairs." Then the texts that say "one gasoline measured twice" (the mediator's change 12):
     - `task_summary.row`: "One measurement of a commercial gasoline sample on the handheld spectrometer."
     - `task_summary.changes`: "The one gasoline measured twice is held out with both of its rows." becomes "The two gasolines measured twice are each held out with both of their rows."
     - `time_basis`: "measured once by one laboratory" becomes "measured by one laboratory"; "and one sample was measured twice" becomes "and two samples were measured twice".
     - Curation notes, the bullet "One sample was measured twice": "Two samples were measured twice (SPLIT-24). Rows 42 and 96 of the concatenated frame agree on all twelve properties (research octane number 102.2, motor octane number 89.2, density 752.9, benzene 0.12), and rows 57 and 151 on the research octane number 102.1 and all ten panel properties, differing only in the motor octane number (89.8 against 89.1), which is measured on 22 samples and about one engine re-rating apart. Over the 13,366 pairs of the 164 rows with a panel, these two agree on all eleven values, one pair on nine and none on ten; with every column shuffled, no pair reaches nine in 20 runs (LEAK-43). Rows 41 and 100 (102.0) differ in density and water, two values measured separately, so they are distinct samples of one grade and stay apart. On the handheld spectra the repeats are not the closest pairs (42/96 ranks 33rd of 15,931 on raw distance, 57/151 73rd), so the properties identify them, not the spectra. They stay as rows, as the source published them, and `sample` holds each pair together (LEAK-19 drops exact copies; these are not exact)." This replaces issue 7 row 8's "a third" and benchtop-distance fix for this bullet.
     - `grouping.definition`: from "178 of the 179 rows" to "test the other." becomes "175 of the 179 rows are a group of their own; the two measurements of the sample at research octane number 102.2 (rows 42 and 96) and of the sample at 102.1 (rows 57 and 151) form the two groups of two, so a split cannot train on one of a pair and test the other."
     - Curation notes, the group-probe bullet: "178 of the 179 rows" becomes "175 of the 179 rows"; "The one group of two is what the key exists for" becomes "The two groups of two are what the key exists for".
     - `splits_comment`, first paragraph: "over the 178 sample groups" becomes "over the 177 sample groups"; "the one sample measured twice is held out with both of its rows" becomes "the two samples measured twice are each held out with both of their rows".
     - Then `dataset check` (expect 0 errors, 0 warnings, the `groups_not_clustered` info), the leak, group and task probes, a regenerated README.md, and the review's Outcome lines that say "178 groups" and "rows 42 and 96 ... share a group".
   - On C: as B, then after the `ngroup` line merge raw row 100 into row 41's group by its values (research octane number 102.0, density 748.3 and water 110 into the row with 748.7 and 130), with a comment that the pair agrees on 9 of 11 values at a chance rate of zero; 176 groups, and the texts above say three pairs.
   - On A: a curation-notes sentence naming 57/151 and why it stays apart (the curator's reason), since the notes' "the only pair" hides it.

   [^l43-6]: **LEAK-43** (Should): is the link real? Count the matches against a chance rate that keeps the data's structure; matches far above chance are repeats, matches at chance are look-alikes.
   [^s24-6]: **SPLIT-24** (Must): group on a true group id or on one constructed from the data, exactly ("identical values in the columns that define the entity") or by a calibrated link whose match rule comes from how the data were recorded, never from the score, with a chance rate showing that most of its links are real. fiat_500: a pair grouped on a key built from the data (Andrej, 2026-11-26).
   [^l42-6]: **LEAK-42** (Must): look-alikes that are distinct units are natural; the random split stays and the notes give the share. forensic_glass_identification (Andrej, 2026-11-12).

7. **Apply the eleven corrections both sides of the review panel agreed on?**

   * **Problem:**
     - The review panel (the agents that audited the dataset this round, with an advocate and a critic who debated and a mediator who ruled) agrees on eleven corrections that both sides accept: split-comment numbers measured on the removed two-instrument frame, a probability tied to the wrong event, the source's own laboratory-to-station design left unnamed, a spectrum description that fits 49 rows at most, a metric reason that misreads a paper, a note on 15 unusual rows, stale facts, the benchtop wording and its lost record, and three record facts.
     - None changes the rows, the target, the split or the metric, and row 7 takes whichever fit issue 5 decides.
     - The edits are text in `dataset.py` and this record, one record restored, one link fixed in another record and a regenerated README; no data is rebuilt.
   * **Background:** The changes, with the reports that found them; the rule each rests on is in the footnotes. "Panel" in the table means the laboratory panel, the ten other properties measured on 164 of the 179 samples.

     | # | Change | Where | Source |
     |---|---|---|---|
     | 1 | The near-duplicate numbers come from the benchtop axis: on the handheld spectra 33.9% of test rows lie within 1.5 times the repeat pair's distance (not 6.2%); one nearest-neighbour R2 with its method (pooled, raw distance 0.789, where the comment says 0.680 and the probe's single standardised fold 0.432); holding near-identical clusters out costs 19% (0.903 to 1.070 and 1.075), not "little"; the verdict stays[^c1-7] | `splits_comment`, curation notes | claim audit, devil's advocate; advocate and critic agree |
     | 2 | The folder paragraph: 0.029 is the chance that a random 36-row test side avoids the 15 rows without a panel, the octane range gives 0.159; delete "one such draw", since the card does not say how the folders were made; give the handheld folder numbers (random forest 0.482 against 0.805, ridge 0.902 against 1.143)[^c2-7] | `splits_comment` | claim audit, split audit, devil's advocate |
     | 3 | Name the source's design (a laboratory training set, models applied to gas-station samples), that the release does not mark which rows are which so the split cannot test that transfer, the three number-format routes (81, 49, 49) and the cross-route numbers (random forest 0.977 against 0.870, SD 0.261; 1.021 against 0.851, ridge 1.884 against 1.129)[^c3-7] | `splits_comment`, `time_basis` | split audit, claim audit, devil's advocate, column audit, critic |
     | 4 | "A mean of three acquisitions" holds for 49 rows at most: say baselined and clipped at a 100.0 floor, in three number formats; the state `processed` stays[^c4-7] | `Spectrum.description`, curation notes | column audit, claim audit, devil's advocate |
     | 5 | Remove "Legner scores a data-fusion model, not this one" and "a threshold the source does not fix as its criterion"; quote Legner's sentence on the ASTM and ISO criteria as the second source with two criteria; `rmse` stays[^c5-7] | metric reason | claim audit; advocate and critic agree |
     | 6 | Name the 15 rows without a panel (11 octane numbers to 0.01, both extremes 89.4 and 104.8), their share of the error (61%, the two extremes about 46%, 13% under PLS), and the owner question (how they were rated, and whether the 49 finest-grid rows are the station samples)[^c6-7] | curation notes | devil's advocate, split audit, column audit, blind review, task gamer; critic rebuttal |
     | 7 | `fit_reason`, whichever fit issue 5 takes: keep the RamanBench quote, add that the release marks no origin and that 89.4 and 104.8 lie outside the quoted range, both in the 0.1-grid route; name the 15 rows and the posted grade | `task_summary.fit_reason` | critic, advocate rebuttal, mediator |
     | 8 | Stale facts: the engine test takes about 25 minutes a sample, not "hours"; the band picks hold on 28 of 30 splits, not every one; the field's best on the handheld is R2 0.906 (0.926 is the benchtop's), with a line that ours, 0.853, is below it; "honest 0.529" is a benchtop number; the repeat bullet's "a third" and benchtop distances do not reproduce; the tiny-data rule is cited by the wrong ID; "too few" applies only to the motor octane number's 22 rows[^c8-7] | `task_summary.use_case`, curation notes, `OTHER_PROPERTIES` comment | claim audit, precedent check, devil's advocate, critic |
     | 9 | "The benchtop release ... is a separate dataset" becomes "is not shipped" | `task_summary.changes`, curation notes, `_load_raw` comment | devil's advocate, claim audit, precedent check |
     | 10 | Restore main's `raman_fuel_benchtop` record, deleted on this branch by commit ad9cd1bf ("The RamanBench review, on main"), with a short CC and Assessment: the benchtop alternative of this dataset; it comes back as main has it, `suggestion: 'Yes'` and the old two-instrument review, until its own screening review decides between a duplicate and a distinct task; fix the stale link in `fuel_ignition_dcn_ron_mon.md`[^c10-7] | `curation/records/raman_fuel_benchtop.md`, `curation/records/fuel_ignition_dcn_ron_mon.md` | precedent check, devil's advocate, critic; advocate concedes |
     | 11 | Record facts: `Samples: No Time Dimension` becomes `Samples: Unknown` (a laboratory set and gas-station samples, a separate campaign in the data); the collection period bounded in the notes (before 2019-12); the AI-unverified marks settled, since Andrej settled the record[^c11-7] | front matter, curation notes | split audit, precedent check, critic |

   * **Panel:** The advocate concedes every row in its brief or its rebuttal and the critic asks for each. Row 7's quote was the one dispute: the critic called the quoted "130 refinery samples spanning RON 95 to 102.2" false, since the 130 rows on the two coarser number formats span 89.4 to 104.8; the advocate answered that equating those 130 rows with the refinery set is an inference nobody has confirmed, and the mediator settled it for the advocate (keep the quote, add that the release marks no origin). Row 10's verdict on the benchtop is left to that record's own screening review. The median step of 0.0 between the old sorted ids, also stale, sits in closed issue 3 and stays there.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave (implemented) | the definition and the records as now | none found | numbers from the removed frame, a misread source, a lost record and stale facts stay |
     | B | Apply all | the eleven rows | the text matches the shipped task and its sources; the benchtop keeps a record | none found |
     | C | Apply all but named rows | the note names the rows left out | keeps out a row you disagree with | the rows left out stay wrong |

   * **Recommendation:** B: both sides agree on every row, and none changes the rows, the target, the split or the score. **Decision:** A, B or C?

   **Notes for the AI:** Never edit a closed issue; the dated CC lines and Assessments stay, and a new CC line records the corrections. If issue 6 takes B or C, apply its texts first, then these. Re-run `dataset check` and regenerate README.md afterwards. The CLEAN-18 citation and the `Multi-target` tag wait for the cross-dataset amendment and are not part of this issue.
   - Row 1: in `splits_comment`, replace from "Of the test rows, 6.2% lie within" to "so it is a measurement and not a design." with: "On the handheld spectra, 33.9% of the test rows lie closer to a training row than 1.5 times the true repeat pair's distance (60 splits, raw Euclidean distance); the pair is only the 33rd closest of 15,931 on this axis, so the share depends on that ruler. A nearest-neighbour lookup over the pooled test rows of the 60 splits reaches R2 0.789 on raw distance. Holding near-identical clusters out whole would cost a random forest 19% (0.903 to 1.075 at twice the repeat distance, 1.070 at three times), but a similarity threshold is not a group key (SPLIT-24), so it is a measurement and not a design." In the curation notes bullet "No test row has an exact copy", replace "reaches R2 0.986 on the closest tenth of the test rows and 0.432 over all" with "reaches R2 0.999 on the closest tenth of the test rows and 0.789 over all (pooled over the 60 splits, raw distance; the leak probe's 0.432 is one fold in its standardised neighbour space)".
   - Row 2: in `splits_comment`, "and the three folders are one such draw (143 and 36, the 143 split again into 107 and 36)" becomes "and the release's three folders hold 143 and 36 rows, the 143 split again into 107 and 36; the card does not say how they were made"; "a random forest reaches RMSE 0.421 and a ridge 0.623, against 0.845 and 1.011" becomes "a random forest reaches RMSE 0.482 and a ridge 0.902, against 0.805 and 1.143"; the last sentence becomes "The reason is structural: all 15 samples without the additive panel sit in train and validation, which a random 36-row test side gives with probability 0.029, and they hold both octane extremes (89.4 and 104.8), so the folders' test side spans only 95.1 to 102.2 (a random draw stays in that range with probability 0.159)."
   - Row 3: a new `splits_comment` paragraph after the folder paragraph: "The source's own design trains on a laboratory set and applies the models to samples from gas stations (Voigt et al. 2019); the release does not mark which rows are which, so the split cannot test that transfer. The rows come in three number formats, each row wholly on one grid (81 on 0.1, 49 on 0.05, 49 on thirds of 0.05), visible from the spectrum (ROC AUC 0.99) and carrying no octane signal; trained on the 130 rows of the first two and tested on the 49, a random forest reaches RMSE 0.977 against 0.870 (SD 0.261) over random draws of the same size, and in a second measurement 1.021 against 0.851, a ridge 1.884 against 1.129. Two routes fall under the three-group floor and their origin is a guess, so they are no group (SPLIT-25)." In `time_basis`, after "a fuel outside the source's range": ", nor the source's own transfer from a laboratory set to gas-station samples, which the release does not mark".
   - Row 4: `Spectrum.description`: "as a mean of three acquisitions quantised to 0.05 (curation notes)" becomes "in three number formats (81 rows on a 0.1 grid, 49 on 0.05, 49 on thirds of 0.05, which may be means of three readings; curation notes)". In the curation notes spectrum bullet, "and every value times three lands on a 0.01 grid, so each row is a three-acquisition mean quantised to 0.05" becomes "and the floor is in all three number formats the rows come in: each row lies wholly on one grid, 81 on 0.1, 49 on 0.05 and 49 on thirds of 0.05, which may be means of three readings; the format is visible from the spectrum and adds no octane signal (a random forest at 0.931 without it and 0.937 with it)".
   - Row 5: the metric reason: "Voigt et al. 2019 report two criteria for the same models and name neither as the one that decides: \"The goodness of the method is expressed both in terms of computational residual mean squared errors and the common experimental reproducibility and repeatability limits\", with \"40-50% of the samples are predicted within 0.2 and 80-90% with 0.7 RON\" (abstract). Legner et al. 2019, on the same 179 samples, does the same: \"Repeatability and reproducibility criteria according to ASTM and ISO norms served as goodness of prediction measures\", two thresholds (0.2 and 0.7 RON) side by side. The Hugging Face cards name no metric; the benchmark the release was found through scores its regression tasks with the root mean squared error, which agrees but is not the source. So the regression fallback, which is also Voigt's computational criterion (MET-5)."
   - Row 6: a curation-notes bullet after the tiny-table bullet: "15 samples carry no laboratory panel. 11 of them have an octane number to two decimals (92.34, 92.96, 95.79, 96.02, 96.25, 96.34, 96.76, 97.36, 97.76, 99.42, 99.76), where ASTM D2699 reports to 0.1, and they hold both extremes, 89.4 and 104.8. They stay: unusual values stay, and no source words name them as another quantity (CLEAN-11). They carry 61% of an untuned random forest's squared error (30 shipped splits), the rows at 89.4 and 104.8 about 46% (13% under PLS on normalised spectra), so the RMSE ranking leans on how a method extrapolates on a few fuels. Asked of the owners (PROV-2): how were these octane numbers rated, and are the 49 rows on the finest grid the station samples?"
   - Row 7: `fit_reason` as in issue 5's notes, A or B.
   - Row 8: `task_summary.use_case` "The engine test takes hours on a dedicated single-cylinder rig; a spectrum takes seconds." becomes "The engine test takes about 25 minutes a sample on a dedicated single-cylinder rig, without warming it up (the authors' application note); a spectrum takes seconds." The band bullet "on every one of the 30 probed splits" becomes "on 28 of the 30 probed splits (the other two pick 1,110 and 1,117 cm-1)". In the task-worth bullet add: "The field's best on this target is R2 0.906 (RamanBench, handheld, its own 80/20 splits); the untuned random forest here reaches r2 0.853, below it (TP-11)." In the sample-column bullet, "reach RMSE 0.178 against an honest 0.529, better on 60 of 60 splits" becomes "reach RMSE 0.178 on the two-instrument frame, against an honest spectral stack's 0.529 there; on today's folds it reaches 0.351 against an untuned random forest's 0.91". In the repeat bullet (if issue 6 stays A), drop "because the handheld's single-measurement noise is a third of its between-sample spread" and replace the benchtop distances with "On the benchtop release the pair is the closest of all 15,931 under raw, normalised and L2 distances, though only 1.03 to 1.17 times closer than the next pair". "179 samples is a tiny table (TP-9)" becomes "(TP-5)". In the dropped-properties bullet, "The motor octane number is measured on 22 of the 179 samples and the other ten on 164, too few to ship as a second target (CLEAN-18)" becomes "The motor octane number is measured on 22 of the 179 samples, too few to ship as a second target; the other ten on 164, of which the ethanol content is named as a companion below (CLEAN-18)"; the `OTHER_PROPERTIES` comment keeps its wording on the motor octane number. A new CC line notes that the 0.926 of the CC of 2026-12-01 is the benchtop's.
   - Row 9: `task_summary.changes` "The benchtop release of the same samples is a separate dataset." becomes "The benchtop release of the same samples is not shipped."; in the curation notes instrument bullet, "that release is its own dataset, as the benchmark these releases come from keeps them, and not a second block of columns here" becomes "that release is not shipped and not a second block of columns here; its record, raman_fuel_benchtop, takes its own verdict"; in `_load_raw`, "the benchtop release of the same samples is a separate dataset" becomes "the benchtop release of the same samples is not shipped".
   - Row 10: `git show main:curation/records/raman_fuel_benchtop.md > curation/records/raman_fuel_benchtop.md`. It carries the old two-instrument review (issues 1 to 4, as on main) and `suggestion: 'Yes'` with no folder; leave the review and the verdict for its screening review, and run `review_page.py check --names raman_fuel_benchtop` (if the parser refuses an `added` outcome without a folder, ask Lennart before rewriting it). Through the store API, add `CC (<date>, Lennart): The benchtop alternative of raman_fuel_handheld: the same 179 gasolines and research octane numbers on the benchtop FT-Raman (961 bands, 1,064 nm). Not shipped: the curator took the handheld for its use case (raman_fuel_handheld, review issue 4, Andrej, 2026-12-01). Whether it is a duplicate (PROV-6) or a distinct task (PROV-7, such as cross-instrument transfer or a refinery laboratory as the actor) is decided in its own screening review.` and `**Assessment (AI, <date>):** the benchtop alternative of raman_fuel_handheld, restored so the release keeps a record; its verdict waits for its screening review (PROV-6 or PROV-7).` In `fuel_ignition_dcn_ron_mon.md` (Siblings line), "`raman_fuel_benchtop` (draft PR 134, Raman spectra of fuels, related only)" becomes "`raman_fuel_handheld` (Raman spectra of gasolines, related only; its benchtop alternative `raman_fuel_benchtop`)".
   - Row 11: through the store API: the tag `Samples: No Time Dimension` becomes `Samples: Unknown` (then `pytest -q tests/test_collection_types.py`); remove `AI (UNVERIFIED)` from `checked_by` (Andrej stays), the `AI-Filled (Verify)` tag and `ai_unverified` from `needs_review` (then `pytest -q tests/test_records_integrity.py`); the disclaimer above the screening block stays, since that block is still the AI's text. A curation-notes sentence in the opening paragraph: "The samples were collected before 2019-12 (Legner et al., online 2019-12-04), part of them before 2018-09 (Voigt et al., Fuel 236)."

   [^c1-7]: **LEAK-42** (Must): look-alikes that are distinct units are natural, the random split stays and the notes give the share; **LEAK-43** (Should): the verdict rests on three tests, never on the size of a score gap; **SPLIT-24** (Must): never group on a similarity-threshold cluster.
   [^c2-7]: **EV-7** (Must): never claim a check you did not run, and each check carries its evidence.
   [^c3-7]: **SPLIT-36** (Should): the split is decided by walking the decision tree, and the split comment names a design the source chose that differs; **SPLIT-30** (Must): a hidden group is a question, re-split only on context or very strong evidence; **SPLIT-25** (Must): never group on a guess.
   [^c4-7]: **CLEAN-26** (Should): a spectrum ships as the source publishes it, declared with the state the source left it in.
   [^c5-7]: **MET-5** (Should): a paper that reports several criteria side by side without naming the one that decides has no unique original, so the fallback.
   [^c6-7]: **CLEAN-11** (Should): values that are only unusual stay; **PROV-2** (Should): a plausible source unclear in a detail stays, with a note of what to clarify.
   [^c8-7]: **TP-5** (Must): a small dataset as such is a tiny-data task; **TP-11** (Must): check the score against what the field reports.
   [^c10-7]: **PROV-6** (Must): cuts of one underlying dataset are duplicates when neither adds a distinct task; **PROV-7** (Must): records that share a source but give different tasks are not duplicates.
   [^c11-7]: **SPLIT-32** (Should): the collection facts are read from the source, and a fact the source leaves open is `Unknown`; the AI-screening convention in the records guide: the curator's check replaces `AI (UNVERIFIED)`.

**Review panel:** ship after changes (second-round mediator, 2026-12-11). Second round: Andrej's four decisions
stand (the spread question, the ethanol companion, the renumbered ids, the handheld alone); the fit `direct` is
reopened as a weighing (issue 5); the grouping key falls for a second repeat pair, rows 57 and 151 (issue 6); both
sides agree on eleven text and record corrections, among them near-duplicate numbers measured on the removed
two-instrument frame and the benchtop release's lost record (issue 7). No game gains more than 0.0006 RMSE. First
round (2026-12-01): ship after changes (mediator), with no change to the target, the rows or the metric, and two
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

<details><summary>Second round 2026-12-11: Mediator</summary>

**Mediator ruling: raman_fuel_handheld (second round, PR #134, 2026-12-11, for Lennart)**

I read every report (the eight fresh-panel and devil's advocate reports, both opening briefs, both rebuttals), the decisions on trial, the check, `dataset.py`, the record with its full review, and the rules USE-5, USE-6, USE-8, USE-9, SPLIT-24, LEAK-42 and CLEAN-18. I ran one decisive experiment, the re-key, on a scratch copy of the definition.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL holds. USE-1 holds. USE-5/USE-8: fit `direct` is disputed, a weighing (issue 5). LEAK-10 holds (spectrum only).
  LEAK-33 holds (D3). SPLIT-24 triggered again: 57/151 is a second repeat; the key change is the curator's call under
  SPLIT-24 (issue 6). LEAK-42 "natural" holds; its evidence is restated on the handheld axis. SPLIT-36: every walk of
  the tree gives the same split. PROV-6 holds for this dataset (one instrument ships); the benchtop record is to be restored.
Value: TP-2 real signal (RF 0.911 against dummy 2.478). TP-3 spread 0.449 (SE 0.039). TP-5 tiny-data. TP-11 below the
  field (r2 0.853 against RamanBench's 0.906).
Quality: CLEAN-26 state `processed` holds, the averaging text falls. CLEAN-11 all rows kept, with a note. CLEAN-18 tag
  goes to the cross-dataset amendment.
Weighed: source +, use case +, uniqueness + (only spectral octane task), shape - (179 rows), risk - (15 rows of unknown
  origin carry 61% of the RF's squared error).
For the curator: issue 5 (fit, a weighing), issue 6 (re-key 57/151, and whether 41/100 joins).
```

**Rulings on the past decisions**

| Decision | Ruling | What was tried |
|---|---|---|
| D1 ship despite `no_spread` (Andrej, 2026-11-27) | **stands** | Moot on today's task. The task probe reproduced to the digit: spread 0.449, SE 0.039, no flag. |
| D2 ethanol named as a companion, not shipped (Andrej, 2026-11-27) | **stands** | Counts 179 / 164 / 22 reproduce. The CLEAN-18 citation is wrong (text fix, plus a cross-dataset point). |
| D3 ids numbered by first appearance (Andrej, 2026-12-01) | **stands** | Spearman 0.0393 reproduced. Interpolating labels on the new id gives RMSE 2.827, worse than the dummy. The id does not encode the batch (AUC 0.467). "Honest 0.529" in the notes is a benchtop number (text). |
| D4 handheld only (Andrej, 2026-12-01) | **stands** | Both sides and the blind reviewer prefer the field device; the benchtop card confirms the benchtop is the stronger instrument. Its consequence was never carried out: no benchtop record exists (change now). |
| Group key = all twelve properties equal (AI/panel, not argued) | **falls** for 57/151 → issue 6 | See issue 6. |
| Spectrum `processed`, "a three-acquisition mean" (first mediator) | state **stands**, averaging text **falls** | The 100.0 floor is in all three number formats. Only 49 rows are on thirds of 0.05; 81 are on a 0.1 grid and 49 on a 0.05 grid. |
| Release folders not used (panel) | **stands** | The reasoning is stronger than written: a random test side avoids all 19 special rows with P 0.011, and the folders split 57/151. "One such draw" is unsupported, and the 0.029 is attached to the wrong event (text). |
| LEAK-42 "natural" (first mediator) | verdict **stands**, evidence **falls** | The share and cost were measured on the benchtop axis (text, see below). No other choice is open: SPLIT-24 bars a similarity-cluster key. |
| Metric `rmse` fallback (Andrej, 2026-11-27) | **stands** | Two criteria side by side, so MET-5 gives the fallback. The reason misreads Legner (text). |
| Fit `direct` (AI, not argued) | **reopen** → issue 5 | A weighing; the debate split. |
| All 179 rows kept, random grouped 20x3, `Timeless` | **stands** | Holding out the batch costs the RF nothing (2.43 against 2.47). A batch split would fall under the three-group floor, and SPLIT-25 forbids grouping on a guess. Note and owner question only. |

**(1) Changes to make now, no decision needed**

1. **`splits_comment`, LEAK-42 evidence (LEAK-42/43).** Replace the benchtop-axis numbers with the handheld ones (claim auditor #61-63, devil's advocate):
   - 33.9% of test rows lie within 1.5x the repeat distance (the comment says 6.2%).
   - Give one 1-NN R2 with its method: pooled raw 0.789; the probe's standardized single fold 0.432; the comment's 0.680 matches neither.
   - Holding near-identical clusters out costs +19% (0.903 → 1.070/1.075), not "little".
   - Or drop the bin table. Keep the verdict.
2. **`splits_comment`, folder paragraph (writing).** 0.029 is the probability that a random 36-row test side avoids the 15 no-panel rows; the octane range gives 0.159. Delete "one such draw". Use the handheld folder numbers (RF 0.482 against 0.805; ridge 0.902 against 1.143, claim auditor).
3. **`splits_comment` and `time_basis` (SPLIT-36/SPLIT-30 note).** One sentence each:
   - Voigt trains on a laboratory set and applies the models to gas-station samples.
   - The release does not mark which rows are which, so the split cannot test that transfer.
   - The three number-format routes (81 / 49 / 49) and the cross-batch numbers: RF 0.977 against 0.870 (SD 0.261, DA); RF 1.021 against 0.851 and ridge 1.884 against 1.129 (claim auditor).
4. **`Spectrum.description` and CC-6 (CLEAN-26).** "A mean of three acquisitions" holds for 49 rows at most. Say: baselined and clipped at a 100.0 floor, in three number formats.
5. **Metric reason (MET-5).** Remove "Legner scores a data-fusion model, not this one" and "a threshold the source does not fix as its criterion". Quote Legner's "Repeatability and reproducibility criteria according to ASTM and ISO norms served as goodness of prediction measures" as the second two-criteria source. `rmse` stays.
6. **Curation notes (CLEAN-11, PROV-2).**
   - Name the 15 no-panel rows: 11 RONs at 0.01 (D2699 reports to 0.1), and both extremes, 89.4 and 104.8.
   - The 15 rows carry 61% of the RF's squared error, and the rows at 89.4 and 104.8 about 46% (13% under PLS).
   - Owner question: how were these RONs rated, and are the 49 rows the station samples?
7. **`fit_reason`, whatever issue 5 decides.** Keep the RamanBench quote ("130 refinery samples spanning RON 95 to 102.2"), and add:
   - The release does not mark origin.
   - 89.4 and 104.8 lie outside the quoted range, and both sit in the 0.1-grid route.
   - Name the 15 rows and the posted grade.

   The critic's "false sentence" rests on the unconfirmed inference that the 130-row format batch is the refinery set, so this point is settled for the advocate.
8. **Stale facts in the definition (writing).**
   - "takes hours" → about 25 min (the authors' application note).
   - The 868-883 / 1,052-1,070 band picks hold on 28 of 30 splits, not every one.
   - Field best R2 0.926 → 0.906 (handheld). Add one TP-11 line: our r2 0.853 is below it.
   - "Honest 0.529" is a benchtop number (isotonic today 0.351 against RF ~0.91).
   - CC-4 "a third" and the benchtop pair numbers do not reproduce.
   - TP-9 → TP-5.
   - CC-5's "too few" applies to MON's 22 rows only.
   - The median id step is 0.0. That sentence sits in closed issue 3, so leave it there.
9. **"The benchtop release ... is a separate dataset" → "is not shipped".** It appears in `changes`, `curation_comments` and the `_load_raw` comment.
10. **Restore a `raman_fuel_benchtop` record** (the main-branch screened candidate, `chlange/FuelRamanSpectraBenchtop`). Its verdict (PROV-6 duplicate, or PROV-7 if Lennart names a distinct actor) goes through its own screening review; it is not an issue here. Fix the stale `raman_fuel_benchtop` link in `curation/records/fuel_ignition_dcn_ron_mon.md` (line 39).
11. **Record facts.**
    - `Samples: No Time Dimension` → `Samples: Unknown`.
    - Bound the collection period in the notes ("before 2019-12", from Legner online 2019-12-04).
    - Per records.md, settle the `AI (UNVERIFIED)` / `AI-Filled (Verify)` / `ai_unverified` marks, since Andrej settled the record.
12. **After issue 6 is applied:** the "one gasoline measured twice" text (TS.changes, `time_basis` "measured once", CC-4, CC-12, the `Grouping.definition`), then re-run `dataset check` and the probes and regenerate the README.

**(2) Issues for Lennart, ranked (validity first, Must first)**

**Issue 5. Is the fit `direct` or `approximate`? (P3, USE-8 Must and USE-5 Must; a weighing.)**
- **Problem:** the fit is declared `direct`. Against that:
  - 15 rows have a RON of unverified construction: 11 values at 0.01, all in one number-format route, none with the additive panel.
  - The inspector the use case names knows the posted grade, which the data lacks.
  - The `fit_reason` itself names a gap: a sample set "narrower than the fuels an inspector meets".
- **Each side's best evidence:**
  - *For `approximate`* (critic, domain practitioner): USE-8 says "An unverified label definition is a known gap and makes the fit approximate" (differentiated_thyroid_cancer_recurrence). USE-8's definition is "a stand-in with a known gap, named as such", and `fit_reason` names one. ecoli in the same PR went to `approximate` on a gap its definition names (qsar_oral_toxicity precedent). A grade-mean oracle scores 0.871 against the RF's 0.939; this is an upper bound, since the grade is cut from the target.
  - *For `direct`* (advocate): USE-5 says such a label "**may** ship with `fit="approximate"`", which is a permission, case by case. The card and RamanBench document RON by ASTM D2699 for the release. The doubt covers 15 of 179 rows (8.4%), whose RON does not differ (Mann-Whitney p 0.24). "An inspector or a laboratory" has been in the use case from the start, so it is not a rephrasing. The off-spec rarity (3 of 179) is a selection the inspector's setting shares, which USE-8 says keeps a fit direct.
  - *My reading, not measured:* field octane analyzers estimate RON from the spectrum alone, and the posted grade enters the pass/fail comparison afterwards. So the missing grade is weak support for `approximate`. The deciding fact is the 15 rows' label.
- **Options:**

  | | Option | Effect |
  |---|---|---|
  | A | `direct` (implemented), `fit_reason` rewritten per change 7, without the "gap" wording | no data change; needs a stated fact that sets it apart from thyroid and ecoli |
  | B | `approximate`, `fit_reason` names the 15 rows' unverified RON construction and the posted grade; back to `direct` if the owners confirm CFR ratings | one word plus text; no data change |

- **Recommendation:** B. USE-8's thyroid clause fits a label whose construction the source does not settle for a subset of the rows, and `fit_reason` already states a gap. It is reversible on the owners' answer.
- **Reflection:** a question nobody asked. No one looked at the decimals of the target, and the gap sentence was written beside a `direct` fit without checking it against USE-8.

**Issue 6. Group the second repeat, rows 57/151? (P4, SPLIT-24 Must; whether a calibrated link holds is "the curator's call, case by case".)**
- **Problem:**
  - Rows 57 and 151 agree on RON 102.1 and all ten panel values (ETBE 12.5, density 750.2, water 44, benzene 0.11, ...).
  - They differ only in MON (89.8 against 89.1), which is measured on 22 rows.
  - The all-twelve key misses them, and they sit on opposite sides in 30 of 60 folds.
  - Four reports found the pair independently. A column-shuffled null gives 0 pairs agreeing on 9 or more of 11. The match counts jump from 9 to 11 with nothing at 10. Their spectra are each other's and 42/96's nearest neighbours.
- **Decisive experiment (mine, scratch copy).** Key = the twelve properties without MON, `sort=False`:

  | | Today | MON-free key |
  |---|---|---|
  | Groups | 178 | 177 |
  | Merged pairs (raw rows) | 42/96 | exactly 42/96 and 57/151 |
  | 57/151 on opposite sides | 30 of 60 | 0 of 60 |
  | 41/100 on opposite sides | 26 of 60 | 30 of 60 |
  | `dataset check` | 0 errors, 0 warnings, info `groups_not_clustered` (0.6% vs 0.0%; 1.00 vs 0.99) | 0 errors, 0 warnings, same info (1.1% vs 0.0%; 1.00 vs 0.96) |
  | Test-fold assignments unchanged | | 1,340 of 3,580 row-repeats (about chance: a full re-split) |

  Effect on the score: +0.0006 fold RMSE (claim auditor, task gamer).
- **Options:**

  | | Option | Effect |
  |---|---|---|
  | A | All-twelve key (implemented) | breaks SPLIT-24 on evidence as strong as the evidence that grouped 42/96 |
  | B | Key without MON: 177 groups; name 41/100 as natural | re-split and rebuild; nobody has scored the folds |
  | C | B, and also group 41/100 (RON 102.0; density 748.7 against 748.3, water 130 against 110) | 176 groups; two values were measured separately, so it is likely two samples of one grade |

- **Recommendation:** B. Advocate and critic agree. 41/100 differs in two independently measured values, which is how the notes define distinct samples of one grade.
- **Reflection:** evidence missing. The match rule was chosen so that 42/96 came out unique; no near-match count was run. The rule did not mislead.

No other issue meets the bar.
- The `[EXP.meets]` leaf question: all three walks give the same split, and only the tag differs.
- The LEAK-42 cost: no other choice is open under SPLIT-24.
- The benchtop verdict: it belongs to that record's screening.
- The `Multi-target` tag: cross-dataset.

**(3) Cross-dataset points (knowledge skills, not issues)**

1. **CLEAN-18 amendment**, the same item as the ecoli mediator's point 1 (third case: ecoli, this record, electric_motor_temperature_prediction). The `Multi-target` tag records the source's targets when one ships and the others are named. Fix the paraphrased citation in both Raman definitions.
2. **verification.md:** when a decision changes the columns or the frame, re-run every number that `splits_comment` and the notes quote from panel measurements, not only the probes. This is how the benchtop numbers survived issue 4.
3. **SPLIT-24 guidance:** a repeat key over laboratory panels should not require equality on a property that is re-measured on few rows. Run a near-match count with a chance rate before calling a pair "the only one".
4. **task_probes.md draft** (ecoli point 2, second case here): score the baseline the actor has without the instrument (here the posted grade, 0.871 as an oracle upper bound) beside the dummy.
5. **CLEAN-26 Cases row:** the first state set from the values. Number-grid inferences (the "×3 on 0.01" test) must be checked per row, since a coarser grid passes trivially.

**Agreed facts**
- 179 rows. RON 89.4 to 104.8, 58 distinct values. MON on 22 rows, the panel on 164.
- Every kit row matches the release exactly. No exact copy across any of the 60 splits.
- Task probe: RF 0.911, LightGBM 1.015, linear 1.464, dummy 2.478. Spread 0.449 (SE 0.039), no flag.
- D3's id carries nothing: Spearman 0.0393; interpolation 2.827.
- Three number-format routes:

  | Grid | Rows | Two-decimal RONs | No-panel rows | RON range |
  |---|---|---|---|---|
  | 0.1 | 81 | 0 | 2 | 89.4-104.8 |
  | 0.05 | 49 | 0 | 0 | 95.6-102.2 |
  | thirds of 0.05 | 49 | 11 | 13 | 92.34-102.0 |

  The route is visible from the spectrum (AUC 0.99) and does not carry RON (p 0.24).
- The `processed` 100.0 floor is in every route.
- The near-duplicate numbers in `splits_comment` are from the benchtop axis.
- The metric fallback holds.
- No game gains more than 0.0006 RMSE.
- The handheld best in the field is R2 0.906.
- No benchtop record exists.

**Task gamer's exploits, mapped**

| Exploit | Rule | New or known | Ruling |
|---|---|---|---|
| Copy the label of the 57/151 partner | SPLIT-24 | new | issue 6; gain 0.0006 |
| Averaging count / route | SPLIT-30, CLEAN-26 | new | no gain (count alone 2.491); note (change 3) |
| Clip floor, intensity | CLEAN-26 | known | no gain |
| Id and order | LEAK-33 (D3) | known | no gain |
| kNN look-alikes | LEAK-42 note | known | the note's share differs (6.2% against 33.9%); text fix only, since no other choice is open (change 1) |
| Transductive scaling / PCA | LEAK-30 | new | no gain; nothing to note |
| Lookup in the public release | | known | not ranked |

**Consistency with precedent**
- Re-key B follows 42/96 itself and fiat_500 (a key built from the data); SPLIT-24 drift flags do not involve this case.
- Fit B follows differentiated_thyroid_cancer_recurrence and ecoli in this PR. Keeping A needs the fact that sets it apart (the source documents RON for the release, and the doubt is 15 rows), recorded as the reason.
- LEAK-42 natural follows forensic_glass_identification.
- The metric fallback follows gallstone_disease; ecoli's issue 5 cites this dataset as the fallback precedent.
- The tag goes with ecoli to the CLEAN-18 amendment.
- The benchtop restore follows the precedent checker's option (b) or (a) (open_soil one-instrument reading; lung_adenocarcinoma_metastasis PROV-7), decided at its screening.

</details>

<details><summary>Second round 2026-12-11: Devil's advocate</summary>

**Devil's advocate: raman_fuel_handheld (second round, PR #134, 2026-12-11)**

Data: the three release files; splits and the frame from the participant kit (rows mapped back to the release by spectrum). The models are untuned unless the text says otherwise, scored on the shipped splits (30 or 60, as stated).

**What the earlier review covered.** The grouping key as the target's rank (issue 3), one instrument or two (issue 4), the family spread (issue 1), the companion target (issue 2), the `processed` state, the reason for leaving the release folders, the near-duplicate look-alikes (LEAK-42) and the citations. Nobody asked three questions: how each row's RON was obtained, where each row came from (the source's own lab-set and station-set design), and whether any other pair of rows shares its laboratory panel.

**Overlooked problems, confirmed (most fundamental first)**

**1. A second repeat pair is not grouped (SPLIT-24, Must; P4).** Rows 57 and 151 agree exactly on the research octane number and on all ten panel properties: RON 102.1, ethanol 0.3, ETBE 12.5, MTBE 0.2, density 750.2, water 44.0, oxygenates 13.1, oxygen 2.1, olefins 13.4, aromatics 33.6 and benzene 0.11. They differ only in the motor octane number (89.8 against 89.1), which is measured on just 22 samples, and both of them carry it. The key needs all twelve properties to agree, so it misses them. Chance rate: with every column shuffled independently, 0 pairs out of about 13,000 agree on 9 or more of the 11 (5 shuffles). In the data, three pairs do: 42/96 (11 of 11), 57/151 (11 of 11) and 41/100 (9 of 11; they differ in density, 748.7 against 748.3, and water, 130 against 110). On the spectra, 57/151 is about as close as the accepted pair: raw rank 72 against 32, SNV rank 63 against 74. The nearest spectrum to row 42 is row 151, and the nearest to row 96 is row 57. The release folders also split this pair: 57 is in train and 151 in test.
*Effect on the task:* none on the score. When its partner is in training, 57/151 scores per-row RMSE 0.105 and 0.170; when it is not, 0.084 and 0.072. It is a correctness issue, not a score shortcut.
*Options:* (A) group 57/151 by the same evidence that grouped 42/96, which re-splits the task and costs nothing but a rebuild, since nobody has scored the folds; (B) also group 41/100; the con is that it differs on two independently measured values, which is what the notes call distinct samples of one grade; (C) keep both pairs ungrouped with a note; the con is that it breaks SPLIT-24 for a link whose chance rate is zero.
*Recommendation:* A, and name 41/100 as natural in the notes. The key's rule could be "agree on RON and every panel value present" instead of "all twelve equal". Then the motor octane number, which the lab re-measured, stops breaking the link.
*Reflection:* evidence missing. The match rule was chosen to make 42/96 come out unique ("the only pair of 15,931 agreeing on every one of the twelve"). It was not taken from how the data was recorded, and nobody ran a near-match count. SPLIT-24 already asks for the match rule to come "from how the data were recorded ... and a chance rate". The rule did not mislead; it was not applied to near matches.

**2. How the target was obtained differs within the rows, and 15 rows carry most of the error (USE-5 / P5 question; P6 effect).** ASTM D2699 reports RON to 0.1. Yet 11 RON values have two decimals (92.34, 92.96, 95.79, 96.02, 96.25, 96.34, 96.76, 97.36, 97.76, 99.42, 99.76). All 11 are among the 15 rows without the additive panel, and all 11 are in the 49-row acquisition batch of finding 3. The 15 rows also hold both extremes, 89.4 and 104.8. Neither is a German commercial grade (95, 98 and 100 to 102), and the card and RamanBench call the samples commercial refinery gasolines (RamanBench A.17.7: "130 refinery samples spanning RON 95-102.2"). Measured on 30 shipped splits with a random forest, the 15 rows (8.4% of the rows) carry 61% of the squared error: RMSE 0.942 over all rows, 0.615 without them. Rows 8 (89.4) and 85 (104.8) alone carry about 46%, with per-row RMSE 7.02 and 4.91. A PLS model on SNV-normalised spectra (components chosen by an inner cross-validation) extrapolates to 104.8 (0.93) but not to 89.4 (4.43). With PLS the two rows carry 13% of the error. So on this dataset, the RMSE ranking of methods leans heavily on how they extrapolate on two or three fuels.
*Options:* (A) keep everything and add a note. This is CLEAN-11: "values that are only unusual stay". It is honest, but the score stays dominated by two rows. (B) Drop the two out-of-range rows, or the 15. No source words support it, so CLEAN-11 bars it today. (C) Keep, add a note, and ask the owners (the HTW-KI-Werkstatt release; the PROV-2 question the screening already raised) whether the 15 rows are commercial gasolines rated on a CFR engine, and what the two-decimal values are (an average, a calculation, another laboratory).
*Recommendation:* C. If the owners say those RONs are not engine measurements, the rows go under CLEAN-11's "a row whose target the source names as not the task's quantity".
*Reflection:* a question nobody asked. The review counted the 15 rows only to explain why the folders' test side is easier. Nobody looked at their target values, or at the per-row error.

**3. Two acquisition batches, visible in the spectrum; the source's own design is lab set to station set (SPLIT-30 question; P4).** The prep found 130 rows on a 0.05 grid and 49 that need a factor of three. This is not only a number format. With values rounded to 0.5, a random forest tells the 49 apart from the spectrum with ROC AUC 0.995; after SNV and rounding, 0.890. The 49 rows have about twice the total intensity (median 2.14M against 1.07M) and less high-wavenumber noise (second-difference SD 11.4 against 14.4 over 1,800 to 2,300 cm-1, AUC 0.116), which fits averaged or longer acquisitions. The Voigt et al. 2019 abstract (Semantic Scholar) says the method "is demonstrated on a laboratory sample training set" and the models "are then applied to samples from gas stations". 130 matches RamanBench's refinery count, but the 130-row batch spans 89.4 to 104.8, not 95 to 102.2, so it is not cleanly the refinery set. Decisive test: train on the 130 and test on the 49, RMSE 0.977. On 20 random 130/49 draws, 0.870 (SD 0.261). The batch does not carry the target either (RON 97.89 against 97.43, Mann-Whitney p 0.24).
*Effect:* no measurable shift, so the random grouped split stands. Two texts are wrong. `Spectrum.description` and CC-6 say "each row is a three-acquisition mean". That holds for 49 rows at most; the 130 are not shown to be averaged. The `processed` state still holds in both batches: 16.8% and 15.1% of cells read 100.0.
*Recommendation:* name the two batches in the notes, with the transfer number. Correct the averaging sentence in the description and in CC-6. Add to the owner question whether the 49 rows are the station samples.
*Reflection:* evidence misread. "Every value times three lands on a 0.01 grid" is true, but trivially so for values already on a 0.05 grid, and the claim was generalised to every row. Where the rows came from was also a question nobody asked, though the screening named origin as a risk.

**4. The near-duplicate evidence in `splits_comment` comes from the two-instrument frame (LEAK-43 evidence; text).** On the handheld frame, the share of test rows within 1.5 times the repeat pair's distance is 34.0% (raw Euclidean) or 36.7% (SNV) on 60 splits; the comment says 6.2%. The bins do not reproduce on any distance tried, and with z-scored bands 98% fall in the first bin. The 1-NN R2 over all rows is 0.789 (raw), 0.695 (z-scored) or 0.823 (SNV); the comment says 0.680, and the leak probe says 0.432. The repeat pair is the 33rd closest pair on this axis, so it cannot serve as a ruler. The folder comparison does reproduce for the random forest: 0.468 against 0.846 (SD 0.274), where the comment says 0.421 against 0.845. My ridge does not reproduce (1.049 against 1.349), but the test folder is still the easier side (RF at the 5th percentile, ridge at the 0th).
*Effect:* the LEAK-42 verdict "natural" still stands. Outside the three pairs of finding 1, no spectral look-alike shares its laboratory panel above chance, so the close neighbours are distinct fuels.
*Recommendation:* replace the bin table and the 0.680 with handheld numbers measured on property links, not on a distance ruler, or drop them. Keep the folder sentence.
*Reflection:* evidence carried over. The first panel measured on the merged frame, and issue 4 rewrote `splits_comment` without re-running the split audit. The issue 4 notes for the AI asked for "re-run the checks and probes" but not the panel's own measurements.

**5. "The folders are one draw of a group-aware split" is unsupported (text).** RamanBench A.4 draws its own split for each seed ("train_test_split / GroupShuffleSplit with random_state=seed"), and the release cards do not say how the folders were made. The folders put 57 in train and 151 in test. The mediator's "not group-aware" holds, and the comment's "one such draw" should go.
*Reflection:* inference stated as fact. EV-2 ranks the release card above it, and the card is silent.

**6. CLEAN-18 is miscited, and its own instruction is not followed (P7, Should).** CLEAN-18 today reads "Remove a `Multi-target` tag when the dataset predicts one target". The definition and issue 2's footnote cite it as "ship one target, name the rest". The record still carries the `Multi-target` tag. CC-5 also says the ten panel properties on 164 samples are "too few to ship as a second target"; 164 of 179 is not too few, and only the motor octane number (22) is.
*Recommendation:* drop the tag, cite selection.md's `problem_type` / `Multi-target` paragraph, and reword CC-5.
*Reflection:* a rule misread. The footnote paraphrase never got checked against the rule text.

**7. "The benchtop release is a separate dataset now" has no record behind it (PROV-6 question; process).** There is no benchtop record or folder on the branch (grep for `FuelRamanSpectraBenchtop` finds only this record). Under PROV-6, a benchtop dataset on the same 179 samples with the same target would be a duplicate of this one, unless the record argues a distinct task (cross-instrument transfer, which is what RamanBench keeps the pair for: "enable evaluation of cross-instrument transferability"). The benchtop card says the benchtop "generally led to more accurate and precise predictions".
*Recommendation:* create a `raman_fuel_benchtop` record with a verdict (an alternative of this dataset: `No`, or 2nd tier with the PROV-7 argument), so a later screening does not re-add it blind. Reword CC-2 from "is its own dataset" to "is not shipped".
*Reflection:* a question nobody asked. The D4 resolution described a consequence that no step carried out.

**Looked at and found sound**

* TP-11, the score against the field: our random forest reaches r2 0.853. RamanBench's best on handheld RON is R2 0.906, and Voigt reports 80-90% of samples within 0.7 RON. Ours is below the field, so there is no gap to explain.
* The batch as a target leak: it does not carry RON (p 0.24), and the renumbered id does not encode the batch (AUC 0.467).
* The `processed` state: the 100.0 pedestal is in both batches.
* Purpose: the other fuel records (`fuel_ignition_dcn_ron_mon`: molecules; `shell_ai_2025_fuel_blend_properties`: blend fractions) are other inputs. This is the benchmark's only spectral octane task, and no duplicate.
* Order and drift: the time probe on raw order gives p 0.61; the hidden-groups and generated probes have no hits.
* The repeat pair 42/96: confirmed by the twelve properties, and grouped.
* Use case: the card says the handheld measured 2 mL vials on a laptop or AA batteries, so the conditions are a laboratory's with a fieldable device. `fit: direct` is fair.

**Decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| D1 ship despite `no_spread` (issue 1) | Andrej, 2026-11-27 | no tuned run was ever made | task probe on today's task | spread 0.449 (SE 0.039); probe identical | stands | TP-1, TP-3, TP-4 |
| D2 ethanol named as a companion, not shipped (issue 2) | Andrej, 2026-11-27 | 164 rows would carry a second task | counts | 179 / 164 / 22 reproduce | stands (citation wrong, finding 6) | CLEAN-18 miscited |
| D3 ids by first appearance (issue 3) | Andrej, 2026-12-01 | the new id encodes the release order | Spearman; id against batch and folder; label interpolation on the id | 0.0393 = 0.0393; batch AUC 0.467; test folder AUC 1.000; interpolation RMSE 2.827 (worse than the dummy) | stands | LEAK-33, SPLIT-26 |
| D4 handheld only (issue 4) | Andrej, 2026-12-01 | benchtop is better and raw; the handheld is in vials and processed; C keeps both | card read; batch check | the card confirms the benchtop is stronger; the actor argument still holds | stands; its "separate dataset" consequence is missing (finding 7) | USE-1, PROV-6/7 |
| Group key = all twelve properties equal | AI, panel; never argued | misses pairs whose MON was re-measured | near-match count with a chance rate | "only pair" vs 2 more pairs at 9+ of 11 matches, chance 0 | **falls** for 57/151 | SPLIT-24 |
| All 179 rows kept, extremes included | AI; not argued | two rows carry 46% of the RF error; 11 RONs at 0.01 | per-row error | 61% from 15 rows | stands under CLEAN-11; question for the owners | CLEAN-11, USE-5 |
| Eleven properties dropped; band 702 dropped | AI; agreed by all | none found | constant check | 702.0 is the only constant band | stands | LEAK-10, CLEAN-26 |
| Target RON, no transform | AI; agreed | ascertainment mixed | decimals | 11 values at 0.01 | stands, with a question | USE-5 |
| Random grouped 20x3, `Timeless` | AI; agreed | the source designs lab set to station set; two batches | train on 130, test on 49 | 0.977 vs random 0.870 (SD 0.261) | stands | SPLIT-30, L-EXP.item |
| Release folders not used | panel, mediator | none | RF and ridge on the folders vs 20 draws | RF 0.421 vs 0.845 / mine 0.468 vs 0.846 | stands; "group-aware draw" falls (finding 5) | splits leaf |
| LEAK-42 "natural" | mediator | the evidence table is stale | bins and 1-NN on the handheld | 6.2% vs 34-37%; 0.680 vs 0.43-0.82 | verdict stands, evidence falls (finding 4) | LEAK-42/43 |
| Metric RMSE fallback | Andrej, 2026-11-27 | the source's ASTM-limit share; RMSE dominated by two rows | quote check; per-row error | quotes verbatim; 46% from two rows | stands | MET-5, MET-6/7 |
| Spectrum `processed`, "three-acquisition mean" | mediator | 130 rows are not means | grid and pedestal per batch | the pedestal in both; the averaging claim holds for 49 rows at most | state stands; averaging text **falls** | CLEAN-26 |
| No warnings or exceptions | check | none | check.txt | 0 / 0 / 1 info | stands | |

**Per decision that falls or is weakened**

*Group key (falls for 57/151).* The case, the evidence and the options are in finding 1. Recommendation: group 57/151 by the rule "agree on RON and on every panel value both rows carry". That rule keeps 42/96 and adds 57/151, while 41/100 stays natural. It is a re-split. Reflection: evidence missing; SPLIT-24 was applied to exact equality only.

*Three-acquisition mean (text falls).* Finding 3. Change the `Spectrum.description` and CC-6 sentence to "a baseline-corrected, clipped spectrum in two acquisition batches (130 rows on a 0.05 grid, 49 that look like three-acquisition means)". The state stays `processed`. Reflection: evidence misread.

*`splits_comment` near-duplicate table and the "group-aware draw" (evidence falls, verdict stands).* Findings 4 and 5. Re-measure the table on the handheld frame, or drop it, and delete "one such draw". Reflection: numbers carried across a change of frame. A rule that would catch this in future: when a decision changes the columns, every number in `splits_comment` and the notes is re-run or marked stale. Today, verification.md asks for the probes to be re-run, not the panel's own measurements.

*D4 consequence (the decision stands; the follow-up is missing).* Finding 7.

**For the mediator, without a test I could run:** whether the 15 no-panel rows (the 11 two-decimal RONs, 89.4 and 104.8) are commercial gasolines rated on a CFR engine, and whether the 49-row batch is the station set. Only the owners or the paper's full text can say. The paper is closed access (Elsevier; Semantic Scholar marks it CLOSED).

Sources: [Voigt et al. 2019 abstract, Semantic Scholar API](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.fuel.2018.09.006), [handheld card](https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld), [benchtop card](https://huggingface.co/datasets/chlange/FuelRamanSpectraBenchtop), [RamanBench, arXiv 2605.02003](https://arxiv.org/abs/2605.02003) (A.4, A.17.7).

</details>

<details><summary>Second round 2026-12-11: Claim audit</summary>

**Claim auditor, raman_fuel_handheld (second round, phase A, 2026-12-11).** Definition at commit 0afa7f14. Data: the handheld release; the benchtop release (`chlange/FuelRamanSpectraBenchtop`, sha256 equal to its LFS oids) downloaded for the claims that compare instruments. Splits and features come from `data_foundry.probes.inputs.from_definition`. Every model runs with two threads. "Distance" means raw Euclidean distance between spectra unless a row says otherwise. I did not read the record's review or the decisions on trial.

**Summary.** Five findings change the definition. (1) There is a second repeated sample, raw rows 57 and 151, which the key misses because their motor octane numbers differ. The shipped splits put the two rows on opposite sides in 30 of 60 folds (SPLIT-24, Must; the measured effect on the score is tiny). (2) The `splits_comment` numbers on look-alikes, the 1-NN score and cluster hold-outs were measured on the benchtop axis, which this dataset no longer has. On the handheld axis the look-alike share is about five times larger. Holding out clusters costs 19%, not "little". (3) The metric reason misreads Legner et al. 2019. The fallback still holds. (4) The spectra carry a 130/49 batch that the number format gives away exactly. It is visible on both instruments, and training across it costs 20% to 67% RMSE. The definition does not mention it, and the use case (Voigt: train on a laboratory set, apply to gas-station samples) may need it. (5) The `Spectrum` description claims every row is a mean of three acquisitions. That is false for 130 rows.

**Claims table**

| # | claim (where) | test | result | evidence | rule |
|---|---|---|---|---|---|
| 1, 2 | question RON from spectrum; use case is the source's own, quote "the feasibility of fast and simple near-pump RON determination" (TS) | Voigt 2019 abstract (BL catalogue copy) | holds | quote exact: "...rarely reported rendering the feasibility of fast and simple near-pump RON determination debatable". The same abstract: models built "on a laboratory sample training set ... are then applied to samples from gas stations" (see implicit claim B) | USE-1 |
| 3 | CFR engine test "takes hours" (TS.use_case) | the authors' group's application note (Thermo AN52906, Legner, Friesen, Voigt, Horst, Jaeger) | refuted (wording) | "The standard RON determination using the combustion motor usually takes about 25 min per sample without warming-up period" | USE-1 |
| 4, 5, 6 | row = one sample measured once; target RON by ASTM D2699; known = 1,900 bands only (TS) | feature list from `from_definition` | holds, but "measured once" contradicts the repeats (#10) | 1,900 features, `sample` and target not among them | LEAK-10 |
| 7, 55 | split: a gasoline not measured before; 20 x 3 over groups, leaf L-EXP.item (TS, SC) | split_tree.md, `from_definition` splits | holds for the leaf; the group key is incomplete (#10) | 20 repeats x 3 folds, each repeat partitions the 179 rows | SPLIT-24 |
| 8, 30 | eleven other properties dropped, none known at the spectrum (TS, CC-5) | columns | holds | only the target remains | LEAK-10 |
| 9, 20 | benchtop release "is a separate dataset" (TS, CC-2) | grep of records and folders | holds for the source benchmark only | RamanBench Table 12 lists two datasets; no benchtop record or definition in the repo | PROV-6 |
| **10, 29, 51, 54** | "The one gasoline measured twice"; 178 of 179 rows are their own group (TS, CC-4, CC-12, GD) | pairs agreeing on RON and the ten panel properties, against a chance rate; neighbours on both instruments | **refuted** | raw rows 57 and 151 agree on RON 102.1 and all ten panel values (ETBE 12.5, density 750.2, water 44, olefins 13.4, aromatics 33.6, benzene 0.11, ...). They differ only in MON (89.8 vs 89.1). Among the 13,366 pairs of the 164 panel rows, 4 agree on water and density together and 2 on all ten (42/96 and 57/151); assuming independence the chance expectation is 4.5e-13 pairs. On the handheld axis 151's three nearest rows are 42, 57 and 96, and 57's are 96, 42 and 151. On the benchtop axis 151's nearest row is 57. Shipped groups 57 and 150 are separate, and the pair straddles train and test in 30 of 60 folds; in the release folders 57 is in train and 151 in test. Effect: RF absolute error on the test twin 0.136 with its twin in training against 0.157 without; fold RMSE changes by +0.0006 on average (6 folds) | SPLIT-24 (Must), LEAK-43 |
| 11, 12, 84 | fit direct; "130 refinery samples spanning RON 95 to 102.2", the rest from stations (TS.fit_reason, screening) | data; RamanBench A.17.7 (body not readable in the HTML) | untested as quoted; the data match the count | 171 of 179 rows in [95, 102.2]; the number-format batch has exactly 130 rows (implicit claim B) | PROV-2 |
| 13, 76 | HF release, CC BY 4.0, 2025, by the studies' authors; citations corrected against Crossref | HF API, Crossref, arXiv author list | holds | created 2025-12-16, cc-by-4.0. Uploader Christoph Lange / HTW-KI-Werkstatt; RamanBench co-authors include Legner and Jäger. Both bibtex entries match Crossref (Fuel 236:829-835; Energy Fuels 34(1):103-110, 2019-12-04, six authors each) | PROV-9 |
| 14, 18, 83 | three parquet files; 1,901 bands, 400-2,300 cm-1, 785 nm; 12 properties | read the files, card | holds | 107/36/36 rows x 1,913 columns; card: IDRaman mini 2.0, 785 nm, resolution 13 cm-1 (bins are 1 cm-1) | |
| 16, 17 | `Timeless`; no date; split cannot test another spectrometer, laboratory or out-of-range fuel (TB) | columns; batch test | holds literally, incomplete | no date column. The data can test a second sample population (implicit claim B); "measured once" contradicts #10 | SPLIT-3 |
| 19 | prediction point: only the spectrum is known (CC-1) | features | holds | | LEAK-10 |
| 22, 95 | benchtop stronger when preprocessed (PLS-SNV 0.660 vs 1.027), handheld stronger untuned raw (RF 1.045 vs 0.934) (CC-2) | PLS on SNV with ncomp tuned inside each fold, and RF raw, on the 30 first shipped folds, per instrument | holds in direction, numbers differ | PLS-SNV benchtop 0.552, handheld 0.926; RF raw benchtop 1.053, handheld 0.923. "Honest stack" 0.529/0.906 not rerun | EV-1 |
| 23, 24, 57 | folders not used; their test side is easier: RF 0.421, ridge 0.623 vs 0.845, 1.011 over 20 random draws (CC-3, SC) | train+val to test vs 20 random 36-group draws, per instrument | holds in direction; numbers match no instrument | handheld RF 0.482 / ridge 0.902 vs 0.805 / 1.143; benchtop 0.806 / 0.457 vs 1.021 / 0.632; merged 0.395 / 0.901 vs 0.898 / 1.143 | SPLIT-4 |
| 25, 26 | rows 42/96 agree on all twelve (RON 102.2, MON 89.2, density 752.9, benzene 0.12); the only pair of 15,931 | exact comparison, NaN-aware | holds literally | the only pair of 15,931 equal on all twelve. "MON among them" is the reason #10 was missed: 57/151 differ only in MON | SPLIT-24 |
| 27 | on handheld 32 distinct pairs are closer than the repeat; single-measurement noise "a third" of between-sample spread (CC-4) | pairwise distances | 32 holds; "a third" not reproduced | rank 33 of 15,931 on raw distance (790 on standardized bands). Pair distance / median pairwise 0.046; / median nearest-neighbour distance 0.54 | |
| 28 | benchtop: pair closest of 15,931 (0.125 vs median 6.55), 1.26x the next (CC-4) | raw, SNV, L2 distances | holds in substance; numbers not reproduced | raw 1.074 vs 23.0, next/first 1.17; SNV 0.318 vs 4.44, 1.04; L2 0.009 vs 0.127, 1.03; rank 1 under all three | |
| 31, 52 | MON 22, others 164, RON 179; RON 89.4-104.8, mean 97.8 | counts | holds | 179/22/164; 89.4-104.8, mean 97.76, 58 distinct | CLEAN-18 |
| 32, 33, 34, 35, 37 | state `processed`: 16.34% cells at 100.0, every row's p10 = 100.0, 169 rows min 100.0, 45 cells below (CC-6) | counts; benchtop control | holds | 55,589 / 340,279; 179; 169; 45. Benchtop has no cell at 100 (min 0.0032) and is raw-looking. The card says "the raw data ranged from 2300 to 400", which is about the range, not the state | CLEAN-26, spectra.md |
| **36** (and `Spectrum.description`) | "every value times three lands on a 0.01 grid, so each row is a three-acquisition mean quantised to 0.05" (CC-6) | per row: are all 1,901 cells on the 0.05 grid as they stand? | **refuted** | 130 rows lie on the 0.05 grid as they stand; only 49 need the factor of three (values like 334.1667). A mean of three 0.05-quantised readings lands on the 0.05 grid in all 1,901 cells with negligible probability, so the 130 rows are not such means. The x3 test is true for all rows but carries no information for the 130 | CLEAN-26 |
| 38, 49, 50 | bands renamed; `702.0` constant at 100.0 on all rows, neighbours 701 and 703-705 at 100.0 for 176-178 rows; the only constant band in either spectrum; neighbours average 100.1-101.4; axis 33.7-35,322 | counts | holds | 701: 176, 703-705: 178; means 100.09, 100.69, 101.41 (705: 102.14); min 33.67, max 35,322.6; benchtop has no constant band | CLEAN-26 |
| 39, 40 (first part), 99 | RF 0.911 vs dummy 2.478 on 100% of splits; LGBM 1.015, linear 1.464, single band 1.437; families 0.449 apart (paired SE 0.039) | task probe | holds | identical to the digit. The two-instrument "0.008" was not rerun (historical) | TP-2 |
| **41, 101** | single-feature r2 0.650; picks 868-883 and 1,052-1,070 cm-1 "on every one of the 30 probed splits" | count the probe's picks | **refuted (wording)** | 28 of 30 picks fall in the ranges; 2 do not (`handheld_1110.0`, `handheld_1117.0`) | |
| 42, 102 | no test row has an exact copy in its training side (60 splits) | leak probe | holds | 0.0% of 3,580 test rows | LEAK-19 |
| **43, 62** | 1-NN R2 0.986 on the closest tenth, 0.432 over all (CC-9); 0.680 over all (SC) | 1-NN on the 60 shipped splits, raw distance, pooled | **refuted: two different numbers for one quantity, neither stable** | pooled R2 0.789 (per-fold mean 0.783), closest tenth 0.999. The probe's 0.432 is one fold in its standardized neighbour space (`leak/core.py`, `pairs[0]`); the SC's 0.680 matches neither | LEAK-42 |
| 44 | `sample` is never an input | `feature_cols` | holds | `sample` not in the 1,900 features | |
| 45, 47, 73 | sorted ids were the RON rank (Spearman 0.9995, no exception); by first appearance 0.0393, 86 of 178 steps wrong way | recompute | holds | 0.9995 with 0 downward steps; 0.0393 with 86 downward of 177 group steps (178 row steps) | LEAK-10 |
| 46, 81, 94 | isotonic on the sorted id reaches 0.178 vs an honest 0.529 on 60 of 60; interpolation 0.360 | isotonic on the sorted id over today's first 30 folds | historical, numbers not reproduced | 0.351, better than RF on 30 of 30. The "honest 0.529" is the benchtop stack, not this dataset's (handheld RF ~0.91). The defect is fixed | |
| 48 | the build orders rows by a hash over every column | `definition/preprocessing.py::content_order` | holds | `hash_pandas_object(df, index=False)` then argsort | |
| 53 | ethanol companion named; the source scores all twelve properties as tasks | RamanBench A.10, Table 4 | holds (A.10: "the 12-target Gasoline Properties datasets"); the HTML of Table 4 is garbled at the ethanol row | | |
| 56, 64 | folders are one group-aware 80/20 draw (SC) vs "not group-aware" (mediator) | RamanBench A.3; probability the folders' test side avoids the special rows | 56 weakened; 64 consistent | RamanBench: "Each seed produces a different stratified (classification) or group-aware (grouped datasets) 80/20 train/test split". A random 36-row test side avoids all 19 no-panel-or-extreme rows with P = 0.011, and 57/151 straddle the folders: the folders look designed, not one random draw | SPLIT-4 |
| **58** | the test side spans 95.1-102.2, "which a random draw would give with probability 0.029" (SC) | hypergeometric | **refuted (number misattributed)** | P(36 random rows avoid the 8 rows outside 95.1-102.2) = 0.159. The 0.029 is P(avoid the 15 no-panel rows) = 0.0294 | |
| 59, 60, 103 | LEAK-42 natural: distinct samples of one grade; no order | file order; folder classifier; #10 | verdict plausible; the "distinct samples" premise fails for 57/151 | file position vs RON Spearman 0.049; folder from spectra CV AUC 0.452 / 0.403 (claimed 0.532 / 0.431, another classifier) | LEAK-42, LEAK-43 |
| **61** | shares by distance / repeat-pair distance: 6.2 / 9.1 / 15.3 / 32.3 / 37.1%, RMSE 0.372 ... 1.385 (SC) | RF on 30 shipped folds; distance to nearest training row on each axis | **refuted for this dataset (measured on the benchtop axis)** | benchtop axis 6.3 / 8.6 / 14.5 / 32.7 / 37.9%, matching the SC. Handheld axis (the shipped features): 33.9 / 13.0 / 10.4 / 19.6 / 23.1%, RF RMSE 0.857 / 0.619 / 0.431 / 1.274 / 1.084 (no gradient) | LEAK-42 |
| **63** | holding near-identical clusters out costs little: RF 0.909-0.930 at 2x, 0.924 at 3x (SC) | single-linkage clusters at 2x and 3x the handheld repeat distance, grouped 3-fold x 10 | **refuted for this dataset** | shipped grouping 0.903; 2x: 101 clusters, largest 43, RF 1.075; 3x: 80 clusters, largest 58, RF 1.070 (+19%) | SPLIT-24 (clusters never a key) |
| 65, 79 | 60 distinct test and training sets; folds 59-61; overlap at most 30 | enumerate | holds | 60/60 distinct; 59-61 test, 118-120 train; max overlap 30 | |
| 66 | metric `rmse` fallback, lower better, no original or reference | `MetricSpec` | holds | origin fallback, `original=None`, `reference=None` | MET-11 |
| 67 | Voigt abstract quotes | BL catalogue copy | holds | both quotes present (en dashes) | MET-1 |
| **68** | the share within ASTM limits "would be a metric of our own with a threshold the source does not fix as its criterion" | Legner 2019 abstract (OpenAlex) | **refuted (reason)** | Legner: "Repeatability and reproducibility criteria according to ASTM and ISO norms served as goodness of prediction measures". The norm fixes the thresholds, the source names them as its criterion, and there are two (0.2 and 0.7 RON) | MET-5, MET-7 |
| **69** | "Legner et al. 2019 scores a data-fusion model, not this one" | same abstract | **refuted** | Legner has 179 samples (the release's count) and scores PLS-1 per instrument: "two Raman spectrometers ... Among the methods applied, benchtop Raman and 1H NMR performed best". Fusion is only its best result | MET-1, MET-5 |
| 70 | HF cards name no metric; RamanBench scores regression by RMSE; RMSE is Voigt's computational criterion | cards, RamanBench 4.3 | holds | "RMSE for regression"; cards name no metric | MET-5 |
| MET-2 | computable per fold | `data_foundry.metrics.score` of the train-mean prediction on all 60 folds | holds | 59-61 rows per fold, dummy RMSE 2.141 to 2.829, all finite; no scoring column needed | MET-2 |
| 71, 74 | 0 errors, 0 warnings, 1 info | the check | holds | `groups_not_clustered` | |
| 77 | on benchtop no band reaches r2 0.645; best 522.55 at 0.612 | in-sample r2 per band | holds | benchtop 522.5545: 0.612 | |
| **78** | "this task's best score there is R2 0.926" (CC 2026-12-01) | RamanBench Table 4 | **refuted (stale)** | 0.926 is the benchtop RON (ReZeroNet). Handheld RON best is 0.906 (TabPFN v2.5); our RF r2 0.853 is consistent with it (TP-11) | TP-11 |
| 82, 85, 86 | release dates, licence; no sample id; no repo duplicate | HF API; columns; grep | holds; "origin does not ship" is incomplete (B) | 2025-12-12 / 2025-12-16; 12 properties plus bands only | PROV-2 |
| 92 | file order carries no drift (0.049); folders invisible (AUC 0.532, 0.431) | recompute | holds | 0.049; my RF AUC 0.452 / 0.403 | |
| **93** | sorted neighbours differ by a median of 0.10; 121 of 178 share the octane | recompute | **refuted (median)** | the median step is 0.0 (120 of 177 group steps are zero); 0.10 is the median of the non-zero steps | |
| 96 | 2,861 merged columns; 8 / 10 components to 99% | PCA | holds | 8 handheld, 10 benchtop | |
| 21, 72, 75, 80, 87-91, 97, 40 (0.008), 22 ("honest stack") | decisions, history, earlier panel numbers | none | untested | decisions or numbers about the removed two-instrument frame. #97's "four ids" agrees with the 42/96/57/151 cluster found here | |

**Implicit claims**

| | implicit claim | test | result | evidence | rule |
|---|---|---|---|---|---|
| A | every feature is known at the prediction point | features | holds | spectrum only | LEAK-10 |
| **B** | the split is the one the use case needs; the rows are one population | number format per row; batch from spectra; cross-batch fit | **questioned (untested as origin)** | 130 rows on the 0.05 grid against 49 with thirds. The 49 hold 13 of the 15 no-panel rows, all 11 two-decimal RON values (92.34, 96.02, ...) and none of the 22 MON values. The batch is predictable from spectra rounded to 1.0 (CV AUC 0.992) and from the benchtop spectra (0.973), so it is a property of the samples, not of the handheld's export. RON by batch 97.89 vs 97.43 (Mann-Whitney p 0.24), so it is no target leak. Train on 130, test on 49: RF 1.021, ridge 1.884, against random 49-group test sides at 0.851 and 1.129. 130 is the source's refinery count; Voigt applies a laboratory-set model to gas-station samples | SPLIT-3, USE-10, P4 |
| C | the target is the real-world target | sources | holds; the 11 two-decimal RONs (all in the 49 batch) suggest those references are averages or come from another laboratory (untested) | ASTM D2699 reports to 0.1 | USE-5 |
| D | no row is a copy across the split | exact copies; #10 | exact copies: holds. A repeat across the split: refuted (57/151) | | SPLIT-24 |

**Refuted and questioned, ranked (validity first, Must first)**

1. **SPLIT-24 (P4, Must): second repeat 57/151 not grouped** (claims 10, 29, 51, 54, TS.changes, GD, CC-12). What it changes: group count 177, not 178; the "one gasoline measured twice" text; every fold moves. The measured score effect is negligible (+0.0006 fold RMSE), because 42/96 sit in the same four-row neighbourhood. Mildest remedy: key the repeat on RON plus the ten panel properties without MON, which is measured on 22 rows and is the property that differs. Write the LEAK-43 chance rate (2 of 13,366 pairs agree on all ten; 4 agree on water and density) in the notes, and re-split. Rows 41/100 (RON 102.0, 8 of 10 equal, density 748.7 vs 748.3, water 130 vs 110) are a weaker candidate for the curator's call.
2. **P4: an unmentioned 130/49 sample batch, and a split that may not match the use case** (implicit B; claims 17, 85). What it changes: the use case is a near-pump check on station fuels, and the source's own design trains on a laboratory set and applies to gas-station samples. If the 49 are those samples, the random split overstates the field score: RF 0.85 random against 1.02 across batches. Mildest remedy: state the batch and the cross-batch scores in `splits_comment` and `time_basis`, and ask the authors (Legner, Jäger, both RamanBench co-authors) or the Legner paper's methods whether the 49 are the station samples. Only on confirmation would a batch split be weighed (SPLIT-3, USE-10).
3. **P4, LEAK-42 evidence from the wrong instrument** (claims 61, 62, 63, 43). The verdict "natural" may still stand, but its numbers describe the benchtop axis. On the shipped handheld features: 33.9% of test rows sit closer to a training row than the repeat pair is to itself (claimed 6.2%); 1-NN pooled R2 is 0.789 (claimed 0.432 and 0.680); holding clusters out costs +19% (claimed "little"). Mildest remedy: re-measure on the handheld axis and restate in `splits_comment`, with one 1-NN number and its method.
4. **P6, metric reason** (claims 68, 69). The fallback `rmse` survives: Legner names two norm criteria side by side and Voigt names two, so MET-5 gives no unique original. The reason must not say that Legner scores only fusion or that the source fixes no threshold. Mildest remedy: rewrite the reason with Legner's sentence ("Repeatability and reproducibility criteria according to ASTM and ISO norms served as goodness of prediction measures", 0.2 and 0.7 RON) as the second two-criterion source.
5. **P5/P7, `Spectrum.description` and CC-6** (claim 36). Not every row is a three-acquisition mean: 130 rows sit on the 0.05 grid as they stand and 49 on thirds of it. The state `processed` stands (claims 32-35 hold). Mildest remedy: correct the description and note the two number formats (tied to remedy 2).
6. **Folder evidence** (claims 56, 57, 58). The decision to leave the folders stands and is stronger than written (P = 0.011 that a random test side avoids all 19 special rows, and 57/151 straddle the folders). The 0.029 belongs to the no-panel rows, not to the octane range (0.159), and the RF/ridge numbers match no instrument (handheld 0.482 / 0.902 vs 0.805 / 1.143). Remedy: restate with the handheld numbers.
7. **Wording and stale numbers** (quality): 3 ("hours", the authors write about 25 min per sample), 41/101 (28 of 30 picks, not every one), 78 (the handheld best is 0.906, not 0.926), 46/81 ("honest 0.529" is benchtop; isotonic today 0.351), 93 (median step 0, not 0.10), 27 ("a third" not reproduced), 28 (numbers not reproduced; the substance holds), 9/20 (no benchtop record exists in the repo). Remedy: correct in place.

**Untested**: 11 and 12/84 as quoted (RamanBench A.17.7 body not readable; the data agree with a 130-row subset), 21, 72, 75, 80, 87-91, 97 and the two-instrument numbers in 22 and 40. These are decisions or history about the removed merged frame.

**Sources read**: Voigt et al. 2019 abstract (British Library catalogue copy, https://eld.bl.uk/catalog/100156271299_0x000001); Legner et al. 2019 abstract (OpenAlex record of doi 10.1021/acs.energyfuels.9b02944); Crossref records of both DOIs; RamanBench (https://arxiv.org/html/2605.02003v4: A.3, 4.2, 4.3, A.10, Tables 4 and 12); HF cards and API of both releases; Thermo application note AN52906 (https://documents.thermofisher.com/TFS-Assets/CAD/Application-Notes/AN52906-picoSpin-80-II-r16-12-05.pdf).

</details>

<details><summary>Second round 2026-12-11: Column audit</summary>

**Column auditor, raman_fuel_handheld (second round, fresh panel, 2026-12-11)**

Read: `dataset.py` and README, the record's front matter and `## Comments` (not its review, not the decisions on trial), the Hugging Face card, RamanBench A.17.7 (arXiv:2605.02003v4), `principles.md`, `use_case.md`, `leak_checks.md`, `cleaning_features.md`, `spectra.md`, and the probe and check outputs. I loaded the cleaned frame through `data_foundry.probes.inputs.from_definition`.

**Verdict.** No column is a leak. The spectrum is the only input, and it is measured at the prediction point. The cleaning matches CLEAN-26. There are three findings, all small:
1. The grouping key probably misses a second repeated sample (rows 57 and 151).
2. The spectrum's description, and the note behind it, say something about how every row was acquired that the values show is true for 49 rows at most. The rows come in three recording routes with different intensity scales.
3. 11 octane values carry two decimals, all of them in one of those routes.

**Files of the release**

| File (HF `HTW-KI-Werkstatt/FuelRamanSpectraHandheld`, sha 3df97e5a) | Size | Read by `_load_raw` | Note |
|---|---|---|---|
| train.parquet | 2,336,398 | yes | 107 rows |
| val.parquet | 1,619,897 | yes | 36 rows |
| test.parquet | 1,608,146 | yes | 36 rows |
| README.md, .gitattributes | small | no | the card |

Every data file is read. The benchtop release (`chlange/FuelRamanSpectraBenchtop`) is left out, and `curation_comments` gives the reason (one instrument, review issue 4). RamanBench's own Hub repo also has a `fuel_handheld/` folder (one parquet, 2,423,182 bytes, updated 2026-12-09). I compared it to the release: the same 179 rows and 12 properties, with the spectra stored as float32 (largest difference 0.0016). It adds no rows and is a later copy, not the origin. No file is missing.

**Column table**

| Column | Meaning (source) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `research_octane_number` (target) | RON by CFR engine, ASTM D2699 / DIN EN ISO 5164 (RamanBench A.17.7; card) | It is the label: the engine number the spectrum stands in for | float64, 179 of 179 present, 89.4 to 104.8, 58 distinct values. Decimals: 20 rows have 0, 148 have 1 and **11 have 2** (92.34, 92.96, 95.79, 96.02, 96.25, 96.34, 96.76, 97.36, 97.76, 99.42, 99.76). D2699 reports to 0.1 | fine as the target; the two-decimal values are a question (finding 3) | USE-5, P5 |
| `sample` (group key) | built by us: one id per distinct tuple of the 12 lab properties, numbered by first appearance | not a feature (outside `feature_cols`, checked) | int64, 178 groups, largest group 2 (rows 42 and 96). Spearman with RON 0.039. The ids follow the order of the authors' train, val and test files, so id ≥ ~143 marks the authors' test folder, which is harmless while the column stays out of the inputs | **question**: likely misses the pair 57 and 151 (finding 1) | LEAK-17, LEAK-42/43, SPLIT-24, LEAK-33 |
| `handheld_400.0` … `handheld_2300.0` (1,900 bands) | Raman intensity at 785 nm on the IDRaman mini 2.0, 400 to 2,300 cm-1, 1 cm-1 steps (resolution 13 cm-1, so neighbouring bands are interpolated) (card; A.17.7) | yes: it is the measurement the use case takes at the pump | float64, no NaN or inf, 33.67 to 35,322.6. Declared `Spectrum(state="processed")` and absent from `_feature_types` (CLEAN-26). The dtype probe flags 0 of 1,900 columns | fine; the description is wrong for most rows (finding 2) | CLEAN-26, SPLIT-30 |
| the 100.0 floor inside the bands | a baseline floor of the source's processing, not a fill: 16.3% of cells (prep). 210 bands have ≥50% of rows at exactly 100.0, in 15 stretches between peaks (585-604, 686-714, 832-856, 1,493-1,539, 1,683-1,705 cm-1 among them). Only 45 cells in 10 rows fall below it, at 413-424, 490-492 and 560-569 cm-1, smoothly beside real readings | yes | kept as published. Setting it to missing would discard "at or below baseline", and CLEAN-26's fill clause covers a constant beside a real reading, not a clip floor shared by most rows | fine | CLEAN-26, CLEAN-11 |
| edge bands 400-404, 2,296-2,300 | as above | yes | no fill at either edge: 400 cm-1 has 2 rows at 100.0, 401-404 have 0 to 3. The last five bands have 28 to 34 rows at 100.0 with means 130 to 133, the same floor as the interior | fine | spectra.md pitfalls |
| `702.0` (dropped) | a band | n/a | 179 of 179 rows at exactly 100.0, so constant. Dropping it leaves the axis gap at 702 (checked) | fine | CLEAN-5, CLEAN-26 |
| 11 lab properties (dropped): MON, ethanol, ETBE, MTBE, density, water, oxygenates, oxygen, olefins, aromatics, benzene | laboratory reference analyses of the same sample (card; A.17.7) | **no**: each is a lab result that the engine test, or the lab, produces after the sample leaves the pump. As inputs they would replace the instrument | dropped, correctly. Their missingness (MON present on 22 rows, the panel on 164) goes with them | fine (dropped leak) | LEAK-10, CLEAN-18 |

There is no time column. The task is `Timeless`, so step 4 (missing share by period) does not apply. `probe time` reads bands as "period columns", which means nothing here. There is no training weight, so probe 22 does not apply. `probe leak` reports no exact copies across any of the 60 splits, a best single band of r2 0.739 (`handheld_1060.0`, alone) and no missing-indicator signal. `probe generated` shows no flag.

**Finding 1: a second repeated sample the key misses (P4; LEAK-17, LEAK-43, SPLIT-24). Question for the curator, weak effect.** `_clean` groups rows that agree on all twelve properties, MON included. MON is measured on only 22 rows, and one MON disagreement separates a pair that agrees on everything else. I compared all pairs of the 164 panel rows on RON plus the ten panel properties:

| Rows agreeing on k of 11 properties | k=7 | k=8 | k=9 | k=11 |
|---|---|---|---|---|
| Pairs (of 13,366) | 1 | 1 | 1 (41/100: density and water differ) | **2 (42/96 and 57/151)** |
| Column-shuffled null (20 runs), pairs with k ≥ 9 | | | 0 (mean 0, max 0) | |

Rows 57 (authors' train) and 151 (authors' test) agree on all eleven:

| Property | Row 57 | Row 151 |
|---|---|---|
| RON | 102.1 | 102.1 |
| ETBE | 12.5 | 12.5 |
| density | 750.2 | 750.2 |
| water | 44 | 44 |
| oxygenates | 13.1 | 13.1 |
| olefins | 13.4 | 13.4 |
| aromatics | 33.6 | 33.6 |
| benzene | 0.11 | 0.11 |
| MON | **89.8** | **89.1** |

On the spectra, the pair ranks 73rd of 15,931 pairs by raw distance and 64th after SNV. The grouped pair 42/96 ranks 33rd and 75th. The evidence for 57/151 is therefore as strong as the evidence that grouped 42/96. A 0.7 MON gap is about one engine re-rating's reproducibility. The four rows of this 102 grade are also each other's nearest neighbours: 42 to 151 and 96 to 57. In the shipped plan, 57 and 151 sit on opposite sides in **30 of 60 splits**. The mildest remedy is to build the key without MON (the eleven properties measured on 164 rows): that gives 177 groups, merges exactly these two pairs, and merges no two no-panel rows, since their RONs are all distinct. The effect on scores is one test row in half the splits, so this is consistency of the grouping, not a strong leak. The notes' claim "the only pair of 15,931 agreeing on every one of the twelve" is true as worded, but hides this pair. Whether 57/151 is one gasoline rated twice for MON, or two samples sharing one batch certificate, is for the curator. Under either reading, 42/96 and 57/151 get the same treatment.

**Finding 2: the spectrum comes in three recording routes, and the declared description fits 49 rows at most (P7 documentation; SPLIT-30 kept with a note).** Each row's values sit exactly on one quantisation grid:

| Route (grid of every cell) | Rows | Median total intensity | RON mean (sd) | Two-decimal RONs | No-panel rows | Authors' folders train/val/test |
|---|---|---|---|---|---|---|
| 0.1 | 81 | 857,177 | 97.94 (2.77) | 0 | 2 (89.4 and 104.8) | 52/15/14 |
| 0.05 (not 0.1) | 49 | 2,502,088 | 97.79 (2.05) | 0 | 0 | 24/10/15 |
| 0.05/3 (a mean of three 0.05 values) | 49 | 2,136,561 | 97.43 (2.37) | **11** | **13** | 31/11/7 |

- The routes interleave in every file, so they show no file order. The 0.1 route reads about a third of the others' intensity, which points to another integration time or power setting.
- A random forest finds the 0.05/3 route from the spectrum at out-of-fold AUC **0.991**. Noise and level alone give 0.755.
- The route does not carry the label. Adding it as a feature leaves the RF out-of-fold RMSE unchanged (0.931 without, 0.937 with; 3x3-fold), and the RON means differ by 0.5 (prep's MWU p 0.237). So there is no leak and no `Class-dependent Recording` marker.
- The definition's `Spectrum.description` ("as a mean of three acquisitions quantised to 0.05") and the curation note ("every value times three lands on a 0.01 grid, so each row is a three-acquisition mean quantised to 0.05") do not follow from the data. Any value on a 0.05 or 0.1 grid also passes the ×3-on-0.01 test. Only 49 rows show the mean-of-three signature, and 81 sit on a coarser 0.1 grid.

Remedy (mildest): correct the description and the note, and add one SPLIT-30 line naming the three routes, their intensity scales and the measured absence of label signal. The `processed` state still holds: the 100.0 floor is in all three routes.

**Finding 3: 11 octane values recorded at two decimals, all in the 0.05/3 route (P5 / USE-5; question).** ASTM D2699 reports RON to 0.1. The 11 two-decimal values, 10 of them on rows without the additive panel, are probably averages of repeated ratings or values from another reference route. The card and A.17.7 say nothing about them. The target still means RON on all rows, and the values sit within the range, so this is a provenance note, not a change. The question for the owners or the curator is whether these RONs come from the same CFR ratings as the rest. If the answer is no, the fit loses "direct" for those rows.

**Problems ranked (principles.md: validity before quality, then strength, then size)**

1. **P4, LEAK-17 / LEAK-43 / SPLIT-24 (Should, weak).** Rows 57 and 151 match on all 11 properties measured on 164 rows, with a null rate of 0 pairs at k ≥ 9. Only MON (89.8 against 89.1) separates them, and they are split apart in 30 of 60 splits. Remedy: key on the eleven properties without MON (177 groups); otherwise a note giving the pair and why it stays apart. For the curator: whether the evidence that grouped 42/96 also groups 57/151.
2. **P5, USE-5 (question).** 11 RON values have two decimals, all in one recording route. Remedy: a note, and ask the owners how they were rated.
3. **P7, CLEAN-26 documentation / SPLIT-30 (kept with a note).** There are three quantisation routes with a 3x intensity difference. The route is detectable at AUC 0.991 and adds no label signal (RMSE 0.931 against 0.937). The `Spectrum.description` and the curation note say every row is a three-acquisition mean quantised to 0.05, and that holds for at most 49 of 179 rows. Remedy: reword both and add the SPLIT-30 note.

Nothing else: the lab properties are correctly dropped (LEAK-10), the constant band is correctly dropped (CLEAN-5), the 100.0 floor is correctly kept, `sample` is correctly kept out of the inputs (LEAK-33), and no file of the release is missing.

Sources: [HF release](https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld), [RamanBench mirror](https://huggingface.co/datasets/HTW-KI-Werkstatt/RamanBench), [RamanBench paper](https://arxiv.org/pdf/2605.02003) (A.17.7 and the split protocol, line "group-aware ... GroupShuffleSplit").

</details>

<details><summary>Second round 2026-12-11: Split audit</summary>

**Split auditor, fresh panel (phase A), raman_fuel_handheld, 2026-12-11**

**Verdict: right with notes.** The shipped split (20 repeats of 3 folds over the 178 `sample` groups, `Timeless`, `L-EXP.item`) is the split every reasonable walk of the tree reaches, and it holds on the data. I found nothing that calls for a re-split. Three notes go to the curator: (1) `[EXP.meets]` is a question no answer fits cleanly. The leaf could also be a forced tag or `L-PLACE.units`; the split is the same, the tag is not. (2) The release holds a hidden batch of 15 rows. It is no leak, but it carries about 60% of the score's squared error. (3) One probability in `splits_comment` is attributed to the wrong event, and two 1-NN numbers disagree.

Every run went through `data_foundry.probes.inputs.from_definition`.

**The shipped split, checked**

| Check | Measured | Rule |
|---|---|---|
| Repeats and folds | 20 x 3 = 60 folds, 60 distinct test sets, every repeat partitions the 179 rows | SPLIT-33: train side 118-119 groups, under 500, so 20 repeats; holds |
| Test rows per fold | 59-61 | |
| The repeated sample (RON 102.2, frame rows 49 and 52) | on one side in 60 of 60 folds | SPLIT-24, holds |
| Groups | 178 (177 singletons, one pair); enough-groups floor of three | holds |
| Group probe | LightGBM R2 IID 0.821, grouped 0.807, gap 0.014 | expected with 177 singletons |
| Hidden-groups probe | 0 key candidates; near copies at 0.85/0.9/0.8/0.7: none | |
| Time probe | raw order p 0.61 (size 0.049); its "period columns" are spectral bands quantised to 0.05 (158 levels, p 1.0); no flags | nothing temporal in the release |

**1. The tree (SPLIT-36), walked from the record's type `Experimental Results`.** Rank P4, Should. This is a question for the curator, not a defect.

* `[EXP.meets]` (use case). The definition: "An inspector or a laboratory rates a gasoline's octane from a handheld spectrometer". The source's own design (Voigt et al. 2019 abstract, via Semantic Scholar): models built "on a laboratory sample training set ... are then applied to samples from gas stations". Three answers have some fit:
  - *a new item of the kinds the data contains*: the definition's answer, and mine, narrowly. The station gasolines are of the grades the data holds, and the `fit_reason` says the release holds "the rest from filling stations". Then `[EXP.repeated]` is yes (one pair agrees on all 12 properties, MON included). `[EXP.item-count]` is yes (178 items, floor 3). The walk ends at **`L-EXP.item`**, which matches `split_leaf`, the grouping and the `Timeless` tag.
  - *later samples, one after another*: an inspector or certification lab receiving samples. The tree's own example is wine_quality (Experimental Results, certification body, `L-ORDER.windows`), and the principles ask that like cases be treated alike. On this answer, `[ORDER.order]` is no: no date, the release folders are a draw and not an order, and the time probe finds nothing. `[FORCED.test]` measures nothing. `[FORCED.reason]` is for a person, and the agent answers no. For the curator: SPLIT-32 counts "a physical measurement" read by a fixed reference test (the CFR engine) as a reason. Against it stand seasonal summer and winter blends, changing additive and ethanol packages, and the drift of a handheld instrument. `[FORCED.risk]` is no. `[FORCED.groups]` is yes (the sample), so the walk ends at **`L-FORCED.groups`** (`ForcedGroupedFromTemporal`). With a person's reason it would end at `L-FORCED.assumed-unit` instead, a leaf no v0.2 definition reaches yet.
  - *another site*: the paper's laboratory set against gas-station samples. On this answer, `[PLACE.several]` is no: the release has no origin column, and two origins would fall under the three-group floor anyway. `[PLACE.units]` is yes (the pair). The walk ends at **`L-PLACE.units`** (`UnseenGroup`, the other place untested), a leaf no v0.2 definition reaches yet.
* All three walks ship the same split (whole samples held out, 20 x 3). Only the tag differs.
* What is missing: the `splits_comment` explains why the Hugging Face folders are not used, but it never names the **paper's own train-then-apply design** (laboratory set, then gas-station samples). The tree asks for that: a split the source chose for its use case, a leaf that differs, and the reason. Nor does the time basis list that transfer among the things the split cannot test.
* Mildest remedy: no re-split. Add one sentence to the `splits_comment` and the time basis: the source validated on gas-station samples, the release does not record the origin, and the split therefore cannot test that transfer (nor a later season's blends). The curator answers `[EXP.meets]`, with the wine_quality precedent as the consistency question.

**2. A hidden batch of 15 rows: a second campaign the split mixes. No leak, but it dominates the score.** Rank P4 as found here (the regime is fine); it bears mostly on P5 and P6.

| Measurement on the 15 rows without the additive panel | Value |
|---|---|
| RON reported to 0.01 (no other row is) | 11 of 15; 0 of 164 panel rows |
| Spectral separability, batch against the rest (RF, SNV, 5x5-fold) | AUC 0.961 +- 0.011 |
| Nearest spectral neighbour (SNV) also in the batch | 11 of 15 (about 1.2 expected by chance) |
| Off-grade octanes | 89.4, 92.3, 93.0, 104.8 (4 of the 8 rows outside the refinery range 95-102.2) |
| Position in the release folders | 11 in train, 4 in val, 0 in test |

| Fit (raw bands RF; PLS 10 on SNV) | RF RMSE | PLS RMSE |
|---|---|---|
| Batch rows under random 3-fold CV, 10 repeats | 2.470 (sd 0.108) | 1.925 (sd 0.201) |
| Batch held out together, trained on the 164 panel rows | 2.426 | 2.318 |
| 15 random panel rows held out (20 draws) | 0.501 (sd 0.156) | 0.768 (sd 0.254) |
| All rows, random 3-fold CV | 0.916 | 1.007 |

* Holding the batch out costs the RF nothing (2.43 against 2.47) and the PLS +0.39. So it is not a group whose rows inform each other across the split. No grouping change is due, and with two batches the enough-groups check would refuse a batch split anyway.
* It does carry the score. Under random CV with the RF, the 15 rows hold about 61% of the squared error (15 x 2.47^2 = 91.5 out of 179 x 0.916^2 = 150.2). On the 164 panel rows alone the RMSE is about 0.60. Their RON spread is wider (sd 3.40 against 2.33).
* Neither the hidden-groups probe nor the notes caught this. The batch is a subpopulation, not near copies.
* Question for the curator and the panel: is the batch the gas-station samples (the deployment population, which the use case wants scored), or blends or reference values from another lab (a P5 question about the target's footing)? The 0.01 precision points to another reference procedure or averaged engine runs.
* Mildest remedy: a note in the curation notes, plus a question to the data owners. No re-split.

**3. Claims in `splits_comment`.** Rank P4, writing.

* "the folders' test side spans only 95.1 to 102.2, which a random draw would give with probability 0.029". Measured, 171 of 179 rows lie in [95.1, 102.2], so a random 36-row draw stays inside that range with probability C(171,36)/C(179,36) = **0.159**. The 0.029 is the probability that **none of the 15 batch rows** lands in a random 36-row test side: C(164,36)/C(179,36) = 0.0294. The structural argument stands, but on the batch, not on the range. The folders' test side is not spectrally distinct otherwise (adversarial AUC 0.40 raw, 0.42 SNV).
* The 1-NN R2 over all test rows: the `splits_comment` says 0.680, while the curation notes and the leak probe say 0.432. One of the two needs its basis stated, or a correction.
* "the three folders are one such draw" of RamanBench's group-aware 80/20: the sizes (143/36, then 107/36) fit, but the Hugging Face card says nothing about how the folders were made. This is unverified, so keep it as an inference.

**4. Collection facts against the source.** Rank P4, record.

* `Samples: No Time Dimension`: the source describes two sets, a laboratory training set first and gas-station samples applied afterwards, and the batch above is measurably a separate campaign. `Samples: Unknown` (or Over Time with `Time: Lost`) would claim less. It does not move the split on the `L-EXP.item` reading.
* `collection_period: Unknown` can be bounded by the papers: "before 2019-12" (Legner et al., online 2019-12-04), and part of it before 2018-09 (Voigt et al., Fuel 236).
* `Entities: Recur` holds (one pair).

**Regime and leak verdicts**

* The regime the use case implies is a new gasoline, so samples are held out whole. Since 177 of the 178 groups are single rows, that is effectively random. It matches the declared grouping.
* LEAK-42 / LEAK-43, verdict natural, agreed:
  - *Is the link real?* On SNV spectra, 42 rows have a nearest neighbour closer than the true repeat (2.11). The property key finds no further repeat: a repeat would agree on all twelve laboratory values, and only one pair does. The batch's RONs are all distinct.
  - *Does the label travel?* RON agreement falls with distance: median |dRON| 0.10 under 1x the repeat distance, 0.20 at 1.5-2x, 0.50 at 2-5x. That is what shared composition predicts.
  - *Is there an order?* None (raw order p 0.61).
* LEAK-44: not applicable, since no order exists.
* Temporal checks (floor, windows, horizon, gap, newest period): not applicable, as the split is not temporal and the release holds no time.

**Ranked for the curator**

1. P4, SPLIT-36 / SPLIT-5: `[EXP.meets]` has three fitting answers; the leaf `L-EXP.item` is kept on my walk, but the source's own laboratory-to-gas-station design is not named in `splits_comment` or the time basis. Remedy: one sentence in each, plus the curator's answer, with wine_quality as the consistency question. No re-split.
2. P4 (found here) bearing on P5 and P6: a hidden 15-row batch (RON to 0.01, no panel, AUC 0.961) mixed by the split, no leak (held out together: RF 2.43 against 2.47), but about 61% of the RF's squared error. Remedy: a note, plus a question about its origin.
3. P4, writing: the 0.029 is attributed to the wrong event (range 0.159; batch 0.029), and the 1-NN R2 reads 0.680 in one place and 0.432 in another. Remedy: correct the sentence.
4. Record: `Samples: No Time Dimension` against the two campaigns, and the collection period can be bounded. Remedy: edit the record facts.

Sources: [Voigt et al. 2019 abstract (Semantic Scholar API)](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.fuel.2018.09.006), [Hugging Face card](https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld), [RamanBench (arXiv 2605.02003), A.3](https://arxiv.org/html/2605.02003), [raman_data loader](https://github.com/ml-lab-htw/raman_data), [RamanBench splitting.py](https://github.com/ml-lab-htw/RamanBench).

</details>

<details><summary>Second round 2026-12-11: Domain practitioner</summary>

**Use-case review, raman_fuel_handheld (fresh panel; the record's review and the decisions on trial were not read)**

**Fit: approximate.** The definition says direct. A handheld Raman spectrum in and the CFR research octane number out is a real task. But the inspector the use case names always knows the octane grade posted on the pump, and the data does not have it (USE-6). That one input does as well as the spectrum (table below). The decision is also a pass/fail screen against the posted grade, and the data holds 3 off-spec samples, which every model I ran misses (USE-5, USE-8).

**How the decision is made today.** US state fuel programs screen gasoline at the station with a portable octane analyzer (NIR or FTIR) and compare the reading with the posted grade. Maryland passes a reading within -0.5 of the posted grade. A reading below that sends fresh nozzle and tank samples to the lab for an engine test, and North Carolina and Wisconsin work the same way. The engine number is the legal one, and the field reading only decides whether to send a sample. In the EU, compliance is judged against EN 228 (RON at least 95), and disputes are settled with EN ISO 4259 precision rules. The source's own aim is the same screen: "the feasibility of fast and simple near-pump RON determination" (Voigt 2019).

**Answering as the inspector**

1. **Inputs.** I have the spectrum, and nothing shipped is unavailable at that moment. The eleven dropped laboratory properties are rightly dropped (CLEAN-18, USE-3). What I always have and the data lacks is the posted grade (Super E10, Super 95, Super Plus 98, premium 100/102), plus the station or brand and the date.
2. **Target.** The RON is the quantity compliance is decided on, so it is the right target and not a proxy. I act on a number compared against a threshold (posted grade minus tolerance). Ideally I would want a probability that the sample is below that threshold, or a prediction interval, rather than a point estimate.
3. **Rows and test data.**
   - One row is one sample and one screening decision, which matches.
   - The test side is a new gasoline from the same closed pool: one lab, one instrument unit, unknown date.
   - It is not next season's blends, a new supplier or a second handheld unit (calibration transfer). `time_basis` says so honestly.
4. **Would I trust it?** Not as a screen, judged on what this data shows. Details below.
5. **Metric.** Covered in its own section below.

**What I measured**

All splits are 3-fold over sample groups, untuned.

The RON values cluster by grade:

| RON band | rows |
|---|---|
| below 95 | 3 (89.4, 92.3, 93.0) |
| 95 to 97.75 ("95" grade) | 113 |
| 97.75 to 100.75 ("98" grade) | 30 |
| above 100.75 ("100/102" grade) | 33 |

RON correlates with ethanol at r = -0.711, with ETBE at +0.880 and with benzene at -0.809. The probe's single best bands, 868-883 and 1052-1070 cm-1, are where ethanol's C-C-O and C-O stretches sit (my domain reading, not measured). So the spectrum's main signal is the oxygenate blend, and the blend marks the grade.

The grade can only be rebuilt from the RON clusters, so it acts as an oracle stand-in for the pump label, cut at 97.75 and 100.75 where few rows sit. Against that stand-in (5 repeats):

| predictor | RMSE, all rows | grade 95 | grade 98 | grade 101 |
|---|---|---|---|---|
| global mean | 2.482 | 1.855 | 1.255 | 4.460 |
| training mean of the posted grade | **0.871** | 1.013 | 0.533 | 0.498 |
| random forest on the spectrum | 0.939 | 0.975 | 0.731 | 0.965 |
| random forest on spectrum plus grade | 0.904 | 0.960 | 0.640 | 0.899 |

On the 176 on-spec rows only, the spectrum adds little or nothing within a grade:

| predictor | grade 95 (sd 0.607) | grade 98 (sd 0.505) | grade 101 (sd 0.482) | all on-spec |
|---|---|---|---|---|
| grade mean | 0.609 | 0.520 | 0.496 | 0.575 |
| random forest | 0.628 | 0.775 | 0.867 | 0.707 |
| SNV + ridge | 0.825 | 0.769 | 0.400 | 0.754 |

The three off-spec samples are the ones the screen exists for:

| true RON | random forest | SNV + PLS(10) | SNV + ridge |
|---|---|---|---|
| 89.4 | 96.38 | 94.99 | 94.76 |
| 93.0 | 95.04 | 94.68 | 94.85 |
| 92.3 | 95.67 | 95.33 | 95.42 |

At a -0.5 tolerance on a posted 95 (flag below 94.5), none of the three is flagged by any model. In my rough sum, these 3 rows carry about 40% of the random forest's squared error. All three lack the additive panel and their origin is unknown, and 3 rows are thin evidence.

**Gaps between the dataset and the real decision, largest first**

1. **The posted grade is missing (USE-6).** I would always have it at the pump. The untuned spectrum models do not beat it (0.939 against 0.871 overall, and no better within a grade). So the shipped task is largely "recover the grade from the oxygenate bands". It is still a valid regression task, but it is not the inspector's problem, which is the deviation from the grade. Tuned models may do better within a grade: RamanBench reports R² 0.906 for TabPFN v2.5 on this target, on the easier folder split (TP-11).
2. **The decision is a threshold screen, and the off-spec class is almost absent (USE-5).** There are 3 of 179 samples below 95, and every model misses all three by 2 to 7 RON. Rarity is realistic, since RON non-compliance is rare, but it means the data cannot show whether a model catches off-spec fuel.
3. **The test side is a closed pool.** It covers one unit, one lab, unknown dates and refinery-heavy samples (130 refinery samples per RamanBench; the card says "various refineries"). There is no new instrument unit, no new season and no new supplier. `time_basis` already states this, and no split can fix it.
4. **A point estimate where I would want an interval** or a probability of being below the limit. This is minor, since RMSE still ranks models sensibly.
5. **Not gaps.** One row per sample matches the decision. The spectrum shipped as a processed three-acquisition mean matches what a handheld reports. The repeat-pair grouping is right (SPLIT-24).

**What a domain expert would change**

- **Set `fit="approximate"`.** The `fit_reason` should name three things: the missing posted grade, that the real decision is a screen against grade minus tolerance, and that the 3 off-spec samples are the only decision-relevant positives. The alternative is to keep direct and rephrase the use case as "a laboratory rates an unlabelled gasoline", for example a blend component or a seized fuel. I would not do that: in practice the lab also receives the sample with its grade, so it is the rephrasing to excuse a gap that the weighed factors under USE-9 warn against.
- **Say in the notes what the signal is.** The single-band probe picks ethanol's bands, and within a grade the untuned models do no better than the grade mean. A benchmark reader should know the headline r2 0.650 is mostly grade identification.
- **Keep the three low-octane rows** and name them in the notes (no additive panel, origin unknown). They are the most decision-relevant rows, and dropping them would make the task easier and less real.
- **Ask the data owners for the grade or product label and the station or refinery origin** (PROV-2 is already raised in the screening). With the grade, the task could ship it as an input, and the screen could be scored.
- **Data, split and target need no other change.** RON from CFR is the right target, and the grouped repeated 3-fold split matches "a new gasoline".

**Metric: yes. `rmse` scores my decision as far as this data allows, and I would keep it.**

- RMSE (RMSEP) is how chemometric octane calibrations are compared. ASTM D6122 and D6708 validate a multivariate analyzer by its bias and precision against the primary method, which RMSE combines.
- RMSE weighs the large misses on off-spec fuel quadratically, which is the right direction for an inspector.
- The metric I would ideally use is the hit rate of the screen: flagging RON below the posted grade minus 0.5. It cannot be scored, because the grade is not shipped (MET-2: an input the metric needs must ship).
- The paper's shares within 0.2 and 0.7 RON are two thresholds side by side with RMSE, so neither is a single fixed decision (MET-5, MET-6, MET-7).
- MAE would rank much the same and would underweight the off-spec misses. MET-1 and MET-8 hold: a regression fallback on the scale the task means, at the unit I act on (one sample).
- One optional addition: report the share of predictions within 0.7 RON as a TP-11 comparison with Voigt's "80-90% within 0.7 RON", as a number and not as the metric.

**Rules cited:** USE-3, USE-5, USE-6, USE-8, USE-9 (and its weighed factor), CLEAN-18, SPLIT-24, PROV-2, TP-11, MET-1, MET-2, MET-5, MET-6, MET-7, MET-8.

**Sources**
- The definition and README, the record's front matter and comments, the task probe.
- [HF card, FuelRamanSpectraHandheld](https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld)
- [RamanBench (arXiv 2605.02003, HTML)](https://arxiv.org/html/2605.02003), Table 4: handheld RON best R² 0.906 (TabPFN v2.5); 80/20 splits over 3 seeds; RMSE for regression.
- Voigt et al. 2019, Fuel 236:829-835 ([doi](https://doi.org/10.1016/j.fuel.2018.09.006)), abstract as quoted in the definition and in search results.
- [Maryland motor fuel inspection procedure 903](https://www.marylandcomptroller.gov/about/field-enforcement-bureau/procedural-manual/900/903-motor-fuel-inspection.html): portable octane instrument, tolerance (-0.5) against the posted grade, engine verification on a fail.
- [North Carolina fuel quality field testing](https://www.ncagr.gov/divisions/standards/fuel-quality-program/standards-fuel-quality-field-testing), [Wisconsin DATCP guidance](https://docs.legis.wisconsin.gov/code/register/2019/764a3/register/guidance_documents/department_of_agriculture_trade_and_consumer_protection_atcp/public_notice_fuelqualityconsiderations.pdf), [Oregon motor fuel quality](https://www.oregon.gov/oda/programs/MarketAccess/Pages/MotorFuelQuality.aspx): screen in the field, confirm by engine.
- [ASTM D6122](https://store.astm.org/d6122-25.html): validation of multivariate (IR, Raman) analyzers by bias and precision against the primary method.
- [EU fuel quality monitoring report 2012](https://circabc.europa.eu/d/a/workspace/SpacesStore/fafe5b4a-1746-4043-a82f-cdec67cf734e/2012%20FQM%20report-Issue-1.pdf): EN 228 compliance, with disputes settled under EN ISO 4259.

</details>

<details><summary>Second round 2026-12-11: Blind review</summary>

**Verdict:** Include, with one condition. Do not score this together with the benchtop sibling (`chlange/FuelRamanSpectraBenchtop`) as two independent tasks: they appear to be the same 179 fuels with the same RON labels, measured on two instruments.

**What the task is.** A real use. Fuel inspectors or quality-control staff would take a handheld Raman spectrum (IDRaman mini 2.0, 785 nm) of a petrol-station gasoline in a 2 mL vial. From it they would estimate Research Octane Number (RON) instead of sending the fuel for a lab engine test. The decision is a field pass/fail screen. Voigt et al. 2019 (Fuel 236) is titled "Using fieldable spectrometers and chemometric methods to determine RON of gasoline from petrol stations…". At prediction time only the spectrum is known, and the prepared table uses only the spectrum.

**How I checked.** I downloaded the public parquet files from Hugging Face (`HTW-KI-Werkstatt/FuelRamanSpectraHandheld`: train/val/test, 179 rows x 1914 columns) and matched them to `data.parquet`:
- Every prepared row matches a raw row exactly (spectral distance 0.0, target difference 0.0, 179 distinct matches).
- The 11 other lab reference properties were dropped: MON, ethanol, ETBE, MTBE, density, water, oxygenates, oxygen, olefins, aromatics, benzene. That is correct. They are lab measurements made alongside RON, and ETBE in particular gives away the RON-102 premium grade.
- The 702 cm⁻¹ column was dropped. It is constant at 100.0 in every row (the normalisation anchor), so dropping it is right.
- No missing values. 1900 float spectral columns, no negative values, no constant columns.
- `sample` is not a feature. Its Spearman correlation with RON is 0.04 (p=0.60), and a random forest on `sample` alone gets R² = −0.27.

**Grouping is right.** `sample` merges exactly one pair, raw rows 42 and 96. They have identical values on all 12 reference properties (RON 102.2, MON 89.2, ETBE 12.6, density 752.9 …). Their spectra differ (correlation 0.9988; neither is the other's nearest neighbour), so this is one fuel measured twice. It is the only pair with an identical reference vector, and no two spectra are exact copies.

**Baselines** (grouped 3-fold by `sample`, 5 repeats)

| Model | RMSE | R² | share within ±0.7 RON |
|---|---|---|---|
| mean | 2.48 ± 0.23 | −0.04 | 0.11 |
| PLS(10), raw | 1.47 ± 0.19 | 0.63 | 0.48 |
| Ridge, raw | 1.41 ± 0.21 | 0.66 | 0.47 |
| SNV + PLS(10) | 0.98 ± 0.14 | 0.83 | 0.65 |
| SNV + Ridge | 0.92 ± 0.15 | 0.85 | 0.69 |
| SNV + SVR | 1.02 ± 0.33 | 0.82 | 0.73 |
| RandomForest | 0.88 ± 0.26 | 0.87 | 0.78 |
| LightGBM | 0.91 ± 0.23 | 0.86 | 0.76 |

There is clear signal and the task is not trivial. The best RMSE is about 0.9 RON. Lab engine RON reproducibility is about 0.7 (my own knowledge, not checked here), so there is little room left above the label noise. The models also differ in a meaningful way: SNV preprocessing matters a lot for linear models (1.41 → 0.92).

**Concerns, most serious first**

1. **The benchtop sibling is a duplicate task.** RamanBench (arXiv 2605.02003, Table 12) lists "Gasoline Properties" Benchtop (961 features) and Handheld (1901 features), each with 179 samples and the same 12 targets. The handheld card even carries `pretty_name: Gasoline Raman Spectroscopy Dataset (Benchtop)`, apparently copy-pasted from the sibling. If both enter the suite, the same fuels and labels count twice. Change: keep one, preferably this handheld version because it is the field use, or count them as one dataset when aggregating. I did not download the benchtop data to confirm the samples line up row by row.

2. **The score depends heavily on telling the premium grade apart.** The target has two modes:
   - 32 of 179 rows sit at 101.8–102.3 (ETBE-rich premium 102 fuels).
   - Most of the rest sit at 95–99.8.

   An oracle that only knows "premium or not" and predicts each group's mean already gets R² = 0.72 (RMSE 1.30). Within RON < 101 (n = 146, sd 1.42), R² falls to about 0.45–0.56. Within the premium group (sd 0.48), R² is between −1.5 and 0.34. The task is still worth having, because models do improve on the grade oracle (0.88–0.92 vs 1.30). But headline R² flatters the models. Change: prefer RMSE over R² as the metric for this task, and document that the target is bimodal.

3. **A sub-group of 15 rows looks different and holds the extremes.** These 15 rows have RON but no value for any of the other 11 properties. Eleven of them carry RON to two decimals, while all other rows have one decimal (e.g. 92.34, 92.96, 99.76). They contain every extreme value: 89.4, 92.34, 92.96 and 104.8. They may be lab blends or come from a different reference lab rather than petrol-station samples. I could not confirm which.

   Models pull these extremes toward the middle: 92.34 is predicted as 95.6–95.8, and 92.96 as 95.1–95.5. These rows account for 14–17% of the squared error. Without them, RMSE is about 0.89–0.91. Change: keep them, since this is honest out-of-range difficulty, but note it. Optionally record a provenance flag; do not use it as a feature.

4. **Very wide data, few rows: 179 x 1900, contiguous spectral columns.** This is functional data rather than classical tabular data, and the 102 cluster is close to one product sampled repeatedly. A grouped 3-fold split leaves about 60 test rows per fold, and fold-to-fold RMSE spread is 0.15–0.33. The task's 20x3 repeats are enough to compensate. I have no change to request; just be aware the suite gains another p ≫ n spectral task.

5. **Smaller points.**
   - Grouping by `sample` cannot separate repeated purchases of the same branded product (brand and station are not in the data). Such repeats also happen in real deployment, so I do not count this as leakage.
   - No training-weight column is defined in `task.md`, so there is nothing to judge there.
   - The column names `handheld_<wavenumber>.0` are fine.

**What I could not check**
- The full text of Voigt 2019 and Legner 2019/2020. I could only read abstracts and catalogue snippets. I could not confirm sampling dates, stations or brands, the RON reference method (presumably DIN EN ISO 5164), or whether spectra were repeated per vial.
- RamanBench Appendix A.17.7, which describes the gasoline data. The HTML fetch did not reach it.
- Whether a time order exists in the data. None is given, so a temporal split cannot be judged.
- Whether the benchtop rows line up one-to-one with these rows.

Sources: [HF handheld dataset](https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld), [HF benchtop dataset](https://huggingface.co/datasets/chlange/FuelRamanSpectraBenchtop), [RamanBench arXiv 2605.02003](https://arxiv.org/abs/2605.02003), [Voigt et al. 2019, Fuel](https://doi.org/10.1016/j.fuel.2018.09.006), [Legner et al., Energy & Fuels](https://doi.org/10.1021/acs.energyfuels.9b02944).

</details>

<details><summary>Second round 2026-12-11: Task gamer</summary>

**Verdict:** I could not game this task. Nothing I tried beat an honest model by more than noise. The only flaw-like finding is one pair of repeated measurements of the same fuel that the grouping keeps apart, and fixing that is worth at most 0.0006 RMSE.

**Baselines.** Same 60 shipped splits, RMSE, lower is better.

| Model | Mean RMSE | Range over splits |
|---|---|---|
| Train mean | 2.478 | 2.14 to 2.83 |
| LightGBM, untuned, raw spectra | 0.990 | 0.61 to 1.42 |
| Ridge on SNV spectra (better honest model) | 0.865 | 0.46 to 1.21 |
| PLS15 on SNV | 0.884 | 0.54 to 1.20 |

Adding a random column changes the LightGBM mean by only 0.990 to 0.991. For ridge the spread is 0.849 to 0.879, so any ridge change smaller than about ±0.015 is noise.

**Exploits ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Two rows of the same fuel sit in different groups (samples 57 and 150; the refs match except MON); copy the partner's label | 0.8649 | 0.8643 | 0 to 0.0055 (on 30 of 60 splits) | Partly: an earlier measurement of the same fuel batch could be in its history | Merge samples 57 and 150 into one group |

Nothing else gained, so there is nothing more to rank.

**Mechanism of #1.** The kit's `sample` id is the source row index, with source rows 42 and 96 merged because their 12 reference values are identical. Source rows 57 and 151 (kit samples 57 and 150) are identical on 11 of 12 references, including RON 102.1, and differ only in MON (89.8 vs 89.1). They were left as two groups, and they fall on opposite sides in 30 of 60 splits. Their spectra are not unusually close (correlation 0.9989; the partner is only the second nearest neighbour), so a participant cannot reliably find the pair. Even copying its label using the source file as an oracle gains 0.0006 RMSE.

**Flaws that hurt an honest model.** None found. The 15 rows that lack the other reference values carry most of the error (out-of-fold RMSE 1.90 vs 0.72 for the other rows). They include all 11 RON values given to two decimals and the extremes 89.4, 92.34 and 92.96; the RamanBench paper describes extra petrol-station samples added to 130 refinery samples, and these 15 are probably those. Dropping them from training makes the score worse (0.894 vs 0.865), so they are hard rows, not wrong ones.

**Attacks that found nothing**
- **Averaging count.** Each spectrum is an average of 10, 20 or 30 scans: every row times 10, 20 or 30 is all integers (81, 49 and 49 rows). The target mean by count is 97.9, 97.8 and 97.4. Count alone in LightGBM scores 2.491, no better than the mean (2.478). Adding it to ridge as one-hot gives 0.868 to 0.872, and adding it to LightGBM gives 0.990. Count is a setting chosen when measuring, so a deployed model would have it anyway.
- **Clip floor and intensity level.** Intensities have a floor at 100: 169 rows reach it, and each row has 208 to 453 cells at exactly 100. The count of such cells has Spearman -0.08 with RON. A format-only model (count, floor flag, cells at 100, row max, row sum) scores 1.894, which is just the intensity level, and adds nothing to the full model (0.9904 vs 0.9903).
- **Ids and order.** `sample` has Spearman 0.04 with RON, and kit row position 0.03. Next-row label correlation is 0.025; predicting the previous row's label gives RMSE 3.46.
- **Exact duplicates.** No exact duplicate rows. The two rows of sample 42 are correctly kept in one group, and every split keeps groups apart.
- **Nearest training row's label.** kNN-3 scores 0.926 to 0.936, worse than ridge. Neighbours sharing a RON reflect the fuel grade (about 40 premium ETBE fuels at 101.8 to 102.3), which is real spectral signal.
- **Statistics over train and test together.** Z-scoring on all rows gives 0.9345 vs 0.9356 on train only. PCA with 10, 20 or 40 components on all rows gives 0.985, 0.956 and 0.893, vs 0.985, 0.957 and 0.894 on train only. The test-minus-train target mean ranges from -1.04 to +0.88 and is just random composition.
- **No time column, no weight, no other targets.** There is no temporal or weight attack to run. Of the source's 12 reference columns only RON was kept, so no post-outcome column is present.
- **Columns.** The column for 702 cm⁻¹ was dropped from the source; it is constant at 100 in every row, so dropping it is harmless.

**Lookup in the published source.** It works: every kit row matches a row of the HuggingFace HTW-KI-Werkstatt/FuelRamanSpectraHandheld parquet with zero difference, RON included. The benchtop dataset holds the same 179 fuels. Not ranked, as instructed.

**Web.** The RamanBench paper (arXiv 2605.02003) reports R² 0.906 for TabPFN v2.5 on handheld RON, roughly RMSE 0.76. It uses GroupShuffleSplit and reports no leak. I found no competition, forum or "magic feature" thread for this dataset.

**Could not check.** Measurement dates or sessions are not in the kit or the source, so I could not test drift or a session-to-label link beyond the averaging count. I also could not tell whether other refinery samples are the same production batch measured again; the fact that would decide it is the sampling log of the 2019 Fuel and Energy & Fuels papers.

Sources:
- [HTW-KI-Werkstatt/FuelRamanSpectraHandheld](https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld)
- [chlange/FuelRamanSpectraBenchtop](https://huggingface.co/datasets/chlange/FuelRamanSpectraBenchtop)
- [RamanBench, arXiv 2605.02003 (HTML)](https://arxiv.org/html/2605.02003v4)

</details>

<details><summary>Second round 2026-12-11: Precedents</summary>

**Precedent check, raman_fuel_handheld (fresh panel, phase A, 2026-12-11)**

I read today's `dataset.py`, the record's front matter and comments, the check, the task and group probe outputs, the decision register, the split tree and sibling definitions; not this record's review or the decisions on trial.

**Summary.** Most of the definition's choices match their precedents. Two departures have no stated fact behind them, and both are about the record rather than the data:
- **A.** The benchtop release has lost its record.
- **B.** The `Multi-target` tag stays on a dataset that ships one target.

Neither changes the rows, the split, the target or the metric. There are also four smaller items: two rule citations that point at the wrong rule, a stale sibling link, and the record still marked AI-unverified.

**Per decision**

| # | Decision | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Ship the handheld instrument only (benchtop columns removed) | consistent as a task choice; **departs without a reason** on the record (A) | open_soil_spectral_library screening (one instrument or range, PROV-6); heart_disease merge (PROV-6, Lennart 2026-10-27) |
| 2 | Drop the 11 other laboratory properties as inputs; name ethanol as a companion task | consistent | raman_ecoli_fermentation: acetate dropped, one target ships (Andrej 2026-11-27) |
| 3 | Keep the repeat pair (rows 42 and 96) as two rows and group them | consistent | CLEAN-26 ("Spectra of one sample ... are one group"); ecoli (both replicate spectra kept and grouped); micro_mass; fiat_500 (a pair grouped on a key built from the data, Andrej 2026-11-26) |
| 4 | Group id numbered by first appearance (`sort=False`) | consistent | airfoil_self_noise, concrete_compressive_strength, diamonds, fiat_500, mortgage all use `ngroup(sort=False)` |
| 5 | Drop band `702.0` (exactly 100.0 on all 179 rows) | consistent | micro_mass constant bins dropped (Lennart 2026-11-02). The edge-or-inner fill clause of CLEAN-26 (open_soil, 2026-11-05) does not apply, because the band is constant and not a fill. |
| 6 | Spectrum declared `processed`, inferred from the values (16.34% of cells exactly 100.0, every row's 10th percentile 100.0) | consistent with EV-2 and spectra.md ("what the source did decides") | No earlier case sets the state from the values alone (micro_mass set it from its README). This is the first such case and is worth a CLEAN-26 Cases row. |
| 7 | Target: research octane number, regression | consistent | Screening (2026-10-31); measured on all 179 samples |
| 8 | `Multi-target` tag kept on a one-target dataset | **departs without a reason** (B) | caracas_cervical_cancer: tag removed (Lennart 2026-10-15); ecoli: tag kept "so the second target is not lost" (Andrej 2026-11-27) |
| 9 | Split leaf `L-EXP.item`, 20 x 3 folds over 178 groups, time basis `Timeless` | consistent | Leaf examples concrete, micro_mass, musk; ecoli 20 x 3 over 24 cultivations; SPLIT-33 tier. The three-group floor (`groups_below_floor`) is not touched (178 groups). |
| 10 | Release's train/val/test folders not used | consistent | SPLIT-19 as worded ("where it differs from that leaf the leaf decides"); ecoli left its released files for the cultivation key (curator's decision, issue 4) |
| 11 | LEAK-42 verdict "natural" for gasolines of one grade; no similarity-based groups | consistent | forensic_glass_identification (random split kept despite near-copies, Andrej 2026-11-12); santander_customer_satisfaction (natural); SPLIT-24 forbids similarity-threshold clusters |
| 12 | Metric: `rmse` fallback | consistent | MET-5 cases gallstone_disease and early_stage_diabetes (several criteria, none deciding, so the fallback); Andrej's metric mark (2026-11-27) |
| 13 | No accepted check warnings; `groups_not_clustered` info left standing | consistent | With 178 single-row groups the probe can find no structure. The key exists for one pair (fiat_500 again). |

**Notes on the consistent calls, where a fact carries the call**

- **Row 3 (repeat pair).** LEAK-42's entity fix, read literally, reduces "copies of one record ... read again" to one row and groups only observations "each with its own label". Here the two rows share one laboratory analysis but have two different spectra. The rows that were dropped elsewhere were records entered twice: concrete re-entries, forensic_glass Id 68, indian_liver's 13, wine_quality's 49 double entries. What sets this pair apart is that the spectra really differ: 32 distinct pairs are closer on the handheld axis than this pair (curation notes). That is a replicate acquisition, which CLEAN-26 groups.
- **Row 9 (time basis).** The split tree's `EXP.meets` sends "samples that arrive one after another (sent to a certification body ...)" to the Order and windows step (wine_quality). A near-pump inspector meets gasolines in that way. Still, the closest precedent, forensic_glass_identification (Home Office casework fragments, `Timeless`, "a property of the object"), reads the same way as this definition. wine_quality went temporal only because its file order was a time key that could be rebuilt; this release's order is a random draw. So it is consistent. One wording gap: forensic_glass's "Not tested" names "glass made since then", but this time basis names no later gasolines (other seasonal blends, changing ethanol share). That would be a one-line addition, not a re-split.
- **Row 12 (metric).** In the open_soil_spectral_library MET-5 case, the metric a paper tunes by was kept as the source's metric. If Voigt et al. 2019 select their model by RMSECV, the origin would become `source` and not `fallback`. The metric stays `rmse` either way. This is a question for the claim auditor, not a departure.

**Register flags behind this dataset**
- **TP-4 and the "trivial" mechanism.** The opposite-outcome pairs come from the 2026-11-27 issue about families "within 0.028". That issue was about the old two-instrument definition. Today's families separate by 0.449 (paired SE 0.039), the task probe raises no flag (best skill random forest +0.857; IID 0.821 against grouped 0.807), and the TP-4 pairs do not apply now.
- **SPLIT-24 drift** (Lennart, fremtpl2 / naticusdroid) and **SPLIT-24 opposite outcomes** do not involve this case. It groups on identical values in the columns that define the sample, which SPLIT-24 allows by name.
- **TP-11** has been on main since #157 and is not recorded here. It does not trigger, because the score is not above the field: random forest R2 0.857 on today's split (task probe), against the source benchmark's best R2 0.926 (CC 2026-12-01, though that CC predates the instrument change, so which key it refers to needs a check). One line with the field's number would close it.

**Smaller items (not curator calls)**
- `curation_comments` cites "179 samples is a tiny table (TP-9)". TP-9 is about temporal windows; the rule for a small dataset is TP-5 ("a small dataset as such is a tiny-data task").
- `OTHER_PROPERTIES` and the notes cite CLEAN-18 for "no second target". CLEAN-18 is the rule that removes the `Multi-target` tag, so the citation itself argues for item B.
- `curation/records/fuel_ignition_dcn_ron_mon.md` (line 39, added on main by #183) still links `raman_fuel_benchtop` "(draft PR 134)". The PR updated the same link in shell_ai_2025_fuel_blend_properties but not this one.
- The front matter still has `AI (UNVERIFIED)` in `checked_by`, the `AI-Filled (Verify)` tag and `needs_review: ai_unverified`, although Andrej settled the record. Per `records.md`, the curator's ✓ replaces the AI entry. Of the 159 shipped v2 records, 7 keep the AI-Filled tag; 4 of them are this PR's Raman records.

**Consistency checks drafted for the review (issue shape)**

A. **Does the benchtop release keep a record of its own, and is it a separate task or a duplicate?**
   - **Problem:**
     - On `main`, `curation/records/raman_fuel_benchtop.md` is a screened candidate (`TBD -> Yes`, priority 2). The PR renames it to `raman_fuel_handheld`, so after the merge no record names the benchtop release (`chlange/FuelRamanSpectraBenchtop`).
     - The CC of 2026-12-01 calls the benchtop "a separate dataset now ... not added here", but nothing records that verdict. Under PROV-6, the same 179 samples and target with another block of columns is a duplicate unless the task is distinct (PROV-7).
     - Precedents point both ways. open_soil_spectral_library's screening kept one instrument or range per library to avoid a PROV-6 overlap. RamanBench keeps both instruments on purpose, for cross-instrument transfer. lung_adenocarcinoma_metastasis got a new record for a second task from one study (PROV-7).

   | | Option | Pro | Con |
   |---|---|---|---|
   | a | Restore `raman_fuel_benchtop` as its own record, a distinct task under PROV-7. AI's best guess at the fact that sets it apart: a refinery or QC laboratory rating octane on a benchtop FT-Raman is another actor than the near-pump inspector. | Keeps the candidate visible; follows the lung_adenocarcinoma_metastasis pattern of one record per task | The actor has to be argued from the source; Voigt et al. frame the work as fieldable spectrometers against a benchtop reference |
   | b | Restore the record as `No` with `Duplicate` of raman_fuel_handheld (PROV-6), like the one-instrument reading of open_soil and the heart_disease merge | Treats it like the precedents; records why it does not ship | Gives up the benchtop, which measured better wherever the spectra are preprocessed (PLS on SNV 0.660 against 1.027, curation notes) |
   | c | Leave it as now and change the CC so it no longer calls the benchtop "a separate dataset" | No new record | A screened candidate disappears from the catalogue with no verdict |
   | d | Amend PROV-6: a second instrument on the same samples is a distinct task | Settles future two-instrument sources (hawaii_avocado_nir is in screening with the same question) | A rule change made on one case |

   * **Recommendation:** (b), unless the curator names the distinct actor, which makes it (a). Either way the release keeps a record with its verdict. (note a1)

   Note a1: PROV-6, PROV-7; `records.md` (`unique_name`; a rebuilt task gets a new record, e.g. corporate_issuer_credit_rating).

B. **Keep the `Multi-target` tag on a dataset that ships one target?**
   - **Problem:**
     - The definition ships one target (`research_octane_number`), and CLEAN-18 says to remove `Multi-target` then. The definition cites CLEAN-18 itself.
     - caracas_cervical_cancer had the tag removed when one of four results shipped (Lennart, 2026-10-15). raman_ecoli_fermentation keeps it "so the second target is not lost" (Andrej, 2026-11-27).
     - No reason is written for this record. Recording one would make it the second exception of the ecoli kind, and electric_motor_temperature_prediction is a third shipped one-target record carrying the tag with no reason (sat11_hand_algo_runtime keeps it with a reason of its own: runtimes stacked as rows).

   | | Option | Pro | Con |
   |---|---|---|---|
   | a | Keep the tag as an exception to CLEAN-18. AI's best guess at the fact: the ethanol content (164 of 179 samples) is named as a companion task for a later round, and the tag keeps the record findable for it, as in ecoli. | Matches the PR's own sibling | Makes the tag mean "the source has several targets", which is not what selection.md says |
   | b | Remove the tag, as CLEAN-18 and caracas do | Follows the rule and the earlier case; the companion task is already named in the notes | ecoli then differs until it is changed too |
   | c | Reopen caracas_cervical_cancer to match | | Its four results come from one work-up, so it was a different case |
   | d | Amend CLEAN-18 and selection.md: keep the tag while a companion target is named for a later round | Covers ecoli and this record together, and is due if a third such case comes | A rule change for a tag |

   * **Recommendation:** decide this record and ecoli together: (b), or (d) if the tag should mean "more targets to ship later". (note b1)

   Note b1: CLEAN-18; selection.md, "Reading decision markers and optional fields".

</details>

<details><summary>Second round 2026-12-11: Advocate</summary>

**Advocate, raman_fuel_handheld (second round, PR #134, 2026-12-11): opening brief**

I read `dataset.py`, the README, the decisions on trial, the claims, the check, all eight reports and `principles.md` (plus the texts of SPLIT-24, CLEAN-11, USE-6, USE-9 and CLEAN-18).

**My position.** Ship the dataset, after one definition fix (the second repeat pair) and a set of text corrections. No report found a leak. No report found a game worth more than 0.0006 RMSE, and none found a reason to drop the dataset. All four of Andrej's decisions stand on today's data. The real problems the panel found are a Must that is fixed by re-keying the group (a rebuild, not an exclusion) and text whose numbers came from the old two-instrument frame.

**1. The task is real, honest and worth benchmarking, so D1 stands.** (P3 USE-1, P4 LEAK-10, P6 TP-2/TP-4/TP-11.)
- *Evidence on inputs and leaks.* The spectrum is the only input. Column auditor: "No column is a leak". Blind reviewer: every row matches the release exactly, and the eleven laboratory properties are "correctly" dropped.
- *Evidence on gaming.* The task gamer "could not game this task". The best exploit gains 0.0006 RMSE.
- *Evidence on value.* Random forest 0.911 against a dummy at 2.478, on 100% of splits. The families spread by 0.449 (SE 0.039), so the issue-1 `no_spread` question does not arise on the handheld-only task. The probe numbers reproduced "identical to the digit" (claim auditor, claims 39 and 40).
- *Field check.* Our r2 of 0.853 sits below RamanBench's handheld best of 0.906, so TP-11 finds no gap to explain (devil's advocate; claim auditor 78).
- *Uniqueness.* It is the benchmark's only spectral octane task. The devil's advocate checked `fuel_ignition_dcn_ron_mon` and `shell_ai_2025_fuel_blend_properties` and found no duplicate.
- *Verdicts.* Blind reviewer: "Include". Devil's advocate: D1 "stands".
- *Size.* 179 rows is a tiny-data task under TP-5, not a defect. The tensions table says "Tiny but real ... a small dataset is a tiny-data task".

**2. D3 (group ids by first appearance) stands.** (P4 LEAK-33, SPLIT-26.)
- The sorted id was the octane rank. Spearman 0.9995 reproduced, and after the change 0.0393 with 86 wrong-way steps (claim auditor 45/47).
- The devil's advocate tried the strongest attack on the new id. Interpolating labels on it gives RMSE 2.827, worse than the dummy. The id does not encode the batch (AUC 0.467).
- Precedent: `airfoil_self_noise`, `concrete_compressive_strength`, `diamonds`, `fiat_500` and `mortgage` all use `ngroup(sort=False)` (precedent checker, row 4).
- I concede one stale number. The "honest 0.529" in CC-10 is the benchtop stack, and today's isotonic number is 0.351 (claim auditor 46). That is a text fix (P7), not a reason to reopen the decision.

**3. D4 (handheld only) stands. Its missing follow-up is a record, not a data change.** (P3 USE-1 over P6.)
- *The use case names the field device.* Voigt 2019: "the feasibility of fast and simple near-pump RON determination". The blind reviewer independently prefers the handheld "because it is the field use".
- *Score does not choose the actor.* The benchtop scores better once preprocessed (claim auditor: PLS-SNV 0.552 against 0.926). The tensions table settles this kind of conflict for the use case ("the split follows what the task does in reality, not the size of the gap", the same ordering of P3/P4 over P6).
- *Devil's advocate verdict:* "stands".
- *Concession.* The precedent checker (A) and the devil's advocate (7) are right that no benchtop record exists, and CC-2 says it "is a separate dataset". The mildest remedy keeps this dataset whole:
  - restore a `raman_fuel_benchtop` record with a verdict: `No`/`Duplicate` under PROV-6, or a PROV-7 alternative if Lennart names a distinct actor;
  - reword CC-2 to "is not shipped".
- The blind reviewer's condition (do not score both instruments as two tasks) is already met by D4.

**4. Conceded: the second repeat pair 57/151 must be grouped. The fix is a re-key.** (P4 SPLIT-24, Must.)
- *Evidence.* Rows 57 and 151 agree on RON 102.1 and on all ten panel values, and differ only in MON (89.8 against 89.1). In a column-shuffled null, 0 of about 13,000 pairs agree on 9 or more properties (devil's advocate, column auditor, claim auditor).
- *Why it outranks keeping the key.* By `principles.md`, a Must "is fixed in the definition when it can be". It can be.
- *Remedy.*
  - Key the group on RON plus the panel values both rows carry, without MON. That gives 177 groups and merges exactly 42/96 and 57/151.
  - Leave 41/100 natural. It differs in two independently measured values (density and water).
  - This is a re-split and needs a rebuild, which only happens when Lennart asks.
- *Effect on scores.* Negligible: +0.0006 fold RMSE (claim auditor), "at most 0.0006" (task gamer). So the fix changes correctness, not the benchmark's ranking, and it is no argument against shipping.
- *Text.* Correct "the one gasoline measured twice" in TS.changes, CC-4, CC-12 and GD.

**5. Keep all 179 rows, the 15-row batch and the random grouped split. LEAK-42 "natural" stands.** (P7 CLEAN-11, Should; P4 SPLIT-24/25, Must; the three-group floor.)
- *The rows are hard, not wrong.* Dropping the 15 no-panel rows from training makes the model worse (0.894 against 0.865, task gamer: "hard rows, not wrong ones"). The domain practitioner says the three low-octane rows are "the most decision-relevant rows, and dropping them would make the task easier and less real". CLEAN-11 says "values that are only unusual stay", and no source words name these targets as a different quantity.
- *The batch is not a group.* Holding the batch out costs the random forest nothing (2.43 against 2.47, split auditor). Training on the 130 and testing on the 49 gives 0.977, against 0.870 (SD 0.261) over random draws of the same size, which is within noise (devil's advocate).
- *A batch split cannot ship.* Two batches fall below the three-group floor (split auditor), and "the 49 are the station samples" is a guess, which SPLIT-25 forbids grouping on.
- *I accept the claim auditor's larger cross-batch gap* (random forest 1.021 against 0.851) as a question for the owners, not a finding.
- *Look-alikes.* Clustering near-identical spectra costs +19% (claim auditor). But SPLIT-24 bars "a similarity-threshold cluster", and outside the three panel-matched pairs no look-alike shares its panel above chance (devil's advocate). These are distinct fuels of one grade, which an inspector meets too (blind reviewer).
- *Split tree.* All three walks of `[EXP.meets]` give the same split (split auditor). Only the tag could differ.
- *Remedy.* A note naming the batch and its transfer number, one sentence saying the split cannot test the lab-set-to-station transfer (split auditor 1), and the PROV-2 owner question on the 11 two-decimal RONs.

**6. The RMSE fallback and the `direct` fit stand.** (P6 MET-5; P3 USE-9 over USE-8.)
- *Metric.* The domain practitioner: "`rmse` scores my decision as far as this data allows, and I would keep it". Voigt and Legner each name two criteria side by side, so MET-5 gives the fallback (gallstone_disease precedent). RMSE penalises the off-spec misses heavily, which the practitioner calls "the right direction".
- *Metric concession.* The reason text misreads Legner (claim auditor 68/69). Rewrite it with Legner's sentence. The metric does not change.
- *Against "approximate" for want of the posted grade (USE-6), first: the grade baseline is not a measured input.* The practitioner's 0.871 comes from a grade cut out of the target itself (RON cut at 97.75 and 100.75). It is an oracle, and the report calls it an "oracle stand-in".
- *Second: within-grade numbers sit at the label's precision limit.* The within-grade SDs (0.48 to 0.61) are below the 0.7 RON the source itself uses as its reproducibility criterion. Within a grade, any model is near the label's own precision limit.
- *Third: the laboratory reading is not a rephrasing.* The use case has said "an inspector or a laboratory" from the start. A laboratory rating a gasoline's RON from its spectrum is the well-defined use case USE-9 asks for, not a rephrasing to excuse a gap.
- *What I accept.* One sentence in `fit_reason` naming the missing grade. If Lennart prefers `approximate`, that is a one-word change and no data change.

**7. Conceded: text that does not reproduce. Every fix is an edit and none affects shipping.** (P7 and writing; the remedy ladder's "fix the definition".)
- *Near-duplicate numbers in `splits_comment`.* The bin table (6.2%, ...), the 1-NN 0.680 and the "costs little" cluster numbers were measured on the benchtop axis (claim auditor 61-63). Re-measure them on the handheld axis or drop them. The LEAK-42 verdict stands either way (devil's advocate).
- *Two numbers stated twice.* State one 1-NN number with its method; today CC-9 says 0.432 and `splits_comment` says 0.680. The 0.029 belongs to "avoids the 15 no-panel rows"; the octane range gives 0.159.
- *"One such draw" of a group-aware split is unsupported.* Delete it. The decision not to use the release folders stands, and is stronger than written (P = 0.011, and 57/151 straddle the folders).
- *The averaging claim falls.* "Three-acquisition mean" holds for at most 49 rows. Correct `Spectrum.description` and CC-6. The `processed` state stands on the 100.0 floor, which appears in every route.
- *Wrong rule citations.* CLEAN-18 is miscited: cite selection.md's `problem_type`/`Multi-target` paragraph instead. Drop the `Multi-target` tag, and decide this together with `raman_ecoli_fermentation`. D2 stands in substance (counts 179 / 164 / 22 reproduce). TP-9 should be TP-5.
- *Stale facts.* "Hours" should be about 25 min. The band picks hold on 28 of 30 splits, not every one. The field's best is 0.906, not 0.926. Fix the stale `raman_fuel_benchtop` link in `fuel_ignition_dcn_ron_mon.md`. Settle the AI-unverified marks in the front matter.

</details>

<details><summary>Second round 2026-12-11: Critic</summary>

**Critic, opening brief: raman_fuel_handheld (second round, PR #134, 2026-12-11)**

**Verdict asked: ship after changes. Exclusion is not asked for.** It is a real task with signal: RF RMSE 0.911 against the mean predictor's 2.478, and the families separate by 0.449 (SE 0.039). I do not contest D1 (moot today), D3 (reproduced: Spearman 0.0393, and the id does not encode the batch, AUC 0.467) or D4's choice of the handheld. Every point below is something the past decisions missed or got wrong in their consequences.

**1. The fit is declared `direct`, but it has three named gaps (P3, USE-8 Must; USE-5 Must, USE-6).**
- *Problem.*
  - The actor the use case names is an inspector at the pump. That inspector always knows the posted grade, and the data does not carry it. Maryland procedure 903, NC and WI screen against the posted grade minus 0.5 (domain practitioner).
  - The real decision is a pass/fail screen. Only 3 of 179 samples are off-spec, and every model misses all three by 2 to 7 RON.
  - The `fit_reason` says the sample set is "130 refinery samples spanning RON 95 to 102.2". In the data, the 130-row number-format batch holds both extremes, 89.4 and 104.8 (column auditor, routes table; devil's advocate finding 3).
  - The target's origin is unclear for 15 rows. 11 RON values carry two decimals (92.34, 96.02 and others), but ASTM D2699 reports to 0.1. All 11 are among the 15 rows without the additive panel (column auditor, split auditor, devil's advocate).
- *Effect.* A grade-mean predictor scores 0.871, against the RF's 0.939. That grade is rebuilt from RON bins, so 0.871 is an upper bound on what the grade is worth, not a measurement of it. Even so, within a grade the untuned models do no better than the grade mean (0.707 against 0.575 on the on-spec rows). The headline signal is mostly grade identification from the oxygenate bands.
- *Rules.* USE-8 (Must) requires the fit to be written honestly. USE-5 (Must) lets a label whose construction is undocumented ship only with `approximate` and a named gap. Rephrasing the task as a lab rating an unlabelled fuel is the "rephrased only to excuse a gap" factor under USE-9.
- *Remedy (fix the definition, text only).*
  - Set `fit="approximate"`.
  - Make `fit_reason` name the missing posted grade, the screen decision with 3 off-spec rows, and the unverified origin of the 15 rows.
  - Correct the "130 refinery samples" sentence.
  - Add the owner question (PROV-2, already raised at screening): how were the 15 RONs rated, and what are the two-decimal values?

**2. A second repeated sample is not grouped (P4, SPLIT-24 Must).**
- *Problem.* Rows 57 and 151 agree on RON 102.1 and on all ten panel properties (ETBE 12.5, density 750.2, water 44, aromatics 33.6, benzene 0.11 and the rest). They differ only in MON (89.8 against 89.1). MON is measured on 22 rows, and both of these rows carry it.
- *Evidence.*
  - Four independent reports found this pair: the claim auditor (#10), the column auditor (finding 1), the task gamer (exploit 1) and the devil's advocate (finding 1).
  - The chance rate is zero. With columns shuffled, 0 pairs agree on 9 or more of the 11 properties (20 runs). Under independence the expected count is 4.5e-13 pairs.
  - On the spectra, 42 and 96 are the nearest neighbours of 151 and 57.
  - The shipped splits put 57 and 151 on opposite sides in 30 of 60 folds.
- *Why it was missed.* The match rule (all twelve properties equal) was chosen so that 42/96 came out unique. It was not taken from how the data were recorded, which is what SPLIT-24 asks for.
- *Effect.* About +0.0006 fold RMSE. This is a correctness defect, not a shortcut, but a Must does not weigh effect size.
- *Remedy (fix the definition).* Key the repeat on RON plus the ten panel properties, without MON. That gives 177 groups and merges exactly 42/96 and 57/151. Re-split, and name 41/100 (two properties differ) as natural in the notes.

**3. The split leaves out the source's own design (P4, SPLIT-36/SPLIT-5 Should).**
- *Problem.* Voigt 2019 trains "on a laboratory sample training set" and applies the models "to samples from gas stations". The data hold a hidden 130/49 batch that the spectrum gives away at AUC 0.991 to 0.995. Training on the 130 and testing on the 49 gives:
  - RF 1.021 against 0.851 random, ridge 1.884 against 1.129 (claim auditor);
  - RF 0.977 against 0.870, SD 0.261 (devil's advocate).
- *Effect.* No shift is proven: the RF gap is within one SD, though the ridge gap is not. Two batches would also fall under the three-group floor, so I do not ask for a re-split. But `splits_comment` and `time_basis` never mention the source's lab-to-station design, and `Samples: No Time Dimension` claims more than the source supports (split auditor).
- *Remedy (note).*
  - One sentence each in `splits_comment` and `time_basis`: the batches, the cross-batch numbers, and that the split cannot test the lab-to-station transfer.
  - Ask the owners whether the 49 rows are the station samples.
  - Record facts: `Samples: Unknown`; collection period "before 2019-12".

**4. The leak evidence in `splits_comment` was measured on the removed two-instrument frame (P4, LEAK-42/LEAK-43).**

| Claim in `splits_comment` | Measured on the handheld frame |
|---|---|
| 6.2% of test rows within 1.5x the repeat pair's distance | 33.9% (claim auditor) or 34 to 37% (devil's advocate); the 6.2% matches the benchtop axis (6.3%) |
| 1-NN R2 over all rows 0.680 (the notes say 0.432) | 0.789 pooled |
| Holding near-identical clusters out "would cost little" | +19%: 1.070 against 0.903 (claim auditor #63) |
| The folders' test range, "probability 0.029" | 0.159 for the range; 0.029 is the probability for the 15 no-panel rows |
| The folders are "one such draw" of a group-aware split | the cards are silent on how the folders were made |

- *Effect.* The verdict "natural" still holds: outside the pairs in point 2, no look-alike shares its laboratory panel. But the numbers a reader is given are false for this dataset, and the repeat pair (33rd closest pair) cannot serve as a distance ruler. Issue 4 rewrote the frame without re-running these measurements.
- *Remedy (repair the text).* Re-measure on the handheld features, or drop the bin table. State one 1-NN number with its method. Correct the 0.029 sentence and delete "one such draw".

**5. The benchtop release lost its record (P5, PROV-6/PROV-7 Must).**
- *Problem.* The PR renamed `raman_fuel_benchtop` to this record. No record now names `chlange/FuelRamanSpectraBenchtop` (grep finds none: claim auditor #9, precedent checker A, devil's advocate finding 7). Yet `changes` and the notes call it "a separate dataset".
- *Effect.* A benchtop dataset on the same 179 fuels with the same RON is a PROV-6 duplicate unless a distinct task is argued under PROV-7. The blind reviewer independently says not to score both. With no record, a later screening can re-add it blind.
- *Remedy (record and text).*
  - Restore a `raman_fuel_benchtop` record with a verdict: `No`/`Duplicate` under PROV-6, or a PROV-7 argument (cross-instrument transfer, a refinery QC actor).
  - Change "is a separate dataset" to "is not shipped".
  - Fix the stale `raman_fuel_benchtop` link in `curation/records/fuel_ignition_dcn_ron_mon.md`.

**6. The score is carried by a few rows, and the metric reason misreads its source (P6, MET-5).**
- *Effect on the ranking.* The 15 no-panel rows are 8.4% of the rows but carry 61% of the RF's squared error. Rows 8 (89.4) and 85 (104.8) alone carry about 46% (devil's advocate; split auditor: 15 x 2.47² of 179 x 0.916²). With PLS the two rows carry 13%. So the RMSE ranking leans on how methods extrapolate on two or three fuels. CLEAN-11 keeps these rows, and I do not ask to drop them.
- *The metric reason has two false statements.*
  - It says Legner et al. 2019 "scores a data-fusion model, not this one". Legner scores PLS per instrument on the same 179 samples.
  - It says the ASTM thresholds are ones "the source does not fix as its criterion". Legner says: "Repeatability and reproducibility criteria according to ASTM and ISO norms served as goodness of prediction measures" (claim auditor #68, #69).
  - The fallback to RMSE still holds: two criteria side by side, so MET-5 finds no single original.
- *Remedy (note).* Rewrite the metric reason with Legner's sentence. State in the notes that the score is concentrated in these rows.

**7. Quality text that is wrong (P7; fix where cheap).**
- `Spectrum.description` and the notes say every row is "a mean of three acquisitions". That holds for at most 49 rows; 130 sit on a 0.05 or 0.1 grid as they stand (column auditor finding 2, claim auditor #36). The `processed` state still stands, since the 100.0 floor appears in every batch.
- CLEAN-18 is cited as "ship one target", but its text is "remove a `Multi-target` tag", and the tag is still on the record (precedent checker B). Remove the tag, or record the exception jointly with ecoli.
- CC-5 calls 164 rows "too few" to ship as a second target. Only MON's 22 rows are too few.
- TP-9 is cited for the small size; the rule is TP-5.
- Stale or wrong numbers:
  - the engine test takes "hours" (the authors' own note says about 25 min);
  - the field best is given as R2 0.926 (that is the benchtop's; the handheld best is 0.906);
  - the single-band picks fall in the ranges on 28 of 30 splits, not "every one";
  - the median step between sorted ids is 0.0, not 0.10;
  - "honest 0.529" is a benchtop number.
- The record still carries the `AI-Filled (Verify)` tag and `ai_unverified` markers.

**Summary for the mediator.**

| Rank | Point | Rule | Strength | Remedy |
|---|---|---|---|---|
| 1 | Fit is `direct` despite named gaps | USE-8 / USE-5 | Must | set `approximate`, rewrite `fit_reason`, ask the owners |
| 2 | 57/151 not grouped | SPLIT-24 | Must | key without MON, re-split |
| 3 | Lab-to-station design and batch unnamed | SPLIT-36 / SPLIT-5 | Should | note, owner question |
| 4 | Leak evidence from the wrong frame | LEAK-42 / LEAK-43 | evidence | re-measure or drop |
| 5 | Benchtop has no record | PROV-6 / PROV-7 | Must | record with a verdict |
| 6 | Score concentrated in a few rows; metric reason wrong | MET-5 | text | note, rewrite the reason |
| 7 | Wrong description and citations | CLEAN-26, CLEAN-18, TP-5 | quality | correct in place |

Only point 2 changes the data (a re-split). Nobody has scored the folds yet, so it costs only a rebuild.

</details>

<details><summary>Second round 2026-12-11: Advocate rebuttal</summary>

**Advocate, rebuttal: raman_fuel_handheld (second round, PR #134, 2026-12-11)**

The critic and I agree on the verdict, ship after changes, and on what is not contested: D1, D3 and D4's choice of the handheld. We disagree on two things. First, whether `approximate` is required (point 1). Second, the strength the critic gives points 5 and 6. Everything else I concede, with the same remedies I proposed.

**1. Fit `direct` against `approximate` (USE-8, USE-5). Partly conceded; the rest disputed.**
- *Conceded.*
  - `fit_reason` must name the missing posted grade, that the screen decision has only 3 off-spec rows, and that the origin of the 15 two-decimal / no-panel RONs is unverified.
  - The PROV-2 owner question goes in.
  - These are documentation duties under USE-8, and they are cheap.
- *Disputed: USE-5 does not force `approximate`.* The rule says a label whose construction cannot be checked "**may** ship with `fit="approximate"` and a note naming the gap; decide the details case by case". That is a permission and a curator's case-by-case call, not "only with approximate". The card and RamanBench say the target is CFR RON (ASTM D2699). The doubt covers 11 of 179 values, and their means do not differ from the rest (RON by batch, Mann-Whitney p 0.24).
- *Disputed: the grade's value is not measured.* The 0.871 grade baseline is cut from the target itself. The critic concedes it is "an upper bound, not a measurement". The within-grade comparison runs on SDs of 0.48 to 0.61, below the 0.7 RON the source uses as its own reproducibility criterion. So "the spectrum adds nothing within a grade" is largely the label's noise floor, not proof of a missing input.
- *Disputed: the laboratory actor is not a rephrasing.* The use case has said "an inspector **or a laboratory**" since the definition was written. A laboratory rating RON from a spectrum without a grade is Voigt's stated question ("RON determination"). It is the case USE-9 asks for, not a rephrasing written after the gap was found.
- *What follows.* This is a weighing call for Lennart, not a Must violation. If he takes `approximate`, it is a one-word change with no data change.
- *The "130 refinery samples" sentence.* I dispute "correct it". It quotes RamanBench (A.17.7). The claim that the 130-row number-format batch *is* the refinery set is an inference nobody has confirmed: it is exactly the owner question. The mildest fix is to keep the quote and add that the release does not mark which rows are which.

**2. 57/151 not grouped (SPLIT-24, Must). Conceded in full.** Re-key on RON plus the panel properties without MON, giving 177 groups, and name 41/100 as natural. I agree a Must is not weighed by effect size. The +0.0006 only shows the fix costs nothing but a rebuild.

**3. The source's lab-to-station design is not named. Conceded as a note, not a re-split.** The critic also asks for no re-split. The three-group floor and SPLIT-25 (never group on a guess) rule one out. I accept the sentences in `splits_comment` and `time_basis`, both cross-batch numbers (including the claim auditor's ridge 1.884 against 1.129), the owner question, `Samples: Unknown` and the "before 2019-12" bound.

**4. Leak evidence measured on the removed frame. Conceded.**
- Re-measure on the handheld features or drop the table.
- State one 1-NN number with its method.
- Correct the 0.029 (it belongs to the no-panel rows; the octane range gives 0.159).
- Delete "one such draw".
- The verdict "natural" stands, as the critic agrees. The +19% for cluster hold-outs is the price of a grouping SPLIT-24 forbids ("never on a similarity-threshold cluster"), not a cost the split avoids.

**5. Benchtop record. Remedy conceded; the rank disputed.** PROV-6 is a Must against shipping a duplicate. This PR ships one instrument, so nothing breaks the rule today. The missing record is a process gap (a candidate disappearing without a verdict). It is not a P5 validity failure of this dataset. Remedy as proposed:
- restore the record with `No`/`Duplicate` or a PROV-7 argument;
- reword the text to "is not shipped";
- fix the stale link in `fuel_ignition_dcn_ron_mon.md`.

**6. Score concentration and the metric reason. Reason conceded; concentration noted, not a defect.**
- *The reason.* Rewrite it with Legner's sentence. RMSE stays, under MET-5, as the critic agrees.
- *The concentration.* The rows carrying the error are the off-spec and extreme fuels. The domain practitioner calls RMSE's quadratic weight on them "the right direction for an inspector", and calls these "the most decision-relevant rows". CLEAN-11 keeps them, and dropping them from training makes the model worse (0.894 against 0.865, task gamer). A note in the curation notes, yes. A metric problem, no.

**7. Wrong text and citations. Conceded in full.**
- The averaging claim holds for at most 49 rows; the `processed` state stands.
- CLEAN-18: cite it correctly and drop the `Multi-target` tag, decided jointly with `raman_ecoli_fermentation`.
- CC-5's "too few" applies only to MON's 22 rows.
- TP-9 becomes TP-5.
- Stale numbers: "hours" becomes about 25 min; 0.926 becomes 0.906; the band picks hold on 28 of 30 splits; the median id step is 0.0; "honest 0.529" is a benchtop number.
- The AI-unverified markers go.

**Net result.** One definition change, the re-key and re-split. One curator weighing call, `direct` or `approximate`. One record to restore (benchtop). Everything else is text.

</details>

<details><summary>Second round 2026-12-11: Critic rebuttal</summary>

**Critic, rebuttal: raman_fuel_handheld (second round, PR #134, 2026-12-11)**

The advocate and I agree on the verdict: ship after changes, with one re-split and text fixes. Only the fit is still in dispute.

**A1 (task real, D1 stands): conceded.** I asked for no exclusion. The point leaves out one value fact, which still needs a note in the curation notes. Rows 8 (RON 89.4) and 85 (RON 104.8) carry about 46% of the random forest's squared error, and the 15 no-panel rows carry 61% (devil's advocate). The RMSE ranking therefore depends heavily on how a model extrapolates on two fuels.

**A2 (D3 stands): conceded.** I did not contest it.

**A3 (D4 stands, the benchtop gets a record): agreed.** The remedy is the one in my point 5: restore `raman_fuel_benchtop` with a PROV-6 or PROV-7 verdict, reword CC-2, and fix the stale link in `fuel_ignition_dcn_ron_mon.md`.

**A4 (57/151 must be grouped): agreed.** Key on RON plus the ten panel values without MON, which gives 177 groups and a re-split. Leave 41/100 natural.

**A5 (keep the rows and the random grouped split): conceded.** I never asked for a batch split or for dropping rows. My point 3 asked for a note and an owner question, and the advocate accepts both. CLEAN-11 and the three-group floor rule out the alternatives.

**A6, metric (keep RMSE, rewrite the reason with Legner's sentence): agreed.**

**A6, fit: disputed.** This is the one real disagreement.
- *Conceded: the oracle.* The 0.871 grade baseline is cut from the target, so it is not a measurement of what the grade is worth. I called it an upper bound in my brief.
- *Conceded: the laboratory actor.* "an inspector or a laboratory" is in `use_case` from the start, so the laboratory reading is not a rephrase made after the fact.
- *Disputed: the label's origin, which the advocate does not answer.* USE-8 (Must) says: "An unverified label definition is a known gap and makes the fit approximate" (differentiated_thyroid_cancer_recurrence). USE-5 (Must) lets an undocumented label construction ship "with `fit="approximate"` and a note naming the gap". Four reports found that 11 of the RON values carry two decimals, though D2699 reports to 0.1 (column auditor, split auditor, blind reviewer, devil's advocate). All 11 sit among the 15 rows with no panel and an unknown origin. For those rows the label's construction is not verified.
- *Disputed: a false sentence in `fit_reason`, also unanswered.* It says the sample set is "130 refinery samples spanning RON 95 to 102.2". In the data, the 130-row batch holds both extremes, 89.4 and 104.8 (column auditor, routes table). The sentence the `direct` fit rests on does not match the rows.
- *The precision argument cuts the other way.* If the within-grade SDs (0.48 to 0.61) already sit at the label's precision limit, then beyond the grade the spectrum can show little. That supports a note saying the headline signal is mostly the grade. It does not support `direct`.
- *Ruling I ask for.* `fit="approximate"`, with `fit_reason` naming:
  - the unverified origin of the 15 rows' RON values;
  - the missing posted grade;
  - the screen decision, with 3 off-spec rows.

  Also correct the "130 refinery" sentence. If the owners confirm the 15 RON values are CFR ratings, the fit can return to `direct`. This is a weighing call for Lennart. The advocate's fallback (one sentence naming the grade, `approximate` if Lennart prefers) is close to it.

**A7 (text that does not reproduce): agreed in full.** It covers my points 4, 6 and 7. One addition: correct the "130 refinery samples" sentence in `fit_reason` together with these (see A6).

**What remains for the mediator.**

| Issue | Who decides | Change |
|---|---|---|
| `fit`: `direct` or `approximate` | Lennart (a weighing call) | one word plus `fit_reason`, no data change |
| 57/151 grouping | none, agreed (SPLIT-24, Must) | re-key, re-split, rebuild |
| benchtop record | none, agreed (PROV-6 or PROV-7 verdict) | restore the record |
| text fixes | none, agreed | edits only |

</details>

