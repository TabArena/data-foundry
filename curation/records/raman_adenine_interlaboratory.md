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
laboratories held out. `dataset check` gives 0 errors and 0 warnings, with two accepted (`splits_rows_never_tested`, since the
standards are never scored, and `dataset_spectrum`). Issues 1 to 7 are settled, the last three on 2026-12-01; the
second round of 2026-12-11 opens issues 8 to 10.
Validity: SPLIT-1 holds. SPLIT-36 is in question: the leaf named, L-PLACE.groups, holds a laboratory out with all its
rows, and the warm start of issue 6 does not (issue 8). SPLIT-23 is triggered: the source scores one prediction per
prepared solution and the definition scores each spectrum, and the literal `sample` column ships as half of the group
key, which with the substrate is an exact lookup of the target (issue 9). PROV-8: the copy is the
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
where on the old task they spread +0.128. Once a bench's own standards train, the other laboratories add nothing: a model on the
held-out bench's own rows alone scores R2 0.477 against 0.480 pooled. So the task measures in-house calibration with
pooled data beside it (issue 8), and the cost recorded for holding a laboratory out comes from holding the solution
out (issue 10 row 5). The headline
falls from the panel's 0.601 to 0.489 for the same reason the task got better: on the old target a model was paid
for knowing which substrate's series a row sat in, worth R2 0.355 on its own, and on the normalised target that is
worth 0.000, so what is left to explain is the concentration inside a range. The bands the single-feature probe
picks are the adenine ring breathing region, 730 to 739 cm-1, on 27 of 30 splits; no test row has an exact copy in
its training side on any split, and a nearest-neighbour lookup reaches R2 0.011 overall. The ridge ladder, the
per-laboratory figures and the group-probe artifact recorded here on 2026-12-01 do not reproduce on today's task;
issue 10 rows 4 and 6 replace them.
Quality: the spectrum ships as published and is declared, state `raw`; 179 of 3,512 rows have bands their laboratory
did not reach, all in two laboratories (issue 2, settled). Per method on today's target the old finding has reversed:
cAu@785 (0.781) and cAg@785 (0.639) are the best, sAu@785 (0.340) the worst (issue 10 row 6). All six stay.
Weighed: source + (paper, Zenodo with the full metadata), use case - (in-house calibration of a model analyte,
issue 8), gap 0, shape + (3,512 spectra, 15 groups), risk - (a model analyte).
For the curator: issue 8 (ship as in-house calibration and under which split leaf, or retire), issue 9 (one
prediction per prepared solution, on an opaque key), issue 10 (the agreed corrections).

**Main points:** Andrej settled issues 1 to 7, the last three on 2026-12-01 (the study's scale, its warm start, its
inputs). Second round (2026-12-11, for Lennart): issues 8 to 10 (ship as in-house calibration and under which split
leaf, or retire; one prediction per prepared solution on an opaque key; the agreed corrections).

**Record judgment:** the record is valid; it was renamed from the colloidal-gold cut (issue 3). It was screened as the smallest of four substrate cuts
(225 spectra) and says the other three are aliases of it; this definition is the one dataset over all four that the
record itself proposes, built from the study's table rather than the benchmark's files, which carry only the
concentration. Priority rises from 2 to 3: the shape factor turns plus (3,512 spectra over 15 laboratory groups).

**Issues for Andrej and Lennart:**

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

   What is held out, and so what the group is. The unit a fold withholds is a prepared solution, not a
   laboratory: a bench's standards train while its unknowns are scored, so the laboratory is the wrong grain. The
   group is `["labcode", "sample"]`, one solution at one laboratory, 225 of them over the 15 benches and the kit's
   15 solutions, each holding that solution's 6 to 21 measurements across substrates, lasers, batches and
   replicates. It also keeps a repeat of the very same prepared liquid, measured on another substrate or in
   another batch, off both sides.

   Measured on the shipped folds: 0 of 30 have a group on both sides, and every fold tests 25 groups.
   `splits_rows_never_tested` is accepted, because the standards are never scored, which is the design.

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

8. **Ship as a bench calibrating itself on its kit, under which split leaf, or retire?**

   * **Problem:**
     - Issue 1 shipped this dataset on the transfer framing (a calibration carried to a bench it has never seen), but issue 6 B then put each held-out laboratory's own blanks and calibration standards into training, a warm start: the new bench arrives with labelled rows of its own.
     - Under that warm start the other ten laboratories add nothing: a model fitted on the held-out bench's own rows alone scores R2 0.477 on its blind unknowns against 0.480 for the shipped model that also has every other bench, so the score measures the in-house calibration of a model analyte.
     - Decide whether that reading earns a slot, and if so which split leaf records the warm start, or whether the dataset retires[^i8u1].
   * **Reopens:** issue 1, settled by Andrej on 2026-11-27 as option A (ship on the transfer framing, fit `approximate`, `Not Representative` kept). It also weakens the reason the definition gives for issue 6 B (Andrej, 2026-12-01): the rows it chose stand, but "it is also the question the study asked, since the training side still holds every other bench" does not hold on the measurements.
   * **Background:**
     - A cold start holds a laboratory out with all its rows, so the model has never seen that bench. A warm start trains on the held-out bench's own labelled rows and scores only its blind unknowns. "Own rows only" is a model fitted on nothing but the held-out bench's own blanks and standards (about 140 to 250 rows per laboratory), as each participant of the study did.
     - The study sent every participant a kit from which it prepared its blanks, nine standards and five blind unknowns, and each bench fitted its own straight line on the 715-750 cm-1 band before predicting its unknowns. The warm start mirrors that design; a cold start departs from the kit and, on the raw bands, scores near the mean, though one preprocessed model still reaches R2 0.297 there (table below)[^i8s23].
     - The split leaf names the branch of the split tree a definition takes. Today's, L-PLACE.groups, holds a laboratory out with all its rows, which the warm start does not. The split auditor's walk from the study's situation (a new prepared solution at a bench that has calibrated) reaches L-EXP.item instead, which holds whole items out; its item is the solution at a laboratory, with the time basis `Timeless`. The tree's table of definitions that ship another split lists none today[^i8s36].
     - A sub-point, not an option: the laboratory's identity (`labcode`) as an input beside the spectrum. A bench knows who it is, and it adds R2 0.029 per spectrum (better on 26 of 30 splits) but only 0.002 of RMSE per solution. It is a coarsening of the group key, which the rule on group columns keeps out of the inputs, so it needs an amendment of that rule first, and nobody recommends it[^i8l33].
   * **Effect on the task:** under A, B and C the score is the same; what changes is what the benchmark says it measures. Read as a bench with its kit, it compares a model pooled from other benches plus the bench's own standards with the bench's own line, and it separates methods that can use a bench's kit inside pooled data from methods that cannot (a ridge fitted per bench beats the pooled LightGBM on 9 of 9 splits). Under D the dataset leaves the collection.
   * **Experiments:** untuned LightGBM on the raw bands with the substrate and the laser unless a row says otherwise, scored on the 1,175 blind unknowns of the 30 shipped splits (9 where a row says so); R2, higher is better.

     | Training side | Recorded | Second round | Source |
     |---|---|---|---|
     | Warm start as shipped: the other laboratories and the bench's own rows | 0.489 (probe, 2026-12-01) | 0.480 to 0.487 | devil's advocate, claim auditor, precedent checker |
     | The bench's own rows only | not measured (issue 6's open unknown) | 0.477, better than pooled on 11 of 30 | devil's advocate |
     | Warm start, a standard normal variate and a Savitzky-Golay first derivative | not measured | 0.581 | devil's advocate |
     | The bench's own rows only, the same preprocessing | not measured | 0.580, better on 17 of 30 | devil's advocate |
     | The bench's own rows only, PLS per laboratory and method | not measured | 0.540, better on 20 of 30 | devil's advocate |
     | The bench's own rows only, ridge per laboratory and method, 9 splits | not measured | 0.577 against 0.483, better on 9 of 9 | split auditor |
     | Cold start: the bench's own rows removed | -0.248 at the median laboratory (issue 6, raw bands) | 0.004 (9 splits), 0.060, 0.068, 0.069 (worse on 30 of 30) | split auditor, claim auditor, precedent checker, devil's advocate |
     | Cold start, a standard normal variate and a Savitzky-Golay first derivative | not measured | 0.297 (LightGBM); ridge -0.106 (9 splits) | devil's advocate, split auditor |
     | Grouped by solution with no laboratory held out, 9 splits | "holding a laboratory out costs 0.163" | 0.434 against 0.483 shipped | split auditor |
     | Warm start with `labcode` as an input | not measured | 0.509 (+0.029), better on 26 of 30 | precedent checker |

     - Against the field, RMSE per spectrum on the same scored rows (lower is better; domain practitioner, 30 splits). Per solution, the pooled model's error is 21.4% of the calibration range against the study's Table 3 at 22.1% pooled (devil's advocate)[^i8tp11].

     | Model | RMSE per spectrum |
     |---|---|
     | Pooled LightGBM, warm start | 0.221 |
     | The study's own straight line per bench, 715-750 cm-1 band area | 0.274 |
     | The same line after a standard normal variate | 0.241 |
     | The same line after a standard normal variate, the split auditor's reproduction (9 splits) | 0.215, against 0.222 for the pooled model; better on 8 of 9 |
     | The study's line on the band area, the precedent checker's reproduction | 0.293 |

   * **Unknown:** whether the pooled model beats the study's own line; the three reproductions differ in baseline and in splits (9 against 30), and one run of each on the 30 shipped splits would settle it.

   * **Consistency:**
     - Every definition under L-PLACE.groups (heart_disease, gossis_icu_hospital_mortality, early_learning_predictors, international_stroke_trial_outcome, gusto_i_mi_mortality, economic_well_being_prediction_challenge, gse40279_methylation_age) holds whole groups out. The nearest warm start is home_credit_default_risk (Andrej, 2026-11-11), where a tested client's earlier applications train and are never scored, under another leaf.
     - credit_approval ships with `Not Representative`; every retirement that carries that marker had a second ground (early_stage_diabetes and nba on the use case, pennsylvania_oak_hickory `Too Small`, sepsis_survival `Trivial`), and none applies here.
   * **Panel:** the claim auditor, the split auditor, the precedent checker and the domain practitioner each found that the texts describe a cold start while the split is warm. The advocate argues to ship: signal on every split, an error in line with the study's own, and a per-bench ridge beating the pooled model, which leaves methods room to differ. The critic and the devil's advocate argue that without the transfer reading the screening's objection (a model analyte nobody acts on) comes back, and that you should decide it rather than re-confirm it. On the leaf, the split auditor recommends B and the mediator C.
   * **Reflection:** evidence was missing. Issue 6 named its own unknown (what a warm start is worth) and was decided before anyone measured it, and the re-measurement of 2026-12-01 compared the warm start with a random split rather than with the bench's own rows alone. No rule asks what the other groups add once a warm start is chosen[^i8gap].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | As decided, the transfer framing (implemented) | leaf L-PLACE.groups, time basis `UnseenGroup`, use case and fit reason about a calibration carried to a new bench | no change | the use case, the fit reason and the leaf describe a task the score does not measure |
     | B | Ship as a bench with its kit, leaf L-EXP.item | use case and fit reason rewritten as in-house calibration with pooled data beside it; leaf L-EXP.item, time basis `Timeless`; folds still drawn over laboratories, said in the split comment | the leaf the tree gives for a new solution at a calibrated bench; its item is already the group key | folds drawn over laboratories still depart from the item leaf's random draw of items |
     | C | Ship as a bench with its kit, keep L-PLACE.groups | the same texts; the warm start recorded as the first row of the split tree's table of definitions that ship another split, with the kit as the reason | describes the folds over laboratories as they are; home_credit_default_risk is the nearest precedent | the first warm start under a place leaf |
     | D | Retire, `No Good Target / Scientific Discovery` | `suggestion` `No`, the folder removed | the strict reading of the screening: "nobody acts on an adenine concentration" | discards the collection's only interlaboratory design, which has signal on 100% of the splits |

   * **Recommendation:** C, shipping: the use case is rewritten as in-house calibration with the pooled data beside it, the fit stays `approximate`, and the departure from the leaf is recorded where a reviewer looks for one. C over B because the folds are drawn over laboratories, which a place leaf describes and the item leaf's random draw of solutions does not. No experiment settles this; the call is whether "a pooled model plus my own standards against my own line" is a decision worth a slot. **Decision:** A, B, C or D?

   **Notes for the AI:**
   - Under A, B and C, issue 10's row 1 corrects the four sentences that are false whatever is chosen here (`question`, `known`, the `time_basis` text, curation bullet 4); this issue decides `split_leaf`, the time basis's tag, `task_summary.use_case` and `fit_reason`.
   - B and C, in `dataset.py`: `use_case` becomes "A laboratory that quantifies an analyte by surface-enhanced Raman spectroscopy calibrates on standards it prepared from a shared kit. The question is whether a model pooled from other benches' spectra, plus its own standards, reads its unknowns better than its own straight line on the 715-750 cm-1 band." followed by the study quote as now; `fit_reason` becomes "Adenine in buffer is a model analyte, so nobody acts on the number itself. What the task scores is a bench calibrating itself with other benches' data beside it: a model fitted on the bench's own rows alone reaches R2 0.477 against 0.480 pooled (untuned LightGBM on the 30 shipped splits, 2026-12-11), so carrying a calibration to a new bench is not what it tests. The task is the study's own situation: a bench calibrates on the standards it was sent and is scored on the 1,175 blind unknowns, as the participants were."
   - B only: `split_leaf = "L-EXP.item"`; `time_basis = TimeBasis("Timeless", ...)` with the text "the concentration of a prepared solution does not change and no row carries a date. The use case is a new solution at a bench that has calibrated on its own standards; the folds are drawn over laboratories, five per fold, rather than over the solutions at random, so that a fold scores whole benches' unknowns together." plus the colloid-lot sentences as now; `splits_comment` names the departure from the leaf's random items.
   - C only: keep `split_leaf` and `UnseenGroup`; the `time_basis` text as issue 10 row 1 gives it. In `.claude/skills/knowledge-curation/references/split_tree.md`, "Definitions that ship another split": replace "None does at present." and add `| raman_adenine_interlaboratory | L-PLACE.groups | whole laboratories out, their blanks and standards in training, their blind unknowns scored (a warm start) | Lennart | <date of the decision> | the study sent every bench a calibration kit, so a new bench always holds labelled standards (SPLIT-23, USE-10); a cold start scores at the mean (untuned LightGBM R2 0.004 to 0.068) |`.
   - B and C: re-run `dataset check` and the three probes, let the check regenerate the README, add a CC line in `## Comments` through the store API and a dated entry in the working copy's `CHANGELOG.md`.
   - D: through the store API `suggestion` `No` and the marker `No Good Target / Scientific Discovery` added (`Not Representative` stays), a CC line; remove the folder, clear `v2_path`, a `CHANGELOG.md` entry. Issues 9 and 10 then change only the record's text.
   - `labcode` as an input is no option: it would need an amendment of LEAK-33 for a bench's own identity under a warm start, drafted for the curator only if Lennart asks for it.

   [^i8u1]: **USE-1** (Must): a use case is an actor, a moment and a decision; issue 1 named the decision "whether to trust a transferred calibration". The screening's objection: "nobody acts on an adenine concentration", and the paper calls the choice of adenine "exclusively practical".
   [^i8s23]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is and what is known about a new group when predicting. **USE-10** (Must): decide from the use case whether the entity the model predicts for is new or known, before choosing the split. **SPLIT-28** (Must): a regression task whose models all score below the mean on unseen groups has no signal across groups; then the use case has to allow known groups, or the dataset goes.
   [^i8s36]: **SPLIT-36** (Should): the split is decided by walking the tree in split_tree.md from the record's collection type, and the leaf gives the split and its tag. split_tree.md: L-PLACE.groups "Whole places or groups held out with all their units and occasions"; L-EXP.item "Whole items held out with all their rows"; the table "Definitions that ship another split": "None does at present."
   [^i8l33]: **LEAK-33** (Must): a group id column is split metadata, never a feature; a column that is a deterministic function of the group key is treated as the key and left out as well (gse40279_methylation_age).
   [^i8tp11]: **TP-11** (Must): check the score against what the field reports for the same question at the same prediction point.
   [^i8gap]: The mediator's proposed addition near SPLIT-23 and USE-10, a point across datasets and not yet a rule: under a warm start, measure the group's own rows alone against the pooled model; when the other groups add nothing, the framing says the task is a per-group one.

9. **Score one prediction per prepared solution, and ship the group key as an opaque id?**

   * **Problem:**
     - The study scores one error per laboratory, method and blind unknown (its Table 3 counts 35 accepted calibration curves times 5 unknowns), while the definition scores each of a solution's 3 or 9 spectra on its own and calls averaging them an exploit[^i9s23].
     - The second half of today's group key, the literal `sample` column (C0 to C9, X1 to X5), ships in the data, and with the substrate it reproduces every target exactly (R2 1.000 on 30 of 30 splits), kept out of the inputs by the container, which drops a group column, but not by TabArena's `default` pipeline, which still reads a group id as a feature.
     - Decide what one scored prediction is and what the group key ships as.
   * **Reopens:** the prediction unit `row`, in the definition since its first build and never argued in an issue; and the group key `["labcode", "sample"]` set with issue 6 B (Andrej, 2026-12-01), whose grain (a solution at a laboratory) stands while its literal `sample` column falls.
   * **Background:**
     - The unit is what one prediction is made and scored for: here one prepared solution measured with one method (a substrate and a laser) at one laboratory, which holds 3 spectra on the colloids (one per colloid lot) and 9 on the chips (three spots on each of three chips). The task has 585 such units, 195 of them scored.
     - Every laboratory prepared the same five blind unknowns from the shipped kit, so `X3` on sAg at a held-out bench has the same concentration as `X3` on sAg at the ten benches in training; that is why the code plus the substrate gives the answer.
     - An opaque id is a code such as `u017` that names a unit inside this dataset and means nothing across laboratories, so it cannot be looked up to a concentration the way `sample` can. Group plus mean keeps one row per spectrum for training, averages the model's predictions over a unit's spectra, and scores that mean once.
     - The source: Table 1 says "N is the number of samples in the TEST set", and Table 3's N is 25, 35, 25, 35, 30 and 25 over the six methods. The screening read the paper through a page summary and never saw it.
     - Today's key changes no fold, since the folds are drawn over laboratories. What it does is keep the inner validation warm like the outer split (R2 0.455 on the inner validation; with the laboratory alone as the key it would be a cold start, which scores 0.069 on the outer split). Its text "one group is one solution" is false: 195 of its 225 groups span substrates, and 182 hold more than one concentration[^i9l33].
     - TabArena scores every task per row until its harness item "Scoring at the prediction unit" lands, and under its `default` pipeline a group id is still a feature (harness item "Model inputs"). fraud_detection_in_electricity_and_gas_consumption_1m already ships group plus mean on that understanding.
   * **Effect on the task:** scoring per spectrum charges a model for replicate noise a laboratory averages out, and weights the chips three times as much as the colloids. In the domain practitioner's four models the ranking is the same under both units, so the gaps change size, not order. Under TabArena's `default` pipeline the literal `sample` column is an input today, so there a model can read the answer (the blind reviewer's LightGBM reached R2 0.981 with it, 0.547 without).
   * **Experiments:**
     - Per spectrum against per unit, untuned LightGBM on the 30 shipped splits, 1,175 blind unknowns; R2, higher is better.

     | Measure | Recorded | Second round | Source |
     |---|---|---|---|
     | R2 per spectrum | 0.489 | 0.480 to 0.487 | devil's advocate, claim auditor |
     | R2 per unit, the mean over a solution's spectra | not measured | 0.618 to 0.628 | claim auditor, devil's advocate |
     | Chips' share of the scored rows, and of the scored units | not measured | about 75%, and 100 of 195 | domain practitioner |
     | Lookup of (substrate, `sample`) from the training side | `sample` "explains 50.6% of the target's variance" (raw concentration) | R2 1.000 on 30 of 30; 99.88% of today's target's variance | column auditor, claim auditor, devil's advocate |
     | LightGBM with `sample` as an input, on the blind reviewer's own grouped split | not measured | 0.981, against 0.547 without it | blind reviewer |

     - RMSE per spectrum and per unit, lower is better (domain practitioner, 30 splits). The lead of the pooled model over the study's own line shrinks from 0.053 to 0.023 when scored per unit.

     | Model | Per spectrum | Per unit |
     |---|---|---|
     | Pooled LightGBM | 0.2206 | 0.1845 |
     | Pooled LightGBM with `labcode` | 0.2144 | 0.1824 |
     | The study's own straight line per bench, 715-750 cm-1 band area | 0.2739 | 0.2073 |
     | The same line after a standard normal variate | 0.2411 | 0.1995 |
     | Training mean | 0.3127 | 0.3142 |

     - The mediator's build check on scratch copies of the definition: option D, and the key spelled with the source's columns, against today's. On D, `task.score` of a noisy oracle gives 0.0938, the same as a per-unit RMSE computed by hand and against 0.1995 per row; the dummy scores 0.3142.

     | Variant | `dataset check` | Folds | Model inputs | Scored groups per test fold | Inner validation, first fold |
     |---|---|---|---|---|---|
     | Today (A) | 0 errors, 0 warnings, 2 accepted | as shipped | 536 | 25 | 41 groups, 14 laboratories on both sides |
     | D: opaque unit id, group plus mean | 0 errors, 1 warning (10 x 3 where the protocol asks 20 x 3) | identical on 30 of 30 | 536 | 55 to 75 | 105 groups, 15 laboratories on both sides |
     | Key on (laboratory, substrate, laser, `sample`) | as D | identical | 534: the substrate and the laser drop out | 55 to 75 | 101 groups |

   * **Consistency:** fraud_detection_in_electricity_and_gas_consumption_1m ships group plus mean on the same schema. pancreatic_cancer_mouse_detection counts each mouse once by a weight while each serum sample is read on its own; this case is set apart by its facts, since the spectra are technical replicates of one prepared solution and the source counts one error per solution[^i9m17]. This is the only grouped definition whose group key is finer than its fold key; D keeps that, with an opaque unit. Options A to C keep scoring each spectrum where the source scores one prediction per solution; the rule behind that allows no exception, so choosing one needs the fact that sets this case apart or an amendment of the rule[^i9s23].
   * **Panel:** the claim auditor, the domain practitioner and the blind reviewer found the unit and the lookup independently; the devil's advocate rated the unit `row` and the literal `sample` as fallen; the critic first offered a weight per unit as the milder fix, the advocate answered that the weight rule's own text says a weight never changes what one prediction is, and the critic conceded; the mediator ran the build check above.
   * **Reflection:** a question nobody asked: Table 3's N settles the unit in one line, and the screening never read the table. The rule on group columns misled as well, since it assumes a group id carries nothing across groups, and after the key changed on 2026-12-01 nobody re-read which checks had gone quiet.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Per spectrum, key `["labcode", "sample"]` (implemented) | as shipped | no change | scores a unit the source does not; the exact lookup sits in the data |
     | B | Per spectrum, an opaque (laboratory, solution) id in place of `sample` | `sample` dropped; same folds and inner validation | removes the lookup | still scores per spectrum, against the source's unit |
     | C | Per spectrum, a weight per unit on an opaque (laboratory, substrate, laser, solution) id | each unit gets one vote in the score; `sample` dropped | removes the lookup; pancreatic_cancer_mouse_detection is the precedent | by the weight rule's own text it does not change what one prediction is |
     | D | One prediction per unit, the mean of its spectra, on an opaque (laboratory, substrate, laser, solution) id | `sample` dropped; 20 repeats of 3 folds; averaging leaves the list of exploits | the source's unit; builds with 0 errors, identical folds, 536 inputs, a per-unit score and a warm inner validation; fraud_detection_in_electricity_and_gas_consumption_1m is the precedent | TabArena scores per row until its harness scores at the prediction unit, which the notes must say |

     Effort: D needs 20 repeats instead of 10 to clear its one warning, which doubles the fits.

   * **Recommendation:** D: the spectra are technical replicates of one prepared solution and the source's figure of merit counts one error per solution, which sets this case apart from pancreatic_cancer_mouse_detection; the opaque id removes the lookup without touching a fold. **Decision:** A, B, C or D?

   **Notes for the AI:**
   - Not an option: the key spelled with the source's columns, `on=["labcode", "substrate", "laser", "sample"]`. A group column is never an input, so the substrate and the laser would leave the inputs (536 to 534) and reverse issue 5 B, as the build check shows.
   - D, in `dataset.py` (the mediator's scratch patch, which built as measured above): in `_clean`, after `drop_columns(df, ["type"])`, build `key = labcode + "|" + substrate + "|" + laser + "|" + sample`, `codes, uniques = pd.factorize(key, sort=True)`, a fixed-seed permutation `np.random.default_rng(<seed>).permutation(len(uniques))`, `df["unit"] = "u%03d"` of the permuted code, then `drop_columns(df, ["sample"])`. `Grouping(on=["labcode", "unit"], labels="per_group", prediction_unit="group", aggregation="mean", context="none")`; `_feature_types` categorical `["labcode", "unit", "substrate", "laser"]`; `REPEATS = 20` and its comment (SPLIT-33 asks 20 x 3 for 585 units and for the 195 scored ones). Rewrite the grouping definition (one group is one solution measured with one method at one laboratory, 585 of them, 195 scored, the folds drawn over laboratories), `task_summary.row`, `changes` and `split`, the module comment on `sample`, and curation bullets 5 and 13 (they replace issue 10's rows 3 and 7). `splits_comment`: a test fold holds five independent laboratories (`groups_test_groups_few` stays silent under the finer key, so it cannot be accepted); TabArena scores every row until it scores grouped tasks at their prediction unit, which departs from the declared unit; the protocol line allows averaging the predictions of one unit, which is the scoring itself, and still forbids ranking, scaling or any statistic across other test units. Re-run `dataset check` (expect 0 errors and 0 warnings) and the three probes, let the check regenerate the README, a CC line and a `CHANGELOG.md` entry.
   - B: the same opaque id built from `labcode|sample` only (225 groups), `sample` dropped, `Grouping(on=["labcode", "solution"], labels="per_sample", prediction_unit="row")`, `REPEATS` stays 10; issue 10 row 3's texts rewritten for the new column.
   - C: D's id, `prediction_unit="row"`, and a `ScoringColumn(column="unit_weight", role="weight", used_by="rmse", unit="unit", ...)` holding 1 over the unit's number of spectra, declared as in pancreatic_cancer_mouse_detection; the metric's text names the per-unit weight; repeats as `dataset check` asks.
   - Under B, C and D the PR body's line that says the solution id is dropped becomes true; under A it is corrected (issue 10 row 3). Nothing is posted without an ask.
   - The supporting information may say how the study combined a solution's replicates into one residual (issue 10's follow-up); it bears on D's `aggregation="mean"`.

   [^i9s23]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is (a row, or a whole group: replicates averaged, any instance positive, the latest row, the best of several candidates) and what is known about a new group when predicting. **SPLIT-33** (Should): 20, 10, 3 or 1 repeats as the training side holds fewer than 500, 2,500 or 250,000 units.
   [^i9l33]: **LEAK-33** (Must): a group id column is split metadata, never a feature. The second round proposes, as a point across datasets and not yet a rule: a group key column whose values recur across groups and carry the target ships as an opaque id.
   [^i9m17]: **MET-17** (Should): when units have unequal numbers of rows and the actor decides once per unit, each row weighs 1 over its unit's rows through a weight scoring column; "The weight changes how much a prediction counts, never what one prediction is (SPLIT-23)."

10. **Apply the agreed corrections?**

   * **Problem:**
     - The fresh panel and the devil's advocate found sentences in the definition and the record that the decisions of 2026-12-01 left false or stale, and numbers measured on the old target that no longer hold.
     - The advocate and the critic agree on all eleven corrections, and the mediator lists them as changes that need no decision.
     - Apply them all, all but the rows you name, or none?
   * **Background:** the corrections, in the mediator's order. Rows 1 and 5 follow issue 8's wording; rows 2, 3 and 7 change under issue 9 as the last column says.

     | # | Correction | Source | Depends on |
     |---|---|---|---|
     | 1 | The four sentences that describe a cold start: the `question` ("whose spectra the model has never seen"), `known` (leaves out the bench's own labelled standards), the time-basis text ("held out with all their spectra") and curation bullet 4 ("since the training side still holds every other bench") | claim auditor, split auditor, precedent checker, devil's advocate | issue 8 sets the leaf, the use case and the fit reason |
     | 2 | Remove the claims that the grouped check's warning about a split laboratory is accepted (the split comment, bullet 4, the PR body); say in the split comment that a test fold holds 5 independent laboratories | claim auditor, column auditor, split auditor, devil's advocate | under issue 9 D, part of D's new split comment |
     | 3 | The `sample` texts: "Dropped: the solution's identity" and "Two columns are dropped" are false, "50.6% of the variance" is 99.88% on today's target, "one group is one solution" is false, and the key's stated purpose is already met by the laboratory folds | claim auditor, column auditor, critic, devil's advocate | corrected as here under issue 9 A; replaced by new text under B, C or D |
     | 4 | Delete curation bullet 3 (the rename "is an issue for the curator") and bullet 16 (the group-probe artifact, which today's probe no longer shows) | claim auditor, devil's advocate | none |
     | 5 | Replace "holding a laboratory out costs 0.163 ... so the transfer is what the task measures" with the like-for-like figures below | split auditor, devil's advocate | issue 8's wording |
     | 6 | Re-measure the Value bullet on today's task and name the pipeline behind any ladder: the ridge ladder and the per-laboratory figures do not reproduce, the per-method finding has reversed, and the study's own line is missing as the field's baseline[^i10ev8] | claim auditor, domain practitioner, devil's advocate | none |
     | 7 | Rewrite the kept-leak bullet with today's sizes, and name the adenine kept leak in the PR body[^i10l9] | claim auditor, devil's advocate, task gamer | under issue 9 D, averaging leaves the list of exploits |
     | 8 | Correct the reason `batch` is dropped and keep the drop: on the colloids it is the replicate and a lot shared across laboratories, on the chips the chip index[^i10c22] | column auditor | none |
     | 9 | Facts: X4 equals the standard C7 on cAg, cAu and sAg; only cAg's X5 sits above 1, not "a few unknowns"; the cAg range is 1.8, not 1.82; the screening's "prepared centrally" is wrong; `Dataset.zip`'s median step and axes | split auditor, claim auditor, column auditor | none |
     | 10 | A line on the 225 rows of the calibration curves the study rejected: the study left them out of its figures of merit, they move the score by at most 0.004, and why nhanes_dxa_body_fat's drop does not apply[^i10c11] | precedent checker, domain practitioner, critic | none |
     | 11 | Regenerate the README with `dataset check` | mediator | after every other row |

   * **Experiments:** the numbers behind rows 2 and 5 to 8, today's against the definition's; untuned models on the 30 shipped splits, scored on the 1,175 blind unknowns, unless a row says otherwise.

     | Row | In the definition or the record | Today | Source |
     |---|---|---|---|
     | 2 | "four are raised and all four are accepted", the split-laboratory warning among them | 0 warnings, 2 accepted (`splits_rows_never_tested`, `dataset_spectrum`) | claim auditor |
     | 5 | laboratory held out costs R2 0.163 (0.489 against 0.652) | grouped by solution with no laboratory held out 0.434 against 0.483 shipped (9 splits); random over the blind unknowns 0.612 against 0.480 | split auditor, devil's advocate |
     | 6 | ridge ladder: raw -0.379, normal variate 0.369, with derivative 0.349 | 0.233, 0.132, 0.078 (ridge with median imputation and standardisation) | claim auditor |
     | 6 | per laboratory, ridge on raw bands: median 0.161, 10 of 15 above zero | median 0.242, 13 of 15 | claim auditor |
     | 6 | the three colloidal methods are weak (old target) | cAu@785 0.781 and cAg@785 0.639 are the best, sAu@785 0.340 the worst | claim auditor |
     | 6 | no field baseline | the study's line RMSE 0.274 per spectrum (0.241 after a normal variate) against LightGBM 0.221; per solution 0.207 (0.1995) against 0.1845; Table 3 at 13 to 29% of range against LightGBM's 13.6 to 23.3% | domain practitioner, claim auditor |
     | 7 | ranking inside a block worth R2 0.086 (old target, cold start) | +0.21 to +0.22 (0.692 to 0.710 against 0.480 to 0.487) | devil's advocate, claim auditor |
     | 7 | averaging over a solution's repeats, RMSE 1.724 on the old target | R2 0.606 to 0.618 | devil's advocate, claim auditor |
     | 7 | not measured | shifting each block's mean from the features alone: RMSE better by 0.015 on 29 of 30 | task gamer |
     | 8 | `batch` is "the replicate letter under another name" | colloid lot 2 of cAg is +0.137 log intensity over 14 laboratory-lasers; adding `batch` changes RMSE by +0.0005 | column auditor |

   * **Panel:** the advocate conceded every row in its rebuttal and the critic listed them as changes with no decision; the mediator lists rows 1 to 11 under changes to make now.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Apply all | rows 1 to 11 as the notes give them | the definition and the record say what was measured; both sides agree | none found |
     | B | Apply all but the rows you name | the named rows stay as they are | you keep a sentence you disagree with | the kept rows stay false or stale |
     | C | Leave (implemented) | nothing changes | no work | the definition keeps false sentences and numbers from the old target |

   * **Recommendation:** A: every row is a fact both sides of the debate accept, and none changes the data, the split or the metric. **Decision:** A, B or C (with the rows)?

   **Notes for the AI:** the edits are in `dataset.py`'s texts unless a row says otherwise; afterwards `dataset check`, which regenerates the README. Rows written by issue 8 or 9's choice are not applied twice.
   - Row 1: `question` "How much adenine is in a solution, from its surface-enhanced Raman spectrum, measured in a laboratory that has calibrated on its own standards?"; `known` appends "The laboratory's own blanks and calibration standards, with their concentrations, are in the training side."; the `time_basis` text "whole laboratories are held out with all their spectra, batches and replicates" becomes "whole laboratories are held out except their own blanks and calibration standards, which train with their labels" (issue 8 B replaces the whole text); curation bullet 4 drops ", and it is also the question the study asked, since the training side still holds every other bench"; the `_make_splits` comment "The folds are drawn over the laboratories, which is the study's transfer question" drops ", which is the study's transfer question".
   - Row 2: `splits_comment` "Why a laboratory is split across the sides, which the grouped check reports and the definition accepts:" becomes "Why a laboratory is split across the sides:", and a sentence "A test fold holds five laboratories, the independent units of this comparison, though the grouping key counts 25 groups in it." Curation bullet 4 drops "which the grouped check reports and the definition accepts,". In `## Comments` through the store API: "Assessment (AI, <date>): the CC of 2026-12-01 and the review's outcome name `splits_group_leakage` as accepted and four warnings as raised; since the group key moved to the solution the check raises none and accepts two (`splits_rows_never_tested`, `dataset_spectrum`)." The PR body's line for the main session, when Lennart asks.
   - Row 3 (issue 9 A only): `task_summary.changes` "Dropped: the solution's identity and the method string, which hand over or copy the answer" becomes "Dropped: the method string, which copies the substrate and the laser; the solution's code stays only as half of the grouping key, which no model reads"; bullet 5 "Two columns are dropped because each would hand over the answer or copy another column." becomes "`method` is dropped as a copy, and `sample` stays only as half of the grouping key, which no model reads, because with the substrate it hands over the answer." and "the solution alone explains 50.6% of the target's variance" becomes "the solution alone explains 99.88% of the target's variance (50.6% of the raw concentration's)"; the grouping definition's first paragraph: one group is one solution code at one laboratory across that bench's substrates (195 of the 225 span substrates); the laboratory folds already keep a solution off both sides, and what the finer key adds is an inner validation that follows the warm outer split (R2 0.455 against 0.069 with the laboratory alone); the `_make_splits` comment likewise; the `_clean` comment "The solution's identity and the method string (curation notes)." becomes "The method string, a copy of the substrate and the laser (curation notes)."
   - Row 4: delete curation bullets 3 ("The record's name is historical ...") and 16 ("One probe number to disregard ...").
   - Row 5: in the Value bullet, "Holding a laboratory out costs 0.163 of R2 against a random split of the same rows (0.489 against 0.652), so the transfer is what the task measures." becomes "Holding out the prepared solution is what costs: grouped by solution with no laboratory held out, LightGBM reaches R2 0.434 against 0.483 on the shipped split (9 splits), and a random split over the same blind unknowns reaches 0.612 against 0.480." (wording on transfer per issue 8).
   - Row 6: the Value bullet's ladder sentence becomes "A ridge (alpha 1, median imputation, standardisation) on the same splits: raw bands 0.233, a standard normal variate 0.132, that variate with a Savitzky-Golay first derivative 0.078; no rung reaches the untuned tree model." The per-laboratory sentence: "median 0.242, 13 of the 15 benches above zero, the best 0.641 (P04), the worst -0.752 (P07)". Delete the last paragraph of the "Why the headline is lower" bullet (the per-method figures on the old target) and add "Per method, against its own mean, on today's target: cAu@785 0.781, cAg@785 0.639, sAg@785 0.620, sAg@532 0.402, cAg@532 0.399, sAu@785 0.340." Add the field baseline bullet with row 6's numbers in the Experiments table.
   - Row 7: curation bullet 13's measurements become today's: ranking a block's solutions onto the unknowns' levels R2 0.692 to 0.710 against an honest 0.480 to 0.487; averaging over a solution's repeats 0.606 to 0.618; shifting each block's mean from the features alone (the laboratory recovered from the training rows' `labcode` at 92%) RMSE better by 0.015 on 29 of 30. Under issue 9 D drop the averaging clause and say it is the scoring. The PR body names the adenine kept leak beside ecoli and fuel (main session, on ask).
   - Row 8: bullet 6's sentence on `batch` and the `_clean` comment become "`batch` goes too: on the chips it is the chip index, a repeat; on the colloids it is the replicate and also a lot shared across laboratories (cAg lot 2 is +0.137 log intensity), which adds nothing measurable (+0.0005 RMSE)."
   - Row 9: curation bullet 10's "Five unknowns per substrate were prepared off the standards' grid and one of them sits just above the top standard" becomes "The five unknowns per substrate are mostly off the standards' grid (X4 equals C7 on cAg, cAu and sAg), and only cAg's X5 (1.82, target 1.011) sits above its top standard"; `predicted` "a few unknowns sit just above it" becomes "one unknown, cAg's X5, sits just above it"; the substrate bullet's "cAg to 1.82" becomes "cAg to 1.8"; bullet 11's "median step 1.08 cm-1, out to 400-4,000 cm-1" becomes "median step 1.34 cm-1, axes from -159 to 4,832 cm-1". In `## Comments`: "Assessment (AI, <date>): the screening's 'calibration and test samples prepared centrally' is wrong: each laboratory prepared its own calibration and test set from centrally provided materials (paper, Experimental Section)."; the screening block stays as written.
   - Row 10: append to curation bullet 12: "The study left these curves out of its figures of merit; scoring without them moves the error by at most 0.004. nhanes_dxa_body_fat drops the scans its source flags because the flag makes the label unreliable; here the label is a prepared concentration, which the failed fit does not touch."
   - Row 11: `dataset check` on the definition after the other rows.
   - AI follow-up, no decision: read the paper's supporting information for how a solution's replicates were combined into one residual, and which of the 8 sAg@532 sets in the table Table 3 left out (its N of 35 is 7 sets; P07 has only 55 standards and 6 blanks); write the answer into the record as an Assessment line. It bears on issue 9 D's mean and on the rejected-curve rows.

   [^i10ev8]: **EV-8** (Should): say where a number comes from: how many splits and which models. **TP-2** (Should): a signal is judged in two steps. **TP-11** (Must): check the score against what the field reports.
   [^i10l9]: **LEAK-9** (Should): an evaluation leak, where a model can read other test rows, is fixed in the scoring or by a protocol line the benchmark checks, not in the data.
   [^i10c22]: **CLEAN-22** (Must): columns leave for what they are, never for what they score.
   [^i10c11]: **CLEAN-11** (Should): a row leaves only when it is no task row or a copy; nhanes_dxa_body_fat (Lennart, 2026-11-29) left invalid scans out "as CDC's analysts do".

**Review panel:** ship after changes (second-round mediator, 2026-12-11). Second round (fresh panel, devil's
advocate, advocate and critic, mediator): issue 1's transfer reading is reopened as issue 8, the scored unit and the
literal `sample` key as issue 9, and eleven agreed corrections are issue 10; issues 2, 3, 5 and 7 stand, 4 stands as
superseded by 5, and issue 6's rows stand while its stated reason is weakened. First round: ship after
changes (mediator), with no change to the target, the features, the rows or the split.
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

<details><summary>Second round 2026-12-11: Mediator</summary>

**Mediator ruling: raman_adenine_interlaboratory (second round, PR #134, 2026-12-11, for Lennart)**

I read every report (both briefs and both rebuttals included), the decisions on trial, the claims, the check, the record with its full review, `dataset.py` and `principles.md`, and ran one decisive experiment on scratch copies of the definition. No repository file was edited. The ruling's issues 1 and 2 are the review's issues 8 and 9, and its changes to make now (2) are issue 10.

**The decisive experiment (the remedy for the prediction unit: does it build, what it does to the folds, the inner validation and `dataset check`)**

| Variant (scratch copy) | `dataset check` | Folds vs shipped | Model inputs | Scored groups per test fold | Inner validation, repeat 0 fold 0 | `task.score` |
|---|---|---|---|---|---|---|
| control (as shipped) | 0 errors, 0 warnings (2 accepted) | — | 536 (bands + substrate + laser) | 25 | 41 groups, 14 labs on both sides | per row |
| **unit**: an opaque id per (lab, substrate, laser, solution); `sample` dropped; `on=["labcode","unit"]`, `per_group`, `group` + `mean` | 0 errors, **1 warning `splits_dimensions_off_protocol`** (10x3; SPLIT-33 asks 20x3 for 585 units, and for the 195 scored units too) | identical, 30 of 30 | 536, the same | 55 to 75 | 105 groups, 15 labs on both sides: still warm, like the outer split | per unit. A noisy oracle gives 0.0938 from `task.score` and 0.0938 by hand per unit, against 0.1995 per row. The dummy scores 0.3142 |
| literal: `on=["labcode","substrate","laser","sample"]` | same as unit | identical | **534: substrate and laser drop out of the inputs** | 55 to 75 | 101 groups | per unit |

The unit change builds, leaves every fold the same and keeps the inner validation warm. It brings one new warning, which 20 repeats remove (15 labs give 126,126 distinct 5-5-5 partitions). The key has to be an opaque id. Spelling it with the source's columns, as the advocate's point 4 wrote it, would quietly take the substrate and the laser out of the inputs and reverse issue 5. `groups_test_groups_few` stays silent under both keys, so it cannot be "accepted" as both sides proposed. The five-labs fact goes into `splits_comment` instead.

**1. Recommendation (judgment record)**

```text
Verdict: ship after changes.
Validity: SEL holds. USE-1 holds at fit `approximate`, but the decision the texts name (trust a transferred
calibration) is not what the score measures: under the warm start the other 10 labs add nothing (issue 1, a
weighing). USE-10/SPLIT-23 warm start holds (cold scores at the mean, R2 0.004 to 0.068; SPLIT-28). SPLIT-23
triggered: the source scores one residual per (lab, method, solution) and the definition scores each spectrum;
fixed in the definition by group + mean on an opaque unit id (issue 2, a change of the settled scored unit and key).
LEAK-33 holds as the rules read; latent: `sample` ships and with `substrate` is an exact lookup (R2 1.000), removed
by issue 2's opaque id. LEAK-10 holds for substrate and laser (R2 -0.011). LEAK-9 triggered, kept by the protocol
line, size restated. LEAK-19 and PROV-8 hold.
Value: TP-2, a real signal (LightGBM R2 0.48-0.49, 100% of splits, family spread +0.195, SE 0.016); TP-11 in line
(21.4% of range per unit against Table 3's pooled 22.1%; ML beats the study's own line, 0.221 vs 0.274 per spectrum).
Quality: CLEAN-26 holds (gaps kept); CLEAN-11 rejected-curve rows kept with the reason written; CLEAN-22 `batch`
drop kept, reason corrected.
Weighed: source +, shape +, signal +, use case - (in-house calibration of a model analyte), gap 0.
For the curator: issue 1 (ship on the in-house reading, or retire; leaf), issue 2 (score per solution, opaque key).
```

**Per past decision**

| Decision | Ruling | What was tried |
|---|---|---|
| 1 Ship on the transfer framing (Andrej, 11-27) | **reopen** | Its reason is refuted. Each held-out lab's model on its own standards alone scores R2 0.477 against 0.480 pooled (raw), and 0.580 against 0.581 with SG+SNV (DA). Cold transfer scores 0.068 (precedent checker; 30 of 30 worse), 0.060 (claim auditor) and 0.004 (split auditor). It bears on whether to ship, so it is a weighing for Lennart (issue 1). |
| 2 All 534 bands, gaps kept | stands | Cut to 355 bands: 0.472 against 0.480 (DA). |
| 3 Rename | stands | — |
| 4 Drop substrate and laser | stands as superseded by 5 | Bands only 0.458 against 0.480 with both. |
| 5 Range-normalised target; substrate and laser back; `rmse` source | stands on the scale | Target rebuilt exactly (blind reviewer). Substrate alone -0.011. Dividing by the max rather than the range is a uniform 9/8. The unit is issue 2. |
| 6 Warm start, unknowns scored | the choice stands; its stated reason is **weakened** | SPLIT-23/USE-10 (the kit). The reason "it is also the question the study asked, since the training side still holds every other bench" fails on the own-only result. The text moves into issue 1. |
| 6b Group key `["labcode","sample"]` | grain stands; **literal `sample` falls** | No fold changes (folds drawn on `labcode`). The key keeps the inner validation warm (0.455 against 0.069 cold, DA). The lookup scores R2 1.000 on 30 of 30. "One group = one solution" is false: 195 of 225 groups span substrates (claim 55). Remedy in issue 2. |
| 7 Drop `batch` | stands, reason corrected | +0.0005 RMSE. On colloids it is also a shared lot (cAg lot 2 +0.137 log-intensity, about 3.3 SE). On chips it is the chip index. One column with two meanings. |
| 4 duplicates dropped | stands | Byte-identical archive pairs. |
| 225 rejected-curve rows kept | stands | Effect ≤ 0.004. The nhanes/sdss precedents differ: the flag there made the label unreliable. |
| Prediction unit `row` | **falls** | Table 3 N = 25/35/25/35/30/25 = 35 curves x 5 unknowns. Per unit R2 0.618 to 0.628 against 0.480 to 0.487 per row. Goes to issue 2. |
| Split 10x3 over labs | stands under `row`; 20x3 under issue 2 D | My run above. |
| Accepted warnings / texts | weakened (stale) | the check: 0 warnings and 2 accepted, not "four" and not `splits_group_leakage`. |
| LEAK-9 kept + protocol line | stands; size **weakened** | Now +0.21 to +0.22 R2 (rank-in-block 0.692 to 0.710), not +0.086. |
| "Lab held out costs 0.163" | weakened | Item split 0.434 against 0.483 shipped (split auditor). The cost comes from holding the solution out. |
| Bullet 16 "artifact" | falls (stale) | Today's group probe: 0.237 / 0.456 / 0.485 / 0.273. |
| Fit approximate, `Not Representative` | stands; re-read inside issue 1 | — |

**On the debate's two disputes.** (1) Issue 1 goes back to Lennart as a decision, not a re-confirmation. The bar's first case applies: the evidence it cited no longer holds, and it bears on whether to ship. The resolution recorded no curator reasoning beyond the transfer framing, and that framing is now refuted. Both sides recommend ship, so only the procedure differed. (2) Settled for the advocate by MET-17's own text: a weight "changes how much a prediction counts, never what one prediction is (SPLIT-23)". The critic conceded in rebuttal. Group + mean is buildable (table above) with an opaque id and 20 repeats. It is still a curator issue: it changes the settled scored unit and key, and a precedent (pancreatic, a MET-17 weight with each sample read on its own) leaves more than one option on the facts.

**2. Changes to make now (no decision needed)**

1. Correct the sentences about what the split does; they are false under every shipping option (writing; SPLIT-23):
   - `question`: drop "whose spectra the model has never seen".
   - `known`: add the bench's own labelled blanks and standards.
   - `time_basis` text: it is not "held out with all their spectra".
   - `curation_comments` bullet 4: drop "since the training side still holds every other bench".
   - `split_leaf`, `use_case` and `fit_reason` follow issue 1.
2. Remove the `splits_group_leakage` acceptance claims: the `splits_comment` clause "which the grouped check reports and the definition accepts", bullet 4, and the PR body. Say in `splits_comment` that a fold holds 5 independent labs (SPLIT-33/writing).
3. `sample` texts (writing, LEAK-33):
   - `task_summary.changes` "Dropped: the solution's identity" and bullet 5 "Two columns are dropped" are false.
   - "50.6% of the variance" is 99.88% on today's target.
   - The grouping text "one group is one solution" is false.
   - The key's stated purpose is already met by the lab folds; its real effect is the warm inner validation.
   - Under issue 2 D these texts are replaced instead.
4. Delete bullet 3 (the stale "rename is an issue") and bullet 16 (the group-probe artifact, which no longer exists).
5. Replace "costs 0.163 … so the transfer is what the task measures" with the item-split figures: 0.434 against 0.483, and a random split over the X rows at 0.612 against 0.480 (EV-1).
6. Re-measure the Value section on today's task and name the pipeline behind any ladder (TP-2, EV-8):
   - Ridge ladder: raw 0.233, SNV 0.132, SNV+SG 0.078 under the claim auditor's pipeline, against the recorded -0.379 / 0.369 / 0.349.
   - Per lab: median 0.242, 13 of 15 above zero.
   - The per-method result has reversed: cAu@785 0.781 and cAg@785 0.639 are the best, sAu@785 0.340 the worst. Delete the old-target paragraph on weak colloids.
   - Add the field baseline (TP-11): the study's own 715-750 cm-1 line scores 0.274 per spectrum (0.241 with SNV) against LightGBM 0.221. Per solution, 0.207 (0.1995) against 0.1845. Table 3 gives 13 to 29% against LightGBM's 13.6 to 23.3%.
7. Rewrite the LEAK-9 note with today's numbers (LEAK-9):
   - rank-in-block with the frame's group ids: +0.21 to +0.22 R2;
   - averaging per unit: 0.606 to 0.618;
   - the features-only block-mean shift: +0.015 RMSE on 29 of 30.
   - Name the adenine kept leak in the PR body. The protocol line still closes them. Under issue 2 D, averaging leaves the exploit list.
8. Correct the `batch` reason (CLEAN-22): on colloids it is the lot and the replicate at once, a shared lot worth +0.0005 RMSE; on chips it is the chip index. Keep the drop.
9. Fact fixes:
   - X4 = C7 on cAg, cAu and sAg.
   - Only cAg's X5 (1.011) is above 1, so drop "a few unknowns".
   - The cAg range is 1.8, not 1.82.
   - The screening's "prepared centrally" is wrong.
   - `Dataset.zip`: median step 1.34, axes -159 to 4,832.
10. Rejected-curve rows: add the line that the study left them out of its figures of merit, that the effect is ≤ 0.004, and why nhanes_dxa_body_fat differs (CLEAN-11).
11. Regenerate the README with `dataset check`.
12. AI follow-up, no decision: read the supporting information for how the replicates were combined, and for which sAg@532 set Table 3 left out (N = 35 is 7 sets; the table holds 8).

**3. Issues for Lennart, ranked**

**Issue 1 (P3, USE-1 / USE-10 / SPLIT-23; reopens closed issue 1, Andrej 2026-11-27). The task scores in-house calibration, not transfer: ship on that reading, or retire?**
- **Problem:** Issue 1 shipped on "the transfer, not the quantity, is what the task tests". Issue 6 B then put each held-out bench's standards into training. Since then, the other ten labs add nothing: own rows alone 0.477 against 0.480 pooled, and 0.580 against 0.581 with SG+SNV.
- **Effect:** What the benchmark says it measures. A cold start is no alternative: it scores at the mean (0.004 to 0.068) and departs from the study's kit design (SPLIT-23, SPLIT-28).
- **Best evidence to ship (advocate):**
  - signal on 100% of splits, families spread +0.195;
  - TP-11 in line, and ML beats the study's own line;
  - headroom: a per-bench ridge scores 0.577 against pooled LightGBM 0.483 on 9 of 9, so a method that uses the bench's kit wins;
  - no second ground for retirement exists (every `Not Representative` retirement had one: precedent checker);
  - it is the collection's only interlaboratory design.
- **Best evidence against (critic / DA):** it becomes in-house calibration of a model analyte ("nobody acts on an adenine concentration"; the paper: the choice of adenine was "exclusively practical"). The pooled data is inert, and the earlier weighing rested on the transfer reading.
- **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | A | As decided (implemented): transfer framing, L-PLACE.groups | no change | its texts are false on the measurements |
  | B | Ship as "a bench with its kit, pooled data beside it"; leaf L-EXP.item / `Timeless` (split auditor's walk); folds still over labs, said in `splits_comment` | the leaf the tree gives for a new solution at a calibrated bench | the lab-drawn folds still depart from the item leaf's random items |
  | C | Same reading; keep L-PLACE.groups and record the warm start as the first row of split_tree's "Definitions that ship another split" (reason: the kit, SPLIT-23/USE-10) | describes the lab-drawn folds as they are; nearest precedent home_credit_default_risk | the first warm start under a place leaf |
  | D | Retire, `No Good Target / Scientific Discovery` | the strict reading of the screening | discards a clean 15-lab design with real signal |

  Sub-option: `labcode` as an input gives +0.029 R2 (26 of 30), but only +0.002 RMSE per solution. It is a coarsening of the group key, which LEAK-33 (Must, the gse40279 case) excludes, so it would need an amendment. Not recommended.
- **Recommendation:** C, shipping. The texts are rewritten as in-house calibration with pooled data, and the fit stays `approximate`.
- **What would settle it:** no experiment. The call is whether "a pooled model plus my own standards against my own curve" is a decision worth a slot.
- **Reflection:** Evidence was missing. Issue 6 named its own unknown and was decided before anyone measured it. The re-measurement of 12-01 compared the warm start with a random split, not with own rows only. There is also a rule gap: nothing asks what the other groups add under a warm start.

**Issue 2 (P4, SPLIT-23 Must; LEAK-33; new, plus closed issue 6's key). Score one prediction per solution, on an opaque key?**
- **Problem:** The study's RMSEP has one residual per (lab, method, solution): Table 1 says "N is the number of samples in the TEST set", and Table 3's N is 35 curves x 5. The definition scores each spectrum and calls averaging a solution's repeats an exploit. The literal `sample` column also ships, and with `substrate` it reproduces every target exactly (R2 1.000 on 30 of 30). The blind reviewer scored 0.981 with it as a feature. Under TabArena's `default` pipeline a group id is still a feature (BENCHMARK_CHANGES_TODO item 2).
- **Effect:**
  - Per unit, R2 is 0.618 to 0.628 against 0.480 to 0.487 per row.
  - Solid substrates hold about 75% of the scored rows but only 100 of the 195 units.
  - The ML lead over the study's line shrinks from 0.053 to 0.023 RMSE.
  - The ranking of the practitioner's four models does not change.
- **Options:**

  | | Option | What it does |
  |---|---|---|
  | A | As shipped (implemented) | breaks SPLIT-23; the lookup sits in the frame |
  | B | Row; opaque (lab, solution) id replaces `sample` | same folds and inner validation; fixes the lookup only |
  | C | Row + MET-17 unit weight on an opaque (lab, substrate, laser, solution) id | one vote per unit; precedent pancreatic_cancer_mouse_detection; by MET-17's text it does not change what a prediction is |
  | D | `prediction_unit="group"`, `aggregation="mean"`, `labels="per_group"` on an opaque (lab, substrate, laser, solution) id, `sample` dropped, 20x3 repeats, averaging off the LEAK-9 list; notes say TabArena scores per row until item 9 lands | measured above: builds with 0 errors, identical folds, 536 inputs, per-unit `task.score`, warm inner validation; precedent fraud_detection_in_electricity_and_gas_consumption_1m |

  Not an option: the literal column key, which drops substrate and laser from the inputs.
- **Recommendation:** D. The fact that sets this case apart from pancreatic: these are technical replicates of one prepared solution, and the source's figure of merit counts one residual per solution.
- **Reflection:** Nobody asked the question: the screening read the paper through a page summary, and Table 3's N settles it in one line. LEAK-33 also misled: it assumes a group id carries nothing across groups. And after the 12-01 key change, nobody re-read which checks had gone quiet.

**4. Points that span datasets (for the knowledge skills, not issues)**
- **split_tree.md, Place step:** a branch for "a new place arrives with labelled rows of its own (a calibration kit)" leading to a warm leaf. Draft it once a second case appears; until then the departure table carries it.
- **Near SPLIT-23 / USE-10:** under a warm start, measure the group's own rows alone against the pooled model. When the other groups add nothing, the framing says it is a per-group task.
- **LEAK-33:** a group key column whose values recur across groups and carry the target ships as an opaque id.
- **spectra.md, "Each spectrum can still be one prediction":** say when replicates call for group + mean (the source scores per sample) and when for a MET-17 weight or row scoring.
- **Checks:** a fold key coarser than `Grouping.on` hides how many independent units a fold holds. Here `groups_test_groups_few` is silent while a fold has 5 labs. A check that fires when the fold key differs from `Grouping.on` would catch it.
- **Workflow:** a change of target, scored rows or group key re-runs the probes and re-checks every number and accepted-warning text in the same edit.

**5. Agreed facts** (advocate, critic, DA and panel; numbers from the reports cited)
- **Source:** the source file's md5 matches. All 3,512 rows match a source spectrum, and the 4 dropped rows are exact duplicates.
- **Target:** equals conc / C9 exactly. Substrate alone scores R2 -0.011.
- **Warm against cold:** warm LightGBM 0.480 to 0.489. Cold 0.004 to 0.068. Own rows only 0.477 (raw) and 0.580 (SG+SNV), with the pooled models at 0.480 and 0.581.
- **Unit:** the source scores 195 units (one per lab x method x unknown). Per unit the score is 0.618 to 0.628.
- **`sample`:** the (substrate, sample) lookup scores R2 1.000 and `sample` alone explains 99.88% of the target. It is no input in `task.X`.
- **LEAK-9 size today:** +0.21 to +0.22 R2 with group ids, +0.015 RMSE from the features alone.
- **TP-11:** 21.4% against 22.1%. The study's own line scores 0.274 per spectrum against LightGBM's 0.221.
- **Inputs:** `batch` adds +0.0005 RMSE. The rejected-curve rows move the score by ≤ 0.004. Cutting to 355 bands gives 0.472 against 0.480.
- **Stale texts:** every stale text listed in section 2.

**6. Consistency with precedent** (the precedent checker's report)
- Target (airfoil_self_noise), metric source (MET-5; raman_fuel_handheld's fallback is distinguished), duplicates (wine_quality), never-tested rows (home_credit, danish_ed_triage), the protocol line (medical_facility_operational_data) and the marker (credit_approval ships; the retirements had a second ground): consistent.
- **Departs:** the warm start under L-PLACE.groups, with a stated reason (the kit) that was never recorded in split_tree's table. Nearest precedent: home_credit_default_risk. Issue 1 C records it.
- Grouping key finer than the fold key: no precedent (every other `grouped_splits` definition has them equal). Issue 2 D keeps the same pattern, now with an opaque unit.
- Rejected curves kept against nhanes/sdss: set apart by a stated fact (the label is a prepared concentration, not an unreliable reading).
- Group + mean follows fraud_detection. Against pancreatic's MET-17 weight, it is set apart by the source scoring one residual per solution.
- No drift and no third exception.

</details>

<details><summary>Second round 2026-12-11: Devil's advocate</summary>

**Devil's advocate: raman_adenine_interlaboratory (second round, PR #134, 2026-12-11)**

Every model number below is from untuned LightGBM (default parameters, raw bands + substrate + laser
unless I say otherwise), on the 30 shipped splits from the participant kit, scored on the 1,175 blind unknowns. My
LightGBM on the shipped split gives R2 0.480 (RMSE 0.2227); the probe gives 0.489 (0.2207). The gap is the model
settings, not the data.

**What the earlier review covered.** The seven issues and the panel asked about: the use-case framing, the gaps, the
name, the substrate's bound on the raw target, the target scale, cold versus warm start, `batch`, the rejected curves,
whether the score is just recognising the concentration series, and the LEAK-9 kit exploits. Nobody asked these: what
the *other* laboratories add once the held-out bench's own standards are in training; what one prediction is in the
source (Table 3's N); what the new group key ships and which checks it turns off; whether the kept-leak and Value
numbers still hold after the changes of 2026-12-01; and TP-11.

**Overlooked problems, most fundamental first**

**1. Under the warm start the other 10 laboratories add nothing. The task scores in-house calibration, but the texts
and the case for issue 1 say it scores transfer (P3, USE-1; facts measured, the weighing is the curator's).**

| model, scored on the held-out bench's unknowns | raw bands R2 | SG 1st deriv + SNV R2 |
|---|---|---|
| warm (shipped: other labs + own blanks and standards) | 0.480 | 0.581 |
| own only (one model per held-out lab, its own ~140-250 standards and blanks) | 0.477 (better on 11/30, paired dRMSE +0.0015) | 0.580 (better on 17/30, +0.0007, SE 0.0013) |
| own only, PLS(5) on SNV per (lab, method) | 0.540 (better than warm on 20/30) | - |
| cold (held-out lab's standards removed: the transfer question) | 0.069 | 0.297 |
| cold, then each bench's own linear recalibration | 0.375 | - |

- Effect: the whole score comes from each bench's own kit. Two thirds of the training rows (the other benches) are
  neutral distractors. Yet the definition still says otherwise in four places: the `question` ("a laboratory whose
  spectra the model has never seen"), the `fit_reason` ("holding whole laboratories out puts [transfer] to the test"),
  the `time_basis`, and bullet 4 ("it is also the question the study asked, since the training side still holds every
  other bench"). Issue 1 was settled on "the transfer, not the quantity, is what the task tests". That is no longer
  what the score measures.
- Options:

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | A | Keep the warm start and rewrite the framing as in-house calibration from the bench's own kit, beside other benches' data | text only | the study's own situation (SPLIT-23: the source decides what a new group knows); real signal (0.48 to 0.58) with headroom (per-bench PLS 0.54) | the screening's objection comes back without the transfer answer: an in-house calibration of a model analyte. Issue 1 has to be re-decided on that ground |
  | B | Cold start scored on the unknowns only (hold the lab out entirely, score its X rows) | `_make_splits` drops the held-out lab's known rows from training | tests the transfer the name and question describe; signal under preprocessing (0.297) | departs from the source's design (each bench got a kit), which SPLIT-23 makes a Must; raw-band models are near nothing (0.069) |
  | C | Retire (`No Good Target / Scientific Discovery`) | | the strict reading of the screening | discards a clean 15-lab design with real per-bench signal |

- Recommendation: reopen issue 1 for the curator with these numbers. Choose A (by SPLIT-23) and rewrite every
  transfer sentence, or choose B knowingly as a departure. Shipping the warm-start task under the transfer framing
  should not stand.
- Reflection: evidence missing. Issue 6 named its own unknown ("what a warm start is worth ... was not measured") and
  was decided before anyone measured it. The re-measurement of 2026-12-01 compared warm with a random split, not with
  own-rows-only. Rule gap: USE-10 and SPLIT-23 decide that a known group's history is legitimate, but nothing asks
  what the other groups add once it is. Proposed addition near SPLIT-23: "Under a warm start, measure a model on the
  group's own known rows alone against the pooled model; when the other groups add nothing, the task is a per-group
  task and its framing says so."

**2. The source's prediction unit is one value per (laboratory, method, solution). The definition scores each spectrum,
and calls averaging the repeats an exploit (SPLIT-23, Must; nobody asked).**

- Evidence: the paper's Table 3 has the columns "N | RMSEP | SEP | BIAS", and its footnote says "N is the number of
  residuals for each method". N = 25, 35, 25, 35, 30, 25, which is 175 = 35 accepted curves x 5 test solutions (read
  from PMC7997108). Each unit holds 3 spectra (colloids: "three replicates using the three different batches") or 9
  (solids: "three different substrates for each sample, for a total of nine spectra"). So the source predicts one
  concentration per solution per bench and method. Here the table gives 195 such units (39 lab-method sets x 5).
- Effect: per unit, warm LightGBM has R2 0.628 (RMSE 0.188), against 0.480 (0.223) per row. The averaging that the
  protocol line forbids (my `avg_group`: RMSE 0.193, better on 30/30) is the source's own aggregation.
- Options: (A) keep `prediction_unit="row"`. It breaks a Must, and a Must has no exceptions. (B)
  `prediction_unit="group"` with mean aggregation on (labcode, substrate, laser, sample): the source's unit. It needs
  harness item 9 (BENCHMARK_CHANGES_TODO, "score grouped tasks at their prediction unit", 3 tasks already). (C) Average
  the spectra into one row per unit. That changes the data, and SPLIT-26 keeps the source's rows.
- Recommendation: B. Until item 9 lands, record the row-level scoring as a known departure.
- Reflection: a question nobody asked. The screening read the paper "through a page summary". Table 3's N column
  settles it in one line.

**3. The shipped frame carries `sample`, which with `substrate` is an exact target lookup. The texts say it is dropped.
The finer group key changes no fold, and it switches off two checks (P4 hazard; LEAK-33 rule gap).**

- Evidence: the prep's lookup, which I reproduced, gives RMSE 0.0000, R2 1.000 on 30/30 splits. The texts that say it
  is dropped: `task_summary.changes` ("Dropped: the solution's identity"), bullet 5 ("Two columns are dropped ...
  `sample`"), and the PR body line 117. Today only TabArena's `tabarena_default` pipeline drops group columns; "under
  `default` (`AutoMLPipelineFeatureGenerator`) the group id is a feature" (BENCHMARK_CHANGES_TODO, item 2, still open).
- `_make_splits` builds folds with `group_on="labcode"`, so the key `["labcode","sample"]` changes no fold. Its stated
  purpose ("keeps a repeat of the same prepared liquid off both sides") is already met by the lab folds. What it does
  change:
  - it turns off `splits_group_leakage` and `groups_test_groups_few`: 25 groups per test fold, where the independent
    units are 5 labs;
  - it hands every harness the exact repeat structure (finding 4);
  - one real benefit nobody wrote down: the inner validation (`task.validation_split`) follows the outer task (inner
    R2 on X rows 0.455 against outer 0.480). A labcode-only key would make the inner validation a cold start (0.069).
- Options: (A) keep it as shipped: correct under the house rule (`task.X` drops it), but one harness slip away from an
  exact leak, and the texts are false. (B) Replace `sample` in the key with an opaque per-(lab, solution) id in a
  shuffled order, and drop `sample`: the same folds and the same inner validation, no cross-lab lookup. Accept
  `groups_test_groups_few` with the 5-lab reason. (C) Key on labcode alone and accept `splits_group_leakage`. The inner
  validation then turns cold. (D) With finding 2's option B, key on an opaque (lab, method, solution) id.
- Recommendation: B, or D with finding 2. Fix the texts either way.
- Reflection: the rule misled. LEAK-33 says "A group id column is split metadata, never a feature" and assumes the id
  carries nothing across groups. It should add: "A group key column whose values recur across groups and carry the
  target (a design level, a dose code) is not shipped as is; group on an opaque id built from it." The second miss:
  the key change of 2026-12-01 was checked only for "0 of 30 folds have a group on both sides". Nobody re-read which
  checks went quiet, or why.

**4. The kept evaluation leak (LEAK-9) is now about two and a half times larger than the record says, and the group
key hands it over.**

| on today's target, per row | RMSE | R2 | better than honest |
|---|---|---|---|
| honest warm LightGBM | 0.223 | 0.480 | - |
| average the predictions over each test group's repeats (keys from the frame) | 0.193 | 0.606 | 30/30 |
| rank the group means inside each test (lab, method) block, assign the substrate's X levels | 0.165 | 0.692 | 29/30 |

- The record states +0.086 of R2 (RMSE 1.849 to 1.658, on the raw-concentration target and the cold start). Today it
  is +0.21 of R2. The protocol line is still the only barrier.
- Recommendation: re-measure and rewrite bullet 13. Finding 2's option B removes the averaging exploit, because
  averaging becomes the scoring. Rank-in-block stays a protocol matter (harness item 14).
- Reflection: the evidence went stale. Issues 5 and 6 changed the target and the scored rows after the panel measured,
  and the numbers were carried over.

**5. Stale or false texts after 2026-12-01 (quality).**

- `splits_group_leakage` is called accepted in the CC of 12-01, `splits_comment`, bullet 4 and the PR body. The
  Outcome says "four are raised and all four are accepted". Today's check raises none and accepts two.
- Bullet 16 tells readers to disregard a "learnability" line of -1.5. Today's group probe prints linear 0.237, random
  forest 0.456, LightGBM 0.485, 5-NN 0.273.
- "Holding a laboratory out costs 0.163 (0.489 against 0.652)": the probe's random side scores all 3,512 rows,
  standards included. Like for like (a random 3-fold split over the same 1,175 unknowns, everything else trains):
  0.612 against 0.480, a cost of about 0.13 .
- Claims 6 and 41 (0.000) against claim 48 (-0.011): I measure -0.011.
- Bullet 3 still says "a rename is an issue for the curator".

**Questions (not tested)**

- Table 3's N = 35 for sAg@532 means 7 bench sets. The table holds 8 (P01, P03, P07, P08, P14, P15, P17, P18). P07 has
  only 55 standards and 6 blanks. Which set did the study leave out, and why? The answer is in the supporting
  information, which nobody has read. It bears on the rows-kept decision.
- `labcode` as an input under the warm start: +0.029 R2, better on 26/30. USE-10 makes a known bench's identity
  legitimate, but LEAK-33 excludes a coarsening of the group key. That is a question for the curator, not a finding.

**Gaps looked at and found sound**

- TP-11, the score against the field: warm LightGBM per unit, on the accepted curves, reaches 21.4% of the calibration
  range. The paper's Table 3, pooled by N, gives 22.1%. In line. My univariate replication of the source's method
  (715-750 cm-1 area, own C1-C9, no EMSC) reaches 29.9%.
- Normalisation: the paper divides by "the range of the concentration values of the calibration references". All
  four ladders are nine equal steps with C1 = top/9, so dividing by the maximum or by the range differs by a uniform
  9/8. No effect on rankings.
- MET-18: on the normalised target the substrate mean scores R2 -0.011, so no method group carries the score and the
  pooled RMSE stands.
- The scored population's levels carry nothing: a constant equal to the training X mean gives RMSE 0.311, against the
  dummy's 0.313. Snapping predictions to the X levels makes them worse (0.234).
- Fold coverage: every test (fold, method) cell has at least one other lab of that method in training (the minimum
  is 1, for cAu@785 and sAu@785).
- Dedup: joining by spectrum finds every shipped row once in the raw table.
- Target levels: 16 distinct scored values (5 per substrate), 195 units. TP-5 counts classes, so it does not apply.

**The decisions**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 1 Ship on the transfer framing | Andrej 11-27 | under today's split, transfer is not what is scored | own only vs warm, two representations | no experiment / own 0.477 vs warm 0.480; SG+SNV 0.580 vs 0.581; cold 0.069 / 0.297 | **weakened** | USE-1, SPLIT-23 |
| 2 All 534 bands, gaps kept | Andrej 11-27 | cut to 355 | bands355 on today's task | none / 0.472 vs 0.480 | stands | CLEAN-26 |
| 3 Rename | Andrej 11-27 | - | - | - | stands | - |
| 4 Drop substrate and laser (superseded by 5) | Andrej 11-27 | - | bands only vs with both | superseded / 0.458 vs 0.480 | stands as superseded | LEAK-10 |
| 5 Range-normalised target, substrate and laser back | Andrej 12-01 | max vs range; pooled over methods | substrate mean; paper's wording; uniform 9/8 | 0.000 / -0.011 | stands | MET-3, MET-5, MET-18 |
| 6 Warm start, unknowns scored | Andrej 12-01 | its reason "the training side still holds every other bench" | cold / warm / own | "not measured" / +0.41 R2 raw, +0.28 SG+SNV; other labs +0.00 | **weakened** (the choice stands on SPLIT-23, its stated reason does not) | SPLIT-23, USE-10 |
| 6b Group key `["labcode","sample"]` | Andrej 12-01 | ships an exact lookup; changes no fold; turns off two checks | prep lookup; fold build; inner validation | "0 of 30 folds straddle" / lookup R2 1.000 on 30/30; inner 0.455 vs outer 0.480 | **falls** (the literal `sample`; the grain stands) | LEAK-33, LEAK-10 |
| 7 Drop `batch` | Andrej 12-01 | under the warm start, batch is a bench fact | warm + batch | batch-mean R2 0.00006 / dRMSE +0.0002, 13/30 | stands | CLEAN-22 |
| Rows: 4 duplicates dropped | definition | - | join by spectrum | 4 / 4 | stands | LEAK-19 |
| Rows: 225 rejected-curve rows kept | panel mediator 11-30 | the study rejected them | not re-tested; an 8th sAg@532 set is unexplained | - | stands (question) | CLEAN-11 |
| Columns out: method, conc, replica, batch, type | definition | - | - | - | stands | LEAK-10, CLEAN-22 |
| labcode, sample outside the inputs | definition | `sample` ships | finding 3 | - | **falls** for `sample` | LEAK-33 |
| Prediction unit `row` | definition, never argued | the source scores one value per (lab, method, solution) | Table 3 N; per-unit score | - / per unit 0.628 vs per row 0.480 | **falls** | SPLIT-23 |
| Prediction point text ("never seen") | definition | the bench's own spectra train | - | - | **falls** (text) | writing |
| Split 10 x 3 over labs | definition | - | fold coverage | - | stands | SPLIT-1 |
| Metric rmse (source) | Andrej 12-01 | - | TP-11 | - / 21.4% vs 22.1% | stands | MET-5, TP-11 |
| Accepted warnings | definition, CC 12-01 | texts name a warning not raised; the key turns off `groups_test_groups_few` | check.txt | "four accepted" / two | **weakened** | writing |
| Kept leak LEAK-9 + protocol line | panel 11-30 | the size is stale and the key hands it over | `avg_group`, `rank_group` | +0.086 R2 / +0.21 R2 | **weakened** | LEAK-9, LEAK-30 |
| "Lab held out costs 0.163" | CC 12-01 | the random side scores other rows | random split over the X rows only | 0.163 / about 0.13 | **weakened** (direction holds) | EV-1 |
| Bullet 16 "artifact" | CC 12-01 | the probe changed | today's group.log | -1.5 / +0.237 to 0.485 | **falls** (stale) | - |
| Panel: the score is not series recognition | mediator 11-30 | - | substrate mean on today's target | 0.355 raw / -0.011 | stands | - |
| Fit approximate, `Not Representative` | Andrej 11-27 | - | - | - | stands (re-read with issue 1) | USE-1 |

**Per decision weakened or fallen: what to do**

- **Issue 1 and issue 6's reason.** See finding 1. The earlier decision was A, cold transfer; B, the warm start, was
  then taken for the source's design. The alternatives: rewrite the framing as in-house calibration and re-decide
  issue 1 on that ground (my recommendation, A in finding 1), switch to a cold start scored on the unknowns (B), or
  retire (C). Reflection: evidence missing. A weighing done on "transfer" that the measurement now tips.
- **The group key (6b).** See finding 3. Recommendation: an opaque per-(lab, solution) id, `sample` dropped, and
  `groups_test_groups_few` accepted with the 5-lab reason. Reflection: rule gap in LEAK-33. The check results were
  not re-read after the key changed.
- **Prediction unit.** See finding 2. Recommendation: group-unit scoring on (lab, method, solution), mean aggregation.
  Reflection: a question nobody asked.
- **The accepted warnings, the LEAK-9 size, the 0.163, bullet 16.** Re-measure on today's task and rewrite (findings 4
  and 5). Reflection: the evidence went stale after the changes of 12-01. Rule suggestion for the review workflow: a
  change of target, scored rows or group key re-runs the probes and re-checks every number in the notes and the
  accepted-warning texts in the same edit.

</details>

<details><summary>Second round 2026-12-11: Claim audit</summary>

**Claim auditor, fresh panel (phase A), raman_adenine_interlaboratory, 2026-12-11.** Today's definition. I did not read the record's `## Review` or the decisions on trial. The models are untuned LightGBM (300 trees, lr 0.05, the probe's settings) on the 534 raw bands plus substrate and laser, run on the 30 shipped splits unless a row says otherwise. Paper: Fornasaro et al. 2020 (PMC7997108). Zenodo record 3572359, including `Dataset.zip` (47 MB).

**Headline.** The counting claims hold, and so do the dedup, the scored population and the headline model (LightGBM R2 0.487 against the claimed 0.489). The declared metric is computable and on the source's scale. Five findings change what the definition says or measures:
(1) The use case and time basis describe a cold start, but the split is a warm start. Cold, LightGBM falls from R2 0.487 to 0.060.
(2) The source scores one residual per test sample (lab x method x solution), not per spectrum. The definition calls the source's own unit a LEAK-9 exploit. Averaging per solution moves R2 from 0.487 to 0.618.
(3) On today's target the LEAK-9 channel is worth +0.22 R2, not 0.086.
(4) `sample` ships in the frame. On today's target it alone carries 99.88% of the target's variance, yet the text says it is dropped.
(5) Several value claims are stale or turned around on today's target: the colloidal methods are now the strongest, the group-probe "artifact" is gone, and the ridge ladder does not reproduce.

**Claims table**

| # | Claim (short) | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | Question: concentration from a SERS spectrum, unseen lab | DEF question | Compare with `_make_splits` | holds with a caveat (see 13) | "Never seen" holds for the scored spectra. The lab's own standards are in training | USE-1 |
| 2 | Study aim quote; decision is to trust a transferred calibration or build in house | DEF use_case | Paper abstract; cold vs warm runs | quote holds; the decision does not match the split | Abstract: "we tried to define a methodology to assess the reproducibility and trueness of a quantitative SERS method". A transferred calibration is a cold start, but the split is warm (see 13) | USE-10, SPLIT-23 |
| 3 | Row = one spectrum, one substrate piece or one colloid batch | DEF row | Raw cell sizes; paper | holds | Colloidal: 285 cells x 3 rows, batches 1-3. Solid: 288 cells of 9 (3 substrates x 3 spots). Paper: "three different substrates for each sample" | - |
| 4 | Target = fraction of the calibration range; a few unknowns sit just above 1 | DEF predicted | Target min/max | holds | 0 to 1.0111. 42 rows above 1, all cAg X5 (1.82/1.80) | MET-3 |
| 5 | Known: spectrum, substrate, laser | DEF known | `task.X` columns | holds | 536 features: 534 bands + substrate + laser. `labcode` and `sample` are excluded | LEAK-10 |
| 6 | Substrate alone R2 0.000 (norm.), 0.355 (raw) | DEF known | Substrate-mean predictor fit on train, 30 folds | holds | Norm.: -0.0107 per fold (dummy -0.0113), eta2 0.0003. Raw: 0.366 per fold, eta2 0.3551 | LEAK-10 |
| 7 | Split: whole labs held out; own standards train, unknowns scored | DEF split | Splits | holds as built | Each fold has 5 test labs. 631-899 (mean 779) of the held-out labs' own rows train | SPLIT-1 |
| 8 | Four cuts read as one table from Zenodo | DEF changes | `_load_raw` | holds | Reads `ILSdata.csv`, 3,516 rows | PROV-8 |
| 9 | Dropped: the solution's identity, among others | DEF changes; README "Our changes" | Frame columns | **refuted** | `sample` ships in the frame as a group column (README sample rows, categorical list). It is excluded from `task.X` only | LEAK-10 (house rule: group column never a feature) |
| 10 | Fit approximate: model analyte, transfer question real | DEF fit | Judgment | holds as a judgment | `Not Representative` marker set | USE-2 |
| 11 | Mirrors the study: calibrate on the standards sent, scored on the 1,175 unknowns "as the participants were" | DEF fit_reason | Training composition; LightGBM without other labs' unknowns | **partly refuted (wording)** | The model also trains on 725-855 labelled unknowns (X1-X5) from the 10 other labs, which no participant saw. Measured effect is nil: R2 0.481 without them against 0.487 with them | USE-1 |
| 12 | Zenodo DOI, CC BY 4.0, 2019, paper DOI | DEF sources | Zenodo API | holds | 2019-12-16, cc-by-4.0, isSupplementTo 10.1021/acs.analchem.9b05658 | PROV-1 |
| 13 | UnseenGroup: "a laboratory that did not take part in building the model … held out with all their spectra" | DEF time_basis | `_make_splits`; cold vs warm LightGBM | **refuted** | The held-out labs' blanks and standards train (779 rows per fold on average). Warm R2 0.487 (SD 0.124); cold, with those rows removed, R2 0.060 (SD 0.259) and RMSE 0.298 against the dummy's 0.313 | USE-10 (Must), SPLIT-23 (Must) |
| 14 | No date; concentration does not change | DEF time_basis | Columns | holds | No time column | - |
| 15 | Substrate batches are a bench property, not a calendar | DEF time_basis | Raw cells; paper | holds loosely | On solid rows `batch` is which of the three substrates measured per sample, a replicate rather than a lot | - |
| 16 | Three colloid lots made centrally, each on both sides of every fold | DEF time_basis | Batch labels per lab | holds as far as testable | Batches 1, 2 and 3 each appear in all 13 colloidal labs. Paper: colloids "provided by the University of Padova", "three different batches". Physical identity of a lot across labs cannot be checked | - |
| 17 | CSV holds every spectrum with metadata, isSupplementTo | DEF download | Zenodo | holds | Zenodo description lists the nine metadata columns | - |
| 18 | Split leaf L-PLACE.groups | DEF split_leaf | split_tree.md | **weakened** | The leaf reads "Whole places or groups held out with all their units and occasions". The split keeps each held-out lab's standards in training, so it departs from the leaf (see 13) | SPLIT-23 |
| 19 | 3,516 spectra, 534 bands 400-1,999, columns | DEF comments | Raw | holds | (3516, 543), bands 400 to 1999 | - |
| 20 | Prediction point | DEF comments | - | holds | Consistent with the features | - |
| 21 | RamanBench files 225/630/810/1,851 lack lab, batch and solution | DEF comments | Raw counts by substrate | counts hold; contents untested | cAu 225, cAg 630, sAu 810, sAg 1,851. The RamanBench files were not downloaded | PROV-8 |
| 22 | Name historical, rename is an open issue | DEF comments | `unique_name` | **refuted (stale)** | Already renamed (CC 2026-11-27) | - |
| 23 | A lab split across sides "which the grouped check reports and the definition accepts" | DEF comments | the check; group straddles | **refuted (stale)** | 0 warnings, 2 ignored (`splits_rows_never_tested`, `dataset_spectrum`). 0 of 30 folds have a (lab, sample) group on both sides | - |
| 24 | "Two columns are dropped": `sample` and `method` | DEF comments | `_clean` | **refuted** | `method`, `replica`, `batch`, `type` and `conc` leave the frame. `sample` stays | - |
| 25 | Each lab prepared its own solutions to fixed levels; 0 of 60 pairs ambiguous; solution alone 50.6% of the target's variance | DEF comments | Paper; eta2 | pairs hold; **50.6% refuted on today's target** | Paper: "all the participants prepared one calibration set … and one test set", "Only the OL knew the concentration of the test samples". eta2 of `sample` is 0.5058 on the raw concentration but **0.9988** on the shipped target | LEAK-10 |
| 26 | `method` = substrate@laser | DEF comments | Raw | holds | True on all 3,516 rows | LEAK-10 |
| 27 | `type` separates blank/cal/unknown | DEF comments | Raw | holds | blank=C0, train=C1-C9, test=X1-X5 | - |
| 28 | Substrate and laser carry no bound | DEF comments | Substrate x laser mean predictor | holds | R2 -0.0110 against the dummy's -0.0113 | LEAK-10 |
| 29 | Colloidal `replica` empty; `batch` = replicate letter | DEF comments | Raw | holds | Replica NA on 100% of colloidal rows; 3 batches per cell | - |
| 30 | Spectrum `special_features`, raw | DEF comments | Definition | holds | `Spectrum(state="raw")` | CLEAN-26 |
| 31 | 179 rows with gaps (P15 16.70%, P07 3.74%), 355 complete bands | DEF comments | Shipped frame | holds | 179 (134 P15, 45 P07); 0.1670, 0.0374; 355 | CLEAN-26 |
| 32 | Four spectra doubled, differing in batch or replicate; first kept | DEF comments | Raw + archive | holds | 8 rows; the archive files are byte-identical pairs (cmp) | LEAK-19 |
| 33 | 3,512 rows, 15 labs, 43 concentrations 0-9, 234 blanks | DEF comments | Raw/shipped | holds | 43 distinct, 234 at 0 | - |
| 34 | Ranges 0.9/1.8/4.5/9.0; target 0-1.011; "five unknowns per substrate … off the standards' grid, one of them just above the top standard" | DEF comments | Pivot of sample x substrate | ranges hold; **grid claim refuted** | X4 equals C7 exactly for cAg (1.40), cAu (0.70) and sAg (7.00). Only cAg's X5 (1.82) is above its top standard; cAu 0.89, sAg 8.87 and sAu 4.20 sit below | - |
| 35 | Plain RMSE on the normalised target is the study's criterion | DEF comments | Paper Tables 1 and 3 | **weakened** | The scale holds. The unit does not: the study's RMSEP has "N … the number of samples in the TEST set", with N = 25/35 per method = labs x 5 test samples, so one residual per lab x method x solution. The study also reports per method and does not pool methods (see M rows) | MET-1, MET-2, SPLIT-23 |
| 36 | `Dataset.zip`: same 3,516 on native axes, median step 1.08, out to 400-4,000; CSV faithful to 0.1-2% | DEF comments | Read all 3,516 TXT, interpolate | holds in substance; numbers off | Median step 1.34 per file. Axes run -159 to 4,832. Median deviation 0.25%, 95th percentile 0.95%, 2 files above 2% (P03 sAg@532, P06 sAu@785) | CLEAN-26 |
| 37 | Four curves rejected (P14 cAg@532, cAg@785, cAu@785; P06 sAu@785); three present, 225 rows; 3,516 analysed | DEF comments | Paper; raw | holds | Paper quote matches. In the table: 45 + 45 + 135 = 225; P14 cAu@785 absent. 39 lab-method sets = "39 data sets (3516 spectra)" | CLEAN-11 |
| 38 | P10 cAg@532 and cAu@785 (parafilm) absent | DEF comments | Raw | holds | 0 rows each | - |
| 39 | 2,103 standards, 234 blanks, 1,175 unknowns; test 320-450, train 3,062-3,192 | DEF comments | Splits | holds | Exact | - |
| 40 | LEAK-9 kept: honest 1.849, gamer 1.658 (+0.086 R2), block scaling 1.704, averaging repeats 1.724 | DEF comments | Old target not rebuilt; oracle on today's target | numbers untested (old target); **size understated today** | Warm LightGBM RMSE 0.221 (R2 0.487). Averaging per (lab, method, sample) gives 0.190 (0.618). Ranking each block's solutions onto the X levels the training labels give: 0.161 (0.710, +0.222). Averaging is the source's own unit (see 35) | LEAK-9, SPLIT-23 |
| 41 | Series cAu 0.90, cAg 1.82, sAu 4.50, sAg 9.00; substrate R2 0.355 raw / 0.000 norm. | DEF comments | Pivot | **cAg value refuted (minor)** | The cAg series tops at C9 = 1.80; 1.82 is X5. The code uses 1.80 correctly | - |
| 42 | LightGBM 0.489 (SD 0.121), RF 0.453, linear 0.292, best band 0.025, 100% of splits | DEF comments | Today's task probe; own run | holds (band drifted) | Probe: 0.489 / 0.453 / 0.292 / single band 0.039, 100%. Own run 0.487 (SD 0.124) | TP-2 |
| 43 | Lab held out costs 0.163 (0.489 vs 0.652) | DEF comments | Today's group probe | holds approx. | IID 0.666, grouped 0.489, gap 0.177 (3 repeats) | SPLIT-4 |
| 44 | Ridge ladder raw -0.379, SNV 0.369, SNV+SG 0.349; derivative adds nothing; no rung reaches LightGBM | DEF comments | Ridge(alpha 1) with median imputation and standardisation, 30 folds | **not reproduced** | Raw 0.233, SNV 0.132, SNV+SG 0.078: the order turns with the pipeline. "No rung reaches 0.489" holds. The pipeline behind the claim is not stated | EV-8 |
| 45 | Per lab, ridge raw: median 0.161, 10/15 > 0, best 0.493, worst -3.135 | DEF comments | Same ridge, R2 per lab against its own mean | **not reproduced** | Median 0.242, 13/15 > 0, best 0.641 (P04), worst -0.752 (P07). Warm LightGBM: median 0.603, P07 -0.963 | EV-8 |
| 46 | Group probe "learnability" -1.571/-1.503/-1.491/-1.560 is a zero-fill artifact | DEF comments | Today's group probe | **refuted (stale)** | Today the probe prints linear 0.237, RF 0.456, LightGBM 0.485, 5-NN 0.273, "per row"; the artifact is gone | EV-3 |
| 47 | Split gap unaffected | DEF comments | the group probe | holds | 0.666 vs 0.489 | - |
| 48 | Raw: honest 0.601, substrate 0.355; norm.: substrate -0.011 | DEF comments | Base run | norm. holds; raw 0.601 untested | -0.0107 per fold (as 6: 0.000 is eta2, -0.011 is per fold) | - |
| 49 | Old target per method; "the three colloidal methods … are where this dataset is weak; the solid substrates carry it" | DEF comments | Warm OOF per method, today's target | **refuted on today's target** | R2 against the method's own mean: cAu@785 0.781 and cAg@785 0.639 (the best two), sAg@785 0.620, sAg@532 0.402, cAg@532 0.399, sAu@785 0.340 (the worst) | TP-2 |
| 50 | Metric rmse, source, original RMSEP, doi | DEF metric | the check, task.json | holds | As declared; inputs {} | MET-11 |
| 51 | RMSEP named the single acceptability criterion; SEP and bias beside it (Table 1) | DEF metric | Paper | holds | "enabled us to characterize a SERS method by a single acceptability criterion" | MET-5 |
| 52 | Table 3 normalised by each method's calibration range; non-normalised in SI | DEF metric | Paper | holds, with an inconsistency in the source | Methods: "using the range of the concentration values of the calibration references"; Table 3 footnote: S8. The Fig. 7 caption says "the range of the reference values in the test set" | MET-3 |
| 53 | Never-tested rows are exactly the blanks and standards | DEF accepted warnings | Splits | holds | Ever scored 1,175, all X; the 2,337 never scored are all C0-C9 | MET-2 |
| 54 | Missing pattern alone -0.007 | DEF accepted warnings | the leak probe | holds in substance | Missing indicator alone -0.011 = the dummy | LEAK-15 |
| 55 | One group = one prepared solution at one lab; 225 groups of 6-21 | DEF grouping | (lab, sample) vs concentration | counts hold; **"one solution" refuted** | 182 of 225 groups hold more than one concentration and 195 span more than one substrate (P09 C1: 0.2, 0.1, 0.5 µmol/L on cAg, cAu, sAu) | SPLIT-24 |
| 56 | Whole solutions keep a repeat off both sides; lab too coarse | DEF grouping | Straddles | holds trivially | The folds are drawn over labs anyway; 0 straddles | - |
| 57 | 5 of 15 labs per fold; only the five unknowns scored | DEF grouping | Splits | holds | - | - |
| 58 | Each spectrum predicted on its own (row, context none) | DEF grouping | task.json; paper | holds as built; **departs from the source's unit** | See 35 | SPLIT-23 |
| 59 | 10x3; 320-450; 3,062-3,192; 1,175 | DEF splits_comment | Splits | holds | 30 distinct test-lab sets; each lab tested 10 times | - |
| 60 | Lab split "which the grouped check reports and the definition accepts" | DEF splits_comment | the check | **refuted (stale)** | As 23 | - |
| 61 | Nothing a model sees about a scored row was measured on that row | DEF splits_comment | Splits | holds | 0% exact copies; the held-out lab's standards are other solutions | LEAK-17 |
| 62 | Protocol: no use of other test rows | DEF splits_comment | Text | holds as a protocol | It also forbids the source's own per-sample combination (see 40) | LEAK-9 |
| 63 | `sample` + substrate is an exact lookup; stays as a group column; no model reads it | DEF module comment | the prep's lookup; `feature_columns` | holds | Lookup from the training side: RMSE 0.0000, R2 1.0000, coverage 1.000. `task.X` excludes it | house rule |
| 64 | Lab is the grouping key, never an input | DEF `_feature_types` | `task.X` | holds | - | - |
| 65 | 534 bands 400-1,999, missing where not covered | DEF special_features | Frame | holds | - | - |
| 66 | CC 12-01: LightGBM 0.489, spread +0.195, cost 0.163, ridge ladder | REC CC | Probes; own run | holds except the ladder | Spread +0.195 (paired SE 0.016) in today's probe; ladder as 44 | - |
| 67 | CC 12-01: `splits_group_leakage` accepted in the definition | REC CC | Definition | **refuted (stale)** | Not in `accepted_check_warnings`; not raised | - |
| 68, 69, 71 | Panel/old-target numbers (1.658 vs 1.849; R2 0.601/0.603/0.281; RF 2.196 vs 2.794; 0.341/0.272/0.456) | REC CC, Assessment | - | untested: superseded target and split | Today's equivalents in 40, 42, 13 | EV-8 |
| 70 | Check: "four are raised and all four are accepted" | REC Review Outcome | the check | **refuted (stale)** | 0 warnings, 2 ignored. 225 groups, so no group-count warning | - |
| 72 | Screening: calibration and test samples "prepared centrally" | REC screening | Paper | **refuted** | "all the participants prepared one calibration set … and one test set" from centrally provided materials (the DEF's version, 25, is right) | - |
| 73 | "more about methodology than performance"; per-lab linear calibration on 715-750 | REC screening | Paper | holds | Quotes found; "integrated area of SERS intensity between 715 and 750 cm-1" | - |
| 74-77 | Screening regime, metric, risks, cut size | REC | - | superseded, or holds (77: 225 x 534 cAu) | - | - |
| 78 | Collection 2018-07 to 2018-10 | REC front matter | Paper; zip dates | holds | "active participation was from July to October 2018". Archive file times run to 2018-12 (73 P15 files): upload times | - |
| 79, 83, 84 | Rule and weighing lines | REC | - | judgments, not testable | - | - |
| 80 | Single band 730-739 on 27/30; no exact copies; 1-NN 0.011 | REC | the task and leak probes | holds (29/30 today) | 733x16, 736x7, 730x4, 739x2; 1-NN all 0.011 | - |
| 81 | Spread +0.195 (SE 0.016) | REC | the task probe | holds | - | - |
| 82 | Colloidal methods below their own mean even inside the block | REC | Per-method warm OOF | **refuted on today's target** | As 49 | - |
| 85-89, 91, 92, 94, 96, 98, 99 | Old-target panel numbers | REC review answers | - | untested: superseded target/split | Today: cold R2 0.060 vs warm 0.487 (the analogue of 87) | EV-8 |
| 88 | 0 of 30 folds with a group on both sides | REC | Splits | holds | 0 | - |
| 90 | Duplicates byte-identical; method = substrate@laser; blanks 0 | REC | `cmp` on archive | holds | 4 of 4 pairs identical | LEAK-19 |
| 93 | 30 distinct training sides and test-lab sets, each lab 10 times; 1-NN -0.097 | REC | Splits; the leak probe | holds | 30 sets; 10 each; closest tenth -0.097 | - |
| 95 | 95.1% of spectra have their nearest neighbour in their own lab | REC | NN on SNV spectra | holds | 0.951 after SNV (0.909 standardised raw) | - |
| 97 | Raw-state: solution 0.5005, …; lag-1 0.950 | REC | the raw-state leak probe | **stale** | Today: `conc` 0.9415, `type` -0.0001, `method` -0.0107. `sample` is no longer a dropped column and is not scored. Lag-1 0.887 | - |
| 100-102, 105 | PR body: 3,512 / 15 labs / R2 0.489 / 0.163 | PR | As above | hold | - | - |
| 101 | "nothing crosses a fold" | PR | Straddles | holds for the group key | Not for the lab (13) | - |
| 103 | "The solution id … dropped" | PR | Frame | **refuted** | As 9 | - |
| 104 | "0 warnings"; accepted include "a laboratory is split across the two sides" | PR | the check | **half refuted (stale)** | 0 warnings holds; that acceptance no longer exists | - |
| 106 | No test row has an exact copy in training | PR | the leak probe | holds | 0.0% | LEAK-16 |
| 107 | PR body does not name the adenine LEAK-9 kept leak | PR | `gh pr view` | holds | Line 180 names ecoli and fuel only | writing |

**Metric (MET-1, MET-2, MET-3, MET-15)**

| Check | Result | Evidence |
|---|---|---|
| Source names the original | holds | RMSEP, "a single acceptability criterion" (Comparison among Methods), Table 1 |
| Params / scale (MET-3) | holds | Range scaling by the calibration references. Whether C0 counts as a reference, the divisor changes by 1.125 for all four substrates (C1 = top/9), so model ranking does not change. The Fig. 7 test-set range would give 0.83-0.89 of the top, which only moves the method weights slightly |
| Unit of evaluation (MET-1, MET-2; SPLIT-23) | **departs** | The study scores one residual per test sample per lab and method (Table 1: "N is the number of samples in the TEST set"; Table 3 N = 25/35 = labs x 5). The task scores 1,175 spectra (9 or 3 per solution, 65 solutions per test fold on average). The paper's main text does not say how the replicates were combined (the SI may) |
| Aggregation | departs, harmless | The study reports per method and does not pool. The task pools six methods, so sAg rows are 52.8% of the scored rows and 54.1% of the warm model's squared error. MET-18 does not apply: the normalised target leaves no between-substrate variance (eta2 0.0003) |
| Computable per fold (MET-2) | holds | Dummy scored by `task.score` on all 30 folds: RMSE 0.3127 (0.3034-0.3187); `task.score` equals my RMSE. Each fold has 320-450 rows, 5 labs, 2-4 substrates, 4-6 methods. No inputs, no weight, MET-15 n/a |
| Means the same as at the source (MET-2) | holds on the scale | Field check (TP-11): warm LightGBM per method, per solution (rejected curves out) 13.6-23.3% against the study's 13-29%. The study's own procedure (a line on the 715-750 band area, fit on each bench's own C0-C9) reproduces 11-26% per solution, per-row R2 0.395 with SNV |

**Refuted and untested, ranked (validity first, Must first)**

1. **P3/P4, USE-10 and SPLIT-23 (Must): the use case and time basis say cold start, the split is warm** (claims 2, 13, 18; 7 and 11 are the warm side). The `use_case` asks whether "a calibration built elsewhere survives its own bench", and the `time_basis` holds a lab "that did not take part in building the model … with all their spectra". The split puts 631-899 of the held-out labs' own rows in training. That choice is worth +0.43 R2: warm 0.487 against cold 0.060, where cold barely clears the dummy (RMSE 0.298 against 0.313). The warm start is the study's own situation and is defensible, but the text describes the other task.
   *What it changes:* what the benchmark says it measures. *Mildest remedy:* rewrite `use_case` and `time_basis` (and note the departure from L-PLACE.groups) as the warm-start question: does a model pooled from other benches plus my own standards beat a line on my own standards? The data answers it: per-row R2 0.487 pooled against 0.395 for the study's in-house line with SNV. No change to the split.
2. **P4, SPLIT-23 (Must) and MET-1/MET-2: the source's unit is the test sample, not the spectrum** (claims 35, 58, 62, 40). The definition predicts and scores per spectrum and lists "averaging a prediction over the repeats of one solution" as a LEAK-9 exploit. The study's RMSEP has one residual per lab x method x test sample. Averaging per solution lifts R2 from 0.487 to 0.618 (RMSE 0.221 to 0.190).
   *What it changes:* the metric's unit and the protocol line. *Mildest remedy:* keep row scoring but say in the metric definition that the original is per test sample, and take averaging off the exploit list. The stronger remedy is the source's unit: a group on (labcode, substrate, laser, sample) with a per-group prediction and mean aggregation. Note the current key (labcode, sample) is not that unit (55). First read SI how the replicates were combined.
3. **P4, LEAK-9 (Should): the kept evaluation leak is understated on today's target** (40). An oracle that knows the blocks and ranks each block's five solutions onto the X levels the training labels reveal reaches R2 0.710 (RMSE 0.161) against an honest 0.487, which is +0.222, not the "0.086 of R2" carried from the old target. The protocol line remains the only closure.
   *Mildest remedy:* re-measure with a gamer that recovers the blocks from the frame and put today's numbers in the note. Remedy 2 changes this picture too.
4. **P4, LEAK-10 (Must, latent) and the house rule: `sample` ships while the text says it is dropped** (9, 24, 25, 103). On today's target `sample` alone explains 99.88% of the variance (eta2; 50.6% was the raw-concentration figure), and with substrate it is an exact lookup (R2 1.000). Only the group-column exclusion guards it; that holds today (`task.X` has 536 features without it). Any consumer that exports the frame without the task metadata gets the answer in a column.
   *Mildest remedy:* correct the text. If the curator wants defence in depth, ship an opaque group id (lab-and-solution codes that mean nothing across labs) in place of C0-C9/X1-X5.
5. **P6, TP-2 and EV-8: value claims stale or turned around on today's target** (49, 82, 46, 44, 45, 97, 42's single band).
   - The colloidal methods are now the strongest (cAu@785 0.781, cAg@785 0.639) and sAu@785 the weakest (0.340).
   - The group-probe "artifact" paragraph describes output the probe no longer prints (today 0.237-0.485).
   - The ridge ladder and per-lab numbers do not reproduce under a stated pipeline (raw 0.233 > SNV 0.132 > SNV+SG 0.078; per lab median 0.242, 13/15 > 0).

   *Mildest remedy:* drop or re-measure these paragraphs, and name the pipeline behind any ladder.
6. **P7 and documentation: stale or wrong facts** (22, 23, 60, 67, 70, 104 on check warnings and the rename; 34 and 41 on the unknowns' grid; 55 "one group is one solution"; 72 screening "prepared centrally"; 36 step and range).
   - X4 = C7 on three substrates, and only cAg's X5 tops its range.
   - 182 of 225 groups mix concentrations.

   *Remedy:* text edits.
7. **Untested:**
   - The old-target panel numbers (40's RMSEs, 48's 0.601, 68, 69, 71, 85-89, 91, 92, 94, 96, 98, 99), superseded by the target change of 2026-12-01; today's analogues are given above.
   - The RamanBench files' columns (21), not downloaded.
   - The physical identity of colloid lots across labs (16): the labels agree, but the paper does not say whether lot 1 is one batch shipped to everyone.
   - How the paper combined replicates (the SI was not read). This decides how strong item 2 is.

</details>

<details><summary>Second round 2026-12-11: Column audit</summary>

**Column auditor, fresh panel (phase A): raman_adenine_interlaboratory**

Read: `dataset.py` and README on `ramanbranch` (0afa7f14), the record's front matter and `## Comments` (not `## Review`, not `decisions.md`), the paper (PMC7997108), the Zenodo record, the probe outputs and the check. The cleaned frame was loaded with `data_foundry.probes.inputs.from_definition(..., raw=True)`.

**Verdict in one line.** No column is a leak and none is known only after the prediction point. The only label-equivalent column, `sample`, ships as half of the group key and is no input. The findings are about quality and documentation: the reason given for dropping `batch` gets the colloidal lots half wrong, and five passages of the notes contradict the code or today's probes.

**The files of the release**

| File | Read? | Reason given |
|---|---|---|
| Zenodo 3572359 `ILSdata.csv` (10.2 MB, 3,516 spectra) | yes, `_load_raw` | |
| Zenodo 3572359 `Dataset.zip` (47.2 MB, 3,516 native-axis TXT files; checked: 3,516 files) | no | curation_comments: the same spectra on each instrument's axis; the CSV is the study's common grid |
| RamanBench's four per-substrate files (225/630/810/1,851) | no | curation_comments (PROV-8): no laboratory, batch or solution |
| Paper SI Table S1 (the concentration levels) | no (not data) | the levels can be read from `conc` |

Every file has a reason, and the Zenodo API lists only those two files. One side note: the TXT files carry 2018 modification dates (2018-08-01 for P06, for example). That would be a per-spectrum time, but the task is grouped and does not need one, so it is not a finding.

**Column table** (the cleaned frame has 3,512 rows and 539 columns; the model gets 536 inputs: `substrate`, `laser` and 534 bands)

| Column | Meaning (source) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `conc_in_range` (target) | adenine concentration divided by the top standard C9 of its substrate's series (cAg 1.8, cAu 0.9, sAg 9.0, sAu 4.5). The paper normalises by "the range of the concentration values of the calibration references", C0 = 0 to C9 | the label. The divisor is a fixed design constant: `_clean` reads it from the `train` rows and raises unless it equals the design, so no fitted statistic is involved | float. The calibration standards fall on an exact grid of k/9. The unknowns are **not** exact rescalings across substrates (X1: cAg 0.128, cAu 0.100, sAg 0.103, sAu 0.104; X5: 1.011 / 0.989 / 0.986 / 0.933), so the scored rows take 16 distinct values | fine | MET (scale as the source's Table 3), LEAK-29 not triggered |
| `labcode` | participating laboratory P01-P18 (15) | yes | category; split key; not an input | fine | LEAK-33 |
| `sample` | solution code: C0 blank, C1-C9 calibration standards, X1-X5 blind unknowns. Each lab prepared these from a central kit to fixed levels | its code is known (the lab knows which vial it measures). Its value with `substrate` **is the label** | category; half of the group key; the container leaves it out of the features (`feature_cols` = 536; task.md: "The group column is not a feature") | fine as group metadata. **Question for the curator**: an id that encodes the label ships in `data.parquet` (see problem 1) | LEAK-33, LEAK-10 |
| `substrate` | cAg/cAu colloids (made by laser ablation in Padova, 3 lots per metal), sAg/sAu commercial nanopillar chips | yes, a bench fact | category, 4 levels | fine. Alone it scores R2 -0.011 against the normalised target (task probe dummy row; definition: 0.000) | USE-6, LEAK-37 |
| `laser` | excitation wavelength, 532 or 785 nm | yes | category, 2 levels (int 532/785 in raw). A bench label, so a category by meaning is right | fine | CLEAN-14 |
| `raman_400` ... `raman_1999` (534) | SERS intensity on the organisers' common 3 cm-1 grid, stored as integers; `state="raw"`, declared as `Spectrum` | yes (the measurement) | 354 int64 + 180 float64 (the float ones are the gap bands; `raman_742` is float without NA, cosmetic). Against a linear interpolation of the native files the CSV is within a median 0.06-1.0% of each row's range for every lab and method (4 rows per lab-method). Gaps: P07 cAg@532 1,801-1,999 (45 rows, 67 bands); P15 sAg@785 400-514 and the high end (134 rows, 179 bands). Both are instrument coverage. The adenine band at 715-750 is complete. The missing pattern alone scores -0.011 (leak probe) | fine; two notes below | CLEAN-26, CLEAN-11 |
| dropped `method` | `substrate`@`laser` | yes | an exact copy | dropped, right | CLEAN-5 |
| dropped `type` | blank / train / test. A function of `sample` (234 = C0, 2,107 = C1-C9, 1,175 = X1-X5, exact) | yes, but it marks the scored rows | read by `_make_splits` through a band-vector key, then dropped | right | LEAK-33 |
| dropped `conc` | concentration in micromoles per litre (the unit is in the SI, per the notes) | label | replaced by `conc_in_range` | right | |
| dropped `batch` | **two meanings**. On colloids it is the colloid lot ("three different batches of colloids for each metal", one spectrum per lot). On chips it is which of the three chips per solution ("three substrates, with three spectra from random locations on each") | yes, both (the bench knows the vial and the chip) | dropped as "the replicate letter under another name" | drop is harmless, reason half wrong (problem 2) | CLEAN-22, CLEAN-3 |
| dropped `replica` | a/b/c, a random location on a chip; empty on colloids (855 rows) | yes | dropped | right: a repeat index with no meaning across solutions; adding it changes RMSE by +0.0001 | CLEAN-3 |

Checks for a temporal task (missing share by period, `splits_feature_missing_in_test`) do not apply: the task has no time column and the regime is grouped. Missingness by laboratory is in the table above. The task has no training weight, so LEAK-41 and probe 22 do not apply. The dtype probe flagged 0 of 536 columns ("no codebook"), so there is no flagged column to answer.

**Measurements behind the table**

| Test | Result |
|---|---|
| `(substrate, sample)` mean from the training side, as a lookup for the scored rows | RMSE 0.0000, R2 1.000, coverage 100%, 30 splits |
| Shipped frame order: lag-1 autocorrelation of the target | -0.007 (raw order 0.887; the time probe's `sorted_by_target` reads the raw order only) |
| LightGBM, 300 trees, 9 shipped splits: shipped inputs, RMSE | 0.2216 (SD 0.026); dummy 0.3127 |
| + colloid lot (batch on colloid rows, missing on chips) | 0.2221: +0.0005, better on 2 of 9 |
| + `batch` on every row | 0.2221: +0.0005, better on 3 of 9 |
| + `replica` | 0.2218: +0.0001, better on 3 of 9 |
| Other labs' blind unknowns removed from training | 0.2222: +0.0005, worse on 6 of 9. Predictions within 0.005 of a training unknown level: 9.7% of scored rows. The shared design levels are no shortcut |
| Is the lot number the same lot across labs? Mean log-intensity offset by batch, within lab x laser x solution | cAg lot 2 +0.137 (SD 0.157 over 14 lab-lasers, about 3.3 SE), lots 1/3 -0.07; cAu lot 3 +0.074 (5 lab-lasers); chips sAg ±0.01, sAu ±0.03. So the colloid lot numbers name shared physical lots and the chip numbers do not |
| Duplicates dropped | the 4 pairs are all calibration standards (P09 cAg C4 and cAu C4 across two lots; P15 sAg C8 and P18 sAg C6 across two locations). None is scored, and the same concentration holds within each pair |
| Negative intensities | 28 rows, all P09 (27 sAu@785, 1 cAu@785), in the 1,660-1,999 cm-1 tail, down to -3,242. They are present in the native files (P09 sAu@785 CSV against native: median error 0.1% of range). They are not tied to the label (21% of C rows, 18% of X rows) |
| Flat spectra at P06 | 215 of P06's 225 rows have runs of 5-30 equal bands; sAu@785 rows span about 44 counts (952-996). The native step is 3.2 cm-1 and the CSV is faithful there (0.4% of range), so this is a weak bench, not damage. The study rejected P06's sAu@785 calibration |

**Problems, ranked (principles.md: validity before value before quality)**

1. **P4, question (LEAK-33 / LEAK-10): `sample` is the label and ships in the frame.** `(substrate, sample)` reproduces every scored target exactly (R2 1.000, RMSE 0.0000 on all 30 splits). The container keeps it out of the inputs, so the benchmark is honest under the protocol, and LEAK-33 is met. The risk is a harness that takes every column of `data.parquet` but the target. That harness scores perfectly here, where on most grouped datasets a group key is only an id. The folds are drawn on `labcode` (`grouped_splits(group_on="labcode")`). `sample` serves only to make the declared group "the solution at a laboratory", and the scored rows come from `type`, not from `sample`. Mildest remedy: ship the second half of the key as an opaque code. For example, map C0-C9 and X1-X5 to arbitrary tokens, or replace `[labcode, sample]` by one hashed `solution_id`. The groups, folds and scores stay identical. Or keep it as is and add one line to the notes that the group column alone is the answer. This is a curator's call; nothing is wrong under the rules as they read.

2. **P7, cleaning reason (CLEAN-22): `batch` is dropped for a half-wrong reason.** On chips it names which of three chips per solution, a repeat index, as the notes say. On colloids it names one of the three centrally made lots of each metal (the paper's words). The lot effect is shared across labs: cAg lot 2 is +0.137 log-intensity brighter on average over 14 lab-lasers. The bench knows the lot when it measures, so the colloid lot is neither leak nor copy nor meaningless id. It adds nothing measurable, though: +0.0005 RMSE over 9 splits, better on 2 of 9. Mildest remedy: keep the drop and correct the reason in `curation_comments` and the `_clean` comment. Suggested wording: "on chips the chip index; on colloids the lot, shared across laboratories but worth nothing measurable, +0.0005 RMSE". The alternative is to ship `colloid_lot` (missing on chip rows); by the measurement it is not worth the change.

3. **P7, documentation: five passages contradict the code or today's probes** (the README repeats each one):
   - `curation_comments` says "Two columns are dropped ... `sample` names the solution ..." and `task_summary.changes` says "Dropped: the solution's identity". But `sample` ships in the frame as a group column (`COPIED_OR_LEAKING = ("method",)`; README column list line 214). Remedy: say it stays as half of the group key and is no input. The code comment at lines 36-41 already says so.
   - `curation_comments` ("which the grouped check reports and the definition accepts") and `splits_comment` ("Why a laboratory is split across the sides, which the grouped check reports and the definition accepts"). Today's check reports 0 warnings, and `splits_group_leakage` is not in `accepted_check_warnings`; with the finer key nothing fires. Remedy: drop the clause or say why the check no longer reports it.
   - `time_basis` says "whole laboratories are held out with all their spectra, batches and replicates". But a held-out lab's 2,337 blank and standard rows (summed over labs) train. Remedy: one clause, "except its own blanks and standards".
   - "One probe number to disregard": the notes quote learnability -1.571 / -1.503 / -1.491 / -1.560. Today's group probe gives linear 0.237, random forest 0.456, LightGBM 0.485, kNN 0.273, so the probe no longer has that artifact. Remedy: delete the bullet or update it.
   - `task_summary.predicted` says "a few unknowns sit just above it". Only one level does: cAg X5 at 1.011. The other X5 levels are 0.989, 0.986 and 0.933. Also, the notes give the cAg range as 1.8 in one place and "cAg to 1.82" in another; 1.82 is X5, and the range is 1.8.

4. **P7, note only (CLEAN-11, CLEAN-26): two features of the spectrum worth one line in the notes.** P09's sAu@785 has negative intensities down to -3,242 above 1,660 cm-1 in 20% of its rows. They are as published, unrelated to the label, and unusual but not impossible for an instrument that subtracts a background, so they stay. P06's spectra are nearly flat (sAu@785 spans about 44 counts, with runs of up to 30 equal bands). That is a weak bench rather than damage; the CSV is faithful to the native files there. Neither needs a change.

**What holds.** No column comes into existence after the prediction point: the spectrum, the substrate and the laser are the bench's own, and the target is the prepared level. The divisor of the target is the design's own top standard, not a fitted statistic. The four dropped duplicate pairs are training-only standards. The shipped row order carries nothing (-0.007). The other labs' unknowns in the training side do not act as a lookup (+0.0005 without them). Every file of the release is either read or left out with a reason.

</details>

<details><summary>Second round 2026-12-11: Split audit</summary>

**Split auditor, fresh panel (phase A), `raman_adenine_interlaboratory`, 2026-12-11**

**Verdict: right with notes.** Which rows train and which are scored fits the study's own design, and SPLIT-28 backs it: a laboratory held out cold scores at the mean. The labels around it are wrong. The definition names leaf `L-PLACE.groups` with `UnseenGroup` and describes a laboratory "the model has never seen", but it ships a known-laboratory split: the held-out bench's own standards are in training. A second issue is the curator's to weigh: the bench identity is known at the prediction point but withheld, and a per-bench calibration fitted on that bench's standards alone beats the pooled models. None of this needs a re-split.

Data comes from `data_foundry.probes.inputs.from_definition(raw=True)`. Model runs use the first 3 repeats (9 splits) of the shipped 30. Models: LightGBM with 300 trees and learning rate 0.05 on the raw bands plus substrate and laser. Ridge: RidgeCV on a row-wise SNV, then a Savitzky-Golay first derivative (window 11), plus one-hot substrate and laser.

**The shipped split, measured**

| Fact | Value |
|---|---|
| Folds | 10 repeats x 3 folds over the 15 `labcode`s. Each repeat tests every lab once, 5 labs per fold |
| Scored rows per fold | 320 to 450 (mean 392), all `type == test` (X1-X5); 1,175 rows are ever scored |
| Scored groups per fold | 25 (5 labs x 5 unknowns) |
| Training side | 3,062 to 3,192 rows (87-91%), 200 (lab, sample) groups. 100% of each held-out lab's blanks and standards are in training. Train/test overlap: 0 rows |
| Methods | Every method in a test fold has at least 1 other lab in training (cAu@785 and sAu@785 at the minimum, 1) |
| Repeats | 10, as `checks/protocol.repeats_for` gives (3,512 x 2/3 = 2,341 < 2,500) |
| Time | No per-row date (study period 2018-07 to 2018-10). The time probe's `sorted_by_target` flag (Spearman with position 0.021, lag-1 0.887) comes from the table being sorted by lab, method and solution, not from a time order |
| Hidden groups | 0 key candidates. Near copies: 23.9% of rows in clusters at 0.85, gap grouped vs random -0.000 |

**The tree walk (SPLIT-36)**

The record's collection type is Experimental results (tags `Experimental Results`, `Samples: No Time Dimension`, `Entities: Recur`).

* `[EXP.meets]` The answer depends on which use case is read:
  - **The definition's written use case** ("whether a calibration built elsewhere survives its own bench", "a laboratory whose spectra the model has never seen") is "another laboratory". The walk goes to the Place step, then `[PLACE.several]` yes (15 labs, enough-groups check passed), and reaches **`L-PLACE.groups`**: "whole places held out with all their units and occasions", `UnseenGroup`. That is the leaf the definition names.
  - **The study's own situation**, which the split, the grouping text and `fit_reason` all adopt: each laboratory prepared a calibration set and a test set from the kit, "only the OL knew the concentration of the test samples", and each lab-method pair was fitted with its own straight line on the 715-750 cm-1 area (paper, PMC7997108). The model meets a new prepared solution at a bench that has calibrated. The walk goes to "a new item of the kinds the data contains", then `[EXP.repeated]` yes (9 spectra per solution: 3 batches or substrates x 3 replicates), then `[EXP.item-count]` yes (225 solutions), and reaches **`L-EXP.item`**: Grouped, `Timeless`, whole items held out. That item is exactly the declared group key (`labcode`, `sample`).
* **What ships matches `L-EXP.item`, not `L-PLACE.groups`.** The held-out lab is not held out "with all its units". Its 2,337 blanks and standards (across all labs) train in every fold. The README's `Time basis:` line still reads "whole laboratories are held out with all their spectra, batches and replicates", and that is false for what ships.
* The tests pass because both leaves are grouped. The leaf and its tag do not describe the split. `split_tree.md`'s table of definitions that ship another split is empty.
* A third reading ("another laboratory that arrives with its own calibration kit") fits no single answer at `[EXP.meets]`. That is for a reviewer if the curator wants it as its own branch.

**Problems, ranked**

1. **P3/P4, USE-10 (Must), SPLIT-23 (Must), SPLIT-36: the definition declares two regimes, new lab and known lab.** Evidence (LightGBM / ridge, mean R2 over 9 shipped splits, scored on the X rows):

   | Training side | n train | LightGBM R2 (RMSE) | Ridge R2 (RMSE) |
   |---|---|---|---|
   | Shipped (held-out lab's standards in) | 3,120 | 0.483 (0.222) | 0.390 (0.241) |
   | Cold start (held-out lab entirely out, `L-PLACE.groups` literally) | 2,341 | **0.004** (0.307) | **-0.106** (0.324) |
   | Cold start, other labs' unknowns also out | 1,558 | 0.017 (0.305) | -0.271 (0.346) |

   The cold start is worse than the shipped split on 9 of 9 splits for both families. The whole score comes from the held-out bench's own standards. A laboratory "the model has never seen" is predicted at the mean. Under SPLIT-28, a cold start with no signal is kept only where the use case allows known groups. The study's design does allow them (every participant had its kit), so the split's choice of rows stands. What does not stand:
   - the `question` ("a laboratory whose spectra the model has never seen");
   - the `use_case` decision "trust a transferred calibration or build one in house", which this score cannot separate;
   - `known`, which omits the bench's own labelled standards;
   - the `TimeBasis` text;
   - `split_leaf = "L-PLACE.groups"` with `UnseenGroup`.

   My own probe runs were untuned. SPLIT-28's specified-model check (grouped inner CV) was not run, because the cold start is not what ships.

   **Mildest remedy:** relabel, with no re-split. Two options:
   - (a) `split_leaf = "L-EXP.item"`, time basis `Timeless` ("the concentration of a prepared solution does not change; the use case is a new solution at a bench with its own standards"), and the question, use case and known rewritten to the study's situation (recommended);
   - (b) keep `L-PLACE.groups` and record the warm start as a departure in the `splits_comment` and in `split_tree.md`'s departure table, with SPLIT-28 as the reason.

   Either way the curator should be asked; a new branch is a reviewer's call.

2. **P3/P4, USE-3 and SPLIT-23 (what is known about a new group when predicting); a weighing call: the bench identity is known at the prediction point but withheld.** Under the shipped regime a laboratory knows that its standards are its own. `labcode` is half the group key, so the container drops it as an input. A model must recognise the bench from the spectrum, which a logistic regression on SNV-D1 does for 69.2% of scored rows (minimum 53.4%; chance is about 7%). The same 9 splits:

   | Model | Training data | R2 | RMSE | vs shipped LightGBM |
   |---|---|---|---|---|
   | In-house ridge (SNV-D1, per lab x method) | that bench's own standards only | **0.577** | 0.201 | better on 9 of 9 |
   | In-house straight line on SNV area 715-750 (the study's model) | same | 0.515 | 0.215 | better on 8 of 9 |
   | In-house LightGBM per lab | same | 0.456 | 0.229 | better on 3 of 9 |
   | Shipped LightGBM + `labcode` as input | shipped | 0.515 | 0.215 | |
   | Shipped ridge + per-bench slopes | shipped | 0.538 | 0.209 | |
   | Shipped LightGBM (as shipped) | shipped | 0.483 | 0.222 | |

   So the ten other laboratories add nothing a bench's own calibration does not already give. The benchmark as shipped partly measures how well a model guesses which bench a spectrum came from.

   **Remedy, the curator's call.** Either:
   - group on a built solution key (`labcode|sample`) and keep `labcode` as a categorical input (the folds over labs do not change); or
   - keep it withheld and say so in `known`, with the reason.

3. **P4 evidence, misread: "Holding a laboratory out costs 0.163 of R2 against a random split ... so the transfer is what the task measures"** (curation notes; group probe IID 0.666 against grouped 0.489). The gap comes from replicate spectra of one prepared solution, not from the laboratory. Scored on the same X rows with LightGBM over 3 seeds x 3 folds:

   | Split | R2 | RMSE |
   |---|---|---|
   | Row-random | 0.614 | 0.193 |
   | Grouped by solution-at-lab, folds random over items (no lab held out) | 0.434 | 0.225 |
   | Shipped | 0.483 | 0.222 |

   The item split also has fewer training rows. Holding labs out adds nothing measurable beyond holding the solution out. **Remedy:** reword the note. Holding out the solution (the item) is what the split delivers, and it costs about 0.17 of R2 against a row-random split.

4. **P5/notes, a factual correction.** The notes say "Five unknowns per substrate were prepared off the standards' grid". In the raw `conc`, X4 equals C7 on three of the four substrates: cAg 1.40, cAu 0.70 and sAg 7.00 µmol/L. sAu is the exception (X4 3.27, C7 3.50). So 3 of the 20 scored levels are calibration levels. This is no leak, since a bench knows its own C7. **Remedy:** correct the sentence.

5. **Wording now out of date (quality).** The `curation_comments` and `splits_comment` say that a laboratory split across sides is something "the grouped check reports and the definition accepts". Since the key moved to (`labcode`, `sample`), the check reports nothing: the check shows 0 warnings, and only `splits_rows_never_tested` and `dataset_spectrum` are accepted. The CC of 2026-12-01 still names `splits_group_leakage` as accepted. **Remedy:** reword.

**Attacks that found nothing**

* **Recurring target levels across labs (a hidden-group / label-recurrence check).** The unknowns' levels are fixed centrally, so every scored target value is a training label from other labs' unknowns: 100% of test targets, against 17.5% among the blanks and standards alone. Dropping the other labs' unknowns from training changes LightGBM RMSE by -0.0002 (worse on 4 of 9 splits) and improves ridge by 0.005. No leak.
* **The same prepared liquid on both sides.** It cannot happen: groups are whole and scored groups are only X groups.
* **Exact copies.** 0% of test rows have one in training (leak probe). Four duplicate spectra were already dropped inside one lab.
* **Group floor.** 15 labs, well above the three-group floor. The 10 repeats agree with the protocol code.
* **Temporal checks.** Not applicable (no time column; concentrations do not change with time). The time probe's flag is the sort order of the source table.
* **Transductive gaming (LEAK-9).** Measured by the earlier panel and covered by the protocol line in `splits_comment`. Not re-run.

</details>

<details><summary>Second round 2026-12-11: Domain practitioner</summary>

**Use-case reviewer (fresh panel, phase A): `raman_adenine_interlaboratory`**

I read the definition, its README, the record's front matter and `## Comments` (I did not read `## Review` or `decisions.md`), `use_case.md`, `metrics.md`, `spectra.md` and the paper (Fornasaro et al. 2020, PMC7997108). I ran one experiment on the participant kit's data and the shipped 30 splits.

**Fit: approximate. This stands (USE-8).** Adenine in buffer is a model analyte, so nobody acts on the number. The real question is the quantitative-SERS calibration one: should a bench use a pooled multi-lab model updated with its own standards, or its own univariate curve? The labels are prepared concentrations, which is ground truth from outside the spectrum (USE-1, USE-2 pass). USE-9 offers no direct reading, because the analyte stays a stand-in.

**How the decision is made today (from the paper).** Each participant built one straight-line inverse least-squares calibration per method on the band area at 715-750 cm-1, using its own standards. It then predicted its own five blind unknowns. The colloidal substrates were measured in 3 replicates, one per batch, and the solid substrates in 9 (three spots on each of three chips). Figures of merit were pooled per method across labs. Table 1's footnote says "N is the number of samples in the TEST set", and Table 3's N values (25, 35, 25, 35, 30, 25, which is 35 accepted curves x 5 unknowns) give **one residual per lab x method x unknown solution**, not one per spectrum. The four curves that failed system suitability (r2 < 0.6) were left out of the figures of merit.

**As the actor (a lab running the SOP on its own bench)**

1. **Inputs.** I have the spectrum, the substrate and the laser. I also always know **which bench I am** and which standards are mine. The shipped task drops `labcode` because it is a group column, so a model cannot link my scored spectrum to my own standards in the training side. I also know my colloid batch or chip (`batch`, dropped). Nothing shipped is unavailable at prediction time (USE-3, USE-6).
2. **Target.** The concentration as a fraction of the substrate's range is the study's normalised scale. Since the substrate is known, it is a lossless rescaling (USE-5). I want a number, so regression is right.
3. **Row vs decision.** **One row is not one decision.** I report one concentration per solution per method, from 3 or 9 replicate spectra the SOP makes me take. The test population (a new lab's blind unknowns, after it has calibrated on its kit) matches the study (USE-10, a known bench with its standards). However, the `question` text ("a laboratory whose spectra the model has never seen") contradicts the split, which trains on that lab's standards.
4. **Would I use it?** Only if it beats my in-house curve. It does, modestly (table below), and on most methods it sits at the level the field reports in Table 3 (TP-11). If it lost to the univariate baseline I would not trust it, and the record nowhere reports that baseline.

| model (30 shipped splits, 1,175 scored unknowns) | RMSE per spectrum | RMSE per solution (mean of replicates, one vote per lab x method x unknown) |
|---|---|---|
| LightGBM, shipped inputs (untuned, 300 trees) | 0.2206 | 0.1845 |
| LightGBM + `labcode` | 0.2144 | 0.1824 |
| study's in-house curve, 715-750 cm-1 area per lab x method | 0.2739 | 0.2073 |
| same with SNV before the area | 0.2411 | 0.1995 |
| training mean | 0.3127 | 0.3142 |

My reproduction of the study's curve gives a normalised RMSEP per method of 11-25%, against Table 3's 13-29%. LightGBM per solution gives 13.7-23.7% (repeat 0). Leaving out the four curves the study rejected moves every row by 0.001-0.004.

**Gaps between the dataset and the real decision, ranked by how much they change the task**

1. **Unit of scoring (MET-1, MET-2, MET-17).** The study's unit is the solution measured in replicate. The definition scores each spectrum, saying "as a laboratory reads one measurement at a time", which is not the SOP. Its LEAK-9 protocol line also counts "averaging a prediction over the repeats of one solution" as gaming, but that averaging is what the actor does. Scoring per spectrum has two effects. It charges replicate noise the lab averages out: the ML lead over the field's method shrinks from 0.053 to 0.023 (0.047 to 0.015 against SNV). It also weights the solid substrates (9 spectra per unit, about 75% of the scored rows but 100 of 195 units) three times more than the colloids. In my four models the ranking is the same under both units, so the size of the gap moves, not the order. This is the main gap.
2. **Lab identity withheld while the lab's standards train (USE-6).** The task is a lab with its kit, but the model is not told which training rows are that kit. The effect is small: +0.006 RMSE per spectrum without `labcode`, +0.002 per solution. The `question` wording should match the split, whichever way this is decided.
3. **Curves that failed system suitability are scored.** The study excluded them, and a lab whose curve fails r2 < 0.6 would not report. Measured effect is at most 0.004, so it only needs a note.
4. **`batch` dropped although it is known to the actor.** Not tested by me, and likely small.
5. **Model analyte.** This is inherent and is why the fit is approximate.

**What an expert would change**

- Score per solution. Use `prediction_unit="group"` with `aggregation="mean"` on (labcode, substrate, laser, sample), or at least a MET-17 unit weight on that key.
- Narrow the LEAK-9 protocol line. Averaging a lab's own replicates of one solution should be allowed; using other test solutions, their block structure or statistics over them should stay forbidden.
- Either ship `labcode` as an input (it is a seen category, since the lab's standards train) or rewrite `question` to say the lab is known only through its spectra.
- Report the study's per-lab univariate calibration on the 715-750 cm-1 band beside Table 3 as the field's reference (TP-11). It is the comparison the stated decision ("trust a transferred calibration or build one in house") actually asks for.
- Note that the rejected curves are scored and why.

**Does the metric score the decision? Partly.** RMSEP on the range-normalised concentration is the field's own criterion. It is what I would choose models by (MET-5: the paper names it as the single acceptability criterion), and its scale is right (MET-3). It is a value-scored rule, so MET-6 to MET-9 do not apply. The unit is wrong: the decision is per solution per lab x method, which is the source's N (MET-1, MET-2). I would use `rmse` on the mean prediction per (labcode, substrate, laser, sample), declared from context with RMSEP per spectrum named as the original (MET-11), or as the fallback a MET-17 unit-weighted `rmse`.

**Sources**

- Fornasaro et al., Anal. Chem. 2020, doi 10.1021/acs.analchem.9b05658, read via PMC7997108 (calibration method, replicates, Table 1 and 3 N, system suitability, Limitations).
- Zenodo 10.5281/zenodo.3572359, as the kit's `data.parquet`.
- Rules: `use_case.md` USE-1, -2, -3, -5, -6, -8, -9, -10; `metrics.md` MET-1, -2, -3, -5, -11, -17; `spectra.md` (Replicates); `definitions.md` (Grouping aggregation `mean` for replicate measurements).

</details>

<details><summary>Second round 2026-12-11: Blind review</summary>

**Verdict:** I would include it with changes. The spectra and target are real and match the source exactly, and there is real but modest signal. But `sample` must not be a feature, because together with `substrate` it fixes the target exactly. I would also move to a lab-level split, or at least defend the current one.

**What I checked against the source.** I downloaded `ILSdata.csv` from Zenodo 3572359. Its md5 matches the listed one (0f77151643c10f53d871e58bd973e485), and it has 3,516 rows.
- Every one of the 3,512 prepared rows matches a source spectrum, and no source spectrum is missing.
- The 4 rows that were dropped are exact duplicate spectra within the same lab, method and sample, labelled as different batch or replica entries. Dropping them was correct.
- The target is `conc / C9 conc` per substrate. The C9 concentrations are cAg 1.8, cAu 0.9, sAg 9, sAu 4.5. Rebuilt this way, the target matches `conc_in_range` with a maximum absolute difference of 0.0.
- This normalisation follows the paper (PMC7997108): "Residuals were normalized to the range of reference values".
- The source columns `method`, `type` (blank/train/test), `conc`, `batch` and `replica` were dropped. `method` is just substrate plus laser, so nothing is lost.

**Measured results.** LightGBM with 400 trees. "Group split" means 3-fold folds grouped by (`labcode`, `sample`), as in `task.md`.

| Setting | R2 | RMSE (normalised) |
|---|---|---|
| Predict the training mean (group split) | -0.01 | 0.319 |
| Look up substrate + sample, no spectra (group split) | 1.000 on rows whose key was seen in training (0.96 overall) | 0.062 overall |
| LGBM, all columns including `sample` (group split) | 0.981 | 0.043 |
| LGBM without `sample` (group split, 3 repeats) | 0.547 | 0.213 |
| Same, with spectra scaled per row (SNV: centre and scale each spectrum) | 0.626 | 0.194 |
| LGBM without `sample`, random 3-fold row split | 0.699 | — |
| LGBM without `sample`, labs held out (3 folds) | 0.213 | 0.281 |
| Same, SNV, without `labcode` | 0.376 | 0.250 |
| LGBM without `sample`, train on C0–C9, test on X1–X5 (the source's own design) | 0.523 | 0.215 |

**Concerns, from most to least serious**

1. **`sample` is a label code and gives the answer away.**
   - C0–C9 are the 10 calibration levels, at 0, 1/9, …, 1 for every substrate.
   - X1–X5 are fixed test concentrations for each substrate. For example, cAg X5 has conc 1.82, so its target is 1.0111.
   - Within substrate + sample the target has exactly one value. A lookup table gives R2 = 1.000 on every row whose key appears in training, and LightGBM with `sample` reaches 0.981 against 0.547 without it.
   - The split holds out (lab, sample) pairs, so the same sample code from the other 14 labs is always in training.
   - I could not tell whether the harness drops group columns from the features.
   - Change: remove `sample` from the features, for instance by keeping it only as split metadata. If the harness can't do that, build an opaque group id and drop `sample`.

2. **The split is not the one the study is about.**
   - The study asks whether a SERS method is reproducible across laboratories. The paper fits one calibration curve per lab, and only the organisers knew the test-sample concentrations.
   - Holding out (lab, sample) lets the model train on the same lab's other concentration levels and on every other lab's spectra at the held-out level. That is closer to interpolation inside a lab that is already calibrated.
   - R2 is 0.55 under this split, 0.21–0.38 when whole labs are held out, and 0.52 for the source's C-to-X design.
   - Grouping does matter here: a random row split gives 0.70, because each group holds 3 or 9 near-replicate spectra (286 groups of 9 and 284 groups of 3).
   - Change: I prefer grouping by `labcode` alone (15 labs, 5 per fold). If the current split stays, `task.md` should say it measures calibration within known labs, not transfer to a new lab.

3. **Six measurement methods are pooled into one task.** The six substrate and laser combinations are cAg/sAg at 532 nm, cAg/cAu/sAg/sAu at 785 nm. Their concentration ranges differ (sAg runs to 9, cAu to 0.9), and so does the intensity scale of each instrument; raw values range from -3,609 to 408,342.
   - RamanBench (arXiv 2605.02003, A.17.8) keeps only the four 785 nm methods and publishes them as four separate datasets.
   - Pooling is workable, because `substrate`, `laser` and `labcode` are all available as features, and the normalisation matches the paper.
   - Two consequences are worth recording. The target has no units. It also overlaps with the four RamanBench adenine datasets, so if any RamanBench data is in the benchmark too, the same spectra are counted twice.

4. **The real-world use is weak.** This is an interlaboratory study to validate a method. The paper says the analyte was chosen for convenience: "many reasons behind the choice of adenine as the analyte are exclusively practical". No operational decision rests on the prediction.
   - The paper also treats its own results as preliminary. 4 of the 39 lab-method calibrations were rejected for poor fit, and they are still in this table: I count 39 lab-method combinations.
   - Still, predicting concentration from a spectrum is a standard chemometrics task and the signal is real. On normalised RMSE, LightGBM at about 0.19–0.21 is in the same range as the paper's univariate RMSEP of 13–29%.
   - I would keep it, and consider dropping or flagging the 4 rejected calibrations.

5. **The target is discrete and has floating-point twins.** There are 15 design levels per substrate, which become 30 distinct float values. Some differ only in the last bit, for example 0.1111111111111111 for the solid substrates and 0.11111111111111112 for the colloids. Change: round the target to about 6 decimals.

6. **Minor preparation points.**
   - 179 rows have missing values at the spectral edges: P15 sAg@785 has 134 rows with 179 missing values each, and P07 cAg@532 has 45 rows with 67 each. This comes from the source ("missing values were expressed as NAs"), so leaving them as NaN is fine.
   - `laser` is int64 with 2 values; that is fine.
   - `task.md` names no training weight, so there was nothing to judge there.

**What I could not check**
- Whether the benchmark harness drops group columns from the features. This decides whether concern 1 is fatal.
- The concentration units and SI Table S1. The ACS page returned 403, so I worked from the PMC full text.
- Which 4 calibrations the paper rejected, so I could not test whether removing them changes the signal.
- The RamanBench sections on how it handles this dataset. Its text gives the general protocol (fixed 80/20 splits over 3 seeds, RMSE), but I did not find how it splits these four datasets.

I did not open any files outside the clean room.

Sources:
- [Zenodo 3572359 (dataset)](https://zenodo.org/records/3572359)
- [Fornasaro et al. 2020, PMC7997108](https://pmc.ncbi.nlm.nih.gov/articles/PMC7997108)
- [RamanBench, arXiv 2605.02003 (HTML v4)](https://arxiv.org/html/2605.02003v4)
- [ACS DOI (403 for me)](https://doi.org/10.1021/acs.analchem.9b05658)

</details>

<details><summary>Second round 2026-12-11: Task gamer</summary>

This task can be gamed only a little. The one real exploit lowers RMSE by about 0.015 (about 7%). It uses the fact that every held-out lab's test block always holds the same five unknown solutions, X1 to X5, in about equal numbers. Nothing in the features gives the label away.

**Setup.** Splits come from the study's own design. Every test fold holds the X1 to X5 rows of 5 held-out labs, 365 to 420 rows. Training holds every lab's C0 to C9 calibration rows plus the X rows of the other 10 labs.
- Honest baseline: LightGBM on `features()`, untuned, scores RMSE 0.2227 (split range 0.1848 to 0.2769).
- Better honest model: LightGBM on per-row SNV spectra (each spectrum centred and scaled by its own mean and SD) plus substrate and laser scores 0.2066 (0.1541 to 0.2470).
- Noise check: adding a random column to the baseline moves the score by -0.0001 on average (range -0.0038 to +0.0032, SD 0.0020).

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Shift each held-out lab's block (lab, substrate, laser) of test predictions so its mean equals the mean of the X values. The lab is recovered from features by a kNN classifier trained on training rows' `labcode`. | 0.2066 (SNV LightGBM); 0.2227 (baseline) | 0.1920; 0.2081 | +0.0146 (-0.0005..+0.0327), better on 29 of 30 splits. Half-strength shift: +0.0126 (+0.0017..+0.0252), 30 of 30. On the best lab-aware model: 0.2019 → 0.1900. | No | Do not ship `labcode`/`sample` on rows a model reads, or vary which samples each held-out lab contributes to the test |
| 2 | Same shift, but one block per substrate (no lab needed) | 0.2066; 0.2227 | 0.2023; 0.2196 | +0.0043 (+0.0000..+0.0130); +0.0030 (+0.0002..+0.0130) | No | Same as #1 |
| (bound) | #1 with the true lab of test rows | 0.2066 | 0.1857 | +0.0209 (+0.0049..+0.0361) | No | — |
| (bound) | Average predictions within each true (lab, sample) test group | 0.2066 | 0.1594 | +0.047 | No: needs the group ids, which features do not rebuild | — |

**Flaws that hurt an honest model:** none found. Training without the other labs' X rows (C rows only) gives the same score: 0.2068 against 0.2067 for SNV LightGBM, and 0.2228 against 0.2227 for raw LightGBM. Those copies of the same solutions neither help nor hurt.

**Finding 1, how it works.** Every held-out lab measured X1 to X5 with about equal replicate counts, so the true mean of a lab's test block is fixed: the mean of that substrate's X values, about 0.55, which training rows of other labs reveal. Moving each block's predictions to that mean removes most of the lab's calibration bias, the main error in multi-lab SERS. Without the fixed design, recovering the lab adds almost nothing: a lab one-hot in the model gains only +0.0011.
- The lab is recovered at 92% accuracy (worst split 88%) by a 5-nearest-neighbour classifier on spectral PCA plus intensity scale, NaN pattern and format. The classifier needs `labcode` on the training rows.
- Without any `labcode`, clustering test rows into labs fails: adjusted Rand index 0.61, and the shift then loses 0.0083.
- A lab measuring one unknown solution does not know its unknowns' average, so this is an exploit and not signal.
- Mildest fix: keep `labcode` and `sample` out of the shipped training rows (score from a separate file). Alternatively, give each held-out lab a random, unequal subset of samples so a block's label mean is not fixed. Holding out whole labs would not help, since the block mean would then be the fixed mean of all 15 samples.

**Finding 2, how it works.** It is the same leak, applied per substrate. The test set is always the X samples, whose mean differs slightly from the 0 to 1 calibration grid the model learns from. The gain is about 2 noise SDs and positive on every split (the smallest is +0.0000).

**Attacks that found nothing** (gains are against SNV LightGBM unless noted):
- **Snapping to label grids.**
  - Snap to the 15 training label values of the substrate: -0.0020.
  - Snap to the 5 X values: -0.0102.
  - Snap to the labels off the C grid (works without the sample column): -0.0243.
  - Spread each substrate's test predictions evenly over the X values by rank: -0.0141.
  - Same, per recovered lab: -0.0182; per true lab: +0.0012 (stepwise) and +0.0078 (smooth), out of reach without the true lab.
  - Ranking the 735 cm-1 band within lab blocks: -0.0362 with the recovered lab, -0.0138 with the true lab.
  - Rescaling each substrate's predictions to the X mean and SD: -0.0072.
- **Copies across the split.** Label of the 5 nearest X rows of other labs: RMSE 0.3086. Training on C rows only: +0.0001 difference. No exact duplicate spectra (0 rows).
- **Rebuilding (lab, sample) test groups** with k-means inside recovered lab blocks:
  - Averaging predictions over the clusters: -0.0040.
  - Assigning clusters to X values by rank: -0.0242.
  - Spectra do not separate a lab's 5 unknown solutions.
- **Formats.** Fractional values appear only in P07's cAg@532 and P15's sAg@785 rows, and missing values only in P07 cAg and P15 sAg@785. Both are constant across all 15 samples within the lab, so they fingerprint the lab, not the label. No detector saturation pattern: each lab's maximum occurs once.
- **Train vs test.** A classifier telling X rows from C rows, cross-validated by lab, reaches AUC 0.529, and 0.501 within the X concentration range.
- **Order.** Rows are shuffled, with no relation to position.
- **Lab identity as a feature.** One-hot of the recovered lab: +0.0011, which is noise. A deployed lab knows its own identity and calibration anyway, so that is signal. The best honest lab-aware model (SNV + raw + 735 band + recovered lab) scores 0.2019.
- **Per-lab calibration** (lab-blind models are better):
  - Quadratic curve on the 735 cm-1 band: 0.2399 with the recovered lab, 0.2202 with the true lab.
  - Per-lab PLS: 0.2263 recovered, 0.2171 true.
- **Not applicable:** no sample weight, no time column, no transforms computed over all rows.

**Published source file.** Looking rows up in the published Zenodo file `ILSdata.csv` works: all 3,512 kit rows match it exactly. Comparing it with the kit shows what the preparation changed:
- It dropped `method`, `type` (blank/train/test, which matches the C-vs-X split), `batch` and `replica`. Those could carry measurement-order artefacts, and the kit cannot test them.
- It rescaled `conc` to a fraction of the substrate's range.
- The file lists 3,516 spectra and the kit 3,512; all source rows match kit rows, so the 4 missing were most likely exact duplicates.

**Not checked:**
- Whether `batch` would have tracked the sample within a lab: dropped, so this cannot leak.
- Tuned or neural models, which might rank samples within a lab well enough for the rank mapping to pay off. In that case the true-lab bound (+0.0078) suggests the gain stays small.
- RamanBench (arXiv 2605.02003) reports R² of 0.74 to 0.92 on these data, apparently with non-grouped splits. I found no competition or leak threads for this dataset.

Sources: [Fornasaro et al. 2020, PMC7997108](https://pmc.ncbi.nlm.nih.gov/articles/PMC7997108), [Zenodo 3572359](https://zenodo.org/records/3572359), [RamanBench arXiv 2605.02003](https://arxiv.org/html/2605.02003).

</details>

<details><summary>Second round 2026-12-11: Precedents</summary>

**Precedent checker, fresh panel (phase A): `raman_adenine_interlaboratory`, 2026-12-11**

**Summary.** Most of the definition's choices follow their precedents. One choice departs from them in a way that matters: the split. The definition names leaf L-PLACE.groups ("whole places held out with all their units"), but it ships a warm start. A held-out laboratory's blanks and calibration standards are on the training side, and only its 1,175 blind unknowns are scored. A reason is written down (the study sent every bench a kit of standards to calibrate on). Three things are missing or wrong, though:
- The split tree's table "Definitions that ship another split" still says "None does at present".
- Several texts still describe whole laboratories held out cold.
- The departure changes the measured task by about 0.41 of R2, a number no text states.

I measured it on the shipped splits with untuned LightGBM, scoring the same blind unknowns in each case:
- warm split (as shipped): R2 0.480
- whole laboratories out (the leaf's split): R2 0.068
- the cold split is worse on 30 of 30 splits

So the transfer the use case and the question describe ("a laboratory whose spectra the model has never seen", "whether a calibration built elsewhere survives its own bench") carries almost no signal. The task as shipped measures something else: a bench with its own standards plus the pooled data of the other benches. I did not read the record's `## Review` or `decisions.md`.

**Measurements (mine, shipped `data.parquet` / `splits.parquet` from the participant kit, 30 splits, scored on the 1,175 blind unknowns only)**

| Variant | Model | RMSE mean (SD) | R2 mean (SD) | vs shipped |
|---|---|---|---|---|
| shipped warm split | LightGBM untuned, bands + substrate + laser | 0.223 (0.026) | 0.480 (0.124) | — |
| whole labs out (held-out labs' standards removed from train) | same | 0.297 (0.039) | 0.068 (0.254) | −0.411 R2, SE 0.038, worse on 30 of 30 |
| warm split + bench id as a feature | same | 0.216 (0.028) | 0.509 (0.129) | +0.029 R2, SE 0.005, better on 26 of 30 |
| study's own method: each held-out lab×method fits a line on its own blanks + standards, band area 715-750 cm-1 | linear | 0.293 (0.034) | 0.102 (0.213) | — |
| same, peak height over a straight baseline | linear | 0.257 (0.042) | 0.298 (0.232) | — |
| train-mean predictor | — | 0.313 (0.004) | — | — |

The definition gives LightGBM R2 0.489 (SD 0.121), which matches my 0.480.

Other facts from the data:
- Each blind unknown has the same range-normalised target at every laboratory for its substrate: 16 distinct scored values, 5 levels per substrate.
- 179 rows have a band gap, and 60 of them are scored (P07: 15, P15: 45).

**Per decision**

| Decision | Verdict | Closest precedents | Note |
|---|---|---|---|
| Split: folds over the 15 labs, held-out lab's blanks and standards train, unknowns scored | **departs with a stated reason; recorded incompletely; texts contradict it** | Leaf L-PLACE.groups: heart_disease, gossis_icu_hospital_mortality, early_learning_predictors, international_stroke_trial_outcome, gusto_i_mi_mortality, economic_well_being_prediction_challenge, gse40279_methylation_age all hold whole groups out. Nearest warm precedent is home_credit_default_risk (Andrej, 2026-11-11): a tested client's earlier applications train and are never tested, under L-FORCED.random. | Reason given: the study's kit design, and not scoring labels the bench holds (USE-10, a known entity). The split tree table still says no definition ships another split. Measured cost of the departure: +0.411 R2 over the leaf. Consistency check A below. |
| Grouping key `[labcode, sample]` while the folds are drawn on `labcode` | departs with a stated reason; no precedent | Every other `grouped_splits` definition (economic_well_being, gusto_i, home_credit) has `Grouping.on` equal to the fold key. | Reason given: keep one prepared liquid off both sides; the lab is "too coarse". In effect the key change is what clears the `splits_group_leakage` error. `task.validation_split` draws (lab, solution) groups, which roughly mirrors the warm outer test, so I see no harm. A harness that re-derives the folds from `group_on` would build a different task. |
| Target: concentration ÷ the substrate's top standard (`conc_in_range`) | consistent | airfoil_self_noise (Lennart, 2026-10-20; Andrej kept it 2026-11-04): the report's own normalised level is kept as the target, the normalisation being a function of a feature | The range is a design constant (checked against [0.9, 1.8, 4.5, 9.0]), not fitted. The notes give the substrate-only score as both R2 0.000 and −0.011; minor. |
| Metric `rmse`, `Metric.source`, original RMSEP | consistent | MET-5 cases labour_inspection_compliance and forest_fires (a named deciding criterion is kept). raman_fuel_handheld went to the fallback (Andrej, 2026-11-27) because its paper names "both" criteria. | What sets it apart is written down: RMSEP is named as the single acceptability criterion, with SEP and bias as its parts. Andrej's change from the fallback (2026-11-27) to the source (2026-11-30) gives a reason, so it is a correction, not drift. MET-18 does not fire, since the substrate alone scores R2 about 0 on this target. |
| Substrate and laser as inputs | consistent | — | Dropped 2026-11-27 under LEAK-10, brought back 2026-12-01 once the target's scale removed the bound. The fact changed, so this is not drift. |
| Rows: all four substrate cuts as one dataset, from the Zenodo table | consistent | PROV-6 (the record's screening already calls the cuts aliases); PROV-8; raman_ecoli_fermentation also reads the original grid and declares the benchmark repository a copy | — |
| Keep the 225 spectra of the three calibration curves the study rejected (P14 cAg@532 and cAg@785, P06 sAu@785; about 75 of them scored) | departs from a pair, with a stated reason | sdss_dr17_star_galaxy_quasar (Andrej, 2026-11-25, issue 1 B): spectra the source flags are dropped, "follows the source's own quality flag". nhanes_dxa_body_fat (Lennart, 2026-11-29): invalid scans stay out "as CDC's analysts do". | Stated fact: the study rejected the fit, not the measurements, and counts them as analysed; the target is an exact prepared concentration. In the sdss and nhanes cases the flag made the label unreliable. The distinction holds as written, but the nhanes reason ("as the source's analysts do") points the other way, so it is worth a line from the curator. No separate prompt. |
| Drop 4 duplicated spectra, keep the first (LEAK-19) | consistent | wine_quality, audiology_diagnosis | — |
| Accepted `splits_rows_never_tested` | consistent | home_credit_default_risk (Andrej, 2026-11-11); danish_ed_triage_30day_mortality (2026-12-01) | — |
| Accepted `dataset_spectrum` (179 rows with band gaps) | consistent with CLEAN-26 (ship as published); first acceptance in v0.2 | — | The stated reason covers the leak side ("the gap carries nothing", −0.007). It does not cover what the check is about: the registered encodings return a gapped spectrum as missing, which affects 60 scored rows. |
| Repeats 10×3 | consistent | SPLIT-33 as coded: 3,512 rows → 2,341 on the train side → 10. Counting the 1,175 scored rows also gives 10. | — |
| Three-group floor | consistent | 15 labs, 5 per fold. Under the warm split every test bench's standards train, so cAu (5 labs) and sAu (6 labs) always have training rows. | — |
| LEAK-9 protocol line against reading other test rows | consistent | medical_facility_operational_data (the amending case) and about 20 definitions with the same line | — |
| Ship with `Not Representative`, fit `approximate` | consistent | credit_approval ships with the marker. Every retirement that carries the marker had a second ground: early_stage_diabetes and nba (USE-2), pennsylvania_oak_hickory (Too Small), sepsis_survival (Trivial). | The register pairs this record with eucalyptus (No, Lennart, 2026-11-04) under USE-1. That is not a like case: eucalyptus's target rebuilt the assessor's rating from their own scores, while here the target is an independent prepared concentration. See check A on whether the use case's decision is the one the split measures. |

**Drift / third exception.** I found no drift: Andrej's three reversals on this dataset (inputs, metric, split) each give a new fact. There is no third exception of one kind, since the warm-start-with-known-labels pattern has one earlier case (home_credit, under another leaf).

**Stale text the decision left behind (for the AI to fix once A is answered)**

| Where | Says | Fact |
|---|---|---|
| `task_summary.question` | "a laboratory whose spectra the model has never seen" | Its blank and standard spectra train in every fold. |
| `task_summary.use_case` | the decision is "whether to trust a transferred calibration or to build one in house" | The training side holds the in-house standards too; the cold transfer scores R2 0.068. |
| `time_basis` | "whole laboratories are held out with all their spectra, batches and replicates" | Not whole. |
| `splits_comment` | the split "the grouped check reports and the definition accepts" | the check: 0 warnings; `splits_group_leakage` no longer fires and is not accepted. |
| record `CC (2026-12-01, Andrej)` | `splits_group_leakage` "accepted in the definition" | Not in `accepted_check_warnings`; the grouping key changed instead. |

**Consistency check A (draft, issue shape)**

Draft consistency check (AI, 2026-12-11): Record the warm start as this definition's departure from the place leaf, and say which use case it measures?

- **Problem:**
  - The split gives each held-out laboratory its own blanks and standards in training, where the leaf and all seven of its definitions hold whole places out.
  - On the shipped folds that departure is worth R2 0.411 (0.480 against 0.068 for whole labs out, 30 of 30), and no text states it.
  - The question, the use case and the time basis still describe a cold transfer to a bench whose spectra the model has never seen.
- **Background:** The closest precedent is home_credit_default_risk (Andrej, 2026-11-11): a tested client's earlier applications train and are never tested, because the lender holds them. The split tree's table "Definitions that ship another split" lists none.
- **Experiments:**

  | Split | LightGBM R2 (SD) | Study's own per-lab line, peak height |
  |---|---|---|
  | warm (shipped) | 0.480 (0.124) | 0.298 (0.232) |
  | whole labs out | 0.068 (0.254) | — |
  | warm + bench id | 0.509 (0.129) | — |

- **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Keep the warm start, recorded as an exception (implemented) | Fact: the study sent every bench a calibration kit, so a new bench always holds labelled standards (USE-10, a known entity). Add a row to "Definitions that ship another split". Rewrite the question, use case and time basis as "a pooled calibration plus the bench's own standards". | Mirrors the study's design; scores only labels the bench lacks; R2 0.48 leaves room to rank methods | The transfer question the use case names goes untested; first warm-start split under a place leaf |
  | b | Hold whole laboratories out (the leaf) | Score the held-out labs' unknowns with none of their rows in training. | Tests the stated use case directly; follows the leaf and its seven definitions | R2 0.068 with SD 0.254: a thin, noisy signal; ignores the kit every participant had |
  | c | Treat home_credit like this case | Leave this split as is and add home_credit to the split-tree table as a warm departure too. | The two warm-start splits are recorded alike | Touches a dataset outside this PR |
  | d | Amend the place step | Add a branch: "does a new place arrive with labelled rows of its own?" → a warm leaf. | Makes the pattern a rule instead of a one-off | A rule change on one case |

- **Recommendation:** a, with the texts rewritten so the use case is the one measured; d once a second case appears. **Decision:** keep the warm start as a recorded exception, or hold whole laboratories out?

Rules: SPLIT-1 (Must, the split mirrors the application); SPLIT-23 and USE-10 (Must, the use case decides cold or warm start); split tree leaf L-PLACE.groups and the table "Definitions that ship another split"; principles.md, "Exceptions and amendments".

</details>

<details><summary>Second round 2026-12-11: Advocate</summary>

**Advocate, opening brief: raman_adenine_interlaboratory (second round, PR #134, 2026-12-11)**

I defend shipping the dataset and Andrej's decisions of 2026-11-27 and 2026-12-01, using only the eight panel reports. I concede three things. The cold-transfer framing is wrong. Per-spectrum scoring breaks a Must. Every number carried over from before 2026-12-01 is stale. Each of these has a fix in the definition that keeps the dataset.

**1. The warm-start split (issue 6) stands. It rests on two Musts, and the alternative fails a third.**
- **Claim.** A held-out bench's own blanks and standards train, and only its 1,175 blind unknowns are scored. That is the study's own design.
- **Evidence.** The paper says "all the participants prepared one calibration set … and one test set" and "only the OL knew the concentration of the test samples" (claim auditor 25, split auditor). A cold start scores at the mean: LightGBM R2 0.004 (split auditor, 9 splits), 0.060 (claim auditor), 0.068 (precedent checker, worse on 30 of 30). Ridge scores -0.106. The warm start scores 0.480 to 0.489.
- **Rules.** SPLIT-23 and USE-10 (Must) let the source decide what a new group knows, and every participant had its kit. SPLIT-28 (Must) keeps a group split with no signal only where the use case allows known groups. Here it does.
- **Why it outranks the objection.** The devil's advocate's option B (cold start) departs from the source's design, which breaks SPLIT-23. On today's numbers it also lands where SPLIT-28 fires. The devil's advocate ("the choice stands on SPLIT-23"), the split auditor ("right with notes", "none of this needs a re-split") and the precedent checker (option a) all keep the same rows.
- **Conceded.** The labels around the split are false:
  - `question` says "a laboratory whose spectra the model has never seen";
  - the `time_basis` text, `split_leaf = "L-PLACE.groups"`, and the `known` field (which omits the bench's standards);
  - the claim that the grouped check reports a laboratory split across the sides.
- **Mildest remedy.** Relabel, no re-split. Either set `L-EXP.item` with `Timeless` (split auditor a), or keep the leaf and record the departure in `splits_comment` and in `split_tree.md`'s table "Definitions that ship another split". home_credit_default_risk is the nearest warm precedent.

**2. The target and the metric (issue 5) stand. The data are faithful and the score matches the field.**
- **Faithful data.**
  - The md5 of `ILSdata.csv` matches. All 3,512 rows match a source spectrum.
  - The target rebuilt as conc / C9 matches with a maximum difference of 0.0 (blind reviewer).
  - The divisor is the design constant, not a fitted value (column auditor).
- **The substrate gives nothing away.** On the normalised target, substrate alone scores R2 -0.011 (eta2 0.0003), against 0.355 on the raw concentration (claim auditor 6, devil's advocate). MET-18 does not fire.
- **TP-11.** Per solution, warm LightGBM scores 13.6 to 23.3% of the range against the study's Table 3 at 13 to 29% (claim auditor). Pooled, it is 21.4% against 22.1% (devil's advocate).
- **Metric.** RMSEP is "a single acceptability criterion" (MET-5), on the source's own scale (MET-3).
- **Verdicts.** Every report that judges issue 5 says it stands. Dividing by the maximum rather than the range is a uniform factor of 9/8 and changes no ranking.

**3. The dataset earns its place. Issue 1's decision to ship stands, but its "transfer" reason does not.**
- **Conceded.** Under the warm start, the other ten labs add nothing measurable. Own rows only score R2 0.477 against 0.480 pooled; with SG + SNV, 0.580 against 0.581 (devil's advocate). The rule "transfer is what the task tests" is wrong today.
- **What follows is a reframing, not a retirement.** The domain practitioner states the actor's real question: does a model pooled from other benches plus my own standards beat my own univariate curve?
- **Signal and headroom.**
  - LightGBM R2 0.48, above the dummy on 100% of splits.
  - The model families differ by +0.195 (paired SE 0.016).
  - Spectra scaled per row (SNV) give 0.581.
  - An in-house ridge per bench scores 0.577 and beats shipped LightGBM on 9 of 9 splits (split auditor).
  
  So the benchmark separates models that can use the bench's own kit inside a pooled frame from models that cannot. That is a fair test for a tabular spectrum model.
- **Rules.** TP-2 (value). The tension row "the right split against the score" (P4 over P6): a modest signal under the right split is no reason to retire.
- **Against the devil's advocate's option C (retire).** USE-2 is already met by fit `approximate` and the `Not Representative` marker. Per the precedent checker, every retirement that carries this marker had a second ground (Trivial, Too Small, USE-2). None applies here.
- **Mildest remedy.** Rewrite `use_case`, `fit_reason` and the `splits_comment` transfer sentences to the in-house reading. Re-confirm issue 1 on that reading.
- **Left to the curator.** `labcode` as an input (+0.029 R2, better on 26 of 30). LEAK-33 keeps a coarsening of the group key out, so I do not argue for it.

**4. Conceded: scoring per spectrum breaks SPLIT-23 and MET-1 (both Must). Fix the definition, keep the dataset.**
- **Evidence.**
  - Table 3's N is 25/35/25/35/30/25 = 35 accepted curves x 5 unknowns, so one residual per (lab, method, solution).
  - Each unit holds 3 spectra (colloids) or 9 (chips).
  - Scored per unit, LightGBM reaches R2 0.618 to 0.628 against 0.480 to 0.487 per row (claim auditor, devil's advocate, domain practitioner).
  - The protocol line calls the source's own averaging an exploit.
- **Rule.** This failure is independent of point 1: the warm split does not rescue it, and it must be fixed.
- **Mildest remedy that keeps the dataset.**
  - Ground: rung 2 of the remedy ladder (fix the definition).
  - Group on (labcode, substrate, laser, sample) with `labels="per_group"`, `prediction_unit="group"`, `aggregation="mean"`. Each such unit has one label, so the schema's rule that `mean` needs `per_group` is met (`src/data_foundry/schema.py` line 292).
  - Folds stay drawn over `labcode`.
  - `task.score` already aggregates. fraud_detection_in_electricity_and_gas_consumption_1m ships `group` + `mean` while TabArena waits for BENCHMARK_CHANGES_TODO item 9, so this is the house's existing path, not a new one.
  - Take averaging off the LEAK-9 exploit list.
- **Unchanged.** The model ranking is the same under both units in the domain practitioner's four models.

**5. Issue 6's group key: the grain stands, the literal `sample` column should go.**
- **What holds.** `task.X` has 536 inputs without `sample`; the claim auditor and the column auditor verified it. LEAK-33 is met ("nothing is wrong under the rules as they read", column auditor).
- **The finer key does something.** It makes `task.validation_split` mirror the outer task: inner R2 0.455 against outer 0.480. A `labcode`-only key would make the inner validation a cold start (0.069; devil's advocate).
- **Conceded.**
  - `sample` with `substrate` is an exact lookup (R2 1.000 on 30 of 30 splits; on today's target eta2 0.9988).
  - The texts saying it is dropped are false (`task_summary.changes`, `curation_comments` bullet 5, PR body line 117).
  - The key switches off `groups_test_groups_few`, although the independent units per fold are 5 labs.
- **Remedy (cheap and safe, so P7 says do it).**
  - Replace `sample` in the key with an opaque per-unit id, built at the grain of point 4. Same folds, same inner validation, same scores.
  - Accept `groups_test_groups_few` with the 5-lab reason.
  - Correct the texts.

**6. The LEAK-9 kept leak stays a protocol matter, with today's size written down.**
- **Conceded.** The record's size is stale. +0.086 R2 was measured on the old target and the cold start. Today it is +0.21 to +0.22: rank-in-block gives 0.692 to 0.710 against 0.480 to 0.487.
- **Why it is still a protocol matter.**
  - LEAK-9 (Should) and the tension row "a weak transductive leak against the data as published" settle evaluation leaks with a protocol line the benchmark checks. About 20 definitions do the same; medical_facility_operational_data is the amending case.
  - The ceiling exploit needs block and group ids, and both are protocol-forbidden.
  - From the features alone the task gamer's best exploit gains +0.015 RMSE (about 7%). Rebuilding the test groups by clustering loses (-0.004 to -0.024).
  - With point 4, the averaging half of the gain becomes the scoring itself.
- **Remedy.** Re-measure on today's task and rewrite curation bullet 13. No change to the data.

**7. The other decisions stand, and the stale texts need no decision.**
- **Decisions that stand.**
  - Issue 2, gaps kept: 355 complete bands score 0.472 against 0.480 with all bands (CLEAN-26).
  - Issue 3, the rename.
  - Issue 7, `batch` dropped: +0.0002 to +0.0005 RMSE, within noise.
  - The four duplicate rows dropped (LEAK-19; byte-identical archive pairs).
  - The 225 rejected-curve rows kept (CLEAN-11): they move the score by at most 0.004.
  - The metric's origin `source`.
- **Conceded, as text corrections only.**
  - The reason for the `batch` drop is half wrong. On colloids `batch` is a shared physical lot (cAg lot 2 is +0.137 log-intensity brighter). Keep the drop and correct the reason.
  - "Holding a lab out costs 0.163" is about 0.13 like for like, and the cost comes from holding the solution out.
  - The ridge ladder and the per-lab numbers do not reproduce.
  - The colloidal methods are now the strongest, not the weakest.
  - Bullet 16's "artifact" is gone from the probe.
  - The "four accepted warnings" and the `splits_group_leakage` acceptance are stale.
  - X4 = C7 on three substrates, and only cAg's X5 tops its range.
  - cAg's range is 1.80, not 1.82.
  - The screening's "prepared centrally" is wrong.
  - "Rename is an issue" is stale.
  
  All of these are cleanup, in the mediator's category (1).

**Concessions in short.**
- Issue 1's transfer reason falls (reframe the use case and re-confirm shipping).
- Issue 6's stated reason falls, but its choice of rows stands.
- The literal `sample` column falls (use an opaque id).
- Row-level scoring falls (score per lab x method x solution with mean aggregation).
- The kept-leak size and the pre-2026-12-01 numbers fall (re-measure).

None of these needs a re-split, a new target or exclusion.

</details>

<details><summary>Second round 2026-12-11: Critic</summary>

**Critic, opening brief: raman_adenine_interlaboratory (second round, PR #134, 2026-12-11)**

**Verdict asked for: ship after changes.** The data is faithful and the task has real signal: warm LightGBM R2 0.48 to 0.49 on 30 of 30 splits, and its per-solution error is in line with the field (21.4% of range against Table 3's pooled 22.1%, DA). I do not ask for exclusion. Two Must-level problems come first. The definition says it scores cold transfer, but it scores in-house calibration. It also scores per spectrum where the source scores per solution. Next is a latent label lookup that ships in the frame, then a kept leak whose recorded size is stale.

**1. The task scores in-house calibration, but every text and the reason for issue 1 say transfer (P3/P4; USE-10 Must, SPLIT-23 Must, SPLIT-36).**
- Problem. Issue 6 B put each held-out bench's blanks and standards into training. The `question` still says "a laboratory whose spectra the model has never seen". The `use_case` decision is still "trust a transferred calibration or build one in house". The `fit_reason` still says "holding whole laboratories out puts it to the test", and `time_basis` still says "held out with all their spectra". `split_leaf` stays `L-PLACE.groups` / `UnseenGroup`. Issue 1 was settled on "the transfer is what the task tests".
- Evidence. Five agents measured this independently.
  - Warm 0.480 against cold 0.068, worse cold on 30 of 30 (precedent checker). Claim auditor: 0.487 against 0.060. Split auditor: 0.483 against 0.004.
  - The other ten labs add nothing. One model per held-out lab on its own standards scores 0.477 against warm 0.480. With SG+SNV it is 0.580 against 0.581 (DA).
  - Per-bench models beat the pooled one. PLS on SNV per (lab, method) scores 0.540, better on 20 of 30 (DA). In-house ridge per (lab, method) scores 0.577, better on 9 of 9 (split auditor).
  - The "lab held out costs 0.163" note is misread. An item-grouped split with no lab held out scores 0.434 against the shipped 0.483 (split auditor), so the gap comes from holding out the solution, not the lab.
- Effect. The benchmark reports a transfer result it does not measure. The weighing behind issue 1 rested on the transfer framing, and that framing no longer holds.
- Remedy (fix the definition, no re-split). Keep the warm split; SPLIT-23 takes it from the study's kit design. Then:
  - Rewrite `question`, `use_case`, `known` (add the bench's own labelled standards), `fit_reason` and `time_basis` as the study's situation: a bench with its kit, pooled data beside it.
  - Set `split_leaf` to `L-EXP.item` / `Timeless`, or record the departure in split_tree.md's "Definitions that ship another split" table.
  - Reopen issue 1 for Lennart on the new framing: is "a pooled model plus my own standards against my own curve" a use case worth a slot?
  - The withheld bench identity (+0.029 R2 as an input, 26 of 30; USE-10 makes a known bench's identity legitimate) goes to Lennart as an option inside that issue, not as a finding of mine.

**2. The source scores one value per (lab, method, solution); the definition scores each spectrum and calls the source's averaging an exploit (P4; SPLIT-23 Must, MET-1 Must, MET-2 Must).**
- Evidence.
  - Table 1's footnote reads "N is the number of samples in the TEST set". Table 3 has N = 25/35/25/35/30/25 = 175 = 35 accepted curves x 5 unknowns (DA, claim auditor and domain practitioner, each from PMC7997108).
  - Per unit, warm LightGBM scores R2 0.628 against 0.480 per row (DA); the claim auditor gets 0.618 against 0.487.
  - Per spectrum, the solid substrates hold about 75% of the scored rows but 100 of 195 units.
  - The ML lead over the study's own line shrinks from 0.053 to 0.023 RMSE (domain practitioner).
  - In the practitioner's four models the ranking did not change between the two units. So the gap is about what one prediction is (a Must), not yet a proven change of ranking.
- Remedy, mildest first:
  - (a) Take "averaging a prediction over the repeats of one solution" off the LEAK-9 exploit list. Name the per-solution RMSEP as the original (MET-11). Add a MET-17 unit weight on (labcode, substrate, laser, sample).
  - (b) Declare `prediction_unit="group"`, `aggregation="mean"` on that key. The harness scores it once item 9 lands; fraud_detection_in_electricity_and_gas_consumption_1m is the `mean` precedent.
  - Note that today's key (labcode, sample) is not the unit: 195 of its 225 groups span substrates and 182 mix concentrations (claim auditor 55).

**3. `sample` ships in the frame and with `substrate` is an exact target lookup; the texts say it is dropped (P4; LEAK-33 Must, LEAK-10 Must, latent).**
- Evidence.
  - The lookup scores RMSE 0.0000, R2 1.000 on 30 of 30 splits (prep, reproduced by the DA and the column auditor).
  - `sample` alone explains 99.88% of today's target (eta2; the 50.6% in the notes is the raw-concentration figure).
  - The blind reviewer, who could not tell whether the harness drops group columns, scored 0.981 with it in the inputs.
  - BENCHMARK_CHANGES_TODO item 2 is still open: under `default` (`AutoMLPipelineFeatureGenerator`) "the group id is a feature".
  - The finer key changes no fold (the folds are drawn on `labcode`). What it does is silence `splits_group_leakage` and `groups_test_groups_few`.
- Effect. The definition is honest only while every harness drops group columns. One pipeline slip gives a perfect score.
- Remedy (fix the definition, same folds). Build an opaque id per (lab, substrate, laser, solution), which is also the unit of point 2. Group on it and drop `sample`. Accept `groups_test_groups_few` with the five-labs reason. Correct `task_summary.changes`, bullet 5 and the PR body.

**4. The kept evaluation leak is about 2.5 times what the record says (P4; LEAK-9 Should, LEAK-30).**
- Evidence.
  - The record says +0.086 R2, measured on the old raw target with a cold start.
  - On today's task, averaging over a test group's repeats gives 0.606 (30 of 30). Ranking group means within a block and mapping them to the X levels gives 0.692, against honest 0.480 (DA). The claim auditor gets +0.222.
  - The task gamer finds a features-only exploit worth about 0.015 RMSE, better on 29 of 30. It recovers the lab at 92% from the training rows' `labcode` and shifts each block's mean to the fixed X mean.
- Remedy (a note). Re-measure and rewrite bullet 13 and the `splits_comment` protocol line. With point 2 (b), averaging becomes the scoring. Ranking and mean-shifting stay forbidden by protocol.

**5. The value section rests on numbers from the superseded task (P6; TP-2, TP-11, EV-8).**
- Evidence (claim auditor unless noted).
  - The per-method conclusion has reversed. The notes say the colloids are weak, but today cAu@785 (0.781) and cAg@785 (0.639) are the best and sAu@785 (0.340) the worst.
  - The ridge ladder does not reproduce: raw 0.233, SNV 0.132, SNV+SG 0.078, against the recorded -0.379 / 0.369 / 0.349.
  - The per-lab ridge numbers do not reproduce either: median 0.242 against 0.161.
  - Bullet 16's "artifact" is gone: today the group probe prints linear 0.237 to LightGBM 0.485.
  - The 0.163 cost of holding a lab out is misread (point 1).
  - No text reports the field's baseline, the study's own per-lab line on 715-750 cm-1. Measured, it scores RMSE 0.274 per spectrum (0.241 with SNV) against LightGBM 0.221 (domain practitioner).
- Remedy (a note). Re-measure the Value section on today's task, name the pipeline behind any ladder, and add the in-house baseline beside Table 3 (TP-11).

**6. Rows and columns kept for reasons that are half wrong (P7; CLEAN-11 Should, CLEAN-22).**
- The 225 rows of rejected curves (about 75 scored) stay. The study left them out of its figures of merit, and nhanes_dxa_body_fat ("as the source's analysts do") points the other way. The measured effect is at most 0.004, so this needs a line of reasoning, not a change.
- `batch` is dropped as "the replicate letter". On colloids it is a centrally made lot shared across labs: cAg lot 2 is +0.137 in log intensity over 14 lab-lasers, about 3.3 SE (column auditor). It adds nothing measurable (+0.0005 RMSE), so keep the drop and correct the reason.

**7. Stale or false texts after 2026-12-01 (P7, writing).**
- `splits_group_leakage` is called accepted in the CC of 2026-12-01, the `splits_comment`, bullet 4 and the PR body, and the Outcome says "four raised and all four accepted". Today's check shows 0 warnings and 2 accepted.
- Bullet 3 still calls the rename open.
- "One group = one solution" is false (point 2).
- The notes say the unknowns are off the standards' grid, but X4 = C7 on three substrates, and only cAg's X5 is above its top standard.
- "cAg to 1.82" should read 1.8.
- The screening line "prepared centrally" is wrong: each lab prepared its own set from a central kit.
- Remedy: text edits and a regenerated README, no decision needed.

**What I do not argue.** These stand on today's data: issue 2 (all 534 bands; cutting to 355 gives 0.472 against 0.480), issue 3 (the rename), issue 5 (the range-normalised target; the substrate mean scores -0.011, and dividing by the max instead of the range is a uniform 9/8), issue 7 (`batch` dropped), the four duplicates dropped, and the metric's scale under TP-11.

</details>

<details><summary>Second round 2026-12-11: Advocate rebuttal</summary>

**Advocate, rebuttal: raman_adenine_interlaboratory (second round, PR #134)**

The critic and I agree on the verdict: ship after changes, with no exclusion, no re-split and no new target. We also agree on all seven facts. What is left to dispute is how strong two of the remedies need to be, and one precedent.

**1. Cold-transfer texts on a warm-start task. Conceded, with one dispute about scope.**
- **Conceded.**
  - The `question`, `use_case`, `known`, `fit_reason`, `time_basis` and `split_leaf` fields all describe a cold start that does not ship.
  - Issue 1's transfer reason falls. Own rows alone score 0.477 against 0.480 pooled (DA).
  - My "holding a lab out costs 0.163" defence is withdrawn. The split auditor's item split scores 0.434 against 0.483, so the cost comes from holding out the solution.
  - The remedy we both name is relabelling: rewrite the texts and use `L-EXP.item` or a recorded departure.
- **Disputed.** The critic reopens issue 1 as "is this use case worth a slot?" I read it narrower: re-confirm shipping on the new framing, not re-try retirement.
  - USE-2 is already priced in by the fit `approximate` and the `Not Representative` marker.
  - The precedent checker found that every retirement carrying that marker had a second ground. None exists here: TP-2 signal is above the dummy on 100% of splits, the family spread is +0.195 (SE 0.016), and the field match holds.
  - The task also has headroom. An in-house ridge per bench scores 0.577 against shipped LightGBM at 0.483, better on 9 of 9 splits (split auditor). That is the fact the new framing asks for.
  - Rule: the tension row "the right split against the score" (P4 over P6).
- **Agreed.** `labcode` as an input is an option for Lennart inside that issue.

**2. Prediction unit. Conceded as a Must, but I dispute the critic's order of remedies.**
- The critic offers (a), a MET-17 unit weight, as the mildest fix. MET-17 says the weight "changes how much a prediction counts, never what one prediction is (SPLIT-23)".
- SPLIT-23 (Must) names "replicates averaged" as a kind of prediction. Table 3's N makes one prediction per (lab, method, solution).
- So (a) alone still predicts per spectrum and leaves the Must broken. Only (b) meets it: `prediction_unit="group"` with `aggregation="mean"` on (labcode, substrate, laser, sample).
- (b) is buildable today. That unit has one label per group, which `labels="per_group"` requires (`schema.py` line 292). `task.score` already aggregates, and fraud_detection_in_electricity_and_gas_consumption_1m ships the same way pending item 9.
- Rung for rung on the remedy ladder, (a) and (b) are both "fix the definition", so the milder one is the one that resolves the problem, and that is (b).
- (a) can stand as the interim until TabArena lands item 9. Taking averaging off the LEAK-9 exploit list is needed under either option.

**3. `sample` in the frame. Conceded.**
- I accept the opaque id at the unit of point 2, dropping `sample`, accepting `groups_test_groups_few` with the five-labs reason, and correcting the texts.
- One addition the critic leaves out: the opaque id must keep the finer key's one benefit, an inner validation that mirrors the outer task (0.455 against 0.480; a `labcode`-only key gives 0.069, DA). It does, so we agree on the remedy.

**4. Kept leak size. Conceded:** +0.21 to +0.22 R2, not +0.086. Re-measure and rewrite.
- A clarification, not a dispute: LEAK-9 (Should) and the transductive-leak tension row still close this by a protocol line.
- The task gamer's features-only exploit (+0.015 RMSE) reads `labcode` on the training rows to recover the lab. That is a reading of a group column, which the protocol and LEAK-33 already forbid.

**5. Value section stale. Conceded in full.**
- Re-measure it on today's task and name the pipeline behind any ladder.
- Add the study's own line as the field baseline: 0.274 RMSE per spectrum (0.241 with SNV) against LightGBM 0.221, per the domain practitioner. That number supports shipping.

**6. Rows and columns kept for half-wrong reasons.**
- **`batch`: conceded.** Correct the reason; it is a shared colloid lot. Keep the drop (+0.0005).
- **Rejected curves: I dispute the nhanes analogy.** In nhanes_dxa_body_fat and sdss_dr17_star_galaxy_quasar the source's flag made the label unreliable. Here the study rejected the fitted calibration, and the label is an exact prepared concentration (precedent checker).
- The effect is at most 0.004 (domain practitioner). CLEAN-11 stands with the reason written out, which is what the critic asks for anyway.

**7. Stale texts. Conceded.** These are text edits and a regenerated README, needing no decision.

**What follows for the mediator.**
- Our only open difference that bears on a rule is point 2: whether a unit weight can meet SPLIT-23. MET-17's own text says it cannot.
- Our other difference, on point 1, is whether issue 1 goes back to Lennart as a full worth-a-slot question or as a re-confirmation. That is a weighing call for Lennart.
- Everything else is changes to make now.

</details>

<details><summary>Second round 2026-12-11: Critic rebuttal</summary>

**Critic, rebuttal: raman_adenine_interlaboratory (second round, PR #134, 2026-12-11)**

The advocate concedes nearly everything I raised, so the sides now differ on two things: whether shipping is re-confirmed or re-decided (A3), and when the scoring unit moves (A4). Everything else is agreed. I add no new points. I checked two facts the advocate's remedies depend on, and both hold:
- `src/data_foundry/schema.py` lines 292-293 reject `aggregation="mean"` unless `labels="per_group"`.
- fraud_detection_in_electricity_and_gas_consumption_1m ships `labels="per_group"`, `prediction_unit="group"`, `aggregation="mean"` (its `dataset.py` lines 232-234).

**A1, the warm-start split stands; only the labels change.** I concede. Keeping the rows as they are was my own remedy (point 1). One addition: the `known` field has to name the bench's own labelled standards, not only the spectrum, substrate and laser. Otherwise the remedy leaves one false text behind.

**A2, the target and the metric stand.** I concede. I never contested them.

**A3, the dataset earns its place; issue 1 gets "re-confirmed".** I concede the measurements:
- signal on 100% of splits;
- a +0.195 spread between model families;
- per-bench ridge 0.577 against pooled LightGBM 0.483, on 9 of 9 splits.

No ground for retirement stands. I dispute one thing: issue 1 is re-decided, not re-confirmed.
- Issue 1 was closed on "the transfer is what the task tests", and both sides now agree that reason falls. The new framing is a different task: in-house calibration of a model analyte, with pooled data that adds nothing (0.477 against 0.480).
- The bar for an issue in `second_round_brief.md` names "a decision that matters was closed with no curator words in the review". Issue 1 is that case, and its reason is gone. So it goes to Lennart as a decision with both options: ship on the in-house reading, or retire.
- My recommendation is ship, as the advocate's is. The difference is procedure, not outcome.
- The withheld `labcode` stays with Lennart as an option inside that issue, as both of us said.

**A4, per-spectrum scoring breaks a Must; group on (labcode, substrate, laser, sample) with mean aggregation.** I concede, and I take this remedy over my milder option (a), a unit weight:
- It is valid under the schema rule above.
- It has the precedent above.
- It is what SPLIT-23 asks: the replicates are averaged into one prediction, which a weight does not do.

One condition: until harness item 9 lands, the notes must say that TabArena still scores per row and that this departs from the declared unit.

**A5, the grain of the group key stands; the literal `sample` goes.** I concede. Combined with A4, the opaque per-unit id is the group column. Folds, inner validation and scores stay the same. `groups_test_groups_few` is accepted with the five-labs reason, and the texts are corrected.

**A6, LEAK-9 stays a protocol matter, with today's size written down.** I concede that a protocol line is the right tool under LEAK-9 (Should) and the tension row. One correction to the advocate's reason: the ceiling exploit does not need anything absent from the frame.
- `labcode` ships in the training rows.
- The task gamer used it to recover the test lab at 92% accuracy, for the +0.015 RMSE exploit from features alone.

With A4 and A5 the averaging half becomes the scoring. Rank-in-block (+0.21 R2) and mean-shifting stay forbidden only by the protocol line. The rewritten note must give those two numbers.

**A7, the other decisions stand and the stale texts need no decision.** I concede.
- The 225 rejected-curve rows stay, with a line that the study left them out of its figures of merit, the effect is at most 0.004, and nhanes_dxa_body_fat went the other way on a label-reliability ground that does not apply here.
- The stale texts and the `batch` reason are fixes that need no decision.

**Where the debate leaves it.** Ship after changes. The remaining dispute is procedure only: whether issue 1 goes to Lennart as a decision (my position) or is re-confirmed without one (the advocate's).

Changes with no decision needed:
- relabel the split: `question`, `use_case`, `known`, `fit_reason`, `time_basis`, and `split_leaf` or the departure table;
- the per-unit opaque group key with `group` + `mean`, `sample` dropped;
- the LEAK-9 note re-measured;
- the Value section re-measured, with the study's in-house line as the field baseline;
- the stale-text fixes and a regenerated README.

For Lennart: issue 1 on the in-house reading, with the withheld `labcode` as an option inside it.

</details>
