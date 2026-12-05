---
unique_name: raman_rruff_mineral_raw
name: RRUFF Minerals (Raw)
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 2
tags:
- AI-Filled (Verify)
- Non-IID (Grouped)
- Many features
- Many class
- Spectral Data
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Expanding Science Catalogue
collections:
- RamanBench
original_source: Website
collection_period: Unknown
domain: chemistry & material science
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.1515/9783110417104-003
- https://rruff.info/
- https://arxiv.org/abs/2605.02003
v2_path: datasets/_dev/tabarena-v0pt2/raman_rruff_mineral_raw/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

CC (2026-11-25, Andrej): `TBD -> 2nd Tier` becomes `TBD -> Yes`, to be built from rruff.info rather than from RamanBench's bundle. The screening's objections are both properties of the cut, not of the source: the third-party bundle carries no specimen id and about 15 spectra per species. The RRUFF project publishes the spectra with their RRUFF ids, which are the specimen keys a grouped split needs, and far more of them. If the rebuild cannot recover the specimen ids, the record returns to `2nd Tier`.

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> 2nd Tier`, priority 2: the standard public reference library of mineral Raman spectra, but RamanBench's cut is a third-party bundle with about 15 spectra per species and no specimen id; a rebuild from rruff.info is the route.
- Source: the RRUFF Project (University of Arizona), https://rruff.info/, cited as Lafuente, Downs, Yang and Stone, "The power of databases: the RRUFF project", in Highlights in Mineralogical Crystallography, De Gruyter, 2015 (https://doi.org/10.1515/9783110417104-003). As published: spectra per specimen (an RRUFF id) for over 1,000 species, "measured under varying experimental conditions (e.g., 532 nm and 785 nm)" (raman-data card). RamanBench's cut: 1,162 spectra x 1,142 bins (303-853 cm-1, the range all spectra share after alignment), 79 species after dropping those with fewer than 10 spectra ("RRUFF with 79 mineral classes after rare-class filtering", App. A.3). raman-data does not read rruff.info: `GoogleDriveLoader._load_onewarmheart` takes `RRUFF_database/xy_raw.npy` and `yclass.npy` from a third-party `public_dataset.zip` on Google Drive, with preprocessing per github.com/onewarmheart/Raman.
- Use case: a mineralogist or gemmologist identifies an unknown specimen by its spectrum against the reference library; fit approximate: the library is built for search, and a 79-class classifier stands in for the search. Regime grouped by specimen (RRUFF id), since spectra of one specimen at several lasers and orientations are near copies; the bundle ships no id (SPLIT-24, SPLIT-25).
- Siblings and duplicates: `raman_mlrod` (Mars-analogue minerals, another source); the preprocessed RRUFF variant, left out of RamanBench, has no record; no duplicate (grep over the records for RRUFF, rruff.info, the DOI). External collections: RamanBench (a time-series classifier, Arsenal, tops its own splits at macro-F1 0.953 against 0.892 for TabPFN v2.5; another benchmark's score, no evidence, EV-4).
- Better data: a candidate of the benchmark RamanBench; no new search (run brief).
- Papers and pages: Lafuente et al. 2015 (chapter closed, abstract elided by the publisher); rruff.info and rruff.net returned 403; RamanBench Tables 3, 11, 16; raman-data `GoogleDriveLoader`.
- Metric: none found (a database, not a task; rruff.info and the chapter not readable here): fallback `log_loss` (MET-1, MET-5); RamanBench scores macro-F1.
- Risks for /add-dataset: rebuild from rruff.info with the RRUFF id as the group and one laser (PROV-13: the bundle's provenance and filtering cannot be checked); about 15 spectra per species leave a handful per class per grouped test fold (TP-5, TP-8); the aligned range 303-853 cm-1 drops most of each spectrum; whether modality models win (SEL-12) is for our probes; raw spectral bins weigh against (SEL-15).
- Priority: gap + (multiclass thin), use case 0 (the source's own words on the use not read), source + (the RRUFF project and its chapter), shape 0 (1,162 spectra, about 15 per class), risk - (third-party cut without a specimen id, few spectra per class).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the benchmark RamanBench (https://arxiv.org/abs/2605.02003).
- as published: 1,162 spectra x 1,142 wavenumber features; 79 classes (raman-data id: rruff_mineral_raw); target: mineral species.
- Why: Identify the mineral species from its reference Raman spectrum
- Notes: Raw Raman spectral bins (1,142 wavenumber points, 303-853 cm-1) as features; SEL-15 judges such signals case by case. Reference library; 79 of ~1,685 classes kept after dropping classes with < 10 spectra. Preprocessed variant excluded by the benchmark. HF mirror: ...

CC (2026-12-04, Andrej): verdict ship, nothing open; the suggestion becomes `Yes`. Review issue 10, A (ok, as implemented): the species threshold stays at five specimens, and the thin classes that come with it are accepted — the smallest class is scored on 1 row in a test fold and 41 of the 75 on fewer than 5.

CC (2026-12-04, Andrej): the declared metric (log loss over the 75 species, the problem type's fallback: RRUFF publishes a library, not a task, and states no metric) is checked, as implemented.

CC (2026-12-04, Andrej): the declared split (grouped on `specimen`, the RRUFF accession number, 3 repeats of 3 folds) is checked, as implemented.

**Assessment (AI, 2026-12-04):** marks applied. `dataset.py` keeps `MIN_SPECIMENS = 5`; `task_stratify_high_cardinality` is accepted with its reason (the stratification column is the target itself, and the warning fires above 50 classes), so the check is 0 errors, 0 warnings (1 accepted). The thin classes are the source's own labels and the fold sizes are uneven because the split holds out whole specimens, which is the reading micro_mass and mic were kept on (TP-8 cases); the share of the log loss those classes carry is being measured, and goes in the record when it lands.

**Assessment (AI, 2026-12-04):** the share TP-8 asks for, measured: on 3 repeats of 3 grouped folds (test folds of about 1,265 rows), a logistic regression's loss on the classes that hold fewer than five rows in the fold is **7.7% of the fold's log loss** against **3.9% of its rows** (per fold 3.7% to 12.0% of the loss, 2.4% to 5.1% of the rows; 17 such classes a fold on average). That is about twice their share of the rows, between `micro_mass` (18% of the test rows, 25% of the loss) and `mic` (0.7% and 4.8%), both kept on this reading. The task probe's "41 of 75" counts a class whose smallest count over its 30 probed folds falls under five, which is a stricter count than the per-fold one here; neither number is in doubt.

## Review

**Outcome:** added; the curator's verdict is ship (2026-12-04, Andrej), nothing open. Rebuilt from rruff.info as
the record asked: the archives carry the RRUFF accession number in
every file name, so the specimen key a grouped split needs is recovered and the condition on the `TBD -> Yes` line
is met. The task is 3,794 raw spectra of 608 specimens over 75 species — against RamanBench's 1,162 spectra and 79
species with no specimen id at all — the specimen being the physical sample RRUFF accessioned rather than one of
the names it was measured under, and the spectrum is all a model reads. It is strong: an untuned linear model
reaches macro AUC 0.933 and log_loss 1.893 against a dummy's 4.186, beating it on every split, with a wide spread
between model families (linear - random forest +0.327) and no single band carrying it (macro AUC 0.584). The
grouped split costs what it should rather than hiding a leak: ROC AUC 0.960 on IID folds against 0.909 on grouped
ones, a gap of 0.052, and what survives the split is the species rather than the specimen — with the labels
shuffled across specimens the per-group score falls from 0.915 to a null mean of 0.480 (100 runs, p = 0.010).
0 errors from the bundle checks; the one warning is the stratification that 75 classes bring, which is inherent
to a target this wide and accepted with its reason. What the width costs is per-class thinness: the smallest
class scores 1 row in a test fold and 41 of the 75 score fewer than 5. That was issue 10, raised because the estimate I gave for it
when the rung was chosen was wrong, and the curator kept the rung with those classes accepted.

**Main points:** All ten issues are settled by the curator's marks of 2026-12-03 and 2026-12-04, the declared
metric and the declared split are checked, and the verdict is ship. The dataset was rebuilt three times on those
marks: at the threshold of eight specimens, then with the laser column dropped (issue 5) and the group key cut back
to the accession number (issue 7), then at five specimens (issue 9), which is the build the numbers above describe.
Issue 10 corrected me: the ladder the rung was chosen on said the thinnest classes would score about 3 rows, and
the measured number at this rung is 1 row with 41 of 75 classes under 5; the curator kept the rung and accepted
those classes. The probes also raise, on row order, `sorted_by_target` and `class_block_drift`, which the build's
sort by specimen produces and no split uses. No review panel has run yet. No review panel has run yet.

**Issues for Andrej and Lennart:**

1. **RRUFF's terms may forbid us redistributing the spectra. Ship, ask, or park?**

   * **Problem:**
     - RRUFF's terms bar exactly what shipping a container does: "Selling, distributing, publishing, circulating,
       or commercially exploiting the data in this database without the express written permission of the owners of
       the data is expressly prohibited."
     - The bar names "the owners of the data", not the project, so permission may not be RRUFF's alone to give.
     - The archives carry no licence of their own, only `##OWNER=RRUFF` and a sample URL in each file header.
   * **Evidence:** read from the project's Caltech mirror, http://minerals.gps.caltech.edu/RRUFF/, on 2026-12-02;
     the sentence above is verbatim from its "Terms and Conditions". The sentence before it reserves rights "to the
     software, but not the content". rruff.info now redirects to rruff.net, which answers every request with HTTP
     403, so the mirror is the only readable copy. The project asks that users cite Lafuente et al. 2015, which the
     definition does.
   * **Effect on the task:** none on the data; it decides whether the dataset can exist as a container at all.
   * **Consistency:** `biogeographical_ancestry_prediction` has an open licence question where the real upstream turned
     out to be CC BY-NC-ND, and it was not resolved by assuming the permissive reading.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ask RRUFF for written permission | one mail to the project, naming TabArena and the use | settles it properly, and the project is reachable | slow; the answer may be no |
     | B | Ship the definition, not the data | the folder and `download_description` stay, no container is built | nothing is redistributed | every user must clear the reCAPTCHA by hand, so the dataset is not usable as a benchmark |
     | C | ~~Verify the terms first~~ (done 2026-12-02) | read from the Caltech mirror; the bar is real | - | - |
     | D | Park at `2nd Tier` with the finding recorded | the record keeps the terms and the rebuild | honest; reversible the moment permission arrives | loses a strong dataset until someone writes |
     | E | Ship the data, on the precedent of other benchmarks (implemented) | the container is built and shipped | the dataset is usable; the same archives already circulate publicly | the terms are not met, and another project's choice is not a right |

   * **Recommendation:** A. The rebuild is worth a mail: the task is strong, the work is done, and the project is
     reachable and asks only to be cited. D if you would rather not spend the correspondence.
     **Decision:** A, B or D?

   **Notes for the AI:** the source's licence now reads "All rights reserved: no redistribution without the data
   owners' written permission", so the licence warning stands on purpose. On written permission, replace it with
   what the permission grants. On D, the folder is removed and the record returns to `2nd Tier`.

   **Andrej (2026-12-03, discuss):** RamanBench uses this data, so trust it on that. Close this issue.

   **Resolved (2026-12-03, Andrej):** ship the data, on the precedent that RamanBench redistributes the same archives
   publicly. The licence field states what the source says and what we rely on: no licence stated, the terms bar
   redistribution without the data owners' written permission, and the archives are redistributed publicly by other
   benchmarks. Nothing was asked of RRUFF.


2. **208 species leaves classes with one row in a test fold. Raise the threshold above 5 specimens?**

   * **Problem:**
     - The task probe flags `few_minority`[^2-thin]: the smallest class has **1 row** in a test fold, and 62 of the
       208 species fall under 5 rows in a fold.
     - I kept species with at least 5 specimens so that a grouped split has something to hold out for each.
     - That clears the group floor but leaves the thinnest classes with a single scored spectrum per fold.
   * **Evidence:** species with at least N specimens, on the rows that span the window:

     | threshold | species | specimens | spectra |
     |---|---|---|---|
     | >= 3 | 407 | 2,977 | 8,916 |
     | >= 5 (implemented) | 208 | 2,319 | 7,474 |
     | >= 8 | 125 | 1,837 | 6,009 |
     | >= 10 | 86 | 1,507 | 4,951 |

   * **Effect on the task:** raising it trades classes for stable per-class estimates; >= 10 lands at 86 species, near
     RamanBench's 79, and drops a third of the rows.
   * **Consistency:** RamanBench kept species with at least 10 spectra, not specimens, and reached 79 classes.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep >= 5 | 208 species | the widest task; most faithful to a library of 2,487 species | 62 classes under 5 rows in a test fold |
     | B | >= 8 (implemented) | 125 species | the flag is much reduced | loses 83 species |
     | C | >= 10 | 86 species | comparable to RamanBench; stable per-class estimates | loses a third of the rows and more than half the classes |

   * **Recommendation:** B. It keeps the task clearly larger than the published cut while taking the flag out of the
     thinnest range. **Decision:** A, B or C?

   [^2-thin]: **TP-5** and **TP-8** (Should): a class needs enough scored rows in a test fold for its score to mean
     anything.

   **Andrej (2026-12-03, change):** Option B: >= 8.

   **Resolved (2026-12-03, Andrej):** B. `MIN_SPECIMENS` is 8. The rebuilt task is 5,980 spectra of 1,828 specimens over
   124 species, against 7,474 / 2,319 / 208 at the old threshold, and it is still far larger than RamanBench's 1,162
   spectra and 79 species. 0 errors from the bundle checks, and the one warning is the high-cardinality stratification
   that 124 classes bring. The `few_minority` flag does not go away, because a species with eight specimens can put
   three in a grouped test fold: the smallest class in a test fold holds 3 rows and four classes hold under 5, against
   62 such classes at the old threshold.

3. **Is 200 to 1,100 cm-1 in steps of 2 the right window?**

   * **Problem:** every file carries its own axis, so a common grid is unavoidable; the choice of window trades
     spectral range against how many spectra span it.
   * **Evidence:** share of the 14,195 raw spectra that span a window, overall and by laser:

     | window | all | 514 | 532 | 780 | 785 |
     |---|---|---|---|---|---|
     | 150-1200 | 11,552 | 5,292 | 3,133 | 2,356 | 726 |
     | **200-1100 (implemented)** | **13,774** | 5,965 | 3,967 | 2,594 | 1,195 |
     | 300-1050 | 14,151 | 6,206 | 4,026 | 2,623 | 1,243 |

     200-1100 keeps 97% at every laser (514 96%, 532 98%, 780 99%, 785 96%), so the cut is not laser-selective;
     150-1200 keeps only 58% of the 785 spectra and would select by instrument. The window holds the lattice modes
     and the diagnostic stretches of carbonates (~1085), sulfates (~1008), phosphates (~960) and silicates.
   * **Effect on the task:** RamanBench aligned to 303-853 cm-1; this window is more than twice as wide.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 200-1100 at 2 cm-1, 451 bands (implemented) | keeps 97% of spectra at every laser | wide, and not laser-selective | drops the lattice modes below 200 |
     | B | 200-1100 at 1 cm-1, 901 bands | same window, finer | closer to the source's ~0.5 cm-1 spacing | twice the width, and raw bins weigh against[^3-bins] |
     | C | 150-1200 at 2 cm-1 | wider | more lattice modes and the 1,085 carbonate line | drops 19% of spectra, unevenly by laser |

   * **Recommendation:** A. **Decision:** A, B or C?

   [^3-bins]: **SEL-15** (Weigh): raw spectral bins as features are judged case by case.

   **Resolved (2026-12-03, Andrej):** A, as implemented: 200 to 1,100 cm-1 in steps of 2, 451 bands.

4. **Keep RRUFF's poorly rated spectra?**

   * **Problem:**
     - RRUFF rates each spectrum and ships the ratings as separate archives.
     - I kept every rating, which is the minimal intervention.
     - Of the kept rows 111 are rated poor and a further 1,904 unrated.
   * **Evidence:** the kept rows are 3,463 excellent oriented, 1,792 excellent unoriented, 1,781 unrated oriented,
     223 fair unoriented, 123 unrated unoriented, 111 poor unoriented and 10 fair oriented. `ignore_unoriented.zip`,
     the project's own rejects, ships processed files only and so never reaches the raw filter.
   * **Effect on the task:** not measured; 111 rows is 1.5% of the data.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep every rating (implemented) | no quality filter of ours | minimal preprocessing; a real library holds poor spectra | noisier rows a mineralogist might re-measure |
     | B | Drop the poor archive | -111 rows | follows the project's own judgement | our filter on the source's label, and it selects |

   * **Recommendation:** A, since the use case is a search against the library as it stands. **Decision:** A or B?

   **Resolved (2026-12-03, Andrej):** as implemented: RRUFF's own ratings do not filter the rows.

5. **Should the laser wavelength be a feature?**

   * **Problem:**
     - The operator knows which laser they used, so it is known at the prediction point.
     - It carries a little information about the species, because the collection was not measured uniformly.
   * **Evidence:** of the label's 7.379 bits, the laser carries 0.160. For comparison the header's ideal chemistry
     carries 7.310 (it is the species written out), the locality 6.787 and the original point count 3.974: all three
     are left out. The high-cardinality estimates are biased upward, but the ordering is not in doubt.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep it as a number in nm (implemented) | 514/532/780/785 | honest: the operator knows it | 0.160 bits of the label |
     | B | Drop it | spectrum only | nothing but the measurement | throws away something a user really has |
     | C | One laser only | e.g. 514: 6,238 spectra, 370 species | no mixing | loses most species, and 532 is the broad survey |

   * **Recommendation:** A. **Decision:** A, B or C?

   **Andrej (2026-12-03, discuss):** Test whether this is selection bias that leaks or not. The right choice depends on
   that.

   **Answer (AI, 2026-12-03):** the laser is not a selection that leaks, so the question is only whether to keep a
   column that pays nothing. Every one of the 124 species is measured at more than one wavelength, and the median
   species has 80% of its rows at its commonest one, so the laser cannot stand in for a species.

     | wavelengths a species is measured at | species |
     |---|---|
     | 2 | 1 |
     | 3 | 38 |
     | 4 | 85 |

   On its own the laser is worth almost nothing, and added to the spectrum it costs a little rather than paying.
   Accuracy is across specimens, 3 grouped folds, an untuned linear model; chance is 1/124 = 0.008.

     | measure | value |
     |---|---|
     | H(species) | 6.732 bits |
     | H(species \| laser) | 6.618 bits |
     | carried by the laser | 0.115 bits |
     | accuracy, spectrum only | 0.726 +- 0.023 |
     | accuracy, spectrum + laser | 0.704 +- 0.019 |
     | accuracy, laser only | 0.025 +- 0.003 |

   Keeping it (A) now rests on evidence rather than on the argument that the operator knows it; dropping it (B) is
   equally defensible, since it pays nothing. **Decision:** A or B?

   **Andrej (2026-12-03, change):** Option B: Drop it. Spectrum only is more useful as a task, assuming that laser
   information would not always be present in production.

   **Resolved (2026-12-03, Andrej):** B. The laser column is dropped and the task is the spectrum alone, 451
   columns. The ground is usefulness rather than leakage: the test above showed the laser is not a selection that
   stands in for the species, but a user identifying an unknown spectrum may not have the acquisition settings
   recorded beside it, and the column paid nothing when it was there (0.115 bits, accuracy 0.704 with it against
   0.726 without).

6. **log_loss as the metric, where RamanBench scores macro-F1?**

   * **Problem:** RRUFF publishes a library, not a task, and names no metric, so the fallback applies.
   * **Evidence:** a library search is read as a ranked list of candidates, which a probability score matches[^6-met].
     RamanBench scores macro-F1 on its own splits, which is evidence on their task, not ours[^6-ev].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `log_loss`, the fallback (implemented) | the problem type's default | matches a ranked candidate list; calibration counts | not comparable to the benchmark's number |
     | B | macro-F1 | matches RamanBench | comparable to their table | a hard label on 208 uneven classes; their splits are not ours |

   * **Recommendation:** A. **Decision:** A or B?

   [^6-met]: **MET-1** and **MET-5** (Must): the source's metric, else the problem type's fallback.
   [^6-ev]: **EV-4**: another benchmark's score on its own splits is not evidence on ours.

   **Resolved (2026-12-03, Andrej):** as implemented: `log_loss`, the problem type's fallback.

7. **The group key is the measurement id, not the specimen, so one crystal sits on both sides of the split.**

   * **Problem:**
     - The id field of a file name is an accession number with a measurement index attached: `R050173`,
       `R050173-3`, `R050173-4`, `R050173-5` and `R050173-6` are one crystal, the plain id its unoriented
       measurement and the suffixed ones the same crystal at 0, 45 and 90 degrees.
     - The definition groups on the whole field, so those measurements count as different specimens and a grouped
       split can put rotations of one crystal in training and in test.
     - The `Grouping` text already says the group is "a RRUFF specimen, the physical sample the project accessioned
       under one id", so the code and the definition disagree[^7-ent].
   * **Evidence:** in the shipped frame the 1,828 ids resolve to 714 accession numbers; 393 of them hold more than
     one id and cover 89.4% of the rows. Measured on the earlier 208-species build, where the same 2,319 ids were
     1,017 accession numbers, a grouped 3-fold split put 337 to 344 of those 1,017 crystals on both sides, and
     correcting the key cost accuracy:

     | grouped on | rows | groups | accuracy |
     |---|---|---|---|
     | the id, as implemented | 7,474 | 2,319 | 0.663 +- 0.033 |
     | the accession number, same rows | 7,474 | 1,017 | 0.450 +- 0.030 |

     Untuned linear model, 3 folds, 208 species. The numbers on the 124-species frame are not measured.
   * **Effect on the task:** the score is read as identifying an unseen specimen; on the current key a large part of
     it is recognising another rotation of a crystal the model has already seen.
   * **Consistency:** the entity-leakage rules were written for this pattern, and other datasets group on the
     entity rather than on the measurement that names it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Group on the id (implemented) | as built | nothing to change | the same crystal on both sides for 89.4% of the rows |
     | B | Cut the id at the first `-` or `_` and group on that | 714 groups | the group is the physical specimen, as the definition says | a smaller, harder task; the threshold is then counted on specimens too, which changes the species kept |

   * **Recommendation:** B. The definition already promises it, and the gap is large enough that the shipped score
     would not mean what the task summary says it means. It is a task change: the row set moves with it, so it
     wants its own round rather than a quiet fix. **Decision:** A or B?

   **Andrej (2026-12-03, change):** Option B: Cut the id at the first `-` or `_` and group on that.

   **Resolved (2026-12-03, Andrej):** B. The measurement name is cut at the first `-` or `_`, so the group is the
   accession number — the physical specimen the `Grouping` text always described. Rebuilt and re-probed on the new
   key: `dataset check` 0 errors, 0 warnings; an untuned linear model reaches macro AUC 0.950 and log_loss 1.436
   against a dummy's 3.418, beating it on every split; linear - random forest +0.134; no single band carries it
   (macro AUC 0.613); the split gap is 0.977 IID against 0.946 grouped; and the signal across specimens is
   significant (permutation p = 0.010, null mean 0.482). What it costs is size, because the threshold of eight now
   counts crystals rather than measurement names: 2,236 spectra of 359 specimens over 32 species, against 5,980 of
   1,828 over 124. That is issue 9.

   [^7-ent]: entity leakage (Must): a split holds out the entity, not one of its measurements.

8. **The accession year was ruled out as a split basis on a floor I read wrongly.**

   * **Problem:**
     - The time basis said a temporal split was "far under the floor for scored units", but that floor is on the
       training side: `min_train_fraction=0.5`, a curator's exception to 30%, and 33 scored rows in a test window.
     - A cut at 2007 trains on 91% of the rows and scores 553, so it clears both.
     - The conclusion `Timeless` may still be right, but it did not rest on a true reason.
   * **Evidence:** 1,581 of the 1,828 ids were accessioned in 2004-2006.

     | cut | test ids | test rows | test species |
     |---|---|---|---|
     | >= 2007 | 247 (14%) | 553 (9%) | 66 of 124 |
     | >= 2008 | 162 (9%) | 318 (5%) | 57 of 124 |
     | >= 2010 | 135 (7%) | 262 (4%) | 55 of 124 |

     On the earlier 208-species build, specimens accessioned from 2007 scored 0.251 against 0.641 for earlier ones
     *inside a random specimen split*, so the era gap there was which specimens get scored, not the relation
     drifting; the laser mix moved from 78.5% at 514 nm before 2007 to 41.5% at 532 nm and 34.2% at 780 nm after.
   * **Effect on the task:** none on the data; it decides whether the split basis is argued correctly.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `Timeless`, with the reason rewritten (implemented) | the species is fixed before the spectrum is measured, and the arrival order is lopsided | true as written now | the arrival order is real and unused |
     | B | A temporal split on the accession year | train on the library to a year, score what arrived later | the realistic library-grows case | 9% of the rows on the test side, and the eras differ by instrument, not by the relation |

   * **Recommendation:** A. The relation does not drift and the test side would be a tenth of the rows; but the
     reason in the definition is mine to get right, not the curator's, so this is here to be seen rather than
     decided. **Decision:** A or B?

   **Resolved (2026-12-03, Andrej):** A, as implemented: the basis stays `Timeless`, with the reason rewritten so it
   rests on the relation not drifting and on the lopsided arrival order rather than on a floor I had read wrongly.

9. **Grouping on the specimen leaves 32 species, fewer than the cut this rebuild was meant to beat.**

   * **Problem:**
     - The threshold of eight was set when a specimen meant a measurement name; on the corrected key it counts
       physical crystals, and the task falls from 124 species and 5,980 spectra to 32 and 2,236.
     - The ground for eight was that it "keeps the task clearly larger than the published cut", and 32 classes is
       well under RamanBench's 79, so that ground no longer holds at this rung.
     - The case for rebuilding from rruff.info at all was that it yields far more than the third-party bundle, so
       the rung decides whether that case still stands[^9-thin].
   * **Evidence:** after the label and duplicate filters and before any threshold, the kept files hold 13,710
     spectra under 5,498 measurement names, which resolve to 4,087 specimens.

     | at least N specimens | species | specimens | rows | rows per species, min / median |
     |---|---|---|---|---|
     | >= 3 | 317 | 1,402 | 7,182 | 4 / 8 |
     | >= 4 | 143 | 880 | 5,098 | - |
     | >= 5 | 75 | 608 | 3,794 | 9 / 40 |
     | >= 6 | 59 | 528 | 3,451 | - |
     | >= 8 (implemented) | 32 | 359 | 2,236 | 18 / 64 |
     | >= 10 | 21 | 267 | 1,609 | - |

     At the rung in place the probes still flag `few_minority`: the smallest class in a test fold holds 3 rows
     (`Topaz`), and three more hold 4.
   * **Effect on the task:** every rung is a different dataset, so the choice sets the row set, the class count and
     what the score means; it does not change the split key or the features.
   * **Consistency:** RamanBench kept species with at least 10 *spectra* and reached 79 classes. Counting specimens
     is the stricter rule, so the same class count needs a lower number here.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep >= 8 (implemented) | 32 species, 2,236 rows | the steadiest per-class estimates; median 64 rows a species | fewer classes than the bundle we set out to beat |
     | B | >= 5 | 75 species, 3,794 rows | close to RamanBench's 79 with the specimen ids it lacks; median 40 rows a species | the thinnest classes fall to about 3 rows in a test fold |
     | C | >= 4 | 143 species, 5,098 rows | nearly twice the published class count | thinner still, and untested |
     | D | >= 3 | 317 species, 7,182 rows | the widest task, closest to a real library | a class can hold 4 rows in all |

   * **Recommendation:** B. It restores the reason the rebuild was asked for — more species than the published cut,
     and every one of them with the specimen ids a grouped split needs — at a per-class floor no thinner than the
     one already accepted at A. Whichever rung you pick I rebuild and re-probe it, since every number above the
     ladder is measured on A.

   **Andrej (2026-12-04, change):** Option B: >= 5.

   **Resolved (2026-12-04, Andrej):** B. `MIN_SPECIMENS` is 5 and the task is 3,794 spectra of 608 specimens over
   75 species, against RamanBench's 1,162 spectra and 79 species, now with the specimen ids a grouped split needs.
   `dataset check` is clean but for the stratification warning that 75 classes bring, which is inherent to a target
   of this width (the column stratified on is the target itself) and is proposed for acceptance rather than fixed.

   One correction to the table above: the per-class floor at this rung is thinner than I wrote. The option said
   "the thinnest classes fall to about 3 rows in a test fold", which I read off the minimum rows per species; the
   grouped folds do not divide a species' rows evenly, and the probe on the rebuilt task measures the thinnest
   class at **1 row**, with 41 of the 75 classes under 5. At `>= 8` the same probe measured 3 rows and 4 such
   classes. The flag `few_minority` therefore stands at this rung rather than being taken out of the thinnest
   range, and it is a property of the rung, not of the data. It is proposed for acceptance on the ground that a
   reference library really is this uneven and the declared metric weighs rows rather than classes, so a class with
   one scored row contributes one row's loss. Issue 10 puts the choice back with the measured numbers.

   [^9-thin]: **TP-5** and **TP-8** (Should): a class needs enough scored rows in a test fold for its score to mean
     anything.

   **Notes for the AI:** the rung is `MIN_SPECIMENS` in the definition; changing it moves the counts in the task
   summary, the metric reason, the curation comments and the time basis, and the task and group probes have to run
   again.

10. **At five specimens a class can be scored on one row. Accept that, or move the rung?**

   * **Problem:**
     - The ladder in issue 9 estimated "about 3 rows in a test fold" for the thinnest classes at `>= 5`; the probe
       on the rebuilt task measures 1 row, and 41 of the 75 classes score fewer than 5.
     - The estimate was mine and it was wrong: it divided a species' rows by the number of folds, but the folds
       hold out whole specimens, so a species with five specimens can put one specimen with one spectrum in a fold.
     - The rung was chosen partly on that estimate, so the choice is worth making again against what is measured.
   * **Evidence:** both rows below are from the task probe on the built data, 30 of 60 splits.

     | rung | species | rows | smallest class in a test fold | classes under 5 rows |
     |---|---|---|---|---|
     | >= 5 (implemented) | 75 | 3,794 | 1 | 41 of 75 |
     | >= 8 | 32 | 2,236 | 3 | 4 of 32 |

     The task itself holds up at the thinner rung: an untuned linear model reaches macro AUC 0.933 and log_loss
     1.893 against a dummy's 4.186, beating it on every split, and the spread between families is wider than before
     (linear - random forest +0.327).
   * **Effect on the task:** the declared metric is `log_loss` over rows, so a class scored on one row contributes
     one row's loss and cannot swing the aggregate; what it cannot support is a per-class reading of the score, and
     a reader comparing against RamanBench's macro-F1 would be doing exactly that[^10-thin].
   * **Consistency:** `few_minority` is accepted elsewhere where the thin classes are a property of the source
     rather than of our cut, and a reference library is uneven by nature; it is not accepted where our own filter
     created the thinness.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep >= 5, accept the flag (implemented) | 75 species, 3,794 rows | the class count the rebuild was asked for; the aggregate metric is unaffected | 41 classes cannot carry a per-class score |
     | B | >= 6 | 59 species, 3,451 rows | nearly the same rows for a quarter fewer classes | not measured; between the two rows above |
     | C | Back to >= 8 | 32 species, 2,236 rows | every class scored on at least 3 rows | fewer classes than the published cut |

   * **Recommendation:** A. The unevenness is the library's, not ours — the alternative is to keep cutting species
     until the benchmark no longer resembles the search a mineralogist actually runs — and the declared metric is
     row-weighted, so the thin classes are reported rather than amplified. If the per-class reading matters more
     than the class count, C is the honest version of that preference; B I would have to measure first.

   [^10-thin]: **TP-5** and **TP-8** (Must): a class needs enough scored rows in a test fold for its score to
     mean anything. TP-8 asks for the share of the score the short classes carry, and keeps a rare class of the
     source's own labels whose rows carry about their share of the loss.

   **Notes for the AI:** on B, set `MIN_SPECIMENS` to 6, rebuild, re-run the task and group probes and move the
   counts in the task summary, the metric reason, the curation comments and the time basis.

   **Resolved (2026-12-04, Andrej):** A, as implemented. The threshold stays at five specimens — 75 species, 608
   specimens, 3,794 spectra — and the `few_minority` flag is accepted with it. The classes are the source's own
   labels, not a cut of ours, and the fold sizes are uneven because the split holds out whole specimens, which is
   the reading `micro_mass` and `mic` were kept on; the declared `log_loss` weighs rows, so a class scored on one
   row contributes one row's loss. What it cannot support is a per-class reading of the score, which the record and
   the definition both say.

   **Answer (AI, 2026-12-04):** TP-8 asks for the share of the score the short classes carry, which I had argued
   from the metric rather than measured. Measured now, on 3 repeats of 3 grouped folds: the classes holding fewer
   than five rows in a fold are 3.9% of its rows and carry 7.7% of its log loss (per fold 2.4-5.1% and 3.7-12.0%).
   About twice their share of the rows, between `micro_mass` (18% of the rows, 25% of the loss) and `mic` (0.7% and
   4.8%) — the decision stands on the rule's own test, not only on how the metric weighs rows.
