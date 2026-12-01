---
unique_name: raman_adenine_interlaboratory
name: Adenine Interlaboratory SERS Study
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Not Representative
tags:
- AI-Filled (Verify)
- Many features
- Spectral Data
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
- Non-IID (Grouped)
collections:
- RamanBench
original_source: Other
year: '2019'
collection_period: 2018-07 to 2018-10
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1021/acs.analchem.9b05658
- https://doi.org/10.5281/zenodo.3572359
- https://arxiv.org/abs/2605.02003
v2_path: datasets/_dev/tabarena-v0pt2/raman_adenine_interlaboratory/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

CC (2026-12-01, Andrej): Review issues 5, 6 and 7 applied, so nothing is open. The target is the concentration as a
fraction of its substrate's calibration range (issue 5 B), which is the scale the study reports and compares methods
on; with the bound gone the substrate and the laser are inputs again. A held-out laboratory now arrives with the kit
it was sent: its blanks and calibration standards train, and only its 1,175 blind unknowns are scored (issue 6 B),
which deliberately splits a laboratory across the two sides, so `splits_group_leakage` and `splits_rows_never_tested`
are accepted in the definition with that reason. `batch` is dropped (issue 7 B), being the replicate letter under
another name on the colloidal rows. Re-measured on the task as it now is, untuned: LightGBM R2 0.489 (SD 0.121) on
100% of the splits, families spread +0.195, and holding a laboratory out costs 0.163 against a random split. The
headline is below the panel's 0.601 because the old target paid a model R2 0.355 for knowing which substrate series a
row sat in and the new one pays 0.000 for it; on this target the registered preprocessing ladder no longer helps
either, a ridge reaching -0.379, 0.369 and 0.349 on the three rungs against the tree model's 0.489.
CC (2026-11-30, Andrej): the full review panel ran, after the fact, on the three definitions that ship. On this one it found the dataset sound and the measurement wrong. Made without a decision: a protocol line against reading other test rows (the gamer reaches 1.658 against an honest 1.849 by ranking a spectrum inside its own laboratory's block); the duplicate key named positively, which had silently stopped the deduplication and three raw-state probes; the metric declared as the source's RMSEP, since the paper does name one; the two check warnings accepted; the Value section re-measured with the preprocessing the spectrum rule registers, giving R2 0.601 in total and 0.603 within block where the record said 0.281; the scored population written down (2,103 of 3,512 rows are a bench's own standards); and seven factual corrections. New issues 5, 6 and 7 are for you; none blocks the dataset.
CC (2026-11-27, Andrej): verdict `ship`, with the metric and the split marked `ok`: the regression fallback stands (the study reports a slope, an intercept and a recovery per laboratory, which judge a bench and not a prediction) and so does holding out whole laboratories, 5 of the 15 per fold. The record is `Yes` and nothing is open.
CC (2026-11-27, Andrej): Review issues 1 and 4 decided, so nothing is open and the verdict becomes `Yes` (`Not Representative` stays). Issue 4 `change` B: the substrate and the laser leave the inputs because each substrate was given its own concentration series. On the rebuilt definition the probes give a random forest at RMSE 2.196 against 2.794 for the mean predictor, 30 of 30 splits, spread over the linear model +0.128 (paired SE 0.031), no flag; across held-out laboratories R2 0.281 against 0.773 on a random split. The task is smaller than it looked and is now about the spectrum.
CC (2026-11-27, Andrej): the probes ran after the review was written and their numbers are in it. They raise a new Review issue 4: each substrate was prepared with its own concentration series (cAu to 0.90, cAg to 1.82, sAu to 4.50, sAg to 9.00), so the three bench columns alone score R2 0.341 on the shipped splits where the 534 bands alone score 0.272 and both 0.456. The spectrum inside one substrate, one laboratory held out at a time, reaches 0.19 at best. What the task measures is open until that is decided.
CC (2026-11-27, Andrej): renamed from `raman_adenine_colloidal_gold` to `raman_adenine_interlaboratory` (Review issue 3, `change` B). The record was screened as the 225-spectrum colloidal-gold cut; the definition is the whole European interlaboratory study over all four substrates, which the record itself proposes. The folder, the class, the warehouse folder, the two sibling records that named it and the claim moved with it.
CC (2026-11-27, Andrej): Review issue 2, `ok`: the whole 534-band axis ships with its gaps, where two laboratories' instruments did not reach every band.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes, made; the curator's decisions of
2026-11-27 stand. Disputed and sent on: the target's scale against the source's normalised criterion (issue 5), what
a new laboratory arrives with (issue 6), `batch` (issue 7). The panel's own finding is that the first review
measured this dataset with one model class and under-reported it: within-block R2 0.603 against the 0.281 the record
carried, and the headline model it carried sits below a predictor that knows only which block a row is in.

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages, the release file listings and a two-column preview of the data, NOT from a build. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> 2nd Tier`, priority 2: a documented 15-laboratory SERS study (3,516 spectra with lab, substrate and laser columns), but adenine in buffer is a model analyte of a method-reproducibility study, the concentrations are a few designed levels, and this record's cut (colloidal gold, 225 spectra) is the smallest of four.
- Source: Fornasaro et al., "Surface Enhanced Raman Spectroscopy for Quantitative Analysis: Results of a Large-Scale European Multi-Instrument Interlaboratory Study", Analytical Chemistry, online 2020-02-21 (PMC7997108); data on Zenodo, doi 10.5281/zenodo.3572359, 2019-12-16, CC BY 4.0, "isSupplementTo" the paper. As published: "all the 3516 spectra uploaded by all participants" in one CSV whose rows carry "labcode", "substrate", "laser", "method", "sample", "type", "conc", "batch", "replica" and the intensities 400-2000 cm-1 (NA outside a lab's range), plus one TXT per spectrum. Six methods (cAg@532, cAg@785, cAu@785, sAg@532, sAg@785, sAu@785) in 15 labs; calibration and test samples prepared centrally (the levels are in the Supporting Information, not read). RamanBench cuts it by substrate: colloidal gold 225, colloidal silver 630, solid gold 810, solid silver 1,851 spectra (534 bins).
- Use case: the study aimed "to define a methodology to assess the reproducibility and trueness of a quantitative SERS method and to compare different methods" (Abstract), and "this study is more about methodology than performance" (Limitations); nobody acts on an adenine concentration. Fit approximate at best (a lab quantifying an analyte by SERS): each lab fit its own linear calibration on the band 715-750 cm-1 and predicted its own test samples. Regime grouped by lab and batch: a new lab or substrate batch is the interlaboratory question.
- Siblings and duplicates: no other record of these data (grep by DOI, Zenodo id, "adenine"); the other three substrate cuts are aliases of this record (PROV-6: cuts by substrate add no task; one dataset over all 3,516 spectra with the method columns as features, or the largest cut, replaces them). Other SERS records of the run: `raman_hair_dyes_sers`, `raman_cancer_cell_cooh`, `raman_serum_prostate_cancer`. External collections: RamanBench (four "Adenine" datasets).
- Better data: a candidate of the benchmark RamanBench (arXiv 2605.02003); no further search in this run.
- Papers and pages: the paper (PMC7997108, read through a page summary), the Zenodo record.
- Metric: RMSEP, the study's accuracy figure that combines precision and trueness ("RMSEP² ≅ SEP² + BIAS²", Table 1), compared across methods in Table 3 after range normalisation: a deliberate choice (MET-5), so rmse on the concentration. Inputs none.
- Risks for /add-dataset: few distinct concentration levels (TP-5 on the target's spread); a model analyte with no decision (`Not Representative`, USE-2 borderline); the source calibrates per lab, while pooling labs makes a transfer task (decide the regime from the use case, SPLIT-23); labs cover different spectral ranges (NA padding); raw spectral bins (SEL-15).
- Priority: gap - (regression, chemistry not thin), use case - (a method study, no decision), source + (paper, Zenodo with full metadata), shape + (3,516 spectra over the source with categorical method columns, grouped by lab), risk - (few target levels, model analyte).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the benchmark RamanBench (https://arxiv.org/abs/2605.02003).
- as published: 225 spectra x 534 wavenumber features; 1 target(s) (raman-data id: adenine_colloidal_gold); target: adenine concentration.
- Why: Quantify adenine from SERS spectra on colloidal gold substrates measured in many European labs (interlaboratory study) | Quantify adenine from SERS spectra on colloidal silver substrates measured in many European labs (interlaboratory study) | Quantify adenine from SERS spectra on solid gold substrates measured in ...
- Notes: Raw Raman spectral bins (534 wavenumber points, 400-1999 cm-1) as features; SEL-15 judges such signals case by case. Paper marks Adenine as newly released, but raman-data loads it from the 2019 Zenodo record of Fornasaro et al. Few concentration levels; laboratory is a natural group. HF mirror: ...

## Review

**Outcome:** added, on the reframing you asked for, and then reviewed by the full panel, which found the dataset
sound and the way it had been measured wrong. The European interlaboratory SERS study (Fornasaro et al. 2020) as one
dataset over its own Zenodo table: 3,512 spectra from 15 laboratories, 4 substrates and 2 lasers, predicting the
adenine concentration of a prepared solution as a fraction of its substrate's calibration range, with whole
laboratories held out. `dataset check` gives 0 errors and no open warnings: four are raised and all four are accepted
with their reasons (15 laboratories where the check asks for 20, the spectrum's gaps, and the two that the warm start
of issue 6 creates). Issues 1 to 7 are settled, the last three on 2026-12-01, and nothing is open.
Validity: SPLIT-1 and SPLIT-36 hold, whole laboratories held out at the tree's Place step (leaf L-PLACE.groups, beside heart_disease). PROV-8: the copy is the
study's own Zenodo table, not the benchmark's four per-substrate files, which carry only the concentration. LEAK-10, not LEAK-14,
is the rule for the drops: the solution with the substrate is an exact lookup of the concentration, and the substrate
reaches the target through the study's design on the raw concentration. On the range-normalised target it does not:
a predictor handed the substrate scores R2 0.000 there against 0.355 against the raw concentration, which is why the
substrate and the laser are inputs again (issue 5). LEAK-19: four spectra filed twice are deduplicated,
and the key that finds them is now named positively, so a pair that disagreed on the concentration would stop the
build instead of being dropped in silence (LEAK-16). LEAK-9 was triggered and is now closed by a protocol line.
Value: re-measured on the task as it now stands, since the decisions of 2026-12-01 changed both the target and the
scored population, and every earlier number was on the old ones. Probes on the shipped 30 splits, untuned, raw bands,
scored on the 1,175 blind unknowns: LightGBM R2 0.489 (SD 0.121), a random forest 0.453, a linear model 0.292 and the
best single band 0.025, above the dummy on 100% of the splits, no flag; the families spread +0.195 (paired SE 0.016),
where on the old task they spread +0.128. Holding a laboratory out costs 0.163 of R2 against a random split (LightGBM
0.489 against 0.652), so the transfer is what this task measures. The representation ladder, re-run on this task
(ridge, same splits): raw bands R2 -0.379, a standard normal variate 0.369, that variate with a Savitzky-Golay
first derivative 0.349, so the derivative no longer adds anything and no ridge rung reaches the untuned LightGBM.
Both findings are new to this task and neither contradicts the panel, which measured the old one. The headline
falls from the panel's 0.601 to 0.489 for the same reason the task got better: on the old target a model was paid
for knowing which substrate's series a row sat in, worth R2 0.355 on its own, and on the normalised target that is
worth 0.000, so what is left to explain is the concentration inside a range. The bands the single-feature probe
picks are the adenine ring breathing region, 730 to 739 cm-1, on 27 of 30 splits; no test row has an exact copy in
its training side on any split, and a nearest-neighbour lookup reaches R2 0.011 overall.
Per laboratory, against that laboratory's own mean rather than the global one, a ridge on raw bands reaches a median
of 0.161, 10 of the 15 benches above zero, the best 0.493 and the worst -3.135. Read the group probe's own
"learnability across groups" line (ridge -1.571, LightGBM -1.491) as an artifact and not as a number: it fills an
out-of-fold prediction vector with zeros and then scores every row, and under the warm start 2,337 of the 3,512 rows
are never in a test side, so they enter that score as a prediction of 0 against true values up to 1.011.
Quality: the spectrum ships as published and is declared, state `raw`; 179 of 3,512 rows have bands their laboratory
did not reach, all in two laboratories (issue 2, settled). The weakness is the three colloidal methods, 853 rows,
which score below their own mean even inside the block, where the three solid-substrate methods reach 0.438 to 0.535.
They stay: comparing methods that work with methods that do not is what an interlaboratory study is for.
Weighed: source + (paper, Zenodo with the full metadata), use case - (a method study; the transfer framing is what
carries it), gap 0, shape + (3,512 spectra, 15 groups), risk - (a model analyte).
For the curator: nothing. Issues 1 to 7 are settled.

**Main points:** Nothing is open. The task is the study's own on all three counts you decided on 2026-12-01: its
reported scale, its warm start, and its inputs.

**Record judgment:** the record is valid but its name is not. It was screened as the smallest of four substrate cuts
(225 spectra) and says the other three are aliases of it; this definition is the one dataset over all four that the
record itself proposes, built from the study's table rather than the benchmark's files, which carry only the
concentration. Priority rises from 2 to 3: the shape factor turns plus (3,512 spectra over 15 laboratory groups).

**Issues for Andrej:**

1. **Does holding out laboratories make a method study into a task?**

   * **Problem:**
     - The screening's objection was that adenine in buffer is a model analyte and "nobody acts on an adenine concentration", which is a use-case objection, not a size one[^a1u].
     - The reframing answers it by changing what is predicted about: not the concentration for its own sake, but whether a calibration reaches a bench it has never seen.
     - That is the study's own stated aim, and the decision behind it is whether a laboratory trusts a transferred calibration or builds its own.
   * **Effect on the task:** everything. If the framing does not carry it, the dataset is `No Good Target / Scientific Discovery` whatever its size; if it does, this is the largest Raman regression set in the collection with 15 real groups.
   * **Experiments:** none decide a use case. What the data shows is that the study's design supports the question: 15 laboratories, 6 substrate-and-laser methods, 3 substrate batches, the same centrally prepared solutions measured in every laboratory.
   * **Consistency:** heart_disease ships three hospitals as groups for the same reason, and `early_learning_predictors` holds out facilities; in both the transfer, not the quantity, is what the task tests.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship with the transfer framing (implemented) | whole laboratories held out, fit `approximate` with the gap named | the study's own question, with a decision behind it; 15 groups is a real split | the quantity itself is a model analyte, so the fit stays approximate at best |
     | B | Don't ship, marker `No Good Target / Scientific Discovery` | the record returns to `2nd Tier` or `No` | the strictest reading of the screening's objection | discards the only interlaboratory design in the collection |

   * **Recommendation:** A, which is the reframing you asked for; the fit is `approximate` and says why. **Decision:** A or B?

   **Resolved (2026-11-27, Andrej):** `ok`, A as implemented: it ships on the transfer framing, and the record's
   verdict becomes `Yes`. The `Not Representative` marker stays: adenine in buffer is still a model analyte, which
   is what the approximate fit records.

   **Notes for the AI:** on B, `suggestion` `No`, the marker, a CC line, and the folder removed.

   [^a1u]: **USE-1**: a dataset no decision fits is not added; the decision here is whether to trust a transferred calibration.

2. **Keep the whole axis with its gaps, or cut to the 355 bands every laboratory covered?**

   * **Problem:**
     - The laboratories' instruments cover different ranges, and the source leaves a band outside a laboratory's range empty.
     - 179 of the 3,512 rows (5.1%) have a gap, all of them in two laboratories: P15 misses 16.70% of its bands and P07 3.74%.
     - 355 of the 534 bands, from 517 to 1,579 cm-1, are complete for every row.
   * **Effect on the task:** with the gaps, the processing encodings return those spectra as missing, so a method that preprocesses will drop or impute 5% of the rows, and the two laboratories are the ones it loses. Cutting to 355 bands makes every row whole and throws away a third of the axis for all 15 laboratories, including the 1,700 to 1,999 cm-1 region.
   * **Experiments:** the counts above are from the source table; no model comparison was run.
   * **Consistency:** the spectrum rule keeps what the source publishes and treats cutting a range as a modelling choice[^a26]; it drops a fill at an edge position and sets an inner fill missing, which is neither case here, because these bands were never measured.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | The whole axis, gaps kept (implemented) | 534 bands, 179 rows with a gap | what the source published; the two laboratories keep their full spectra where they have them | preprocessing encodings return 5% of rows as missing |
     | B | Cut to the 355 complete bands | 517 to 1,579 cm-1, every row whole | every method can use every row | a third of the axis is dropped for all 15 laboratories because two could not reach it |
     | C | Keep the axis and drop the 179 rows | 3,333 rows, every row whole | both the axis and whole rows | P15 loses most of its spectra, so a laboratory group all but disappears |

   * **Recommendation:** A. The gaps are a property of the instruments the study set out to compare, and hiding them by cutting the axis or dropping the rows would remove the variation the task is about. **Decision:** A, B or C?

   **Resolved (2026-11-27, Andrej):** `ok`, A as implemented: the whole 534-band axis ships with its gaps, and the
   179 rows whose laboratory could not reach a band keep them empty.

   [^a26]: **CLEAN-26**: the spectrum ships as the source publishes it; cutting a range off is a modelling choice.

   **Notes for the AI:** on B, trim in `_clean` to the complete bands and say so in the notes and the Spectrum description; on C, drop the rows with any missing band and re-run the group counts.

3. **Rename the record, now that it is not the colloidal-gold cut?**

   * **Problem:**
     - The record is `raman_adenine_colloidal_gold`, screened as the 225-spectrum colloidal-gold file, the smallest of four.
     - The definition is the one dataset over all four substrates and 15 laboratories, which the record itself proposes.
     - The name now describes a quarter of the data and names a substrate that is one of four columns.
   * **Effect on the task:** none on the data. The name is what a reader sees first, and it is wrong.
   * **Experiments:** none.
   * **Consistency:** records have been renamed when the task changed; the cost is the claim, the `v2_path`, the folder and any reference to the old name.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the name (implemented) | the notes say it is historical | nothing to re-point | the name misdescribes the dataset |
     | B | Rename to `raman_adenine_interlaboratory` | record, folder, `v2_path`, claim and the sibling records' references | the name says what it is | touches the claims board and every reference |

   * **Recommendation:** B, and best done before anything is built on the name. **Decision:** A or B?

   **Resolved (2026-11-27, Andrej):** `change`, B: renamed to `raman_adenine_interlaboratory`. The record file, its
   `unique_name`, `name` and `v2_path`, the dataset folder, the class, the warehouse folder and the two sibling
   records that named it all moved; the claim was retaken under the new name. The raman-data id in the screening
   block stays as the benchmark spells it, since that is the name of the file there, not of this dataset.

   **Notes for the AI:** on B, rename the record file and its `unique_name`, the folder and the class, re-run `sync-notebooks`, release and re-take the claim under the new name, and update the sibling records that name it.

4. **The substrate says what the answer's range is, and most of the score is that, not the spectrum.**

   * **Problem:**
     - Each substrate was prepared with its own concentration series, so the substrate column fixes the range of the answer before a band is read: cAu runs from 0 to 0.90, cAg to 1.82, sAu to 4.50 and sAg to 9.00.
     - On the shipped splits the three bench columns alone reach R2 0.341, where the 534 bands alone reach 0.272 and the two together 0.456, against the mean predictor's -0.101.
     - Inside one substrate, with one laboratory held out at a time, the spectrum alone reaches R2 0.19 on sAg (10 laboratories, 4 of them negative), 0.11 on cAg (12, 4 negative) and 0.07 on sAu (6, 3 negative).
   * **Effect on the task:** as it stands the benchmark would rank methods mostly on how well they use a four-value category that stands in for the concentration range, which is the study's design and not something a laboratory holds about an unknown sample. It does not make the task invalid, but it does decide what the score means, and it is the strongest input by the leak probe's own count: `substrate` is the single feature chosen on 30 of 30 splits.
   * **Experiments:** LightGBM over 3 repeats of the 3 shipped grouped folds, as above; ridge diverges on the raw bands (R2 -19) and is not read. The dropped solution id was removed for the same kind of reason, one step closer to the target.
   * **Consistency:** a column that reaches the target through the study's design rather than through the use case is dropped or the task is re-framed; here the laboratory does know its substrate, which is why it was kept in the first place[^a4].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the substrate, the laser and the batch (implemented) | 537 inputs, R2 0.456 | a laboratory does know all three about its own bench before it measures | the score is mostly the series indicator, so the benchmark would rank methods on the study's design |
     | B | Drop the substrate and the laser, keep the spectrum and the batch | 535 inputs, R2 0.272 | the task becomes reading a concentration from a spectrum, which is what the use case asks | the model loses what a laboratory really knows, and the target still mixes four ranges |
     | C | Ship the sAg cut alone | 1,851 spectra, 10 laboratories, one series | one concentration range and one method, so the transfer question stands on its own | the thinnest version: R2 about 0.19 across held-out laboratories, negative on 4 of 10, and three substrates leave |

   * **Recommendation:** B. The use case is a laboratory reading an unknown sample, which the substrate does not bound, and the measured value of the task drops from 0.456 to 0.272 when that stand-in goes, which is the number worth knowing before issue 1 is decided. C is the cleanest question and the weakest dataset. **Decision:** A, B or C?

   **Resolved (2026-11-27, Andrej):** `change`, B: the substrate and the laser are dropped in `_clean`, and the
   substrate batch stays as the one bench column a laboratory holds that carries no concentration range. Re-run on
   the new definition, the probes give what the option promised: a random forest at RMSE 2.196 against the mean
   predictor's 2.794 on 30 of 30 splits, R2 0.281 across held-out laboratories where the whole set of inputs gave
   0.488, and no single band above the mean predictor. `dataset check` still gives 0 errors and the same two
   warnings.

   **Answer (AI, 2026-11-30):** your choice of B stands on the facts; the numbers that sized it do not. Every
   figure in this issue comes from models fitted to raw intensities, which run 34 times apart between benches.
   Re-measured on the same 30 splits with the representations the spectrum rule registers for this technique:

   | Model | RMSE per fold | R2 per fold | R2 out of fold |
   |---|---|---|---|
   | raw bands (this issue) | 2.264 | 0.272 | - |
   | a standard normal variate | 1.969 | 0.451 | - |
   | a Savitzky-Golay first derivative with that variate | 1.830 | 0.530 | 0.601 |

   The spectrum carries the task after all: R2 0.603 with each laboratory-and-method block centred, against 0.355
   for a predictor handed the block. What is left of this issue is the scale, which is issue 5.

   [^a4]: **LEAK-10** (Must) reaches a column that carries the target through the study's design and not only a copy of it; the solution id was dropped here for the same reason. The first draft cited LEAK-14, whose text is about a class from a separate assay and does not reach either mechanism.

   **Notes for the AI:** on B, add `substrate` and `laser` to the dropped columns with the reason, rewrite `task_summary.known` and `changes` and the input bullet of the notes, and re-run `dataset check` and the three probes. On C, filter `_clean` to the sAg rows, re-count the laboratories and the batches, and rewrite the question, the notes and the group definition.

5. **Does the target move onto the scale the source itself reports, and do the bench columns come back with it?**

   * **Problem:**
     - The study's criterion is the root mean square error of prediction, reported normalised by each method's calibration range so that methods covering different ranges can be compared; what ships is that error pooled and un-normalised over four ranges[^m5].
     - The pooled scale makes one method the task: sAg is 52.6% of the rows and 72.8% of the mean predictor's squared error, so a model can be at 162% of range on colloidal gold and barely move.
     - Which laboratory-and-method block a row is in is 0.355 of the target's variance out of fold, and on a range-normalised target the substrate explains 0.000 of its own share, which would let the substrate and the laser return as the bench facts a laboratory really holds[^m3].
   * **Effect on the task:** the target and the inputs both change, so the score stops mixing four working ranges and starts being the number the field compares methods on. The measured quantification does not change: it is already 0.603 inside the block.
   * **Experiments:** on the 30 shipped splits.

     | | R2 |
     |---|---|
     | an honestly preprocessed model, in total | 0.601 |
     | the same model, within the laboratory-and-method block | 0.603 |
     | a predictor handed the true block | 0.355 |
     | the substrate's series mean, against the concentration | 0.355 |
     | the substrate, against the concentration divided by its method's range | 0.000 |

   * **Consistency:** the records take a metric from the source where the source names one; the four Raman definitions of this round all ship the source's own score where it exists.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the target and the pooled scale (implemented) | the metric reason now names the source's criterion and says what ships departs from its scale | no task change; the quantification is already measured at 0.603 within block | the score is 73% one substrate, and it is not the number the source reports |
     | B | Target as the fraction of the method's calibration range, substrate and laser back as inputs | a re-target and a feature change | plain RMSE then is the source's own normalised criterion, and the series bound leaves the target | a task change; the four ranges are no longer readable as concentrations |
     | C | Keep the target and the inputs, ship substrate and laser as scoring columns and declare a range-normalised error | the metric reads them, no model ever sees them | the source's scale without changing the task | a custom metric in the shared library, with its own naming, reference implementation and tests; unmeasured |

   * **Recommendation:** B if the collection can take a re-targeted spectrum task, otherwise A with the gap named. C is the cleanest in principle and the most work. **Decision:** A, B or C?

   **Resolved (2026-12-01, Andrej):** `change`, B: the target is the concentration as a fraction of its
   substrate's calibration range, and the substrate and the laser are inputs again. The range is the top standard
   of that substrate's own series, read from the data and checked against the study's four (cAu 0.9, cAg 1.8,
   sAu 4.5, sAg 9.0 micromoles per litre); the target runs 0 to 1.011, since five unknowns per substrate were
   prepared off the standards' grid and one sits just above the top one. The metric's reason drops the departure
   clause: a plain root mean squared error on this target is the study's own reported criterion. The bound the
   drop of 2026-11-27 was meant to remove is gone at its root, which is why the two columns come back.

   **Notes for the AI:** on B, divide `conc` by the method's range in `_clean`, return `substrate` and `laser` to the inputs, rewrite `task_summary`, the metric to `Metric.source("rmse", original="RMSEP")` without the departure clause, and re-run the checks and probes. On C, declare the two columns as scoring columns and add the metric to the library first.

   [^m5]: **MET-5** (Should): a paper's metric is the source's where the paper names it as the criterion it ranks by; this study names RMSEP as its single acceptability criterion.
   [^m3]: **MET-3** (Must): the declared metric is on the scale the task means.

6. **What does a new laboratory arrive with: nothing, its own unlabelled spectra, or its own standards?**

   * **Problem:**
     - Of the 3,512 scored rows, 2,103 are a laboratory's own calibration standards and 234 are blanks, concentrations that bench prepared and knows; only 1,175 are the study's blind unknowns.
     - The study's own design calibrated each bench on its standards before predicting its unknowns, and a kit of standards shipped with the samples for that purpose.
     - The first review decided that a method study can be a task; what a new laboratory knows when it predicts was never put.
   * **Effect on the task:** under the shipped answer a bench starts cold and is scored on rows it would have had labels for. Letting its standards train and scoring only its unknowns is the study's situation; what it is worth under the preprocessing that carries this dataset was not measured, and it costs 1,175 scored rows instead of 3,512.
   * **Experiments:** two model classes, which are not comparable with each other.

     | Model class | measurement | R2 |
     |---|---|---|
     | raw bands | a bench calibrating itself, median | 0.614 |
     | raw bands | a model trained on all other laboratories, same rows, median | -0.248 |
     | preprocessed | the median held-out laboratory | 0.506 |
     | preprocessed | the study's blind unknowns alone | 0.527 |

   * **Unknown:** what a warm start is worth under the preprocessing that carries the dataset; the bench-against-transfer comparison re-run on the Savitzky-Golay first derivative would settle it[^s23].
   * **Consistency:** heart_disease scores every patient of a held-out hospital; the warm start would also return the within-laboratory proximity that makes the published benchmark numbers on this data untrustworthy.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | A cold start, every row scored (implemented) | as shipped | the strictest reading, and the one the transfer framing asks for | three in five scored rows are standards the bench knows |
     | B | The held-out laboratory's standards train, only its unknowns are scored | 1,175 scored rows | the study's own situation, and the decision a laboratory actually faces | a third of the rows are scored, and the task becomes easier |
     | C | `context` other than `none`: the laboratory's own spectra, unlabelled | a method may standardise on the new bench | what a spectroscopist does, and the one thing that makes a transferred calibration work | the exploits the protocol line closes come back in another form |

   * **Recommendation:** A as shipped, with the composition now written into the notes; B is the honest alternative if you want the task to be the study's. **Decision:** A, B or C?

   **Resolved (2026-12-01, Andrej):** `change`, B: a held-out laboratory arrives with the kit it was sent. Its
   234 blanks and its calibration standards are in the training side with their labels, and the score is its
   1,175 blind unknowns alone. A test fold now holds 320 to 450 scored rows and a training side 3,062 to 3,192;
   2,337 rows are never scored, which is exactly the standards and the blanks.

   What this costs, and what it turned out not to cost. Declared with the laboratory as the group, the design put
   a group on both sides of every fold, which the grouped check reports as an error. The key was the problem, not
   the split: the laboratory is too coarse a unit for what is actually held out. The group is now the prepared
   solution at a laboratory, `["labcode", "sample"]`, 225 of them over the 15 benches and the 15 solutions of the
   kit, each holding that solution's 6 to 21 measurements across substrates, lasers, batches and replicates.

   Under that key nothing crosses a fold: a laboratory's C5 standard is one group, wholly in training, and its X2
   unknown is another, wholly in test. Measured on the shipped folds, 0 of 30 have a group on both sides, every
   fold tests 25 groups, and the folds themselves did not move, so every number in this review still stands. Two
   findings go with the change: `splits_group_leakage` no longer fires, and neither does `groups_test_groups_few`,
   since 25 test groups clears its floor of 20. `splits_rows_never_tested` stays accepted, because the standards
   are never scored, which is the point.

   The finer key also states a guarantee the laboratory key only gave by accident: a repeat of the very same
   prepared liquid, measured on another substrate or in another batch, cannot sit on both sides.

   **Notes for the AI:** on B, `_make_splits` adds the held-out laboratory's C-rows to the training side and scores only its X-rows; the row counts, `task_summary` and the grouping definition follow. On C, change `context` and say in the protocol line what is allowed.

   [^s23]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is and what is known about a new group.

7. **Which bench facts stay as inputs beside the spectrum: the batch, the laser, both or neither?**

   * **Problem:**
     - `batch` is the only input beside the spectrum, and its description was wrong for 853 rows: on the colloidal substrates it is the colloid lot and it is the replicate, where `replica` is empty[^c3].
     - It carries nothing about the target: a batch-mean predictor scores R2 0.00006, and the column adds 0.005 of R2 over the bands alone.
     - The replicate letter was dropped for exactly the reason that applies to it on those rows: it names the repeat, not a property of the measurement[^c22].
   * **Effect on the task:** almost none either way. Dropping it leaves the spectrum as the only input, which is what the question says.
   * **Experiments:**

     | | value |
     |---|---|
     | normalised mutual information with the concentration's deciles | 3.8e-5 |
     | normalised mutual information with the substrate | 6.0e-5 |
     | bands alone, R2 | 0.223 |
     | bands with `batch`, R2 | 0.228 |
     | `batch` alone, R2 | -0.140 |

   * **Consistency:** the replicate letter is already dropped on this reasoning; other definitions keep a bench label only where it carries something.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `batch`, leave the laser out (implemented) | 535 inputs | a laboratory does know its batch, and keeping it costs nothing | an input that means two different things, and the laser is out on a reason that does not hold of it |
     | B | Drop `batch` too | the spectrum is the only input | one meaning; what is known becomes exactly the spectrum | loses two facts the bench holds |
     | C | Keep `batch` and return the laser | 536 inputs | both bench facts a laboratory holds that carry no concentration range | the laser left by your decision of 2026-11-27; returning it reopens that |
     | D | Keep the laser, drop `batch` | 535 inputs | the one bench fact with a single meaning | `batch` is what the laboratory actually records |

   * **Recommendation:** B, because on the colloidal rows the column is the replicate letter we already dropped for naming the repeat, not because it scores little. A is defensible and its text is now correct. **Decision:** A, B, C or D?

   **Resolved (2026-12-01, Andrej):** `change`, B: `batch` is dropped, for what it is rather than for what it
   scores. On the colloidal rows, where `replica` is empty, it is the replicate letter under another name, and
   that letter was already dropped for naming the repeat.

   What is known beside the spectrum is not "nothing", as this option's wording assumed, because issue 5 was
   decided the same day and returns the substrate and the laser. The inputs are the 534 bands, the substrate and
   the laser: the two facts a laboratory holds about its own bench, on a target scale where neither bounds the
   answer.

   **Notes for the AI:** on B, add `batch` to the dropped columns, remove it from `_feature_types` and the grouping's text, rewrite `task_summary.known` and `row`, and re-run the checks and probes. On C or D, take the laser out of `SERIES_BOUNDING` and correct the reason in the notes and in `task_summary.known`: the substrate carries the series, the laser rides along with it. On A, correct that reason in the definition anyway.

   [^c22]: **CLEAN-22** (Must): a column leaves for what it is, never for what it scores.
   [^c3]: **CLEAN-3** (Should): an identifier that carries no meaning is dropped; one that carries meaning stays.

**Review panel:** ship after changes (mediator), with no change to the target, the features, the rows or the split.
Claims: 24 tested, 14 hold, 9 refuted and all fixed here, 1 untested. Blind review: would not benchmark it as it was
measured; its concern, the concentration series, is answered by the re-measurement. Task gamer: six exploits, three
of them reachable from the shipped frame, all one class and all closed by the protocol line. Agreed: the split, the
drops, the deduplication, the source reading. Disputed and sent to you: the target's scale (issue 5), what a new
laboratory arrives with (issue 6), `batch` (issue 7).

<details><summary>Mediator</summary>

Verdict: ship after changes. The curator's decision of 2026-11-27 stands and is not overturned; issue 4's choice
stands on the facts, but the evidence that sized it is superseded, which is why issue 5 exists.

Settled against the critic: the score is not series recognition. With the representations the spectrum rule
registers for this technique, within-block R2 is 0.603 against the critic's derived floor of 0.280 and the blind
reviewer's -0.006; a predictor handed the true block reaches 0.355. The per-method negatives, "7 of 15 laboratories
negative" and "worse than its own method's mean in 4 of 6" are properties of the raw-band model class: under the
preprocessed model no laboratory of the 15 is negative and the three solid-substrate methods reach 0.438 to 0.535.

Settled against the critic: the 225 rows of the three calibration curves the study rejected stay. What the study
rejected was the fitted per-bench calibration, not the measurements, and its own count of analysed spectra still
holds all 3,516; removing rows by how badly a linear calibration fitted that bench would select the hardest benches
out of the task. The two cuts it rejected as data, P10's cAg@532 and cAu@785 for traces of parafilm, are already
absent.

Settled for the critic: the Value section had to be re-measured before it could be read as settled, because a probe
flag is a question to check against the benchmark's own methods and neither the first review nor issue 4 did that.

Made now: the protocol line; the dedup key named positively with a check that repeated spectra agree on the
concentration; the metric declared as the source's RMSEP with its scale named; the two check warnings accepted; the
Value section rewritten with the model class on every number; the scored population written down; seven factual
corrections; the time basis extended to the colloid lots.

</details>

<details><summary>Advocate</summary>

Argued to ship as defined with text fixes. Its decisive point, which the mediator accepted and the panel's own
measurement then confirmed: the exploits that carry the large numbers all assume the substrate, which the frame does
not ship, and the comparison that made the task look like series recognition was against an untuned model on raw
bands. On one scorer over the same 30 splits: that model 2.311, a predictor handed the true block 2.180, a standard
normal variate 1.951, a Savitzky-Golay first derivative with that variate 1.849 - so the strongest form of the
shortcut loses to an honest spectral model by 0.33 of RMSE. It conceded that 36% of the pooled variance is the
designed series, that the Value paragraph was misleading, and that the re-target is a real remedy, but held that it
is a task change for the curator rather than a precondition.

</details>

<details><summary>Critic</summary>

Argued to ship only changed, with the target's scale and the protocol line settled first. After the advocate's
brief it withdrew its central charge: splitting the target into the block mean and the deviation inside the block,
the series is 0.3914 of the variance and quantification the other 0.6086, and every total score implies a floor on
within-block skill - which for the best honest model is at least 0.280. "The score is series recognition" is false
of that model, and the per-method negatives and the negative laboratories are properties of the raw-band class. What
it kept: the record's own headline model carries no within-block signal, the kit-only exploit is half the band in
which methods can differ by quantification, and the re-target settles a metric Must in the same edit, so it should
go back to the curator. It also asked for the 225 rows of the study's rejected calibration curves to be dropped,
which the mediator settled against.

</details>

<details><summary>Claim audit</summary>

24 claims tested against the data, both Zenodo files and the paper. Holds: the four substrate ladders; 179 of 3,512
rows with an uncovered band and 355 complete bands; the four duplicate spectra, which are four byte-identical file
pairs in the source archive; `method` equals `substrate`@`laser` on every row; blanks always 0; `batch` carries no
target (batch-mean R2 0.00006); every probe number in the first review reproduces exactly.

Refuted: the metric reason (the paper reports RMSEP, SEP and BIAS and names RMSEP as its single acceptability
criterion, so the origin is the source's, not a fallback); "centrally prepared solution, the same concentration in
every laboratory" (each participant prepared its own from a shipped kit; the lookup key is the substrate and the
solution together, 0 of 60 pairs ambiguous, and the solution alone explains 50.6% of the target's variance); the
absent `accepted_check_warnings`; the exclusion-defined dedup key, which with a lineage column dropped 0 rows
instead of 4 and disabled three raw-state probes; pre-deduplication gap figures; "almost all in two laboratories",
where it is all; a priority that was never applied; a stale line calling issue 1 open; `collection_period: Unknown`
against the paper's July to October 2018.

Its own attacks that failed: across held-out laboratories a tree model reads the substrate from the bands at 57.7%
against a 52.7% majority, and predicting from the recovered substrate's mean scores -0.128, worse than the mean;
snapping predictions to the 43 training levels changes nothing.

</details>

<details><summary>Column audit</summary>

One row per column, with the dropped ones. `batch` is not simply the substrate batch: for the 853 shipped colloidal rows it
is the colloid lot and it is the replicate, where `replica` is empty. It carries nothing (normalised mutual
information with the concentration's deciles 3.8e-5, +0.005 of R2 over the bands alone, -0.140 alone). The reason
given for dropping `laser` is false of `laser`: within a substrate both lasers run the same range, so the substrate
carries the series and the laser rides along. The substrate drop is vindicated on its own measurements: substrate
from the bands 0.564 against a 0.526 majority, the true substrate's series mean +0.355, guess-then-mean -0.196.
The Zenodo record holds a second file, `Dataset.zip`, the same spectra on each instrument's native axis, and the CSV
is the study's own common grid, faithful to 0.1-2% against an interpolation of it. The target's unit is in the
study's supporting information. The spectrum block ships as 354 integer and 180 float columns, split by where the
gaps fall.

</details>

<details><summary>Split audit</summary>

Verdict: right with notes. The tree walk is correct and the mechanics are clean: 30 splits, 30 distinct training
sides, 30 distinct test-laboratory sets, each laboratory tested exactly ten times. The dependence ladder on one
model: random rows 0.778, replicate sets held out 0.745, whole prepared solutions 0.612, whole laboratories 0.339.
What the departure from the source's design costs, measured: a bench calibrating itself reaches median R2 0.614
against a transferred model's -0.248 on the same rows, the bench winning in 34 of 39 cells (on raw bands; the
preprocessed model reaches 0.506 at the median laboratory). The colloid lot behind `batch` spans the split but is
not a leak: it carries no target and a model cannot name a held-out laboratory's batch. Hidden groups: none;
`leak_probes` 0% exact copies, 1-NN -0.097, best single band -0.196, missing-value indicators -0.007.

</details>

<details><summary>Domain practitioner</summary>

Fit approximate, agreed, but on a different reason: the study's question is whether a method is reproducible when
each bench builds its own calibration, and nobody transfers a bare calibration between benches, which is why a
calibration kit shipped with the samples. What survives as a real decision is the global-calibration question.
Measured: 2,103 of the scored rows are a bench's own standards and 234 are blanks, against 1,175 blind unknowns;
raw transfer lands at 36.0% of range, and a local recalibration on the bench's own standards at 24.5%. It would not
use the model as shipped and would use the range-normalised error the paper reports.

</details>

<details><summary>Blind review (no notes, no rules, the data and its public sources only)</summary>

Would not benchmark it as prepared: with a scale-normalised model the measurement method is recoverable from the
spectrum at 91.8%, and a shortcut that classifies the method and predicts its training mean reaches R2 0.321
against the model it compared with, 0.351, whose within-method R2 is -0.006. Split per method it found real
transferable signal, 0.295 to 0.608, which the panel's own measurement confirms (0.438 to 0.535 within block on the
three solid substrates). It also found that the published benchmark's scores on this data are almost certainly
leaked: it splits randomly where 95.1% of spectra have their nearest neighbour inside their own laboratory.

</details>

<details><summary>Task gamer (the participant's kit and the web only)</summary>

Six exploits, measured against the best honest model it could fit (a Savitzky-Golay first derivative with a
standard normal variate, RMSE 1.849 on the 30 shipped splits). Three need the substrate, which the frame does not
ship. Three are reachable: recovering the laboratory-and-method blocks from the shipped frame alone and ranking
inside them, 1.658 and better on 29 of 30 splits; scaling each block's columns over the training and test rows
together, 1.704; averaging a prediction over the repeats of one solution, 1.724. The mechanism: a held-out
laboratory's rows are its whole designed series, so a model can rank a spectrum inside its block instead of reading
a concentration. Attacks that found nothing: formats, row order, `batch`, copies across the split, snapping to the
target grid, rank-matching to the training distribution, per-laboratory transforms.

</details>

<details><summary>Precedent check</summary>

All six decisions of 2026-11-27 are consistent with precedent: reading the study's own deposit, holding out whole
laboratories although the source calibrated each bench on itself (the leaf decides, beside heart_disease), dropping
bench settings tied to the label by the design (raman_mlrod's excluded integration time is the direct precedent),
keeping the whole axis, accepting five test laboratories, and the rename. Two departures attached to them were not:
the warnings were not recorded where every sibling records them, and the footnotes cited a rule whose text does not
reach the mechanism. It also measured that the gap pattern marks the laser in one laboratory and the substrate in
another, which the leak probe then showed carries nothing (-0.007).

</details>

<details><summary>Claim audit: the raw-state probes the duplicate fix unblocked</summary>

Probe 19: `_clean` removes 4 of 3,516 rows, none unlabelled. Probe 20, each dropped raw column alone against the
target: the solution 0.5005, the substrate 0.354, the method string 0.354, the replicate letter 0.2251, the
blank/calibration/test label 0.0903, the laser 0.0291. The replicate letter scores as high as it does because it is
empty for every colloidal row, so it marks the substrate family and through it the range - the same mechanism as
the substrate, and the reason to keep it out. Probe 21: no raw row shares its inputs with another. Probe 10 flags
the raw file's row order (lag-1 autocorrelation 0.950), which is the study's own block order; the shipped frame is
not in that order and the task gamer found nothing in it.

</details>
