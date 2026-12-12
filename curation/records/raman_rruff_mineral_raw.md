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

**Outcome:** added. Andrej's verdict of 2026-12-04 was ship; the second round of 2026-12-11 rules ship after changes
and puts seven decisions to Lennart (issues 11 to 17), so the verdict is open again. Issue 16's rows 1 to 3 would
leave 3,786 spectra of 602 specimens over 75 species; the numbers below describe the build of 2026-12-04. Rebuilt from rruff.info as
the record asked: the archives carry the RRUFF accession number in
every file name, so the specimen key a grouped split needs is recovered and the condition on the `TBD -> Yes` line
is met. The task is 3,794 raw spectra of 608 specimens over 75 species (against RamanBench's 1,162 spectra and 79
species with no specimen id at all), the specimen being the physical sample RRUFF accessioned (the key cut from the
file name splits one Natrolite crystal into four; issue 16, row 1), and the spectrum is all a model reads. It is strong: an untuned linear model
reaches macro AUC 0.933 and log_loss 1.893 against a dummy's 4.186, beating it on every split, with a wide spread
between model families (linear - random forest +0.327) and no single band carrying it (macro AUC 0.584). The
grouped split costs what it should, apart from a small leak issue 16 fixes (8 rows: one crystal under four keys, one
spectrum copied across two specimens): ROC AUC 0.960 on IID folds against 0.909 on grouped
ones, a gap of 0.052, and what survives the split is the species rather than the specimen: with the labels
shuffled across specimens the per-group score falls from 0.915 to a null mean of 0.480 (100 runs, p = 0.010).
0 errors from the bundle checks; the one warning is the stratification that 75 classes bring, which is inherent
to a target this wide and accepted with its reason. What the width costs is per-class thinness: the smallest
class scores 1 row in a test fold and 41 of the 75 score fewer than 5. That was issue 10, raised because the estimate I gave for it
when the rung was chosen was wrong, and the curator kept the rung with those classes accepted.

**Main points:** The ten issues of the first round were settled by the curator's marks of 2026-12-03 and 2026-12-04,
the declared metric and the declared split were checked, and the verdict was ship. The dataset was rebuilt three times on those
marks: at the threshold of eight specimens, then with the laser column dropped (issue 5) and the group key cut back
to the accession number (issue 7), then at five specimens (issue 9), which is the build the numbers above describe.
Issue 10 corrected me: the ladder the rung was chosen on said the thinnest classes would score about 3 rows, and
the measured number at this rung is 1 row with 41 of 75 classes under 5; the curator kept the rung and accepted
those classes. The probes also raise, on row order, `sorted_by_target` and `class_block_drift`, which no split uses; their
cause is open, since the claim audit found the build's sort by specimen does not reach the frame (issue 16, row 7).
Second round (2026-12-11, for Lennart): issues 11 to 17 (the labels the source doubts, the laser, new specimen or
next intake, one vote per specimen, the window as an exception, the forced corrections, the fit); read issue 16
first: issues 11, 12, 14 and 15 assume its rows 1 to 3.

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

11. **Drop the labels RRUFF itself doubts: the "not yet confirmed" specimens (12 specimens, 24 rows after issue 16, row 3), and the group name Tourmaline?**

   * **Problem:**
     - Each RRUFF file states how its specimen's species was established, and 14 specimens (pieces of mineral RRUFF accessioned; 28 rows) are marked "not yet confirmed" (12 specimens, 24 rows after issue 16, row 3, which drops two Opal imitations among them), among them 3 of Pyrochlore's 5, one of which reads "chemistry does not match any IMA approved mineral name".
     - `Tourmaline` (6 specimens, 12 rows) is the name of a mineral group, kept as a class beside two of its own species, Elbaite and Dravite, so a model that names the right species for one of its specimens is scored as wrong.
     - The definition keeps both as RRUFF labels them, while `sdss_dr17_star_galaxy_quasar_1m` dropped the labels its source flags as unreliable.
   * **Background:** A specimen is one physical piece of mineral that RRUFF accessioned under one number; it is measured several times (lasers, crystal orientations), so it holds 1 to 27 rows, and the split holds out whole specimens. The header field `STATUS` says how the species was established (devil's advocate, today's build):

     | How RRUFF established the species | Specimens | Rows |
     |---|---|---|
     | X-ray diffraction and/or chemistry | 545 | 3,686 |
     | Raman spectroscopy only | 49 | 80 |
     | not yet confirmed | 14 | 28 |

     The time basis says every species is "settled by X-ray diffraction and chemistry before the spectrum is measured", which these headers contradict; issue 16, row 7, corrects the sentence whatever is decided here. The Raman-only labels stay in every option: they score lower than the rest, not higher (nearest-neighbour search 0.806 against 0.876, column audit), so a label read off the spectrum does not inflate the score. Three Opal specimens whose own description calls them plexiglas, polystyrene or Libyan desert glass leave under issue 16, row 3, which both sides agreed on. Tourmaline's specimens were identified by X-ray diffraction alone; one reads "consistent with dravite", another "supposed to be the new mineral luinaite". Pyrochlore is a group name too (a supergroup), and most of its rows are predicted as Fluorcalciomicrolite, one of its members.
   * **Effect on the task:** rows whose label the source doubts are scored as certain, so a model is penalised for disagreeing with a label RRUFF has not confirmed, and on Tourmaline for naming its species; about 1% of the test rows and 5% of the loss.
   * **Experiments:** nothing was recorded: the first round never read `STATUS`. This round, on today's build; "LR-SNV" is a logistic regression on spectra each scaled to mean 0 and standard deviation 1; log loss lower is better.

     | Rows | Share of test rows | Log loss | Accuracy | Share of the loss | Source |
     |---|---|---|---|---|---|
     | not yet confirmed | 0.7% | 2.737 | 0.632 | 3.5% | devil's advocate (LR-SNV, 30 splits) |
     | Raman spectroscopy only | 2.1% | 0.997 | 0.785 | 3.6% | devil's advocate (same) |
     | X-ray diffraction and/or chemistry | 97.2% | 0.555 | 0.875 | 92.9% | devil's advocate (same) |
     | not yet confirmed, against all other rows | - | - | 0.071 against 0.647 | - | claim audit (logistic regression on raw counts, 9 splits) |
     | Tourmaline | 0.32% | - | - | 1.50% | devil's advocate (60 splits) |
     | Pyrochlore | 0.24% | - | - | 2.10% | devil's advocate (60 splits) |

     Over 60 splits Tourmaline's rows were predicted as Tourmaline 69 times, Elbaite 20, Beryl 20 and Dravite 11 (devil's advocate); the blind reviewer's nearest-neighbour search split them Tourmaline 6, Elbaite 2, Dravite 2 and Beryl 2.

     What each option leaves, measured by the mediator on a scratch copy of the definition with issue 16's rows 1 to 3 applied; in every measured variant each class keeps at least 5 specimens and appears in every test fold of all 60 splits:

     | Variant | Rows | Specimens | Species | `dataset check` |
     |---|---|---|---|---|
     | A | 3,786 | 602 | 75 | 0 errors, 0 warnings (1 accepted) |
     | B | 3,714 | 584 | 73 | not run |
     | C | 3,702 | 578 | 72 | 0 errors, 0 warnings (1 accepted) |
     | Tourmaline only dropped | 3,774 | 596 | 74 | not run |
     | D | 3,765 | 591 | 73 | not run; arithmetic from the Tourmaline-only run less Pyrochlore's 5 specimens and 9 rows |

   * **Consistency:** `sdss_dr17_star_galaxy_quasar_1m` (Andrej, 2026-11-25) dropped the labels its source's quality flag marks unreliable, "as that flag directs"[^u5-11]; B and C follow it. The one fact found to set this case apart is weak: SDSS's flag is a warning its users are told to filter on, while RRUFF's status describes how the label was reached. No precedent decides a group name kept beside its own species.
   * **Panel:** the claim audit, the column audit, the domain practitioner, the blind reviewer and the precedent check each found the doubted labels or the group names. The devil's advocate recommended keeping them with the Opal drop and a corrected sentence, B as a fair alternative; the critic asked to drop the unconfirmed specimens on the SDSS precedent and to drop Tourmaline; the advocate conceded the unconfirmed drop in its rebuttal but would keep Tourmaline with a note, as a group-level label a mineralogist meets in RRUFF's own search. The mediator calls Tourmaline a weighing and recommends C.
   * **Reflection:** a question nobody asked, how each label was established: the headers were read only for how much their fields tell about the label, never for `STATUS`, so the time basis claimed an identification the source does not give for 63 specimens.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both (implemented) | every label as RRUFF names it; 75 species | no cut of ours on the source's labels | 28 rows scored on labels RRUFF has not confirmed; Tourmaline overlaps two kept species; departs from SDSS on a weak fact |
     | B | Drop "not yet confirmed" | the source's own flag removes the unconfirmed specimens left after issue 16, row 3 (12 specimens, 24 rows); Cordierite and Pyrochlore fall under five specimens and leave; 73 species | follows SDSS; the filter is RRUFF's, not ours | two species leave; Tourmaline still overlaps Elbaite and Dravite |
     | C | B, and drop Tourmaline | as B, and the group-level class goes; 72 species | follows SDSS; one level of label, so a correct species is never scored as wrong | three species leave; dropping Tourmaline is our call on the source's label |
     | D | Drop only the group names, Tourmaline and Pyrochlore | the two group-level classes go, the unconfirmed specimens of other species stay; 73 species | one level of label | departs from SDSS for the other unconfirmed rows; its counts are arithmetic, not run |

   * **Recommendation:** C (mediator): following SDSS needs no exception, and C leaves one level of label; Tourmaline alone is a weighing, and keeping it with a note is its other side. **Decision:** A, B, C or D?

   **Notes for the AI:** the counts assume issue 16's rows 1 to 3. In `_read_spectrum`, also return the header's `##STATUS=` value (`status_header`), and drop it with the other helper columns at the end of `_clean`. Every filter below goes before the one-species check and the `MIN_SPECIMENS` count.
   - On B: `df = df[~df["status_header"].str.contains("not yet confirmed", case=False)]`.
   - On C: B, then `df = df[df["species"] != "Tourmaline"]`.
   - On D: `df = df[~df["species"].isin({"Tourmaline", "Pyrochlore"})]`, then measure the counts and run the check.
   - On B, C or D: a notes bullet with the `STATUS` counts, the source's words and the classes that leave; the counts in `task_summary` (`row`, `predicted`), `curation_comments`, `time_basis`, the metric reason and the accepted warning's "75 species" follow; re-measure the short-class shares of issue 10; run `dataset check`, the task and group probes and the leak probe (a limit above 1,500 s); regenerate README.md; a CHANGELOG entry.
   - On A: a notes bullet that the unconfirmed labels and Tourmaline stay as the source labels them, with the shares above.

   [^u5-11]: **USE-5** (Must): predict what the actor would act on, and check how the source built its label before
     accepting it; its case sdss_dr17_star_galaxy_quasar (Andrej, 2026-11-25): the source's own quality flag drops the
     labels its pipeline marks unreliable. **CLEAN-11** (Should): a row whose target the source names as not the task's
     quantity may leave, with the source's words.

12. **Put the laser wavelength back as an input, now that the reason for dropping it is refuted?**

   * **Problem:**
     - Issue 5 dropped the laser as "more useful as a task", assuming a user "would not always" have it, but every RRUFF file records its laser, every user knows the laser of their own instrument, and usefulness is not among the grounds on which the rules let a known column leave.
     - Two rules of the strongest kind, which take no exceptions, say a column known when the prediction is made is a legitimate input and leaves only as a leak, an identifier, a copy or the measurement that defines the label[^c22-12], so the exception the advocate and the critic agreed on cannot be recorded.
     - What is left is to restore the column, or to add a new case under the rule, in your words, that in this library the column records RRUFF's measurement campaign rather than the user's setting.
   * **Reopens:** Issue 5, settled by Andrej on 2026-12-03 as option B (drop the laser: "Spectrum only is more useful as a task, assuming that laser information would not always be present in production").
   * **Background:** the laser wavelength is the colour of the spectrometer's laser (514, 532, 780 or 785 nm); in a raw spectrum it shapes the fluorescence background and the response, so a model reads part of it from the spectrum itself (accuracy 0.691 to 0.738 against 0.697 for always guessing the commonest laser; devil's advocate, claim audit). At RRUFF it also marks the campaign that measured the specimen: 514 nm appears only in accessions of 2004 to 2008, holds 70% of the rows (2,644 of 3,794) and 1,598 of the 1,600 rows of the excellent oriented archive (column audit, domain practitioner, split audit). The `known` line says "Nothing records the instrument, the laser or the operator", which is false whichever option is taken; issue 16, row 7, corrects it. The crystal orientation stays out in every option: a user's unknown is measured unoriented, so the angle of RRUFF's oriented series is not in the user's record.
   * **Effect on the task:** with A a model may read the laser beside the spectrum, as a user's software could; with B or C it infers the laser from the background. Measured, the laser changes the log loss within noise and lowers a logistic regression's accuracy slightly in every split (table below).
   * **Experiments:** issue 5's numbers came from the 124-species build grouped on the measurement name, which put rotations of one crystal on both sides of the split (issue 7).

     | Measure | Recorded (issue 5) | This round | Source |
     |---|---|---|---|
     | information the laser carries about the species | 0.115 of 6.732 bits | 0.166 of 5.866 bits | claim audit |
     | log loss, spectrum only / spectrum and laser (LR-SNV, 9 splits; lower is better) | not measured | 0.584 / 0.590 (paired +0.006, SE 0.005) | devil's advocate |
     | accuracy, spectrum only / spectrum and laser (logistic regression on raw counts) | 0.726 / 0.704 | 0.639 / 0.624, lower with the laser in 9 of 9 splits | claim audit |

   * **Consistency:** `raman_adenine_interlaboratory` kept the laser as an input two days earlier (Andrej, 2026-12-01: a laboratory knows its own bench), and A follows it. The rule's case `qsar_bioconcentration` let a column leave that records how the authors filled their table, while provenance flags in the actor's own record stay[^c22c-12]; the user's laser is in the user's record, so B needs the fact that this column records RRUFF's campaign, not the user's setting, written in your words, and adenine then differs by being its lab's own bench. `open_soil_spectral_library` (Lennart, 2026-11-05) left known inputs out on evidence that its actor's service takes the spectrum alone; no such evidence exists for a Raman library search.
   * **Panel:** the column audit and the precedent check raised the drop as a departure from adenine on a ground the rules do not know; the domain practitioner called it defensible, since here the laser stands for RRUFF's instrument; the devil's advocate re-measured and found it pays nothing. The advocate and the critic agreed to leave it out as an exception on the campaign fact, the critic insisting that the model runs not be part of the ground. The mediator departs from the debate: a rule of this strength takes no exception, so the choice comes to you, with A recommended.
   * **Reflection:** evidence missing, and a ground the rule excludes: the files were not read for the laser, so "would not always be present" went unchecked, and a model run (0.704 against 0.726) was taken as a reason, measured on the leaky measurement-name key.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Restore the laser as an input | one numeric column, `laser_nm`, beside the 451 bands | follows the two rules and adenine; the user knows the laser | the column also marks RRUFF's campaigns (514 nm only 2004 to 2008); measured, it pays nothing |
     | B | Keep it out on a new case of the rule, in your words | the reason becomes "in this library the column records RRUFF's measurement campaign, not the user's setting", written as a case row of the rule | no input that tracks the library's eras | a new case of a rule that takes no exceptions needs your words and a fact that holds; departs from adenine on that fact |
     | C | Out because a user "would not always" have it (implemented) | as now | none found | the ground is refuted: every file and every user records the laser |
     | D | Amend the two rules for acquisition settings across the Raman datasets | a rule change, drafted for you | one stance for the family | broader than this dataset; adenine would follow it |

   * **Recommendation:** A (mediator): the user knows the laser, the rules keep a known input, and adenine kept it; B stays open only as a new case of the rule in your words, since the rule allows no exception. **Decision:** A, B, C or D?

   **Notes for the AI:**
   - On A: in `_clean`, `df["laser_nm"] = pd.to_numeric(df["laser"])` (the file-name field, with `laser_header` as `_load_raw`'s fallback; assert every value is 514, 532, 780 or 785) and drop only `laser`, `laser_header`, `n_points` and the id helpers; it types as a number. `known`: "The spectrum, as intensities on a 2 cm-1 grid from 200 to 1,100 cm-1, and the laser wavelength it was measured at, which a user knows of their own instrument. The crystal orientation is left out: a user's unknown is measured unoriented." Replace the curation bullet "The laser wavelength is not a feature either ..." with: "The laser wavelength ships as `laser_nm` (review issue 12, A; Lennart, <date>): a user knows the laser of their own instrument. In this library it also marks RRUFF's measurement campaigns (514 nm only in accessions of 2004 to 2008, 70% of the rows); it carries 0.166 of the label's 5.866 bits, and added to the spectrum it changed a logistic regression's log loss by +0.006 (SE 0.005, 9 splits)." `task_summary.changes` says the laser ships. Re-run `dataset check`, the task, group and leak probes (leak with a limit above 1,500 s); regenerate README.md; a CHANGELOG entry.
   - On B: keep the code; rewrite the laser bullet with Lennart's words as the ground and the campaign facts, without the model runs; draft a case row for CLEAN-22's Cases table in cleaning_features.md (raman_rruff_mineral_raw: the laser column records the library's measurement campaign) for the curator to confirm; `known` says every file records the laser and why it stays out.
   - On D: draft the amendment of USE-6 and CLEAN-22 for acquisition settings in use_case.md and cleaning_features.md, and raise the same question in adenine's record; nothing here changes until it is confirmed.

   [^c22-12]: **USE-6** (Must): anything known at the prediction point is a legitimate input. **CLEAN-22** (Must):
     columns leave for what they are (a leak, an identifier, a copy, the measurement that defines the label). A Must
     has no exceptions: only a higher-ranked Must overrides it, and anything else is an amendment (principles.md,
     "Exceptions and amendments").
   [^c22c-12]: CLEAN-22 Cases: qsar_bioconcentration (Lennart, 2026-11-02), `logKOW_type` leaves as a record of how the
     authors filled their table, "distinguished from the provenance flags that stay, which are in the actor's own
     record". raman_adenine_interlaboratory, review issue 5 (Andrej, 2026-12-01): the laser stays an input.

13. **Confirm the split reading: the user's unknown is a new specimen of a species the library holds, not the catalogue's next intake?**

   * **Problem:**
     - The split holds out whole specimens (the pieces of mineral RRUFF accessioned, each measured several times) and ignores when RRUFF accessioned them, and the split decision tree reaches that split only if the use case predicts for specimens like those the library holds rather than for the specimens the catalogue adds next, a reading for a person that no curator has given.
     - Issue 8 kept this split on the reason that nothing about a spectrum changes with the accession year, and a forward split on the accession year now refutes that reason.
     - This is the first dataset at that end of the tree, so the reading also sets the example the tree cites.
   * **Reopens:** Issue 8, settled by Andrej on 2026-12-03 as option A (`Timeless`, the reason rewritten), with no words of the curator's in the issue.
   * **Background:** the split decision tree is the house procedure that turns facts about a dataset into its split; each question carries an id in brackets, and each end point, a leaf, names a split. A specimen is one physical piece of mineral RRUFF accessioned under one number, with 1 to 27 spectra. RRUFF is a catalogue that keeps growing (accession years 2004 to 2026, carried in the accession number), and for a catalogue the first question, [CAT.next-items], asks whether the use case predicts for the items the catalogue adds next. Answered no (items like those it holds, or from elsewhere), the walk finds no family key apart from the label and finds items that repeat, and ends at `L-FAMILY.item`: whole specimens held out, `Timeless`. That is what ships, and the split audit, the claim audit and the precedent check each walked it. Answered yes, or "no scope stated", the walk asks for a date of entry (the accession year), checks the test windows and ends at `L-CAT.entry-date`, a split on the accession year; the windows pass (55, 80 and 98 specimens, training on 85.5%, 90.8% and 95.1% of the rows; split audit). A change over time in how features are recorded, such as the laser mix here, goes into the notes, not into the split[^s37-13].
   * **Effect on the task:** A tests a new specimen against a library that holds every era; B tests later specimens against earlier ones, which costs much more, partly because later specimens were measured at other lasers and, by the advocate's reading, which the critic calls untested, partly because species first accessioned late (Fayalite, Alluaudite; 58 rows after 2007 belong to species with no earlier specimen) are outside the use case.
   * **Experiments:** issue 8 recorded, on the 208-species build, that specimens accessioned from 2007 scored accuracy 0.251 against 0.641 for earlier ones inside a random specimen split; on today's shipped splits the same comparison gives log loss 0.898 against 0.535 (devil's advocate). The forward split below trains on the specimens accessioned before a year and scores the later ones, against random draws of as many specimens; log loss, lower is better.

     Per window (split audit: logistic regression; devil's advocate: LR-SNV, a logistic regression on spectra each scaled to mean 0 and standard deviation 1):

     | Test side | Specimens | Training share | Forward | Random draws | Source |
     |---|---|---|---|---|---|
     | 2007 | 55 | 85.5% | 8.178 | 1.017 | split audit |
     | 2008-2010 | 80 | 90.8% | 0.616 | 0.755 | split audit |
     | 2011 on | 98 | 95.1% | 3.010 | 0.574 | split audit |
     | 2007 on, pooled | 233 | 85.5% | 4.688 | 0.720 | split audit |
     | cut at 2007 | 233 | - | 1.748 | 0.766 | devil's advocate |
     | cut at 2010 | 149 | - | 1.144 | 0.614 | devil's advocate |

     Per laser, cut at 2007 (log loss: devil's advocate, LR-SNV; accuracy of a nearest-neighbour search on raw spectra, higher is better: claim audit, 40 random draws):

     | Test laser | Forward, log loss | Random draws, log loss | Forward, accuracy | Random draws, accuracy |
     |---|---|---|---|---|
     | 514 nm | 0.098 | 0.470 | 0.901 | 0.900 |
     | 532 nm | 2.012 | 0.866 | - | - |
     | 780 nm | 1.908 | 1.185 | - | - |
     | 785 nm | 2.117 | 1.137 | - | - |
     | all but 514 nm | - | - | 0.653 | 0.721 |

   * **Consistency:** the catalogues answered no at this question so far (`open_soil_spectral_library`, `qsar_biodeg`, `superconductivity`) went on to the family-key step; the split on the date of entry holds `apistox`, `qsar_tid_11` and `chromophore_optical_properties_db`, catalogues whose use case is the next compounds or materials. No dataset reached `L-FAMILY.item` before this one.
   * **Panel:** the split audit answered no but wrote that "the answer should be the reviewer's, though, because the other reading is not absurd"; the devil's advocate found issue 8's reason refuted and sent the reading to the curator. The advocate held the leaf settled by three independent walks; the critic answered that two of them hand the reading to the curator, that one window of three scoring better forward settles nothing, and asked that the notes give the gap per laser. The mediator sides with the critic on who decides and recommends A.
   * **Reflection:** evidence misread: issue 8 read its own gap inside a random split (0.251 against 0.641) as "no drift", and nobody walked the tree's catalogue questions for this dataset.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the specimen split (implemented): the unknown is a new specimen of a species the library holds | the split as shipped; the time basis is rewritten to give the walk and the forward gap per window and per laser | the user's unknown is a new specimen of a species the library holds; on 514 nm rows forward and random score alike | the arrival order goes unused, though a forward split costs more |
     | B | A split on the accession year, at `L-CAT.entry-date` | trains on the specimens accessioned before a year and scores the later ones, in test windows 2007, 2008-2010 and 2011 on | tests the case of a library that grows; the windows pass | scores species with no earlier specimen (58 rows after 2007), which a library search cannot name; the eras differ by laser, which the tree leaves to the notes |

   * **Recommendation:** A (mediator), with the gap per window and per laser in the notes. **Decision:** A or B?

   **Notes for the AI:**
   - On A: the split stays whole specimens held out, `Timeless`, at `L-FAMILY.item`, with [CAT.next-items] answered no; the `time_basis` text of issue 16, row 7, and a notes bullet with the two tables above in prose; record the reading as "[CAT.next-items] no (Lennart, <date>)" in the time basis; split_tree.md already names this dataset as the example at `L-FAMILY.item` on this branch.
   - On B: `split_leaf = "L-CAT.entry-date"`; an `accession_year` column from the accession number (`2000 + int(specimen[1:3])` for the `R` ids, the rule for the `X` ids checked against the headers first), no model input; `temporal = Temporal(on="accession_year", ...)` with test windows from 2007, 2008 and 2011 as `apistox` declares its catalogue windows, whole specimens kept on one side; a time basis on the catalogue walk; record facts as issue 16, row 7; run `dataset check`, the time, task and group probes; species absent from a training side are a question for the curator before shipping; remove this dataset from the Examples of `L-FAMILY.item` in split_tree.md.

   [^s37-13]: **SPLIT-37** (Should): a cut of an expanding science catalogue is split by the walk of the split tree's
     catalogue branch; its step 4(a) puts a change in how features are recorded over time into the notes, and step 6
     discloses hidden groups such as locality rather than grouping on them. **SPLIT-32** (Should): a catalogue that a
     parent source dates is `Samples: Over Time` with `Time: Dated`.

14. **Count each specimen once in the score, rather than each spectrum?**

   * **Problem:**
     - The log loss counts every spectrum once, so a specimen (one piece of mineral) RRUFF measured 27 times at several lasers and crystal orientations weighs 27 times as much as one measured once, while the mineralogist identifies a specimen once.
     - The rule for repeated units counts each unit once when the actor decides once per unit and its further rows are repeats the source's protocol made[^m17-14], and the definition names no fact for scoring per row.
     - One vote per specimen raises every model's loss and swaps close models in some splits, though the mean ranking of the five models tried stays the same.
   * **Background:** a specimen is one physical piece of mineral that RRUFF accessioned under one number, and the split holds out whole specimens. Specimens hold 1 to 27 rows (median 2); the 178 with 9 or more rows hold 69% of the rows, and 65% of the rows come from the oriented archives, crystal-orientation series no user takes of an unknown (devil's advocate). The per-row score came with the definition as written at the add: the problem type's fallback metric, each spectrum one prediction (`prediction_unit="row"`) and no weight column; none of issues 1 to 10 asked about the scored unit, while the README says the test data "stands for a specimen". The weight would be a scoring column, 1 over the specimen's rows, read by the metric only: never a feature or a training weight, and every row stays.
   * **Effect on the task:** per row, the score is led by the heavily measured specimens, mostly 514 nm oriented crystals, which are the easier ones; per specimen it reads as how well a model names the species of a new specimen, which is what the README promises.
   * **Experiments:** log loss, lower is better, per row as shipped and with one vote per specimen (devil's advocate, 9 shipped splits; the precedent check measured 0.548 against 0.773 for the first model on 6 splits). "SNV" scales each spectrum to mean 0 and standard deviation 1.

     | Model | Per row | One vote per specimen |
     |---|---|---|
     | logistic regression, SNV | 0.584 | 0.833 |
     | logistic regression, log of the counts | 0.719 | 0.945 |
     | random forest, SNV | 0.744 | 1.003 |
     | library search by correlation | 0.836 | 1.094 |
     | logistic regression, raw counts | 1.844 | 2.779 |

     How far the weight moves the ranking:

     | Measure | Value | Source |
     |---|---|---|
     | mean ranking of the five models above | unchanged | devil's advocate |
     | Kendall tau between the two rankings per split, mean / lowest | 0.91 / 0.60; close pairs swap in 3 of 9 splits | devil's advocate |
     | Kendall tau on five models far apart, 6 splits | 1.0 | precedent check |
     | gap between two correlation searches (baseline-corrected against raw) | 0.39 per row, 0.06 per specimen; their order flips on unoriented rows scored per specimen | domain practitioner |

     The thin classes of issue 10 under the weight (classes holding fewer than five rows in a test fold):

     | Scoring | Share of rows, or of the weight | Share of the loss | Source |
     |---|---|---|---|
     | recorded (2026-12-04, other folds) | 3.9% | 7.7% | the record |
     | per row, shipped splits | 5.2% | 12.2% | claim audit (9 splits); 5.3% and 12.3% over 60, devil's advocate |
     | one vote per specimen | 17.0% | 27.6% | devil's advocate |
     | `micro_mass`, kept | 18% | 25% | precedent |
     | `alvin`, retired as too small | - | 51-54% | precedent |

     Under the weight the thin classes sit near `micro_mass` and far from `alvin`, so issue 10's decision holds either way.
   * **Consistency:** `pancreatic_cancer_mouse_detection` and `dementia_prediction` (Lennart, 2026-11-08) count each mouse and each person once, and `micro_mass` scores per strain: repeats of a protocol under one decision, as here[^m17c-14]. `asp_potassco_classification` and `video_transcoding_time_prediction` stay per row because each row is a decision of its actor; here a spectrum is not.
   * **Panel:** the devil's advocate, the domain practitioner, the precedent check, the split audit and the blind reviewer each raised it. The advocate conceded the weight in its opening, saying rankings barely move; the critic answered that a lowest tau of 0.60 and a flip between two searches are not cosmetic. The mediator: all three measurements are true and the notes give all three; B.
   * **Reflection:** a rule nobody checked: the rule on repeated units dates from 2026-11-08, before this dataset was added, but no step of the add workflow asked it, so the per-row default stood unargued.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Per row (implemented), with an exception naming a fact | each spectrum one vote, as now; the notes give the numbers above | no new column; the mean ranking of the five models is the same | "each row is a decision" does not hold here, and no report found another fact |
     | B | One vote per specimen | a scoring-only weight of 1 over the specimen's rows (`specimen_weight`), declared as the task's unit weight | follows pancreatic, dementia and micro_mass; the score stands for a specimen, as the README says | every model's loss 31-51% higher, so not comparable with the per-row numbers recorded so far; close models swap in some splits |
     | C | Score only the unoriented test rows | the oriented series train but are not scored | scores the spectra a user takes | measured on three models only; leaves 65% of the rows out of every score |

   * **Recommendation:** B (mediator), with how far it moves the ranking in the notes. **Decision:** A, B or C?

   **Notes for the AI:**
   - On B: at the end of `_clean`, after every drop, `df["specimen_weight"] = 1.0 / df.groupby("specimen")["specimen"].transform("size")`; declare `scoring_columns = (ScoringColumn(column="specimen_weight", role="weight", used_by="log_loss", unit="specimen", description="1 over the number of spectra of the row's specimen (1/27 to 1), so that each specimen counts once in the log loss; for scoring only, never a feature or a training weight"),)` and import `ScoringColumn`. The metric reason adds: "Each specimen counts once: a spectrum weighs 1 over its specimen's spectra (`specimen_weight`), since the mineralogist identifies a specimen once and its further spectra are repeats of RRUFF's protocol; unweighted, a specimen measured 27 times would count 27 times (review issue 14, B; Lennart, <date>)." `Grouping.definition` ends "..., and each specimen counts once in the score (`specimen_weight`)". A notes bullet with the three tables above in prose (how far one vote moves the ranking); the short-class sentence gives the weighted shares (17.0% and 27.6%). If the check raises `task_metric_weight_without_sample_weight`, accept it with the reason metrics.md gives (a unit weight that gives each unit one vote is for scoring only). Re-run `dataset check` and the task probe; regenerate README.md; a CHANGELOG entry.
   - On A: a notes bullet naming the fact for the exception (a case row in metrics.md's MET-17 Cases for the curator to confirm) and the tables above.
   - On C: a scoring column that marks the unoriented rows needs framework support: ask before building it, and measure first.

   [^m17-14]: **MET-17** (Should; 2026-11-08, Lennart): when the source's rows come in units with unequal numbers of
     rows, the score counts each unit once if the actor decides once per unit and the unit's further rows are repeats
     the source's protocol made; each row weighs 1 over its unit's rows, through a weight scoring column for scoring
     only (MET-15), and the notes say how far one vote moves the ranking.
   [^m17c-14]: MET-17 Cases: pancreatic_cancer_mouse_detection and dementia_prediction, weighted (Lennart,
     2026-11-08); asp_potassco_classification and video_transcoding_time_prediction, per row, each row a decision.
     micro_mass is scored per strain.

15. **Keep the 200 to 1,100 cm-1 window, recorded as an exception that names Diamond?**

   * **Problem:**
     - The spectrum is cut to 200-1,100 cm-1, while the rule for spectra keeps the whole range the source publishes and calls a crop a modelling choice[^c26-15], and issue 3 kept the window with no exception recorded and no words of the curator's.
     - All 47 Diamond spectra have their only Raman band at 1,332-1,338 cm-1, outside the window, so the one line a gemmologist reads diamond from is cut away.
     - Widening the upper end helps Diamond and no other measured class, but only the 46 species with enough spectra reaching 1,350 cm-1 could be measured; Hematite, whose highest point lies above 1,100 in 68% of its rows, could not.
   * **Reopens:** Issue 3, settled by Andrej on 2026-12-03 as option A (200 to 1,100 cm-1 in steps of 2, 451 bands), with no words of the curator's in the issue.
   * **Background:** cm-1 (the Raman shift) is the position along a spectrum, and each band of a mineral sits at a shift of its own. Every RRUFF file carries its own axis and range, so one grid for all needs a window every kept spectrum spans, or missing values where a spectrum ends. 200-1,100 is the widest window that keeps all 75 species with every spectrum whole: of the kept files 98.8% reach 1,200, 78.4% 1,300 and 59.6% 1,500, and 91.4% start at or below 150 (claim audit, column audit). The definition gives the window's reason as the lattice modes and the bands of carbonates, sulfates, phosphates and silicates, and does not name the class it blinds.
   * **Effect on the task:** Diamond is identified from its fluorescence background rather than its band: on the shipped window a logistic regression names it in 0.30 of its 47 rows, mostly calling it Fluorapatite (domain practitioner), and the blind reviewer's nearest-neighbour search in 0.17.
   * **Experiments:** issue 3 counted the spectra that span each window and measured no class. This round, accuracy (higher is better) of a nearest-neighbour search on spectra each scaled to mean 0 and standard deviation 1, 3 repeats of 3 grouped folds, on the rows that reach the wider window (mediator):

     | Class | Rows | 200-1,100, raw | wider, raw | 200-1,100, first differences | wider, first differences |
     |---|---|---|---|---|---|
     | all, upper end widened to 1,350 | 2,236 | 0.854 | 0.853 | 0.896 | 0.904 |
     | Diamond | 47 | 0.546 | 0.894 | 0.610 | 1.000 |
     | Marialite | 58 | 0.971 | 0.960 | 1.000 | 1.000 |
     | Fluorapatite | 84 | 1.000 | 0.968 | 1.000 | 0.996 |
     | Corundum | 10 | 0.300 | 0.300 | 0.700 | 0.700 |
     | all, lower end widened to 150 | 3,469 | 0.806 | 0.803 | 0.859 | 0.857 |
     | Fluorcalciomicrolite | 18 | - | - | 0.94 | 0.78 |
     | Pyrochlore | 9 | 0.333 | 0.259 | 0.185 | 0.148 |
     | Chalcocite | 8 | 0.458 | 0.333 | 0.000 | 0.208 |

     At the upper end no other class with 10 or more rows moves by 0.15 or more; the column audit measured Diamond at 0.511 to 0.894 (raw) and 0.574 to 1.000 (first differences) on the same rows. The critic's list of classes whose highest raw point lies outside the window (Hematite 68%, Marialite 64%, Corundum 55% of their rows) counts fluorescence maxima, not bands that carry the class.

     The windows on offer (column audit, on today's build):

     | Window | Rows | Species with at least five specimens |
     |---|---|---|
     | 200-1,100 (implemented) | 3,794 | 75 |
     | 200-1,200 | 3,748 | 75 |
     | 200-1,300 | 2,975 | 63 |
     | 150-1,100 | 3,469 | 66 |

   * **Consistency:** `open_soil_spectral_library` kept its whole published range (Lennart, 2026-11-05), and `raman_adenine_interlaboratory` and `raman_ecoli_fermentation` keep the source's own grid. A would be the first exception of its kind for a crop, set apart by the source having no common grid.
   * **Panel:** the precedent check, the column audit, the domain practitioner and the blind reviewer each found Diamond's band outside the window. The advocate and the critic agreed to keep the window as an exception naming Diamond; the critic would list more classes and the advocate held that only Diamond loses, which the mediator's run above settles for the advocate. The mediator recommends A.
   * **Reflection:** evidence missing: issue 3 weighed how many spectra span each window and never checked whether a class's diagnostic band falls outside it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep 200-1,100 (implemented), recorded as an exception that names Diamond | the window as now; an exception line with its fact, and Diamond's lost band in the notes | every spectrum whole, no missing values; all 75 species stay | Diamond is read without its band |
     | B | 200-1,200 | 50 more bands; 3,748 rows, 75 species | 50 more bands for every kept spectrum | 46 rows leave; still misses Diamond's band at 1,332 |
     | C | A grid to 1,400 over the union of the ranges, missing where a spectrum ends | each spectrum ships over its own range | the rule's own form; Diamond keeps its band | about 35-40% of the rows carry missing tails, which the spectrum encodings return as missing |
     | D | 200-1,300, whole spectra only | 2,975 rows, 63 species | whole spectra over a wider range | loses 12 species and still misses Diamond's band |
     | E | Drop Diamond | 47 rows, 74 species | no class read without its band | our cut of a real class the source labels |

   * **Recommendation:** A (mediator): the fact for the exception is that every file carries its own axis, and 200-1,100 is the widest window that keeps all 75 species with every spectrum whole; Diamond is named as the one class it costs. **Decision:** A, B, C, D or E?

   **Notes for the AI:**
   - On A: in the window bullet of `curation_comments`, after its reason: "**Exception to CLEAN-26 (<date>, Lennart):** every file carries its own axis, and 200 to 1,100 cm-1 is the widest window that keeps all 75 species with every spectrum whole. Serves P6. It costs one class: Diamond's only band, at 1,332-1,338 cm-1 in all 47 of its spectra, lies outside it, and a nearest-neighbour search names Diamond in 0.546 of its rows on this window against 0.894 on 200 to 1,350 (the 2,236 rows that reach 1,350; no other class moves by 0.15)." Add the same as an `exception` row in CLEAN-26's Cases table (cleaning_features.md) for the curator to confirm, and the exception line in the record's `## Comments` through the store API.
   - On B: `GRID = np.arange(200.0, 1200.0 + 1e-9, 2.0)`; on D the same to 1,300. The counts, the `Spectrum` description, `known` and the notes follow; rebuild, `dataset check`, every probe, README.md, CHANGELOG.
   - On C: a grid from 200 to 1,400, `np.interp` only inside each file's own range and `np.nan` outside, and `_read_spectrum` rejects only a file that does not span 200 to 1,100; first check what the bundle checks and the spectrum encodings do with the tails.
   - On E: `df = df[df["species"] != "Diamond"]` before the threshold, with a notes bullet giving the reason.

   [^c26-15]: **CLEAN-26** (Should; 2026-11-02, amended 2026-11-05, Lennart): a spectrum ships as the source publishes
     it, one column per position on its axis; cropping a range is a modelling choice. A departure for one dataset is
     recorded as an exception with the fact that sets the case apart (principles.md, "Exceptions and amendments").

16. **Apply the corrections the facts force: the group key, two row drops, the number format, one dropout and the text?**

   * **Problem:**
     - The mediator lists the changes the facts force: the group key, a spectrum filed under two specimens, three Opal specimens that are plastic or glass, a number format, one dropout in a spectrum and the text (the fit, row 4, is issue 17); the advocate and the critic agreed on rows 1 to 3 and every wording fix of row 7, and rows 5 and 6 were not argued.
     - Rows 1 to 3 and 5 change choices of Andrej's settled definition (the group key of issue 7, the rows, the feature values), so they come to you rather than being applied without a mark.
     - Applied together, rows 1 to 3 leave 3,786 rows of 602 specimens over 75 species, and the bundle checks pass on a scratch copy of the definition.
   * **Background:** a specimen is one physical piece of mineral RRUFF accessioned under one number, measured 1 to 27 times. The changes, with the reports that found them:

     | # | Change | Changes the definition | Source |
     |---|---|---|---|
     | 1 | Group on the specimen number the file header states (`##RRUFFID`), not on the file name cut at the first `-` or `_`: three measurement names of one Natrolite crystal (`R040022laserparalleltofiberaxes` and two more) carry no separator, so the cut made four groups of it, on both sides of the split in 50 of 60 splits; specimens go from 608 to 605 and Natrolite from 9 to 6, and all 75 species stay[^k-16] | yes: completes the key issue 7 chose (Andrej, 2026-12-03) | claim audit, column audit, split audit, devil's advocate, task gamer; advocate and critic agree |
     | 2 | Drop every exact copy across specimens: Cordierite `R040081-5` and `R040082-3` carry the same 451 values though their headers name two localities (Wyoming, Madagascar), so one file holds the other's data and both rows go; the pair sat on both sides of the split in 26 of 60 splits; Cordierite keeps 5 specimens, and no other such copy is in the kept species[^d-16] | yes: today only copies within one specimen are dropped | claim audit, column audit, blind reviewer, devil's advocate, from the round's preparation; advocate and critic agree |
     | 3 | Drop the three Opal specimens whose own description names another material: `X070002` "matches Polymethyl methacrylate (plexiglas)", `X080018` "matches polystyrene (plastic)", `X070003` "match Libyan desert glass"; 6 rows, and Opal goes from 11 to 8 specimens[^o-16] | yes: rows | devil's advocate, column audit, claim audit; advocate and critic agree |
     | 4 | The fit: decided in issue 17 | - | - |
     | 5 | Round the resampled intensities to one shared precision (2 decimals): unrounded interpolation leaves exact fractions whose denominators encode each file's axis and so mark a measurement session, worth 0.004 of log loss to a participant against an honest 0.3728 (-0.001 to 0.011 per split; a shuffled fingerprint 0.0004 to 0.0010)[^r-16] | yes: every feature value moves by at most 0.005 | task gamer; mediator (not argued in the debate) |
     | 6 | One Sphalerite spectrum (`R040136`, 785 nm) reads exactly 0 at 458-476 cm-1 between readings of 11,011 and 2,012, a dropout; those grid cells become missing[^z-16] | yes: its cleaning, one row | column audit; mediator (not argued in the debate) |
     | 7 | Text and notes: the time basis, the record's time facts, the `known` line, the metric reason, the licence note (issue 1's ground falls: RamanBench carries a third-party cut of 1,162 spectra and itself bars redistribution; asking RRUFF goes on the release checklist, and the outcome stands because a licence is no curation question), stale numbers, notes to add, the archives read, the PR body and a sort that never reaches the frame (the list is in the notes for the AI)[^t-16] | text, and one line of `_clean` | claim audit, devil's advocate, split audit, column audit, precedent check, domain practitioner; advocate and critic agree on every wording fix |

   * **Effect on the task:** rows 1 to 3 take one crystal and one copied spectrum off both sides of the split and 6 rows of plastic and glass out of Opal; row 5 removes a weak shortcut that marks the measurement session; row 6 turns a dropout into missing values.
   * **Experiments:** the mediator's check of rows 1 to 3 on a scratch copy of the definition, over the 60 shipped splits:

     | Build | Rows | Specimens | Species | Fewest specimens in a class | Class-folds missing, test / train | Fewest training specimens of a class | Fewest test rows of a class | `dataset check` |
     |---|---|---|---|---|---|---|---|---|
     | today | 3,794 | 608 | 75 | 5 | 0 / 0 | 3 | 1 | 0 errors, 0 warnings (1 accepted) |
     | rows 1 to 3 applied | 3,786 | 602 | 75 | 5 | 0 / 0 | 3 | 1 | 0 errors, 0 warnings (1 accepted) |

     Rows 5 to 7 move no row; what row 5 removes is to be measured after the rounding, as the rule asks.
   * **Consistency:** the fit, the one change that weighs the use case rather than a fact of the data, is issue 17, as `raman_ecoli_fermentation` (issue 6) and `raman_fuel_handheld` (issue 5) put the fit to the curator as an issue of its own.
   * **Panel:** the advocate conceded rows 1 to 3, the fit and every wording fix of row 7 in its opening or its rebuttal, and the critic asked for each; rows 5 and 6 come from the task gamer and the column audit and were not argued in the debate. The mediator lists these rows and the fit (issue 17) as changes to make now and checked rows 1 to 3 on a scratch copy.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave (implemented) | the definition and the record as now | none found | one crystal and one copied spectrum straddle the split; plastic and glass scored as Opal; wrong text stays |
     | B | Apply all | rows 1 to 3 and 5 to 7 | the definition matches the facts and the sources; the checks pass on rows 1 to 3 | none found |
     | C | Apply all but named rows | the note names the rows left out | keeps out a row you disagree with | the rows left out stay wrong |

   * **Recommendation:** B (mediator): the facts force each row, and no report argues against one. **Decision:** A, B or C?

   **Notes for the AI:** never edit a closed issue; the CC lines are dated records and stay. Apply rows 1 to 3 and 6 first: issues 11, 12, 14 and 15 assume them. Then regenerate README.md, re-run `dataset check` and every probe (the leak and task probes timed out at 1,500 s with exit 124: give them a longer limit), and add a dated CHANGELOG entry naming the rows applied; the entry of 2026-12-04 stays as written.
   - Row 1: in `_read_spectrum`, read `##RRUFFID=` from the header into the returned row (`rruff_header`); in `_clean`, `df["specimen"] = df["rruff_header"].astype(str)` in place of the cut at `-`/`_` (the 7-character accession `str.extract(r"^([A-Z]\d{6})")` gives the same key on all 3,786 kept rows, the fallback for a file without the field); drop `rruff_header` with the helper columns. `Grouping.definition` and the curation bullet "A specimen is the physical sample ..." say the key is the header's `##RRUFFID` and name `R040022` (three measurement names without a separator, one Natrolite crystal the cut made four groups). Re-count "5,498 measurement names ... 4,087 specimens ... 510 ... 49.4%" on the new key. The CHANGELOG entry says issue 7's grouping became complete with this fix.
   - Row 2: in `_clean`, after the within-specimen `drop_duplicates` and before the one-species check (move `bands = ...` up): `h = pd.util.hash_pandas_object(df[bands], index=False)` and `df = df[h.groupby(h.values).transform("size").to_numpy() == 1]`. A notes bullet: "Two files of different specimens carry the same 451 values (Cordierite `R040081-5` and `R040082-3`, whose headers name the Laramie Range, Wyoming, and Madagascar), so one holds the other's data and which cannot be told; both go (LEAK-18, LEAK-19). No other spectrum is shared by two specimens of the kept species."
   - Row 3: `IMITATIONS = frozenset({"X070002", "X070003", "X080018"})` beside `AMBIGUOUS`, with a comment quoting the three descriptions; `df = df[~df["specimen"].isin(IMITATIONS)]` before the threshold; a notes bullet with the three quotes (USE-5, CLEAN-11).
   - Row 5: in `_read_spectrum`, `np.round(np.interp(...), 2)`; then re-run the task gamer's grid-fingerprint exploit on the rounded build (the participant kit's `grid_exploit.py`) and give what the rounding removed in a notes bullet: "The resampled intensities are rounded to 2 decimals: unrounded linear interpolation left exact fractions whose denominators encode each file's axis, a mark of the measurement session worth 0.004 of log loss to a participant (-0.001 to 0.011 per split); after rounding, <measured> (LEAK-13)." The `Spectrum` description adds "rounded to 2 decimals".
   - Row 6: find the kept file of `R040136` (Sphalerite, 785 nm) and set its grid columns 458 to 476 cm-1 to `np.nan`, a dropout between readings of 11,011 and 2,012; first check whether any other kept file reads exact zeros inside its spectrum between non-zero readings, and if so apply one code rule to all of them rather than an id; a notes bullet; if the check warns on the missing values, accept the warning with that reason.
   - Row 7, the text (every count follows the decisions of issues 11 to 15):
     - `time_basis`: "the species is a property of the specimen that RRUFF established apart from its spectrum for most specimens, by X-ray diffraction and/or chemistry; the header's `STATUS` says <n> specimens (<n> rows) were identified by Raman spectroscopy alone and <n> (<n> rows) are not yet confirmed. RRUFF is a catalogue that keeps accessioning specimens (2004 to 2026, the year in the accession number), and the use case identifies a new specimen of a species the library holds, not the catalogue's next intake ([CAT.next-items] no; review issue 13), so the split tree ends at the item leaf. A forward split on the accession year scores worse than random draws of as many specimens (log loss 1.748 against 0.766 for a cut at 2007): the laser mix moved (514 nm is 78.5% of the spectra before 2007 and 17.5% after, and on 514 nm rows forward and random score alike, 0.901 against 0.900), a change in recording that SPLIT-37 4(a) leaves to the notes, and species first accessioned late (58 rows after 2007) are outside the use case. Locality and donor were tested as hidden groups and carry nothing; they are disclosed, not grouped (SPLIT-37 step 6). Not tested: a species the library does not hold, and a spectrum from the user's own instrument." The per-window and per-laser numbers of issue 13 go into a notes bullet.
     - Record facts, through the store API: the tag `Samples: No Time Dimension` becomes `Samples: Over Time`, add `Time: Dated`, and `collection_period` becomes `2004-2026` (SPLIT-32).
     - `known`: as issue 12's decision gives it; in every option it says that every file records its laser.
     - Metric reason, after its first sentence: "RamanBench, which first cut this task, ranks by macro-F1 (Sec. 4.3) without a stated reason, on random 80/20 splits of 79 classes; a hard-label score with no decision fixed is not kept (MET-6), and it is coarse here, where 14 to 27 classes hold fewer than five rows in a test fold."
     - Licence: `license="No licence stated. RRUFF's terms of use bar redistribution without the data owners' written permission; RamanBench's mirror carries a third-party cut of 1,162 spectra and itself bars redistribution without the original authors' permission."`; in the terms bullet of `curation_comments`, replace the last sentence ("The same archives are redistributed publicly ... on 2026-12-02.") with "RamanBench's mirror carries a third-party cut of 1,162 spectra, not these archives, and its card says 'No redistribution without original author permission'. Asking RRUFF for written permission is an item of the release checklist (EV-4)." Through the store API, an `**Assessment (AI, <date>):**` in `## Comments`: the ground of review issue 1 (that other benchmarks redistribute the same archives) does not hold; the outcome stands because a licence is no curation question (EV-4).
     - Stale numbers: "14,151 of 14,195" is the 300-1,050 count: re-count the raw files that span 200-1,100 (the devil's advocate counted 13,813 of 14,274) and the per-laser shares; the ratings bullet gives the shipped rows (72 poor, 133 fair, 935 unrated and 2,654 excellent before the drops; re-count) and their measured shares: "poor-rated rows are 1.9% of the test rows and 12.2% of a logistic regression's log loss, poor and fair 5.4% and 23.1%; training without the poor rows moves the other rows' log loss from 0.526 to 0.518, so they stay (review issue 4)"; the short-class sentence: "5.2% of its rows and 12.2% of its log loss (logistic regression on SNV spectra, 9 shipped splits; 5.3% and 12.3% over all 60)", and on issue 14 B "under one vote per specimen 17.0% and 27.6%"; the header bullet: 5.815, 5.324 and 3.252 of the label's 5.866 bits; the laser bullet, if it stays: 0.166 of 5.866 bits, 0.624 against 0.639; "608" and the other final counts in `task_summary.row`, `curation_comments` and `Grouping`. Through the store API, an `**Assessment (AI, <date>):**` under Andrej's CC of 2026-12-04 on the split: the split ships 20 repeats of 3 folds, not 3 x 3, since about 405 training specimens are fewer than 500 (SPLIT-33); the same correction in the new CHANGELOG entry and the PR body.
     - Notes to add: the Raman-only labels score lower, not higher (nearest-neighbour search on first differences 0.806 against 0.876), so they are not circular; two phase mixtures stay as the source labels them, Beryl `R060944` ("a mixture of the two phases" with actinolite) and Microcline `R050193` ("heterogeneous mixture of K and Na feldspar"); 8 rows reach the 16-bit ceiling of 65,535 at 2 to 4 grid points of their main band, kept; Bobdownsite was discredited in 2018 as whitlockite (McCubbin et al. 2018, Am. Mineral. 103:1319) and keeps its name, since no Whitlockite class ships; the floor of five specimens is the enough-groups convention (TP-7): every class in every test fold with at least 3 training specimens, in all 60 splits.
     - `_load_raw`: read a named tuple `ARCHIVES` (`excellent_oriented.zip`, `excellent_unoriented.zip`, `fair_oriented.zip`, `fair_unoriented.zip`, `poor_unoriented.zip`, `unrated_oriented.zip`, `unrated_unoriented.zip`) instead of `raw/*.zip`; a notes line: `ignore_unoriented.zip` and `LR-Raman.zip` add no raw spectrum, `poor_oriented.zip` was not obtained (the site answers 403), and `excellent_unoriented_raw.zip` repeats the kept archive (5,612 of its 5,625 raw files the same data; its one new spectrum, a Chromatite, is no kept species); `download_description` names the seven archives.
     - The PR body (the main session's): the table row "3 repeats of 3 folds over 608 crystals" becomes 20 repeats of 3 folds over the final count, and "No test row has an exact copy in its training side in any dataset, on any split" holds for this dataset only since row 2.
     - The sort: the last line of `_clean` becomes `df.sample(frac=1, random_state=42).reset_index(drop=True)`, since the claim audit found the frame is not in specimen order, so the stable sort by specimen never reaches it (CLEAN-23); once the leak probe has re-run, remove the Main points sentence "The probes also raise, on row order, ...".

   [^k-16]: **SPLIT-24** (Must): group on a true group id; **LEAK-17** (Must): repeated entities in different rows leak
     the target across the split; **SPLIT-26** (Should): take the group key from the source's own data.
   [^d-16]: **LEAK-18** (Should): an exact match on many values is a collection artefact, dropped with its share;
     **LEAK-19** (Should): exact copies are dropped rather than grouped.
   [^o-16]: **USE-5** (Must): check how the source built its label before accepting it; **CLEAN-11** (Should): a row
     whose target the source names as not the task's quantity may leave, with the source's words.
   [^r-16]: **LEAK-13** (Must): write every row at the precision of the measured values, computed columns included;
     first measure how much the fix removes.
   [^z-16]: **CLEAN-11** (Should): impossible values become missing and the row stays; spectra.md: a fill inside a
     spectrum becomes missing.
   [^t-16]: **SPLIT-32** and **SPLIT-37** (Should): the collection facts and the catalogue walk; **MET-1** (Must) and
     **MET-6** (Should): the metric's origin, and a threshold metric only where the source fixes the decision;
     **EV-4** (Must): a licence is a note for the release checklist, never a reason; **TP-7** (Must): classes dropped by
     an established convention; **CLEAN-23** (Must): the rows of a grouped task are shuffled with a fixed seed;
     **EV-7** (Must): never claim a check you did not run; **SPLIT-33**: the number of repeats.

17. **Call the fit approximate rather than direct?**

   * **Problem:**
     - The fit is the definition's statement of how closely the task mirrors the real use; it says `direct` because "the library they search is exactly this one", while the task keeps 75 of the 2,479 species and 27.6% of the label-filtered spectra.
     - Every test spectrum also comes from RRUFF's own instruments, and 65% of the rows are oriented crystal series that no user takes of an unknown.
     - No issue of the first round asked about the fit, and the screening had said approximate.
   * **Effect on the task:** no row changes; what changes is what the score is said to stand for: a closed set of common species measured on the library's own instruments, not any unknown a user brings.
   * **Consistency:** `sarcoma` (approximate for a closed set of types; Lennart, 2026-10-21), `ljubljana_primary_tumor` and `superconductivity` (Lennart, 2026-10-27) are approximate for a closed set[^f-17]. `raman_ecoli_fermentation` (issue 6) and `raman_fuel_handheld` (issue 5) put the fit to the curator as an issue of its own, because there a fact could keep it direct (whether the facility trains on earlier replicate runs; how 15 octane numbers without a documented rating were rated); here no report offers one.
   * **Panel:** the devil's advocate, the claim audit, the domain practitioner and the precedent check found the reason refuted; the advocate conceded and the critic asked for approximate; the precedent check's one way to keep `direct` needs evidence that routine queries fall on these 75 species, and none was found. The mediator lists it as a change.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Direct (implemented) | `fit="direct"` as now, its reason rewritten to name the 75-species selection | none found | the stated reason is refuted; no evidence that routine queries fall on these 75 species |
     | B | Approximate | `fit="approximate"`, the reason names the closed set, the same-instrument test and the oriented repeats | follows sarcoma, ljubljana_primary_tumor and superconductivity | none found |

   * **Recommendation:** B (mediator): no report offers a fact for direct. **Decision:** A or B?

   **Notes for the AI:**
   - On B: `fit="approximate"`, `fit_reason=("A held-out specimen stands for the mineralogist's unknown and RRUFF is the library they search, with three gaps. The task keeps the species with at least five specimens, 75 of the 2,479 in the label-filtered spectra and 27.6% of those spectra, so a model always answers one of 75 and an unknown of another species is not tested. Every test spectrum comes from RRUFF's own instruments, not the user's. And 65% of the rows are oriented single-crystal series, which no user takes of an unknown.")`, the counts after issue 11's decision; under issue 14 B, reword the oriented-repeats gap, since they then weigh less in the score. Regenerate README.md and add the change to the CHANGELOG entry of issue 16.
   - On A: the precedent check's option (a) wording for the reason, and ask Lennart for the evidence it needs (that routine queries fall on these 75 species).

   [^f-17]: **USE-8** (Must): direct only when the rows, the features, the label's timing and the split mirror the use
     case; a stand-in with a known gap is approximate, named as such. Cases: sarcoma (Lennart, 2026-10-21),
     ljubljana_primary_tumor and superconductivity (Lennart, 2026-10-27).

**Review panel:** ship after changes (second-round mediator, 2026-12-11). Second round (a fresh panel of eight, a devil's advocate, an advocate and a critic, and a mediator): the rung of five specimens, the accepted thin classes, the kept ratings, the fallback log loss and the grouping on the accession number stand, and the licence's outcome stands on another ground, since a licence is no curation question (issue 16, row 7). The laser's ground falls (issue 12); the split reading and the window come back for words of the curator's (issues 13 and 15); new are the labels the source doubts (issue 11) and one vote per specimen (issue 14); six corrections the facts force (issue 16), three of which change the rows or the group key: one Natrolite crystal under four group keys, one Cordierite spectrum copied across two specimens, three Opal imitations; and the fit, refuted as direct (issue 17). Blind review: would include it with changes; main concern Diamond's band outside the window. Task gamer: the best exploit gains 0.017 of log loss, from pooling over test rows, which a deployed model cannot do. Debate: agreed on the verdict and on every change of issue 16 they argued; disputed: Tourmaline, who reads [CAT.next-items], and how many classes the window costs; the mediator departs from both sides on the laser. First round (2026-12-04): no review panel ran; the dataset was settled on its issues alone.

<details><summary>Second round 2026-12-11: Mediator</summary>

**Mediator ruling: raman_rruff_mineral_raw (second round, PR #134, 2026-12-11, for Lennart)**

**Short version.** The dataset should ship after changes. Four fixes are forced by the facts and need no decision: group on the header `##RRUFFID`, drop the Cordierite copy, drop the three Opal imitations, and set the fit to `approximate`. I checked them on a scratch copy of the definition. The result is 3,786 rows, 602 specimens and 75 species. Every class keeps at least 5 specimens and appears in every test fold of all 60 splits, and `dataset check` gives 0 errors and 0 warnings (1 accepted). Five issues go to Lennart (11-15).

I depart from the debate on two points:
- **The laser.** CLEAN-22 is a Must, and a Must takes no exceptions. So the exception both sides agreed on cannot be recorded, and the laser goes to Lennart as issue 12.
- **The fit.** The facts leave only one option, so it is a change now, not an issue.

I ran two experiments; nothing in the repository was edited: the forced changes checked on a scratch copy of the definition, and the per-class effect of widening the window.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SPLIT-24/LEAK-17 triggered, fixed (header ##RRUFFID key; R040022 was 4 groups); LEAK-18/LEAK-19 triggered,
fixed (Cordierite exact copy across two specimens, both rows dropped); USE-5 triggered: 3 Opal imitations dropped on the
source's own words, "not yet confirmed" labels and Tourmaline to the curator (issue 11); USE-8 triggered, fixed (fit
approximate: closed set of 75 of 2,479 species, same-instrument test); USE-6/CLEAN-22: the laser's stated ground is
refuted, to the curator (issue 12); SPLIT-37 holds on [CAT.next-items] = no, the reading for the curator to sign
(issue 13); LEAK-13 triggered weakly (interpolation fingerprint, gain 0.004), fixed by rounding.
Value: TP-1, TP-11 hold; TP-8 holds per row (5.2% rows / 12.2% loss) and per specimen (17.0% / 27.6%); fallback
log_loss holds (MET-1, MET-5); MET-17 departure without a stated fact (issue 14).
Quality: CLEAN-26 crop has no recorded exception, Diamond the only measured loss (issue 15); one inner dropout set
missing (CLEAN-26); ratings kept, with their measured shares in the notes.
Weighed: source +, size + (75 classes with specimen ids), gap + (grouped split; RamanBench has none); licence is
outside curation (EV-4).
For the curator: issues 11-15.
```

**Rulings on the four points still disputed after the rebuttals**

- **(a) Tourmaline.** The rules leave this open, so it is a weighing call and goes to Lennart (issue 11, options C/D).
- **(b) [CAT.next-items].** The critic is right. The split auditor wrote "the answer should be the reviewer's", and the devil's advocate wrote that it "goes to the curator". Nobody with curator standing has given that reading, so it is issue 13. The recommendation is to confirm "no".
- **(c) Diamond only, or a wider list of classes.** Settled by experiment: the advocate is right. Widening the window helps Diamond and no other class.
  - Upper end: on the 2,236 rows that reach 1,350 cm-1, 46 species, 3 repeats × 3 grouped folds, 1-NN on SNV.
    - Diamond goes from 0.546 to 0.894 on the raw spectrum and from 0.610 to 1.000 on first differences.
    - No other class with 10 or more rows moves by 0.15 or more. Marialite goes 0.971 to 0.960, Fluorapatite 1.000 to 0.968, Corundum 0.300 to 0.300 (10 rows).
    - Overall accuracy goes 0.854 to 0.853 (raw) and 0.896 to 0.904 (first differences).
    - Hematite is not in that subset: fewer than 3 of its specimens reach 1,350 cm-1.
  - Lower end: widening to 150-1,100 on the 3,469 rows that start at or below 150 cm-1.
    - Pyrochlore (9 rows) goes 0.333 to 0.259; Chalcocite (8 rows) 0.458 to 0.333 raw and 0.000 to 0.208 on first differences.
    - Overall accuracy goes 0.806 to 0.803.
  - The "strongest raw point outside the window" list counts fluorescence maxima, not bands that carry the class. The notes name Diamond only.
- **(d) How far the specimen weight moves the ranking.** All three measurements are true, and the notes give all three.
  - On the mean, the five models of the devil's advocate rank the same way per row and per specimen: LR-SNV < LR-log < RF-SNV < library search < LR-raw (0.584 / 0.719 / 0.744 / 0.836 / 1.844 per row, against 0.833 / 0.945 / 1.003 / 1.094 / 2.779 per specimen).
  - Per split, Kendall tau has mean 0.91 and minimum 0.60. Close pairs swap in 3 of 9 splits.
  - The precedent checker measured tau 1.0 on models that are far apart.
  - The domain practitioner's two correlation searches move from a gap of 0.39 to 0.06, and their order flips on unoriented rows scored by specimen.
  - Neither "barely moves" nor "not cosmetic" alone describes this.

**Per past decision**

| # | Decision | Ruling | Why |
|---|---|---|---|
| 1 | Ship the data on RamanBench's precedent | outcome **stands** (EV-4), ground **falls** | RamanBench's card says "No redistribution without original author permission", and its RRUFF data is a third-party bundle of 1,162 spectra. Under EV-4 a licence is never an issue for the curator, so the fix is text only. |
| 2 | >= 8 specimens | moot | Superseded by issues 7 and 9. |
| 3 | Window 200-1,100 at 2 cm-1 | **reopen** (issue 15) | CLEAN-26 (Should, since 2026-11-02/05) calls cropping a modelling choice. No exception was recorded, and the cited reason fails for Diamond. No curator words in the issue. |
| 4 | Keep every rating | **stands** | Now measured: poor rows are 1.9% of the rows and 12.2% of the loss. Training without them moves the other rows only from 0.526 to 0.518. The rating judges input quality, so keeping it is the least intervention. The numbers go into the notes. |
| 5 | Drop the laser | **falls** (issue 12) | The ground, "the laser would not always be present in production", is refuted: every file records it, and every user knows their own laser. The 0.704 / 0.726 test ran on the leaky id key. |
| 6 | `log_loss` fallback | **stands** | The reason gains one sentence on RamanBench's macro-F1. The scored unit is issue 14. |
| 7 | Cut the id at `-`/`_` | **stands, incomplete** | Three ids without a separator split R040022 into 4 groups, on both sides in 50 of 60 splits. Re-keying (change now) completes it. |
| 8 | `Timeless`, reason rewritten | **reopen** (issue 13) | The reason "nothing changes with the year" is refuted (forward 1.748 against random 0.766), and the windows pass. The leaf holds only on the [CAT.next-items] = no reading. No curator words. |
| 9 | >= 5 specimens | **stands** | 75 species after the forced changes; 73 under issue 11 B. |
| 10 | Accept `few_minority` | **stands** | Per row 5.2% of rows and 12.2% of the loss. Weighted per specimen 17.0% and 27.6%. That is near micro_mass (18 / 25, kept), far from alvin (51-54, `Too Small`). Refresh the numbers. |
| - | Fit `direct` (unargued) | **falls**, change now | Facts below. |
| - | Per-row score (unargued) | **reopen** (issue 14) | MET-17 departure with no stated fact. |
| - | Copies dropped within a specimen only (unargued) | **falls**, change now | The Cordierite pair. |
| - | Classes as RRUFF names them (unargued) | **weakened** | Opal imitations: change now. Unconfirmed labels and Tourmaline: issue 11. |
| - | Accepted `task_stratify_high_cardinality`; row-order flags; header fields out | **stand** | Verified by the devil's advocate, the claim auditor and the column auditor. |

**(1) Changes to make now (no decision needed)**

Forced by the facts. I verified the first three together on the scratch copy:

| Variant | rows | specimens | species | min specimens per class | class-folds missing (test / train, 60 splits) | min training specimens of a class | min test rows of a class | check |
|---|---|---|---|---|---|---|---|---|
| shipped | 3,794 | 608 | 75 | 5 | 0 / 0 | 3 | 1 | 0 errors, 0 warnings |
| **forced (1-3 below)** | **3,786** | **602** | **75** | 5 | 0 / 0 | 3 | 1 | **0 errors, 0 warnings (1 accepted)** |
| + drop "not yet confirmed" (issue 11 B) | 3,714 | 584 | 73 (Cordierite, Pyrochlore leave) | 5 | 0 / 0 | 3 | 1 | not run |
| + Tourmaline only | 3,774 | 596 | 74 | 5 | 0 / 0 | 3 | 1 | not run |
| + both (issue 11 C) | 3,702 | 578 | 72 | 5 | 0 / 0 | 3 | 1 | 0 errors, 0 warnings (1 accepted) |

1. **Group on the header `##RRUFFID`** (SPLIT-24, LEAK-17 Must; SPLIT-26). This completes issue 7.
   - It equals the 7-character accession `^[A-Z]\d{6}` on all 3,786 kept rows, so either implementation works.
   - Specimens go from 608 to 605 and Natrolite from 9 to 6; all 75 species stay.
2. **Drop exact copies across specimens, every copy** (LEAK-18, LEAK-19). Only Cordierite `R040081-5` = `R040082-3` affects the kept species.
   - The headers name two localities, so which specimen owns the spectrum cannot be read. Both rows go.
   - Cordierite keeps 5 specimens and 47 rows.
   - A generic rule (a band hash shared by two specimens drops every copy) removes nothing else from the kept species.
3. **Drop the three Opal specimens that the source's own description calls another material** (USE-5; CLEAN-11's "the source names it as not the task's quantity"). 6 rows; Opal goes from 11 to 8 specimens.
   - `X070002`: "matches Polymethyl methacrylate (plexiglas)";
   - `X080018`: "matches polystyrene (plastic)";
   - `X070003`: "match Libyan desert glass".
4. **`fit="approximate"`** (USE-8 Must).
   - `fit_reason`'s "the library they search is exactly this one" is refuted: the task keeps 75 of 2,479 species and 3,794 of 13,754 label-filtered spectra (27.6%).
   - A user's unknown can be any species, so the setting does not share that selection. Every test spectrum also comes from RRUFF's own instruments.
   - No report offers a fact for `direct`. The precedent checker's option (a) needs evidence that routine queries fall on these 75 species, and none exists. The screening had said approximate. This follows sarcoma, ljubljana_primary_tumor and superconductivity.
   - `fit_reason` names three things: the closed set, the same-instrument test, and the oriented repeats (65% of rows).
   - If Lennart wants `direct`, that evidence is what it would take.
5. **Round the interpolated intensities to one shared written precision** (LEAK-13 Must; task gamer's exploit 4, new).
   - Unrounded linear interpolation leaves exact fractions whose denominators encode each file's axis, so they mark a measurement session.
   - Gain: 0.004 against the honest 0.3728 (per split -0.001 to 0.011); a shuffled fingerprint gives 0.0004-0.0010.
   - The raw files are written with 0 to 12 decimals (my count over seven archives). Round, for example to 2 decimals, then measure what the fix removes with the task gamer's grid-fingerprint exploit, as LEAK-13 asks.
6. **Sphalerite `R040136` at 785 nm** (CLEAN-26, CLEAN-11). The grid cells at 458-476 cm-1 rest on the raw file's exact zeros, between readings of 11,011 and 2,012. They become missing.
7. **Text and notes.**
   - `time_basis`:
     - the species is settled by X-ray diffraction and/or chemistry for 541 of 605 specimens; give the `##STATUS` counts (49 Raman-only specimens / 80 rows, 14 "not yet confirmed" / 28 rows);
     - the [CAT.next-items] walk;
     - the forward-against-random numbers;
     - the 514 nm era as a SPLIT-37 step 4(a) note;
     - the locality disclosure (SPLIT-37 step 6).
   - Record facts: `Samples: Over Time`, `Time: Dated`, collection period about 2004-2026 (SPLIT-32).
   - The `known` line: every file records its laser. Final wording follows issue 12.
   - Metric reason: name RamanBench's macro-F1 and why it is not kept (MET-1, MET-6).
   - Licence field and comment (EV-4): drop "redistributed publicly by other benchmarks" and "51,853 downloads"; state RamanBench's own bar on redistribution; asking RRUFF goes on the release checklist.
   - Stale numbers:
     - 3 × 3 against 20 × 3 splits: in the CHANGELOG and the PR body, plus an AI note under Andrej's CC of 2026-12-04;
     - the TP-8 figures;
     - the laser information (0.166 of 5.866 bits) and the header-field information figures;
     - the rating counts (72 poor, 133 fair, 935 unrated, 2,654 excellent) with their measured shares;
     - "14,151 of 14,195" is the 300-1,050 count;
     - 608 becomes the final specimen count.
   - Notes to add:
     - the Raman-only labels score lower, not higher, so they are not circular (1-NN 0.806 against 0.876);
     - two phase mixtures, Beryl `R060944` and Microcline `R050193`, are kept as the source labels them;
     - 8 rows clip at 65,535;
     - Bobdownsite was discredited in 2018 (no relabel; no Whitlockite class ships);
     - TP-7: the class floor is the enough-groups convention;
     - list the archives `_load_raw` reads instead of a glob; `poor_oriented.zip` was not obtained, and `excellent_unoriented_raw.zip` duplicates the kept archive.
   - Correct the PR body's "no test row has an exact copy in its training side".
   - The sort by specimen in `_clean`: the claim auditor found the frame is not in specimen order, so the sort is undone downstream. Remove the dead sort and the Main points sentence on `sorted_by_target` (CLEAN-23).
   - The doubled "No review panel has run yet."
   - Then regenerate the README, re-run the check and the probes (leak and task timed out with exit 124; give them a longer limit) and add a CHANGELOG entry.

**(2) Issues for Lennart, ranked**

**Issue 11. Labels the source itself doubts: the "not yet confirmed" specimens and the group name Tourmaline (P3, USE-5 Must).**
- **Problem.**
  - 14 specimens (28 rows) carry `##STATUS` "not yet confirmed". Among them are 3 of Pyrochlore's 5 specimens; one reads "chemistry does not match any IMA approved mineral name".
  - `Tourmaline` (6 specimens, 12 rows) is a group name kept beside two of its own species, Elbaite and Dravite. Its specimens were identified by X-ray diffraction alone, and one reads "consistent with dravite".
- **Effect.**
  - Unconfirmed rows: 0.7% of test rows and 3.5% of the loss. LR-SNV log loss 2.737 against 0.555 (devil's advocate); LR accuracy 0.071 against 0.647 (claim auditor).
  - Tourmaline: 0.32% of test rows and 1.50% of the loss. Its rows are predicted Tourmaline 69, Elbaite 20, Beryl 20, Dravite 11 times over 60 splits.
- **Each side's best evidence.**
  - Critic: the SDSS precedent (same curator, 2026-11-25) dropped the labels its source flags "as that flag directs", and no fact here sets this case apart. A class that contains two kept classes scores a correct species answer as wrong.
  - Advocate: conceded the unconfirmed drop. On Tourmaline: a group-level label is what RRUFF's search returns and what a mineralogist meets, and it costs 12 rows.
  - The only distinguishing fact I can find: SDSS's flag is a warning its users are told to filter on, while RRUFF's status is descriptive. That is weak.
- **Options.**

| | Option | Rows / specimens / species (measured) |
|---|---|---|
| A | Keep both (implemented; the Opal imitations go under change 3) | 3,786 / 602 / 75 |
| B | Drop "not yet confirmed" (SDSS). Cordierite and Pyrochlore fall under the floor | 3,714 / 584 / 73 |
| C | B, plus drop Tourmaline | 3,702 / 578 / 72 |
| D | Drop only the group names, Tourmaline and Pyrochlore | 3,765 / 591 / 73 (arithmetic from the Tourmaline-only run: 3,774 / 596 / 74) |

- **Recommendation.** C. Following SDSS needs no exception, and C leaves one level of label. Tourmaline alone is a weighing call.
- **Reflection.** Nobody asked how the outcome was ascertained. The header was read only for the information its fields carry about the label, never for `STATUS`.

**Issue 12. The laser: the ground for dropping it falls, and the agreed exception is not available (reopens issue 5, Andrej, 2026-12-03; P3, USE-6 Must; CLEAN-22 Must).**
- **Problem.**
  - Issue 5 dropped the laser because "the laser would not always be present in production". In fact every file records it and every user knows their own.
  - USE-6 makes a known input legitimate. CLEAN-22 lets a column leave only as a leak, an identifier, a copy or the measurement that defines the label.
  - Both are Musts, so the debate's agreed "exception to CLEAN-22" cannot be recorded.
- **Effect.** None measured. Log loss is 0.590 with the laser against 0.584 without (paired +0.006, SE 0.005). Accuracy is 0.624 against 0.639 (untuned LR on raw counts).
- **Each side's best evidence.**
  - For leaving it out (both sides): in this data the laser marks RRUFF's measurement campaign. 514 nm appears only in 2004-2008 accessions, and 1,598 of the 1,600 excellent-oriented rows are at 514 nm.
  - Against: `raman_adenine_interlaboratory` kept the laser (Andrej, 2026-12-01). CLEAN-22's case `qsar_bioconcentration` lets a collection-record column leave, but keeps "provenance flags ... in the actor's own record", and the user's laser is in that record.
- **Options.**

| | Option |
|---|---|
| A | Restore `laser_nm` as an input (USE-6, CLEAN-22, adenine) |
| B | Keep it out on a CLEAN-22 ground in Lennart's words: in this library the column records RRUFF's campaign, not the user's setting (a new case row; adenine then differs by its lab's own bench) |
| C | Out on "may not be recorded" (implemented); refuted |
| D | Amend USE-6 / CLEAN-22 for acquisition settings across the Raman family |

- **Recommendation.** A.
- Orientation stays out in every option: the user's unknown is unoriented, so the oriented series' angle is not in the actor's record.
- **Reflection.** Evidence was missing: the files were not read for the laser. The model run was also taken as a ground, which CLEAN-22 excludes, and it ran on the leaky key.

**Issue 13. The split reading at [CAT.next-items] (reopens issue 8, Andrej, 2026-12-03, no curator words; P4, SPLIT-37 Should).**
- **Problem.** The leaf `L-FAMILY.item` holds only if the user's unknown is "a new specimen of a species the library holds", not "the catalogue's next intake". This is also the first definition at this leaf. Issue 8's reason is refuted.
- **Evidence for keeping the specimen split.**
  - On 514 nm rows the forward split scores the same as random draws (1-NN 0.901 against 0.900).
  - The 2008-2010 window scores better forward than random (LR 0.616 against 0.755).
  - Part of the gap comes from species first accessioned late (Fayalite, Alluaudite; 58 rows after 2007), which the use case puts out of scope.
- **Evidence for a temporal split.**
  - The windows pass: 2007, 2008-2010 and 2011+ hold 55, 80 and 98 specimens, each training on 85% or more of the rows.
  - Forward against random, all windows: 1.748 against 0.766. Per window: 8.178 / 0.616 / 3.010 against 1.017 / 0.755 / 0.574.
  - 532 nm alone: 2.012 against 0.866.
  - On lasers other than 514 nm the gap remains: 0.653 against 0.721.
- **Options.** A: `Timeless` with `L-FAMILY.item`, [CAT.next-items] = no (implemented, reason rewritten). B: a temporal split on the accession year (`L-CAT.entry-date`).
- **Recommendation.** A, with the per-laser gap in the notes.
- **Reflection.** Evidence was misread: issue 8 read its own within-split gap (0.251 against 0.641) as "no drift", and nobody walked the tree.

**Issue 14. One vote per specimen (P6, MET-17 Should; a choice no issue argued).**
- **Problem.** Specimens hold 1 to 27 spectra (median 2), repeats of RRUFF's protocol, and the actor decides once per specimen. 178 specimens hold 69% of the rows. The definition gives no fact for scoring per row.
- **Effect.**
  - LR-SNV log loss 0.584 per row against 0.833 per specimen (9 splits); 0.548 against 0.773 (6 splits).
  - The mean ranking is unchanged. Per split, tau has mean 0.91 and minimum 0.60. Close methods converge.
  - Under the weight, TP-8 stays at 17.0% of the weight and 27.6% of the loss, so issue 10 holds.
- **Options.**

| | Option |
|---|---|
| A | Per row (implemented), with an exception naming a fact. "Each row is a decision" does not hold here. |
| B | A scoring-only `unit_weight` of 1/n on `specimen`, as in pancreatic_cancer_mouse_detection, dementia_prediction and micro_mass |
| C | Score only unoriented test rows. Not measured enough; not recommended. |

- **Recommendation.** B. The notes give how far it moves the ranking, with the numbers in (d) above.

**Issue 15. The 200-1,100 cm-1 window as an exception to CLEAN-26 (reopens issue 3, Andrej, 2026-12-03, no curator words; P7, CLEAN-26 Should).**
- **Problem.** Cropping departs from "keep the whole range" with no recorded exception. All 47 Diamond spectra peak at 1,332-1,338 cm-1, outside the window.
- **Effect.** Diamond only. My run: 0.546 to 0.894 raw and 0.610 to 1.000 on first differences when the window is widened; no other class moves.
- **Options.**

| | Option | Cost |
|---|---|---|
| A | Keep 200-1,100 (implemented), recorded as an exception that names Diamond | none |
| B | 200-1,200 | 3,748 rows, 75 species; still misses 1,332 |
| C | Union grid to 1,400, with missing tails (CLEAN-26's own form) | about 35-40% of rows missing tails |
| D | 200-1,300, whole spectra only | 2,975 rows, 63 species |
| E | Drop Diamond | 47 rows |

- **Recommendation.** A.
- The fact for the exception: every file carries its own axis, and 200-1,100 is the widest window that keeps all 75 species with every spectrum whole. It serves P6.
- **Reflection.** Evidence was missing: issue 3 weighed spectrum coverage and never checked a class's diagnostic band.

**Task gamer's exploits.** The definition has no `Potential leak, kept on purpose:` note, and its one accepted warning is unrelated, so every exploit is new.

| Exploit | Gain | Rule | Verdict |
|---|---|---|---|
| 2: self-training on test rows | 0.012 | the protocol: `context="none"` | a compliant model has no access to other test rows; no issue |
| 3: pooling over similar test rows | 0.005 | the protocol: `context="none"` | as above; no issue |
| 4: grid fingerprint | 0.004 | LEAK-13 | change 5 |
| R040022 split into 4 groups | not scored | SPLIT-24 | change 1 |
| Cordierite copy | not scored | LEAK-19 | change 2 |

Row order, number formats, missing values and adversarial validation (AUC 0.39-0.42) found nothing.

**(3) Points that span datasets (for the knowledge skills, not issues)**

- spectra.md / CLEAN-26: an interpolated grid is written at a shared precision (LEAK-13). Check the siblings that interpolate.
- A cheap bundle check for exact feature copies across groups. The leak probe timed out on 451 columns, and the PR body's claim rested on it.
- spectra.md and SPLIT-26: a pattern that compares a parsed group key with the source's header id wherever one exists.
- /add-dataset: ask MET-17 for every grouped task with unequal units; this definition was never asked.
- A USE-5 Cases row for RRUFF's `STATUS` (per issue 11), and the Raman family's stance on acquisition settings under USE-6 / CLEAN-22 (per issue 12, option D).
- A reminder in the panel briefs that a Must takes no exceptions: the debate agreed on one for CLEAN-22.
- The leak and task probes time out on wide spectral tables (exit 124 at 1,500 s).
- After issue 13, list this dataset as the example at `L-FAMILY.item` in split_tree.md.

**Agreed facts**

- R040022 is cut into 4 groups and sits on both sides of the split in 50 of 60 splits. The header key gives 605 specimens and the same 75 species.
- The Cordierite copy straddles train and test in 26 of 60 splits.
- `STATUS`: 49 Raman-only specimens (80 rows), 14 "not yet confirmed" (28 rows). The Raman-only labels score lower, so they are not circular.
- Fit: 75 of 2,479 species.
- 20 × 3 splits ship, correctly under SPLIT-33. The 3 × 3 in the CC, CHANGELOG and PR body is stale.
- TP-8: 5.2-5.3% of rows and 12.2-12.3% of the loss per row; 17.0% / 27.6% under the weight.
- Hidden lots, locality and donor give no shortcut (0.685 against 0.671, SE 0.035).
- Bin averaging changes the score by -0.003.
- TP-11 holds: accuracy 0.873, below RamanBench's random-split macro-F1 of 0.953.
- The gaming gain is at most 0.017, all from pooling over test rows.
- The licence is outside curation (EV-4).
- Verdict: ship after changes.

**Consistency with precedent (precedent checker's report)**

- Issue 11 B/C follows `sdss_dr17_star_galaxy_quasar_1m`.
- Change 4 follows sarcoma, ljubljana_primary_tumor and superconductivity.
- Issue 12 A follows `raman_adenine_interlaboratory`. B would need the distinguishing fact recorded in Lennart's words.
- Issue 14 B follows pancreatic_cancer_mouse_detection, dementia_prediction and micro_mass. The per-row precedents (asp_potassco_classification, video_transcoding_time_prediction) rest on "each row is a decision", which does not hold here.
- Issue 15 A would be the first CLEAN-26 exception for a crop. open_soil_spectral_library kept its whole range, and this case differs by having no common grid.
- Issue 10 sits between mic and micro_mass and far from alvin.
- Register flags 2, 53 and 72 are not like cases.
- No third exception of any kind arises.

</details>

<details><summary>Second round 2026-12-11: Devil's advocate</summary>

**Devil's advocate: raman_rruff_mineral_raw (second round, PR #134, 2026-12-11)**

All numbers come from today's nine archives, rebuilt with the header metadata kept. The rebuild has the same 3,794 rows
as the shipped frame (the same specimen and spectrum for every row), aligned to the participant kit's row order and
scored on the kit's own 60 splits. Unless a line says otherwise, the model is an untuned logistic regression on SNV
spectra ("LR-SNV"; per-row encoding, no fitting across rows). On the shipped splits it reaches log loss 0.575 over 60
splits (0.388-0.851) and accuracy 0.873. The class prior gives 4.18.
The leak probe timed out at 1,500 s, and the task probe was still running, so I used none of
their numbers.

**What the earlier review covered.** It covered the licence, the species threshold (three times), the window, the
ratings, the laser, the metric, the group key, the accession year as a time axis and the thin classes. Its numbers
came from the earlier builds (208, 124 and 32 species), and most of them were never re-measured on the shipped
75-species build. Nobody read the file headers beyond the bits of information in `IDEAL CHEMISTRY` and `LOCALITY`. No
earlier step asked four questions: how each label was ascertained (`##STATUS`), whether the group key matches the
source's own `##RRUFFID`, whether MET-17 (one vote per unit) applies, and whether the fit is really `direct`.

**Part 1: overlooked problems, confirmed (most fundamental first)**

1. **The fit is written as `direct` on a claim the data refutes (P3, USE-8 Must).**
   - *Problem.* `fit_reason` says "the library they search is exactly this one". The shipped task is 75 of the
     2,479 species and 3,794 of the 13,754 spectra left after the label filters (27.6%). The 75 are the species with
     at least five specimens.
   - *What it assumes.* The use case's unknown is measured on the user's own instrument. The shipped split keeps
     RRUFF's own instruments on both sides (item 5 below).
   - *Rule.* USE-8: a selection that the real setting does not share "is a known gap and the fit is approximate".
     The screening had said `approximate` ("a 79-class classifier stands in for the search"). The definition moved to
     `direct` without an issue.
   - *Effect.* None on the data. It changes what the score is said to stand for.
   - *Options.* (a) `fit="approximate"`, with `fit_reason` naming the 75-of-2,479 closed set and the instrument gap.
     Cheap and true. (b) Keep `direct` and rewrite the reason to "a search restricted to the well-represented
     species". That rephrases the use case to excuse a gap, which USE-9's "rephrased only to excuse a gap" factor
     counts against.
   - *Recommendation.* (a).
   - *Reflection.* A question nobody asked. The fit was set when the definition was written and never became an
     issue, and the rebuilds changed the species count three times without anyone re-reading `fit_reason`.

2. **One Natrolite crystal sits under four group keys and straddles the split in 50 of 60 splits (P4, LEAK-17 and
   SPLIT-24 Must; the same mechanism as issue 7).**
   - *Problem.* Three file ids carry no `-` or `_`, so the cut leaves them whole: `R040022laserparalleltofiberaxes`,
     `R040022perptofiberaxes,paralleltofibers` and `R040022perptofiberaxes,perptofibers`. They become three
     "specimens" beside `R040022`. Their headers all say `##RRUFFID=R040022`.
   - *Test.* On the kit's splits, R040022's rows are on both sides in 50 of 60 splits, with 1 to 5 test rows exposed
     each time. The specimen count is 605, not 608, and Natrolite has 6 specimens, not 9; it still
     clears the rung.
   - *Header key.* The header `##RRUFFID` equals the cut key on every other shipped row (3 mismatches in 3,794), and gives the same 75 species.
   - *Effect.* Small: 6 rows. But it is a leak the definition was rebuilt to remove.
   - *Options.* (a) Group on the header's `##RRUFFID`: SPLIT-26, the source's own key, no guessing; it needs the
     loader to keep that header field. (b) Extend the regex to cut at the first non-alphanumeric character or after
     seven characters: it works here but is a guess at the naming.
   - *Recommendation.* (a).
   - *Reflection.* Evidence misread. Issue 7 measured the key on counts (1,828 ids to 714 accession numbers) and
     never checked the cut against the key the files carry. The fresh panel's reports also mention R040022 (I only
     checked for the keyword).

3. **An exact copy across two specimens straddles train and test in 26 of 60 splits (P4, LEAK-18 and LEAK-19
   Should).**
   - *Problem.* Cordierite `R040081-5` = `R040082-3` on all 451 bands; the prep found it.
   - *Headers.* The two are different rocks: Laramie Range, Wyoming, "blue to purple coarsely crystalline", against
     Madagascar, "dark gray ... massive", with different measured chemistry. So one file holds the other's data. That
     is a collection artefact, like `Gelosaite R120031` = `Diadochite R120021` in `raw_extra`.
   - *Effect.* One row's answer is given away in 26 splits. The PR body's "No test row has an exact copy in its
     training side in any dataset" is false here.
   - *Options.* (a) Drop both rows: we cannot tell which specimen the data belongs to. (b) Keep one: LEAK-19, but it
     guesses the owner.
   - *Recommendation.* (a), 2 rows.
   - *Interaction.* Cordierite is at exactly 5 specimens. If item 4's "not yet confirmed" filter were taken, it would
     leave the task.
   - *Reflection.* Evidence missing: `_clean` drops copies only within a specimen, and the leak probe that would
     have shown it (probe 5) was not run on this build before the PR claim was written.

4. **The labels are not all "settled by X-ray diffraction and chemistry", and three classes are not species (P5;
   P3's target).**
   - *Problem.* The time basis says the species is "settled by X-ray diffraction and chemistry before the spectrum
     is measured". The header `##STATUS` disagrees for 63 of the 608 specimens:
     - 49 are "determined only by Raman spectroscopy", 80 rows;
     - 14 are "not yet confirmed", 28 rows.
   - *Classes that are not species*:
     - *Opal.* 3 of its 11 specimens are imitations by their own description: "Raman spectra matches Polymethyl
       methacrylate (plexiglas)", "matches polystyrene (plastic)", "match Libyan desert glass". That is 6 rows, and
       their mean row loss is 3.52.
     - *Tourmaline.* It is a group name, beside its own species Elbaite and Dravite; one specimen is "consistent
       with dravite" and another "supposed to be the new mineral luinaite".
     - *Pyrochlore.* It is a supergroup name. 3 of its 5 specimens are not confirmed, one "chemistry does not match
       any IMA approved mineral name", and its rows are mostly predicted as `Fluorcalciomicrolite`, a member of the
       same supergroup.
   - *Test* (LR-SNV, 30 splits):

     | rows | share of test rows | log loss | accuracy | share of loss |
     |---|---|---|---|---|
     | not yet confirmed | 0.7% | 2.737 | 0.632 | 3.5% |
     | Raman only | 2.1% | 0.997 | 0.785 | 3.6% |
     | confirmed (XRD and/or chemistry) | 97.2% | 0.555 | 0.875 | 92.9% |
     | Opal + Tourmaline + Pyrochlore | 1.1% | | | 5.6% |

     The Raman-only labels are not easier than the rest, so the label taken from the input does not inflate the
     score. It is label noise, not circularity.
   - *Effect.* Small: about 1-4% of the rows and 5-7% of the loss. But the definition states something about how the
     target was ascertained that is false for 10% of the specimens.
   - *Options.*
     - (a) Keep everything and correct the time-basis sentence, naming the status counts and the three non-species
       classes. Faithful to the source's labels; it leaves known-wrong rows in Opal.
     - (b) Also drop the 14 "not yet confirmed" specimens: a source-stated filter, not our judgement. It leaves 73
       species: Pyrochlore goes, and Cordierite falls to 4 specimens. It removes 2 of the 3 Opal imitations.
     - (c) Also drop Tourmaline (12 rows) as a group name overlapping two kept classes: our cut of the source's
       labels.
     - (d) Drop the Raman-only specimens too: that loses Diamond, Cristobalite, Clinohumite, Monazite-(Ce) and Opal
       (68 species), too costly for no measured gain.
   - *Recommendation.* (a) plus dropping the three Opal entries whose own description says they are not opal (a fact
     from the source, 6 rows). (b) is a reasonable alternative for the curator.
   - *Reflection.* A question nobody asked: how the outcome was ascertained. The header was read for its bits of
     information about the label and never for its `STATUS`.

5. **MET-17 (one vote per unit) was not applied, against two spectrum precedents (P6, MET-17 Should).**
   - *The rule.* MET-17 weights each row by 1 over its unit's rows "if the actor decides once per unit and the unit's
     further rows are repeats the source's protocol made". Here a specimen's 1 to 27 rows are RRUFF's protocol:
     three rotations × measurement names × lasers.
   - *How unequal the units are.* 178 of 608 specimens (those with 9 or more rows) hold 69% of the rows.
   - *Precedents.* `pancreatic_cancer_mouse_detection` (`mouse_weight`, bleeds of a mouse, Lennart 2026-11-08) and
     `micro_mass` (accuracy averaged per strain, then per species; technical replicate spectra) are the same pattern.
     The definition gives no reason for scoring per row.
   - *Test* (9 shipped splits):

     | model | per-row log loss (shipped) | one vote per specimen |
     |---|---|---|
     | LR raw counts | 1.844 | 2.779 |
     | LR SNV | 0.584 | 0.833 |
     | LR log1p | 0.719 | 0.945 |
     | library search (correlation) | 0.836 | 1.094 |
     | random forest on SNV | 0.744 | 1.003 |

     Kendall tau between the two rankings is 0.91 on average, with a minimum of 0.60 per split. MET-17's own cases
     range from 0.66 to 0.98.
   - *Effect.* The heavily measured, oriented specimens are the easy ones, so the shipped score flatters the task by
     about 0.25 nats. The README says the test "stands for a specimen", which per-row scoring does not deliver.
   - *Options.* (a) `unit_weight` on `specimen` (a weight scoring column for scoring only), as pancreatic does.
     (b) Keep per-row scoring with an exception that names the fact: each spectrum is a query a user could make on
     its own. But the rows of one specimen are not independent queries of independent unknowns.
   - *Recommendation.* (a).
   - *Interaction with issue 10.* Under the weight, the short classes carry 17.0% of the weight and 27.6% of the
     loss. That is still near `micro_mass` (18% / 25%, kept) and far from alvin (51-54%, `Too Small`), so the rung
     holds either way.
   - *Reflection.* A rule nobody checked: MET-17 dates from 2026-11-08, before this review (2026-12-03), but no step
     of the add workflow ran it. The fresh panel's reports also mention MET-17 (keyword check only).

**Gaps looked at and found sound (one line each)**

- **Hidden lots.** These are specimens of one locality and source, linked without the label: 38 lots of more than
  one specimen hold 95 specimens, and 11% of test rows have a lot-mate in training. Grouping on lots costs LR-SNV
  0.685 against 0.671 (SE 0.035) and the library search 0.812 against 0.819 accuracy (5 × 3 folds).
  That is within the noise.
- **Cross-species near copies at r > 0.999.** The 28 pairs (Fluorapatite with Natrolite and others) join different
  labels and different localities, so they can leak no label. They are raw-count correlation dominated by the baseline.
- **Spectra with no visible peaks.** Only 13 rows (0.3%) have a peak under 5% of the baseline. They carry 2.2% of the
  loss.
- **Classes missing from a training side.** None: every class has at least 3 training specimens in each of the 60
  splits, and no class is missing from any test fold.
- **Resampling.** Linear interpolation onto 2 cm-1 discards about 75% of the points of the 0.48 cm-1 spectra (532,
  780 and 785 nm). Averaging each bin instead changes LR-SNV by -0.003 (SE 0.003, 5 of 9 splits) and the library
  search by -0.001 accuracy.
- **TP-11.** Our accuracy of 0.873 on grouped folds is below what RamanBench reports on its random cut (macro-F1
  0.953, from the record). No score above the field needs explaining.
- **Bobdownsite.** IMA discredited it in 2018 as whitlockite (McCubbin et al. 2018, Am. Mineral. 103:1319). No
  Whitlockite class ships (2 specimens in the pool), so the class is one consistent mineral under an old name: a note,
  no relabel.
- **Laser, re-measured on today's build.** Covered under issue 5 below.

**Part 2: the decisions on trial**

| # | Decision | Who, when | Case against | My test | Recorded | Mine | Verdict | Rule |
|---|---|---|---|---|---|---|---|---|
| 5 | Drop the laser | Andrej, 12-03 | the operator knows it; the earlier test ran on the leaky id key | spectrum vs spectrum + laser, 9 shipped splits | acc 0.726 vs 0.704 (124 spp, id key) | ll 0.584 vs 0.590, paired +0.006 (SE 0.005) | stands | USE-1 |
| 9 | Rung >= 5 specimens | Andrej, 12-04 | thin classes; >= 8 scored 3 rows | counts on today's build | 75 / 608 / 3,794 | 75 / 605 true specimens / 3,794 | stands | TP-5, TP-8 |
| 2 | >= 8 specimens | Andrej, 12-03 | - | superseded by 7 and 9 | - | - | stands (moot) | - |
| 7 | Cut the id at the first `-`/`_` | Andrej, 12-03 | the cut misses ids with neither | the cut key against `##RRUFFID` | 714 accession numbers (124 spp) | 3 wrong keys, one crystal straddling 50/60 splits | stands, incomplete (Part 1, item 2) | SPLIT-24, SPLIT-26 |
| 10 | Accept `few_minority` at >= 5 | Andrej, 12-04 | short classes carry twice their share; a stronger model | TP-8 shares, LR-SNV, 60 splits; then under MET-17 | 3.9% rows, 7.7% loss (LR raw, 3x3) | 5.3% rows, 12.3% loss (per fold 3.2-26.4%); under one vote per specimen 17.0% / 27.6% | stands | TP-8 |
| 1 | Ship the data on RamanBench's precedent | Andrej, 12-03 | the precedent says the opposite | read RamanBench's mirror card | "redistributes the same archives", "51,853 downloads" of this collection | card: "No redistribution without original author permission"; its RRUFF cut is a 1,162-spectrum third-party bundle; 54,016 downloads last month for the whole 87-dataset mirror | outcome stands (EV-4), ground falls | EV-4 |
| 8 | `Timeless`, reason rewritten | Andrej, 12-03 | recorded spectra do change with the era | forward split by accession year against random specimen draws | (208 spp) 0.251 vs 0.641 acc | cut 2007: ll 1.748 vs 0.766; at 532 nm alone 2.012 vs 0.866 | weakened | SPLIT-37, split tree |
| 4 | Keep every rating | Andrej, 12-03 | the effect was "not measured" | loss share by rating archive, 60 splits; training without poor | 111 poor rows, 1.5% (old build) | 72 poor rows; poor 1.9% of rows, 12.2% of loss; poor+fair 5.4% / 23.1%; without poor in training, non-poor ll 0.526 to 0.518 | weakened | CLEAN-1, TP-8 by analogy |
| 3 | 200-1,100 cm-1 at 2 cm-1 | Andrej, 12-03 | point interpolation drops most of the points | bin averaging, 9 splits | 13,774 span it | 13,813 of 14,274; bin averaging -0.003 (SE 0.003) | stands | CLEAN-26 |
| 6 | `log_loss` fallback | Andrej, 12-03 | macro-F1, or a ranked-list metric | rule check | - | the fallback is right; the unit weight is separate (Part 1, item 5) | stands | MET-1, MET-5 |
| - | 20 x 3 splits ship | definition (SPLIT-33) | the CC "checked" 3 x 3 | `dataset check` and the kit | CC, CHANGELOG, PR body: 3 x 3 | 60 splits; about 405 training groups < 500 gives 20 repeats, so 20 x 3 is right | stands; the text is wrong | SPLIT-33 |
| - | Fit `direct` | definition, unargued | 75 of 2,479 species; another instrument | counts | "exactly this one" | 75 of 2,479 species, 27.6% of spectra | falls (Part 1, item 1) | USE-8 |
| - | Per-row score | definition, unargued | MET-17, pancreatic, micro_mass | per-specimen weighting | - | 0.584 vs 0.833; tau 0.91 (min 0.60) | falls (Part 1, item 5) | MET-17 |
| - | Copies dropped only within a specimen | definition, unargued | one copy crosses specimens | straddle count | PR: none | 26 of 60 splits | falls (Part 1, item 3) | LEAK-18, LEAK-19 |
| - | Classes as RRUFF names them | definition, unargued | group names, imitations | `##STATUS`, descriptions | "settled by XRD and chemistry" | 63 specimens not; Opal, Tourmaline, Pyrochlore | weakened (Part 1, item 4) | P5, USE-5 |
| - | Accept `task_stratify_high_cardinality` | Andrej, 12-04 | - | the stratification column is the target | - | no class missing from any fold | stands | - |
| - | Row order (`sorted_by_target`, `class_block_drift`) | noted, not decided | - | the splits are grouped and never read the order | - | - | stands | SPLIT-22 |
| - | Columns left out (header fields, laser, n_points) | definition | - | bits of information (recorded); laser re-tested above | - | - | stands | LEAK-10 |

**The decisions that are weakened or fall**

**Issue 1, the licence: the outcome stands (EV-4), the ground falls.**

- *The case.* The decision rests on "RamanBench uses this data, so trust it on that". The record and the licence
  field say "the archives are redistributed publicly by other benchmarks".
- *What RamanBench's card says.* Read today (huggingface.co/datasets/HTW-KI-Werkstatt/RamanBench): "Each dataset keeps
  its source's licence", "Must respect original dataset licenses", "No redistribution without original author
  permission".
- *What RamanBench holds.* Its RRUFF data is the 1,162-spectrum Google Drive bundle (record, screening), not the nine
  archives.
- *The downloads.* The download count is for the whole mirror of 87 datasets.
- *Not verified.* I could not reach the Caltech mirror to re-read RRUFF's quoted terms (time-out).
- *Rule.* By EV-4 a licence is never a curation criterion and never an issue for the curator. The outcome, no marker
  and the dataset kept, is right on that ground and not on the precedent.
- *Options.*
  - (a) Keep the outcome and correct the licence note to the facts: "RRUFF's terms bar redistribution without written
    permission; RamanBench's mirror carries a third-party cut and itself bars redistribution without the authors'
    permission". Make asking RRUFF (the earlier option A) an item on the release checklist.
  - (b) Ask RRUFF now: it settles the release question early, but it is outside curation by EV-4.
  - (c) Park the dataset: barred by EV-4.
- *Recommendation.* (a).
- *Reflection.* Evidence misread, plus a rule that was not followed. The AI raised the licence as an issue against
  EV-4, and the curator answered with a precedent that nobody read.

**Issue 8, `Timeless`: weakened.**

- *The case.* The rewritten reason says "Nothing about a mineral's spectrum changes with the year its specimen was
  accessioned". The recorded spectra do change. The laser mix is 78.5% at 514 nm before 2007 and 17.5% after.
- *Forward split against random specimen draws of the same size*:

  | | log loss | test rows with a training neighbour at r > 0.95 |
  |---|---|---|
  | forward, cut at 2007 | 1.748 | 61% |
  | random draws | 0.766 | 69% |

  - Cut at 2010: 1.144 against 0.614, with 61% against 74% of test rows near a training neighbour.
  - At 532 nm alone: 2.012 against 0.866. So the gap is not only the laser mix.
  - Inside the shipped splits, specimens from 2007 on score 0.898 and earlier ones 0.535.
  - 58 rows after 2007 belong to species with no earlier specimen.
- *The split tree.* SPLIT-37 and the catalogue branch decide it, and nobody walked them in the record:
  - CAT.next-items: the use case's unknown is "from elsewhere" (the user's instrument), so the answer is no and the
    walk goes to the family-key step, then to `L-FAMILY.item`. The shipped leaf is reachable on that reading.
  - Read as "no scope stated", the answer is yes. Then 4(b) is close (61% against 69-74%), and the later years give
    three windows (2007: 200 rows; 2008-2010: 163; 2011 on: 187). That would lead to `L-CAT.entry-date`.
  - Step 4(a) makes the instrument change a fact for the notes, not a reason to move the split.
- *Options.*
  - (a) Keep `Timeless` and the item leaf, rewrite the reason to the tree's walk ("the unknown comes from another
    instrument: items from elsewhere"), and put the era gap in the notes with the numbers above. True, and the use
    case reads that way.
  - (b) A temporal split on the accession year: it tests "library of the past, query of today", at the cost of
    windows of 163-200 rows and classes missing from training.
- *Recommendation.* (a). CAT.next-items is a person's reading, so it goes to the curator with these numbers.
- *Reflection.* Evidence misread, plus a rule not walked. The issue argued "the relation does not drift" from a
  within-random-split gap that already showed the opposite (0.251 against 0.641), and the record never walks SPLIT-37.

**Issue 4, every rating kept: weakened.**

- *The case.* The decision was taken with the effect "not measured".
- *Measured* (60 splits):
  - RRUFF's "poor" archive is 1.9% of the test rows and 12.2% of the loss (log loss 3.57, accuracy 0.40);
  - poor and fair together are 5.4% of the rows and 23.1% of the loss;
  - training without the poor rows moves the other rows from 0.526 to 0.518.
- *Options.*
  - (a) Keep every rating (the earlier decision): a real library holds poor spectra, and it is the least
    intervention.
  - (b) Drop RRUFF's "poor" archive: the source's own judgement, 72 rows; it removes about an eighth of the loss,
    which says more about RRUFF's quality grading than about mineral identification.
- *Recommendation.* (a), with the numbers recorded in the notes. Neither option breaks a Must, so (b) is a fair call
  for the curator.
- *Reflection.* Evidence missing. Issue 4's counts came from the 208-species build ("111 poor rows"), and nobody
  measured the effect.

**Fit `direct`, per-row scoring, copies dropped only within a specimen, and the classes as RRUFF names them.** These
are Part 1, items 1, 5, 3 and 4 respectively.

**Documentation that needs fixing (no decision changes):**

- The CC of 2026-12-04, the CHANGELOG and the PR body say 3 × 3 splits; 20 × 3 ship, and that is right by SPLIT-33.
- The curation notes' "14,151 of 14,195" is the 300-1,050 count.
- The ratings bullet and issue 4's counts are from the 208-species build (72 poor rows ship).
- The time basis's "settled by X-ray diffraction and chemistry" is wrong for 63 specimens.
- "608 specimens" is 605 physical specimens.

**For the mediator (questions, not findings).**

- (1) CAT.next-items for this use case: is the unknown "from elsewhere" or "items the catalogue adds next"? It decides
  between the item leaf and the entry-date leaf.
- (2) Whether the three non-species classes stay as the source's labels.

Sources: [RamanBench mirror card](https://huggingface.co/datasets/HTW-KI-Werkstatt/RamanBench),
[Discreditation of bobdownsite (Carnegie summary)](https://carnegiescience.edu/discreditation-bobdownsite-and-establishment-criteria-identification-minerals-essential),
[McCubbin et al. 2018 abstract](https://msaweb.org/MSA/AmMin/TOC/2018/Abstracts/AM103P1319.pdf).

</details>

<details><summary>Second round 2026-12-11: Claim audit</summary>

**Claim auditor, raman_rruff_mineral_raw (second round, phase A, 2026-12-11)**

Read: `dataset.py`, `README.md`, the record's front matter and `## Comments` (not `## Review`, not `decisions.md`), the round's claim list, check output and preparation notes. Data: today's nine archives, loaded through `data_foundry.probes.inputs.from_definition(raw=True)` (3,794 x 453, 451 features, 60 splits) plus every kept file's header joined on `raw_rows`.. Models: logistic regression (StandardScaler, C=1) on repeats 0-2 of the shipped splits (9 splits) unless stated; 1-NN on Pearson r. The probes had not finished (only `leak` started empty), so the claims that rest on probe output are untested.

**Claims tested here (the prep's table in claims.md covers 4, 26-29, 31, 33-35, 37, 38, 62-64, 112)**

| claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|
| 36, 57, 108: cutting the name at the first `-`/`_` gives the specimen; one group is one specimen; rotations cannot straddle a fold | curation_comments b5, grouping, PR body | cut key vs header `##RRUFFID` on all shipped rows | **refuted** | Natrolite `R040022` ships as 4 groups (`R040022`, `R040022laserparalleltofiberaxes`, `R040022perptofiberaxes,paralleltofibers`, `R040022perptofiberaxes,perptofibers`), 6 rows; its rows sit on both sides in 50 of 60 splits. 608 groups, 605 header ids. Natrolite still has 6 specimens (>= 5) with the right key | SPLIT-24, SPLIT-37 step 1 |
| 112 (implied by grouping): no test row has an exact copy in its training side | PR body | prep: hash of 451 bands | **refuted** (prep, confirmed) | Cordierite `R040081-5` (Laramie Range, Wyoming) and `R040082-3` (Madagascar): identical 451 values, different localities and PIN ids in the header, so a source error; straddles 26 of 60 splits | LEAK-19, PROV |
| 14: fit `direct`, "the library they search is exactly this one" | task_summary.fit_reason | count the library against the task | **refuted** | the kept raw library holds 2,479 species, 4,115 specimens, 13,754 spectra (prep counts); the task 75 species (3%), 608 specimens, 3,794 spectra (28%): a closed set of the common species. Precedent: sarcoma, "approximate for the closed set of confirmed types" | USE-8 (Must) |
| 19: the species is "settled by X-ray diffraction and chemistry before the spectrum is measured" | time_basis | header `##STATUS` of shipped rows | **refuted for 2.8% of rows** | "determined only by Raman spectroscopy": 80 rows, 49 specimens, 22 species (Diamond 10 specimens, Corundum 5, Beryl 4, Cristobalite 4, Quartz 4); "not yet confirmed": 28 rows, 14 specimens (Opal 5, Pyrochlore 3). LR accuracy: other rows 0.647, Raman-only 0.508, unconfirmed 0.071 (row-level, 9 splits). The Raman-only labels give no shortcut (they score lower); the unconfirmed ones look like label noise | verification "circular features" (LEAK-4, SEL-5); USE-5 |
| 6 (implied): the target is a species, one of 75 | task_summary.predicted | ideal chemistry and description per class | **refuted for 2 classes** | `Tourmaline` (6 specimens, 12 rows) is the group name; it overlaps `Elbaite` and `Dravite`, and one specimen reads "consistent with dravite", another is a watermelon tourmaline. `Pyrochlore` (5 specimens, 9 rows) is a group name; one specimen "chemistry does not match any IMA approved mineral name", others amorphous or metamict | USE-5 |
| 23: "Nothing about a mineral's spectrum changes with the year its specimen was accessioned" | time_basis | laser mix by accession era; accuracy by era; SPLIT-37(b) forward vs random training for the same >= 2007 test rows (matched specimen counts, 40 draws) | **refuted as written; the split stands** | 514 nm share 78.5% before 2007, 17.5% from 2007 (532 41.5%, 780 34.2%). LR accuracy 0.689 before 2007 vs 0.348 after. 1-NN Pearson, forward minus random: -0.059 raw (random ahead in 40 of 40), -0.054 derivative (39 of 40), with the random side holding 23% fewer rows. On 514 nm test rows the gap vanishes (raw 0.901 vs 0.900; derivative 0.950 vs 0.968); on other lasers 0.653 vs 0.721. So the date carries a change in recording (the laser), not waves of new families: SPLIT-37 4(a) keeps the split and asks for the measurement in the notes | SPLIT-37 (Should) |
| 19, 61: `Timeless`, leaf `L-FAMILY.item` | time_basis, split_leaf | FAMILY.key with a site key: test rows with a same-species, same-locality specimen in training vs without | holds | 110 of 608 specimens share species and locality with another; 10.6% of test rows (5.0-14.5%) have such a sibling in training; LR accuracy 0.652 with vs 0.639 without (653 vs 10,729 rows): no site shortcut. 608 groups clear the three-group floor | SPLIT-37, split tree FAMILY.repeats |
| 42, 82: thin classes are 3.9% of a fold's rows and 7.7% of its log loss; 17 a fold; per fold 2.4-5.1% rows, 3.7-12.0% loss | curation_comments b6, assessment | same LR measurement on the shipped splits | **numbers refuted, conclusion holds** | shipped splits: 5.2% of rows (3.6-6.3%) and 12.2% of LR log loss (9.1-16.0%), 18.8 classes a fold (14-22); over all 60 splits 5.3% of rows, 19.2 classes. The recorded figures come from other 3x3 folds. 2.3x their row share, between mic (0.7/4.8) and micro_mass (18/25): kept under TP-8 | TP-8 |
| 40: thinnest class holds one row in a test fold; 41 of 75 under five | curation_comments b6 | count over 60 splits | holds | min 1 row; 41 of 75 classes below 5 rows in some split; every class has >= 1 specimen in every test fold; 16 species have exactly 5 specimens | TP-5, TP-8 |
| 10: other specimens of the same species are in training | task_summary.split | per split | holds | no test class missing from training in any of 60 splits; min 3 training specimens per species | SPLIT |
| 65: metric `log_loss`, fallback, "RRUFF states no metric" | `metric`, README Metric block | RamanBench Sec. 4.3; MET-2 on our folds; dummy on every fold | **holds, reason incomplete** | RRUFF names no metric (holds). RamanBench, the benchmark that defined this task, says "Per-dataset performance is measured by macro-averaged F1-score for classification" and builds its normalized score and Elo from it (Sec. 4.3); it gives no reason for macro-F1, splits 80/20 at random, keeps 79 classes. The reason in `dataset.py` does not name it (MET-1 asks to record where we looked). Keeping the fallback is defensible: macro-F1 is a threshold metric with no decision fixed (MET-6), and on our folds 14-27 classes hold under 5 rows, so per-class F1 is coarse (LR macro-F1 0.39-0.52 against log loss 1.59-2.29). Computable: train-prior dummy log loss finite on all 60 folds (mean 4.184, 4.066-4.271) | MET-1, MET-2, MET-5, MET-6 |
| 66: RamanBench scores macro-F1 | record | paper Sec. 4.3 | holds | quoted above | |
| 86: LR macro AUC 0.933, log loss 1.893 vs dummy 4.186 | record, PR body | LR, 9 shipped splits; dummy 60 | holds | LR log loss 1.887 (1.587-2.292), macro AUC 0.934 (0.915-0.948); dummy 4.184 | TP-1 |
| 88: a specimen held out costs ROC AUC (0.960 IID vs 0.909 grouped) | record | LR on 3x3 stratified row folds vs shipped grouped | direction holds (AUC figures are probe output, untested) | IID log loss 1.475, accuracy 0.733; grouped 1.887, 0.639 | SPLIT-24 |
| 45: every species is measured at more than one wavelength | curation_comments b8 | lasers per species on the shipped frame | holds | 2 lasers: 3 species, 3: 14, 4: 58 | LEAK |
| 46: laser carries 0.115 of 6.732 bits | curation_comments b8 | MI on shipped frame | stale | 0.166 of 5.866 bits (2.8%); figures from the 124-species build | EV-2 |
| 44: ideal chemistry 7.310 of 7.379 bits, locality 6.787, point count 3.974 | curation_comments b7 | MI on shipped frame | stale, conclusion holds | 5.815, 5.324, 3.252 of 5.866 bits; none of them is a feature | LEAK |
| 47, 48: adding the laser lowered accuracy (0.704 vs 0.726) | curation_comments b8 | LR with and without a laser one-hot | direction holds, numbers stale | 0.624 with vs 0.639 without, lower in 9 of 9 splits | |
| 7, 8, 107: inputs are the 451 bands only; nothing records instrument or laser | task_summary, PR body | `feature_cols`; laser from spectrum | holds | 451 feature columns, all bands; `specimen` and `species` are not features; LR predicts the laser from the raw spectrum at 0.738 against 0.697 for the majority laser | LEAK |
| 5: up to four lasers per specimen | task_summary.row | count | holds | 1 laser: 41 specimens, 2: 294, 3: 272, 4: 1 | |
| 20-22: accession year; 375 specimens 2004-2006 with 3,244 rows; 550 rows (14%) from 2007, 288 (8%) from 2010 | time_basis | year from the id | holds exactly | 375 / 3,244; 550 (14.5%), 233 specimens, 63 species; 288 (7.6%), 149 specimens, 56 species | SPLIT-14 |
| 27, 11: rest are processed copies and LR-Raman broad scans | curation_comments b1 | file kinds per archive | holds | all non-kept Raman files are `Raman_Data_Processed`; `LR-Raman.zip` holds `Broad_Scan` only (6,692 raw, 3,429 processed) | |
| 30: the window holds the diagnostic stretches | curation_comments b2 | source axes of shipped rows | holds, with a note | every shipped file covers 200-1,100; 98.8% reach 1,200, 78.4% 1,300, 59.6% 1,500; 91.4% start at or below 150. Dolomite's carbonate band (about 1,097 cm-1, textbook value) sits at the edge; the OH region is outside. CLEAN-26 calls a cut a modelling choice; the notes give its reason | CLEAN-26 |
| 32: all ratings kept | curation_comments b3 | rows by archive | holds | poor 72, fair 133, unrated 935, excellent 2,654 rows ship | |
| 43: header fields | curation_comments b7 | header of shipped files | holds; it also holds `DESCRIPTION`, `MEASURED CHEMISTRY`, `PIN_ID`, `ORIENTATION`, `URL` (not features) | | |
| 53, 54, 55: id filter, one-species filter, dedup | `_clean` | counts | hold | 0 specimens with two species; 15 within-specimen copies dropped (3,809 to 3,794). The id filter also drops files whose header names a specimen (`altered` = R050440, `RS151-1001269` = R070336) and keeps `D12xxxx` drugs until the threshold removes them; no effect on the shipped rows | |
| 56: shuffle, then stable sort by specimen | `_clean` | row order of the definition's frame | does not reach the frame | row 0 `R060562`, row 1 `R050202`: the frame is not ordered by specimen, so the sort in `_clean` is undone downstream | |
| 17, 49: no licence; terms bar redistribution (quote) | license, b9 | fetched http://minerals.gps.caltech.edu/RRUFF/ | holds | the quoted sentence is on the page verbatim; rruff.info answers 301 to rruff.net. A licence is no reason and no marker | SEL (licence) |
| 25: download is manual (403, reCAPTCHA) | download_description | prep NOTE | holds | | |
| 67, 68, 114: one accepted warning; 0 errors, 0 warnings | dataset.py, README |  | holds | | |
| 73: over 1,000 species | screening | name-filtered files | holds | 2,537 names | |
| 85, 69: the specimen key is recovered | record | | holds, except `R040022` above | | |
| 101: laser mix moves after 2007 | issue 8 | reproduced on today's frame | holds exactly | 78.5% 514 before; 41.5% 532, 34.2% 780 after | |

**Untested, and why**

| claim | why |
|---|---|
| 87 (linear minus RF +0.327, single band 0.584), 88's AUC figures, 89 (permutation p = 0.010), 90 (`sorted_by_target`, `class_block_drift` from the build's sort) | probe output; the probes had not finished (only `leak` started). On 90: today's frame is not ordered by specimen (claim 56), so the stated cause needs the new leak report |
| 51 (51,853 downloads of RamanBench's mirror) | the mirror is not linked in the record or the PR; a Hugging Face search for raman/RRUFF found no repository with that count (downloads there are 30-day counts) |
| 77 (Arsenal 0.953, TabPFN v2.5 0.892) | in the paper's tables beyond the part fetched; another benchmark's score (EV-4) |
| 2, 16 (use case as Lafuente et al. 2015 states it) | the chapter is closed |
| 74 ("fewer than 10 spectra") | Sec. 3.1 as fetched reads "classes of fewer than 9 spectra removed"; 79 classes holds; not checked further |
| 91-100, 102-105 | numbers of earlier builds (8 specimens, measurement-name key, 124 and 208 species); not reproducible on today's definition |

**Refuted and untested, ranked (principles.md: validity first, Must first)**

1. **P4, the item key (SPLIT-24, SPLIT-37 step 1; claims 36, 57, 108).** `R040022` (Natrolite) is cut into four groups because three of its measurement names carry orientation text without a separator; 6 rows straddle train and test in 50 of 60 splits. What it changes: one specimen's re-measurements on both sides; the README's 608 groups are 605 specimens. Mildest remedy: take the specimen from the header `##RRUFFID` (or `str.extract(r"^([A-Z]+\d{6})")`), which fixes it with no other change (Natrolite keeps 6 specimens).
2. **P4/P5, an exact copy across specimens (LEAK-19; claim 112, the prep's finding).** Cordierite `R040081-5` and `R040082-3` carry the same 451 values though their headers name two localities: a source error. Straddles 26 of 60 splits; 2 rows. Mildest remedy: drop both rows (which file is right cannot be read from the data) and say so in the notes; fix the PR body's sentence.
3. **P3, the fit (USE-8, Must; claim 14).** "The library they search is exactly this one" is false: the task keeps 75 of 2,479 species and 28% of the raw spectra, a closed set of the well-sampled species; the sarcoma precedent made a closed set `approximate`. What it changes: the fit label and its reason, not the rows. Mildest remedy: `fit="approximate"` with the gap named (a closed set of the 75 species with at least five specimens; the unknown measured on RRUFF's own instruments), or a reworded direct reason that a curator signs as a departure.
4. **P3, the label (USE-5; verification's circular-feature check; claims 6, 19).** 80 rows (49 specimens) were identified only by Raman spectroscopy and 28 rows (14 specimens) are "not yet confirmed"; `Tourmaline` and `Pyrochlore` are group names, and `Tourmaline` overlaps `Elbaite` and `Dravite`. What it changes: about 2.8% of rows and 2 of 75 classes carry a label that is circular, unconfirmed or not a species; the unconfirmed rows score 0.071 accuracy against 0.647. Mildest remedy: drop the 28 unconfirmed rows by `##STATUS` and the `Tourmaline` class (Pyrochlore too, or note it); keep the Raman-only rows with a note (they score lower, so they give no shortcut); correct the time_basis sentence.
5. **P4, the time basis note (SPLIT-37, Should; claim 23).** The split stands: the forward-split loss of close neighbours for later specimens is a change of laser (none on 514 nm rows: 0.901 vs 0.900), which SPLIT-37 4(a) leaves to the notes. But the line "nothing about a mineral's spectrum changes with the year" is wrong for the recorded spectrum (514 nm 78.5% before 2007, 17.5% after; LR accuracy 0.689 vs 0.348). Mildest remedy: reword the time_basis line with these measurements.
6. **P6, the metric reason (MET-1; claim 65).** The fallback holds, but the reason does not say that RamanBench, the task's own benchmark, scores macro-F1 (Sec. 4.3) or why it is not kept. Mildest remedy: add to the reason "RamanBench ranks by macro-F1 (Sec. 4.3) without a stated reason, on random 80/20 splits of 79 classes; a threshold metric with no decision fixed (MET-6), and coarse on our folds, where 14-27 classes hold under five rows".
7. **P6, the TP-8 measurement (claims 42, 82).** 3.9% of rows and 7.7% of the loss do not reproduce on the shipped splits: 5.2% and 12.2% (9 splits), 19 classes a fold. The decision under TP-8 does not change. Mildest remedy: replace the numbers in bullet 6.
8. **Documentation (EV-2).** Stale figures in bullets 7 and 8 (5.815, 5.324, 3.252 of 5.866 bits; laser 0.166 bits; 0.624 vs 0.639); the prep's items (claims 26-29, 33, 37 grown library; the 200-1,100 count in bullet 2 is the 300-1,050 one; the rating breakdown in bullet 3 is from the 208-species build; "3 repeats of 3 folds" in the CC, CHANGELOG and PR body, while 20 x 3 ships). Remedy: refresh the numbers at the next check.
9. **Untested, probe-bound (claims 87-90).** Read the probe reports when the probes finish; claim 90's cause (a sort by specimen) no longer matches the frame's order.

**Worth knowing beyond the claims (not refutations)**

* The raw counts span 16 to 2.9 million per spectrum. LR on the raw columns reaches 0.639 accuracy and splits sharply by laser (514 nm 0.807, 532 0.308, 780 0.134, 785 0.391), while scale-free methods on the same splits do not: LR on row-standardised spectra 0.876, 1-NN on Pearson r 0.837, 1-NN on the first derivative 0.903 (514 / 532 / 780 / 785: 0.915 / 0.901 / 0.841 / 0.874; repeat 0). So most of what separates models here is whether they normalise each spectrum, as the `raw` state intends. Whether that is the test the benchmark wants is for the devil's advocate. The 1-NN numbers are also the field's library search (TP-11 context).
* Near copies across species (prep: 28 pairs at r > 0.999 across species, such as Fluorapatite with Natrolite, Microcline and Diamond) were not examined further; the headers show different localities and sources, so they are not hidden copies of one specimen.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SPLIT-24 / SPLIT-37 step 1 triggered, fixable (R040022 key from the header); LEAK-19 triggered, fixable
(Cordierite exact copy across specimens); USE-8 triggered (fit direct is not what the data mirrors: closed set of 75
of 2,479 species), relabel; USE-5 triggered, small (28 unconfirmed rows, Tourmaline and Pyrochlore are group names,
80 Raman-only labels kept with a note); SPLIT-37 holds for Timeless + item (the date carries a laser change, 4(a)),
time-basis wording to fix.
Value: TP-8 holds (thin classes 5.2% of rows, 12.2% of LR log loss on shipped splits); MET-1 reason incomplete
(RamanBench macro-F1 not named), fallback log_loss holds under MET-2 and MET-6; computable on all 60 folds.
Quality: stale figures in bullets 2, 3, 6, 7, 8 and in the CC, CHANGELOG and PR body (3 x 3 vs 20 x 3).
For the curator: items 1-4 change rows, groups or the fit label; 5-8 are wording.
```

</details>

<details><summary>Second round 2026-12-11: Column audit</summary>

**Column auditor, raman_rruff_mineral_raw (fresh panel, phase A, 2026-12-11)**

I read `dataset.py`, the README, the record's front matter and `## Comments`, and the skill files `principles.md`, `use_case.md`, `leak_checks.md`, `cleaning_features.md` and `spectra.md`. I did not read `## Review` or `decisions.md`. The shipped frame comes from `data_foundry.probes.inputs.load(.., built=False)`: 3,794 rows x 453 columns. I re-parsed all 14,274 RAW files with their headers and mirrored `_clean`, and my rebuild matches the shipped frame on all 3,794 band vectors. When I wrote this was still empty: the leak probe had printed only its header (all features 0.906, shallow tree 0.530 / 0.558), and the dtype probe had run only in `_nodata`. The dtype calls below are therefore mine.

Prediction point (task_summary): a mineralogist has measured one Raman spectrum of an unknown specimen and searches the library. Known at that point: the spectrum, plus the acquisition settings the user chose (laser, orientation). The species is settled independently of the spectrum, according to the definition. The task is Timeless with no time column, so the per-period check (step 4) does not apply. Every column is 0% missing in every accession year.

**Files of the release against `_load_raw`**

| file | in raw/ | read by `_load_raw` | reason given in curation_comments |
|---|---|---|---|
| excellent_oriented, excellent_unoriented, fair_oriented, fair_unoriented, poor_unoriented, unrated_oriented, unrated_unoriented | yes | yes (RAW files only) | kept, all ratings |
| ignore_unoriented.zip | yes | globbed, contributes nothing | processed files only |
| LR-Raman.zip | yes | globbed, filtered out (`Broad_Scan` in the name) | broad scans, a different measurement |
| **poor_oriented.zip** (20K in the Wayback captures of 2024-09-18 and 2025-09-07) | no | no | **none: not mentioned** |
| **excellent_unoriented_raw.zip, excellent_unoriented_processed.zip** (on the site today; Lennart put them in `raw_extra/`) | no | no | **none: not mentioned** |

The prep comparison finds 5,612 of the 5,625 RAW files in `excellent_unoriented_raw.zip` carry the same data as `excellent_unoriented.zip`. The only new spectrum is a Chromatite, which is not one of the 75 species. Some species are renamed there (Pezzottaite to Pezzottaite-(Cs), Trilithionite to Trilithionite-2M1). Leaving the file out changes nothing for this task, but the definition gives no reason for it. `_load_raw` also globs `raw/*.zip`, so the frame depends on which archives a curator happens to drop into the folder. I did not test what poor_oriented.zip holds: it is not on disk and rruff.net answers 403.

**Column table**

| column | meaning (source) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `species` (target) | Mineral name from the file name; equals the `##NAMES` header in all 3,794 rows | target | category, 75 nominal classes, unordered, correct (CLEAN-25) | **cleaning problem**: some labels are contradicted by the source's own words (see problem 2). Opal holds 2 plastic and 1 glass specimen. Tourmaline and Pyrochlore are group names that overlap classes (Dravite, Elbaite; Fluorcalciomicrolite). 108 rows (63 specimens) carry a species "determined only by Raman spectroscopy" or "not yet confirmed". | CLEAN-11 (source names the row as not the task's quantity), USE-5, CLEAN-17 |
| `specimen` (group, not a feature) | RRUFF accession number, cut at the first `-`/`_` | not a model input (`task.X` excludes it) | category, 608 levels. **Parsing bug**: `R040022laserparalleltofiberaxes`, `R040022perptofiberaxes,paralleltofibers` and `R040022perptofiberaxes,perptofibers` have no `-`/`_`, so one Natrolite specimen becomes 4 groups (6 rows). The header `##RRUFFID` equals the 7-character base in every row. | **leak (weak)**: one specimen can sit on both sides of a split | LEAK-17, LEAK-33 |
| `raman_cm-1_200` .. `raman_cm-1_1100` (451) | Raw Raman intensity in counts, linearly interpolated onto a 2 cm-1 grid | yes: the user's own measurement | float64, no missing values, no inf. Native step is 0.48 cm-1 (532/780/785 nm) or about 1.16 cm-1 (514 nm), so interpolation samples rather than averages (documented, acceptable). 687 negative cells in 3 rows (offset, fine per spectra.md). Edge bins are not fills (ratio to neighbour, median 0.995 / 0.999). **Range cropped to 200-1,100 cm-1** while the files run to a median of 1,518 cm-1 (problem 3). **One dropout**: Sphalerite R040136 (785 nm) reads exactly 0 at 458-476 cm-1 between readings of 11,011 and 2,012, giving 19 zero cells in one row. **8 rows** have peak tops clipped at the 16-bit ceiling 65,535 for 2-4 grid points. **Two rows are identical across specimens** (Cordierite R040081-5 and R040082-3 at 0 degrees: different localities, different colours, same 451 values). | **cleaning problem** (crop, dropout, copy); clipping fine with a note | CLEAN-26, CLEAN-11, LEAK-16/19 |
| *dropped:* `laser` (514/532/780/785 nm) | From the file name or header | **yes**: the user chose it | Dropped because "adding it lowered accuracy" and because the case is "the harder case a user faces when the acquisition settings are not recorded" | **question for the curator** | CLEAN-22, USE-6 |
| *dropped:* orientation angle (0/45/90), `depolarized`, oriented/unoriented archive | From the file name | yes, by the measurer | Dropped without comment. 2,463 of 3,794 rows (65%) are oriented-crystal measurements, which a user with an unknown specimen rarely makes | question (with the laser) | CLEAN-22, USE-7 |
| *dropped:* rating archive (excellent/fair/poor/unrated) | RRUFF's quality grade, given after measurement | no (a user's spectrum has no RRUFF grade) | Correctly not a feature | fine | LEAK-10 |
| *dropped:* `n_points`, axis start/end | File artefact (instrument and range) | no meaning for the mineral | Correctly dropped (the record measures 3.97 bits; it identifies the file) | fine | CLEAN-3 |
| *not read:* `IDEAL CHEMISTRY`, `MEASURED CHEMISTRY`, `CELL PARAMETERS` | Formula, microprobe result, XRD cell | no: these come from the identification itself | Correctly left out | fine | LEAK-10 |
| *not read:* `LOCALITY`, `OWNER`, `SOURCE`, `PIN_ID`, `URL`, `STATUS`, `DESCRIPTION` | Specimen provenance and RRUFF's notes | Provenance identifies the specimen; `DESCRIPTION` is written after identification and sometimes names the variety or the label's basis | Correctly left out as features, but `STATUS` and `DESCRIPTION` matter for the target (problem 2) | fine as features | CLEAN-3, LEAK-35 |

Dtypes: every band is a measured intensity typed float64, `species` is an unordered category, and `specimen` is a category used only as the group. No count is typed categorical and no code is typed numeric. No weight column exists, so probe 22 does not apply.

**Problems, ranked by `principles.md`**

1. **P4: one specimen split into four groups, and one spectrum filed under two specimens (LEAK-17 Must, LEAK-19 Should; weak, 8 rows).**
   - Evidence: `specimen` holds 3 keys that are really `R040022` (Natrolite, 6 rows in 4 groups). Separately, the Cordierite spectra `R040081-5` (0 deg) and `R040082-3` (0 deg) are identical on all 451 bands. They are two accessions with different localities and colours (Laramie Range, blue-purple; Madagascar, dark gray), so one file is a copy filed under the wrong specimen.
   - Remedy (mildest): group on the header's `##RRUFFID` or on `str.extract(r"^([A-Z]\d{6})")`. Natrolite keeps 6 specimens and all 75 species stay. Drop both Cordierite copies, because the data cannot say which one is wrong.
2. **P5 / P3: labels the source itself contradicts (CLEAN-11's "source names it as not the task's quantity", USE-5; Should).**
   - Plastic and glass labelled Opal:
     - `X070002`, "Raman spectra matches Polymethyl methacrylate (plexiglas)"
     - `X080018`, "Raman spectra matches polystyrene (plastic)"
     - `X070003`, "Raman spectra that match Libyan desert glass"
     - `R070627`, "probably some polymer filler included"
     - The three plastic/glass specimens are 6 of Opal's 22 rows. Opal keeps 8 specimens without them, so it stays above the floor of five.
   - Group names beside species of the same group:
     - `Tourmaline` (6 specimens, 12 rows; one reads "consistent with dravite", and Dravite is its own class)
     - `Pyrochlore` (5 specimens, 9 rows; 3 are "not yet confirmed", one is "chemistry does not match any IMA approved mineral name")
   - Phase mixtures labelled as one species:
     - Beryl `R060944`, "The Raman signal is a mixture of the two phases" with actinolite, which is another class (10 rows)
     - Microcline `R050193`, "heterogeneous mixture of K and Na feldspar" (27 rows; Albite is another class)
   - Identification that is not independent of the spectrum: 108 rows (63 specimens) have `STATUS` "determined only by Raman spectroscopy" or "not yet confirmed". The time_basis sentence "settled by X-ray diffraction and chemistry before the spectrum is measured" is false for them. Without them 7 species fall below 5 specimens (Clinohumite, Cordierite, Cristobalite, Diamond, Monazite-(Ce), Opal, Pyrochlore).
   - Test of whether those labels are circular: a 1-NN library search on first differences, grouped 3-fold, scores 0.806 on them against 0.876 on the rest. They are not easier, so I see no sign of circularity inflating the score.
   - Remedy: drop the plastic and glass Opal rows with the source's words (6 rows). Put the Tourmaline/Pyrochlore overlap and the two mixtures to the curator: drop them or keep them with a note. Correct the time_basis sentence and give the 108-row share in the notes. Use `STATUS` as a row filter only if the curator wants confirmed labels.
3. **P7: the spectrum is cropped to 200-1,100 cm-1, which removes Diamond's only Raman band (CLEAN-26 Should: "cropping a range is a modelling choice"; strong effect on one class).**
   - Coverage of the kept files: 99.7% reach 1,150 cm-1, 98.8% reach 1,200, 78.4% reach 1,300 and 59.6% reach 1,500. 91.4% start at or below 150. The median file ends at 1,518 cm-1.
   - Diamond: the strongest point lies at 1,331.7-1,338 cm-1 in 47 of 47 Diamond spectra, and all 47 reach 1,340.
   - Experiment on the same 2,236 rows that reach 1,350 cm-1, with the same grouped folds: a 1-NN search identifies Diamond in 0.511 of rows on 200-1,100 against 0.894 on 200-1,350 (raw). On first differences it is 0.574 against 1.000. Overall accuracy barely moves (0.863 / 0.862 raw; 0.904 / 0.913 first differences).
   - Other classes have their strongest point outside the window in a large share of rows: Hematite 68%, Marialite 64%, Corundum 55% and Fluorapatite 47% (above 1,100); Pyrochlore 89% and Chalcocite 70% (below 200).
   - The window trades rows against range:

     | window (cm-1) | rows kept | species with at least 5 specimens |
     |---|---|---|
     | 200-1,100 | 3,794 | 75 |
     | 200-1,200 | 3,748 | 75 |
     | 200-1,300 | 2,975 | 63 |
     | 150-1,100 | 3,469 | 66 |

   - The curation notes justify the window by the diagnostic stretches of carbonates, sulfates, phosphates and silicates, and do not name the classes it blinds.
   - Remedy, for the curator to choose:
     - (a) The cheapest: extend to 200-1,200, which loses 46 rows and no species. It does not save Diamond.
     - (b) The rule's own form: the union grid, with each spectrum missing outside its own range. This is lossless, but the bundle check warns and the processing encodings return missing.
     - (c) Keep the window and add a note naming Diamond, with the numbers above.
4. **P7: a known input left out (CLEAN-22 Must, USE-6; question).**
   - The laser is known to every user. The definition's reasons are not among CLEAN-22's grounds (a leak, an identifier, a copy, the measurement that defines the label):
     - "it lowered accuracy (0.704 against 0.726)" is a model run;
     - "the harder case when the settings are not recorded" does not fit a user, who always knows the laser.
   - The laser also dates the instrument: 514 nm appears only in accessions from 2004-2008 and 532/780 nm from 2007 on. That makes it an era marker as well as a setting.
   - The same holds for orientation and polarisation (65% of rows are oriented-crystal measurements).
   - Remedy: ship `laser_nm` as a number, or record the exclusion as an exception that names the fact setting this case apart.
5. **P7: one inner dropout and clipped peak tops (CLEAN-26 / CLEAN-11, Should; tiny).**
   - Sphalerite R040136 at 785 nm reads exactly 0 for 6 grid bins (458-476 cm-1, 19 zero cells) between readings of 11,011 and 2,012. Its raw file holds 106 zero points across 150-2,383 cm-1. Per spectra.md, an inner fill becomes missing; dropping the one row is the alternative that keeps every spectrum whole.
   - 8 rows hit 65,535 for 2-4 grid points at their main band. That is a real detector ceiling: keep them, with a sentence in the notes.
6. **Files: poor_oriented.zip and the two new excellent_unoriented archives are not accounted for (finding, low effect).**
   - None of the three is read or given a reason in curation_comments, and the loader takes whatever `raw/*.zip` holds.
   - Remedy: name the archives `_load_raw` reads, and add one line on the two duplicate archives. Fetch poor_oriented.zip by hand, check what it holds, and record the reason it is left out.

No post-outcome field, no outcome-driven missingness, no window that ends at the outcome, no value fitted over the whole release and no label carried as a lag was found. The features are one spectrum per row, and nothing else enters `task.X`.

</details>

<details><summary>Second round 2026-12-11: Split audit</summary>

**Split auditor, raman_rruff_mineral_raw (second round, fresh panel, 2026-12-11)**

**Verdict: right with notes.** Grouping on the RRUFF specimen is the right split: the tree reaches `L-FAMILY.item`, which is what the definition names and ships (grouped on `specimen`, `Timeless`, 20 repeats of 3 folds). Four things need fixing or raising. The specimen key splits one specimen into four groups. The time basis gives the wrong reason for not splitting by time, and the record's time facts are wrong. This is the first definition at `L-FAMILY.item`, so a reviewer must see it. The row-weighted score mostly measures the 514 nm oriented spectra.

Sources: the definition on the branch (0afa7f14), the nine raw archives parsed again (headers included), and my own quick models. The probes were still running when I finished:  was empty and only `leak.log` existed (all features 0.906). So no group, hidden-groups or time probe output is used here; I ran the checks they cover myself.

**The tree walk (SPLIT-36)**

| Question | Answer | What it reads |
|---|---|---|
| Collection type | `Expanding Science Catalogue` (record tag) | RRUFF keeps accessioning specimens: 4,171 specimen ids in the raw archives, accession years 2004 to 2026 |
| [CAT.next-items] | **no**: items like those it contains | The use case is a new specimen of a species the library already holds, and the definition says a species outside the library is untested. RRUFF's aim is a reference standard for identification. The catalogue's next entries are not what the user meets. → Family-key step |
| [FAMILY.key] | **no** | The only family is the mineral group or element set. That is the label itself: `IDEAL CHEMISTRY` carries 7.31 of the label's 7.38 bits. Locality and donor can be computed from the headers, but they are not a unit the user meets new, and measured they carry nothing (table below). This goes to SPLIT-37 step 6 (disclose, do not group) |
| [FAMILY.repeats] | **yes** | 605 true specimens with 1 to 27 spectra each (median 2): several lasers, orientation series, re-measurements |
| Enough-groups check | **yes** | 605 specimens, at least 5 per class. Every class appears in every test fold of all 60 splits |
| Leaf | **`L-FAMILY.item`**, Grouped · `Timeless` (the item) | Matches `split_leaf`, the grouping and the shipped tag |

Raise with the curator:

* **First definition at this leaf.** On main, `L-FAMILY.item` says "No v0.2 definition reaches it yet". The branch lists this dataset as its only example, so a reviewer should see it (SPLIT-36).
- **[CAT.next-items] decides the split.** If a reviewer reads "no scope stated" or "the library's next specimens" as **yes**, the walk goes on:
  - [CAT.entry-date] yes: the year is in the id, e.g. R05xxxx is 2005.
  - [CAT.arrival] partly yes. A forward split leaves fewer close training neighbours than a random draw (table below). Arrival also changed how features are recorded: 514 nm oriented series exist only up to 2007-08, and later specimens have one 532 nm and one 780 nm spectrum.
  - [CAT.windows] yes. Three windows (2007 / 2008-2010 / 2011+) hold 55, 80 and 98 specimens and train on 85.5%, 90.8% and 95.1% of rows.
  - [CAT.small]: the agent answers no, which would lead to `L-CAT.entry-date`.

  I answer **no** at [CAT.next-items], because the user meets new specimens of known species, not the catalogue's future intake. The answer should be the reviewer's, though, because the other reading is not absurd.

**Problems, ranked**

1. **P4, SPLIT-24 (Must), small effect: the group key splits one specimen, and one exact copy crosses specimens.**
   - Cutting at the first `-` or `_` misses names without a separator. `R040022laserparalleltofiberaxes`, `R040022perptofiberaxes,paralleltofibers` and `R040022perptofiberaxes,perptofibers` are three groups of their own, besides `R040022`. All carry header `##RRUFFID=R040022` (Natrolite).
   - Its 6 rows sit in 4 groups. In 50 of 50 folds that test any of them, others of the same crystal are in training.
   - The fix changes the counts: 608 specimens become 605, and Natrolite goes from 9 to 6 specimens. It stays above the threshold, so the 75 classes are unchanged.
   - Separately, `R040081-5` and `R040082-3` (Cordierite, 514 nm) are the same spectrum to 6 decimals (LEAK-19).
   - Mildest remedy:
     - Key on `rruff_id.str.extract(r"^([A-Z]\d{6})")`, or on the header's `##RRUFFID`.
     - Drop one of the two Cordierite copies.
     - Correct the 608 in the task summary, the grouping text and the curation notes.

2. **P4, SPLIT-32 / SPLIT-37 (Should): the time basis has the wrong reason, and the record's time facts are wrong.**
   - The record says `Samples: No Time Dimension` and `collection_period: Unknown`. But the accession number encodes the year the specimen entered the catalogue (kept rows 2004-2023, raw catalogue 2004-2026), and the definition itself says "an arrival order does exist". By SPLIT-32 that makes the facts `Samples: Over Time` and `Time: Dated`, with the collection period about 2004-2026: "A catalogue that a parent source dates is `Samples: Over Time` with `Time: Dated` even where the date turns out to carry nothing".
   - The time basis keeps the specimen split because the years are lopsided ("a cut at 2007 leaves 550 rows (14%)"). That is not a reason the tree accepts. The windows check passes: three windows of at least 55 specimens each, and training never under 85%.
   - The real reason is [CAT.next-items] = no, and the line should say so. For a dated catalogue SPLIT-32 also asks the line to give the forward split's share against a random draw's: forward 0.436, random 0.612 (0.522 on the same lasers).
   - It also says the species is "settled by X-ray diffraction and chemistry before the spectrum is measured". By the `##STATUS` header that is not so for 49 specimens (80 rows), labelled "determined only by Raman spectroscopy", and 14 specimens (28 rows), "not yet confirmed". That is 2.8% of rows.
   - Mildest remedy:
     - Rewrite the `Time basis:` text: cite [CAT.next-items], give the forward-versus-random shares, and note the 514 nm era as a change in how features are recorded (step 4a).
     - Correct the record's `Samples`, `Time` and `collection_period`.
     - Pass the Raman-only and unconfirmed labels to the leak/target auditor. A filter of these 63 specimens is the mild option.

3. **P4, note (what the test set stands for): the row-weighted score is driven by the 514 nm oriented campaign.**
   - 109 of 605 specimens hold half the rows, and 68.5% of rows sit in specimens with 10 or more spectra.
   - 514 nm is 70% of rows (2,644 of 3,794). RRUFF used it only from 2004 to 2008, and it is the easiest laser.
   - The use case is one unknown specimen, today usually measured at 532 or 785 nm.
   - This is not a split error: each spectrum is one prediction, as the definition says. It belongs to the metric auditor (a per-specimen weight), or it gets a note.

   LR log loss on the shipped folds, by row and by laser:

   | Shipped folds (3 repeats) | all rows | weighted 1/rows per specimen | 514 nm | 532 nm | 780 nm | 785 nm |
   |---|---|---|---|---|---|---|
   | LR log loss, mean (min-max) | 0.444 (0.299-0.565) | 0.615 (0.420-0.739) | 0.364 | 0.505 | 0.749 | 0.738 |

4. **P3/P4, note: the untested transfer is named inexactly.**
   - The time basis says what stays untested is "an instrument or operator shared across specimens, which no column records". But the laser wavelength is recorded, in the file name and in `##RAMAN WAVELENGTH`, and at RRUFF it stands for the instrument.
   - What the use case leaves untested is the user's own spectrometer.
   - Measured, 1-NN on first-derivative spectra with specimens held out drops when the test laser is absent from training:
     - 532 nm: 0.886 → 0.846
     - 780 nm: 0.832 → 0.782
     - 514 nm: 0.879 → 0.831
   - The user also knows their own laser at prediction time, so "nothing records the laser" in `known` is inexact. That is for the leak/feature auditor; the split stays.

**Checks that hold**

- **Regime.**
  - A new specimen, cold start, one prediction per spectrum, context `none`: right.
  - Grouping is needed. The orientation and laser series of one crystal are near copies: within one specimen, the median correlation with its nearest other spectrum is 0.985.
  - An IID split overstates the score:

| Quick models (3x3 each) | 1-NN raw | 1-NN derivative | LR log loss | LR accuracy |
|---|---|---|---|---|
| Shipped, by specimen | 0.837 | 0.897 | 0.444 | 0.897 |
| IID rows | 0.921 | 0.956 | 0.222 | 0.955 |
| Species × locality (unknown and synthetic left per specimen) | 0.816 | 0.879 | 0.529 | 0.876 |
| Species × donor | 0.761 | 0.831 | 1.566* | 0.817 |

  \* The donor grouping leaves 2.7% of test rows with their class absent from training. On the covered rows, 1-NN reaches 0.853, against 0.860 for specimen folds drawn with the same seeds. That is no real drop.

- **Hidden groups across specimens (LEAK-42, LEAK-43).**
  - Is the link above chance? Barely. The nearest same-species spectrum of another specimen shares the donor 0.168 of the time (chance 0.156) and a known locality 0.024 (chance 0.017).
  - Does the label travel with the link? No: the scores above show no drop under either grouping.
  - Is there an order? Not tested; it is moot once the link is at chance.
  - Verdict: no hidden group. Locality and donor are disclosures under SPLIT-37 step 6, not keys.
  - Near copies: 71 rows have a spectrum of another specimen at raw correlation ≥ 0.999. They are mostly fluorescence-dominated spectra across different species (Microcline/Fluorapatite, Diamond/Grossular), not shared measurements. One is an exact copy (problem 1).
  - No later record carries an earlier label forward (LEAK-44): each specimen has one label, set by its accession.
- **Folds (SPLIT-33).**
  - About 405 training specimens, under 500, gives 20 repeats × 3 folds. That is what ships.
  - Each test fold holds 202-203 specimens and 1,098-1,425 rows. The training share is 62-71%.
  - All 75 classes appear in every test fold, all with training rows. Specimen overlap between train and test is 0 by the key; only R040022 crosses, by problem 1.
  - The thinnest class is scored on 1 row in some folds. 14-27 classes per fold hold fewer than 5 rows; that is already accepted under TP-8.
  - Andrej's CC of 2026-12-04 still says "3 repeats of 3 folds". It is stale: the definition now ships 20.
- **Temporal checks** (the floor, the windows, the horizon, the gap, the newest period): not applicable, since the split is not temporal. The forward measurements above stand in for the time probe, which had not run yet.

Forward split by accession year (train on specimens accessioned before the window) against random specimen draws of the same size. "Close" means a same-species training spectrum with derivative correlation ≥ 0.9:

| Test | Train share | Test specimens | Test rows with class in training | Close share, forward | Close share, random (532/780 rows only) | 1-NN forward | 1-NN random (532/780) | LR log loss forward | LR log loss random (532/780) |
|---|---|---|---|---|---|---|---|---|---|
| 2007+ | 85.5% | 233 | 89.5% | 0.436 | 0.612 (0.522) | 0.682 | 0.846 | 4.688 | 0.720 |
| 2007 | 85.5% | 55 | 79.0% | 0.420 | 0.614 (0.532) | 0.605 | 0.854 | 8.178 | 1.017 |
| 2008-2010 | 90.8% | 80 | 100% | 0.626 | 0.643 (0.553) | 0.859 | 0.847 | 0.616 | 0.755 |
| 2011+ | 95.1% | 98 | 94.7% | 0.353 | 0.646 (0.575) | 0.684 | 0.893 | 3.010 | 0.574 |

The drop is concentrated in two species first accessioned late: Fayalite (2007 and 2010) and Alluaudite (2014 and 2016). The use case puts a species the library does not hold out of scope, so this supports [CAT.next-items] = no rather than a temporal split. The numbers belong in the time basis line.

**For the curator**

- Fix the key (`^[A-Z]\d{6}`) and drop the Cordierite copy. This is a re-split of 7 rows.
- Rewrite the time basis and the record's collection facts (`Samples: Over Time`, `Time: Dated`, about 2004-2026).
- Confirm [CAT.next-items] = no, and confirm the first use of `L-FAMILY.item`.
- Decide whether the 514 nm row weight needs a per-specimen weight or only a note (metric auditor).
- Raman-only and unconfirmed labels: 63 specimens, 108 rows (leak/target auditor).

</details>

<details><summary>Second round 2026-12-11: Domain practitioner</summary>

**Use-case reviewer (fresh panel, phase A): `raman_rruff_mineral_raw`**

I read `dataset.py`, the README and the record's front matter and `## Comments`. I did not read `## Review` or `decisions.md`. I rebuilt the shipped frame from the nine raw archives in the branch's warehouse, keeping the archive, laser and orientation fields that the definition drops. It reproduces the shipped shape exactly: 3,794 rows, 608 specimens, 75 species.

**Fit: approximate, not the declared direct.** The written use case is a mineralogist identifying an unknown with their own spectrometer against the RRUFF library. Here, though, every test spectrum comes from RRUFF's own few instruments, and 65% of the rows are oriented single-crystal measurements that no user takes of an unknown. The label set is also closed: 75 common species, so the model always names one of them. USE-8 says a closed set makes a fit approximate (sarcoma), as does a stand-in with a known gap. USE-9 offers one way to call it direct: the actor becomes a lab identifying new acquisitions on the same instruments as its in-house library. That is a real practice, but the weighed factor "a use case rephrased only to excuse a gap" counts against adopting it just for this.

**As the actor (a mineralogist or gemmologist with a Raman spectrometer and an unknown grain or stone)**

1. **Inputs at the moment of prediction.**
   - **I always have the spectrum:** yes.
   - **I always know my laser wavelength.** The definition says "Nothing records the instrument, the laser or the operator" (`known`). That is wrong from my side, though dropping the laser is defensible here. In this data the laser stands for the RRUFF instrument and protocol, not for mine: 2,644 of 3,794 rows are at 514 nm, and 1,598 of the 1,600 excellent-oriented rows are at 514 nm. The record measured a lower accuracy with it (0.704 against 0.726). This gap is minor.
   - **I would always have more spectral range than the window.**
     - Diamond's only first-order band, at about 1,333 cm-1, is outside 200 to 1,100 cm-1 for all 48 of its spectra (median strongest band 1,333.2 cm-1).
     - Without it, a grouped-CV logistic regression gets Diamond right on 0.30 of its 47 rows and mostly calls it Fluorapatite (16 rows), with precision 0.54. A gemmologist reads diamond off that one line.
     - Pyrochlore (median band 145 cm-1) and Chalcocite (183 cm-1) also lose their strongest band below 200 cm-1.
     - Overall, 93.8% of the kept spectra have their strongest band inside the window.
     - The cut is forced by RRUFF's instruments, not chosen carelessly. Spectra reaching 1,340 cm-1 are 65.8% of the rows and keep only 27 species with five or more specimens. Spectra starting at 150 cm-1 or lower are 91.4%; reaching 1,200 cm-1, 98.8%.
   - **Nothing I would not have is in the inputs.** Header chemistry and locality are correctly left out.

2. **The target.** The species name is what I report, and I want a ranked list of candidates with confidence, so a probability is the right output.
   - The label set mixes levels. "Tourmaline" (12 rows) is a group name, yet Elbaite and Dravite, two of its species, are separate classes. "Pyrochlore" is also a group name since the 2010 nomenclature. This is a small label-overlap question for the curator; I did not test it.
   - The garnets (Almandine, Pyrope, Spessartine, Grossular, Andradite) are solid solutions labelled by their dominant end-member. That is real, and it is what I face too.

3. **Row against decision, and the test data.** I decide once per specimen, but the dataset counts each spectrum.
   - Rows per specimen run from 1 to 27 (median 2). The top 20% of specimens hold 53.8% of the rows and the top 50% hold 85.0%. Axinite-(Fe) is 6 specimens but 157 rows: 4.1% of the score by row against 1.0% by specimen.
   - The repeats come from RRUFF's protocol: four lasers, crystal orientations, depolarized runs. 2,463 rows (65%) are in the oriented archives. A user facing an unknown does not orient it.
   - Holding out whole specimens is the right test of "a specimen the library has not seen". It does not test a spectrum from another instrument, which the definition itself lists as untested.

4. **Would I use it?** Yes, as a screen before XRD or microprobe confirmation, if it beats correlation search. The field's baseline is about 82 to 85% top-1 for nearest-neighbour and weighted-neighbour search on a RRUFF subset (Carey et al., as cited by Liu et al. 2017).
   - On these folds my plain correlation search on baseline-corrected spectra gets 0.875 top-1 and 0.969 top-5 by row, and 0.831 and 0.931 by specimen. A PCA plus logistic regression gets 0.877 and 0.972 by row.
   - I would trust a model that is calibrated and says "not in the library".
   - I would distrust one evaluated only on the library's own instruments. Raw counts carry each instrument's fluorescence and response, so the same-instrument test flatters exactly the raw-spectrum signal this dataset is about.

5. **Metric: partly.** `log_loss` is a strictly proper rule over a ranked candidate list, so the kind of score is right (MET-1, MET-8). MET-6 and MET-7 do not apply: no source fixes a threshold, k or costs. The unit is wrong: MET-17 applies as written. The specimen is a unit the actor decides on once, and its further rows are repeats the source's protocol made. The score should count each specimen once (`unit_weight` on `specimen`, rows weighed 1/n, as in superconductivity and dementia_prediction). It moves the numbers (3 models, 3 grouped folds x 2 repeats):

| model | log loss by row | log loss by specimen | unoriented rows, by row | unoriented rows, by specimen | top-1 row / specimen |
|---|---|---|---|---|---|
| logistic regression (PCA 100, baseline-corrected) | 0.493 | 0.738 | 0.737 | 0.885 | 0.877 / 0.838 |
| correlation search, baseline-corrected | 0.831 | 1.591 | 1.564 | 2.060 | 0.875 / 0.831 |
| correlation search, raw | 1.223 | 1.654 | 1.733 | 1.971 | 0.815 / 0.776 |

   - By row, the two correlation searches are 0.39 apart. By specimen the gap shrinks to 0.06, and on the unoriented rows by specimen their order flips.
   - The metric I would choose is `log_loss` weighted one vote per specimen. The field reads top-1 and top-5 accuracy (Liu et al. 2017; Sci. Rep. 2022, which reports top-1 and top-5 on RRUFF). Top-5 is what I act on, but no source fixes k, so it is a readout and not the declared metric (MET-6, MET-10).

**Gaps between the dataset and the real decision, largest first**

1. **The test spectra come from the library's own instruments, not the user's.** This is untested and not named in `fit_reason`. It is the main reason the fit is approximate.
2. **The score counts spectra, not specimens.** Oriented single crystals measured up to 27 times dominate the score (MET-17). Unoriented spectra, the kind a user takes, score worse: logistic-regression log loss 0.737 against 0.493 over all rows.
3. **The label set is closed: 75 of 2,487 species, with no "not in library" outcome.** The USE-8 sarcoma case calls that approximate. The selection is partly shared with a gemmologist's setting (common gem species), much less with a mineralogist's.
4. **The 200 to 1,100 cm-1 window removes the diagnostic band of Diamond** (0 of 48 spectra keep their strongest band; class top-1 0.30). It also removes the low bands of Pyrochlore and Chalcocite and the OH stretches of the hydrous species.
5. **The laser is dropped although the user always knows theirs.** This is minor and defensible because the laser stands in for the RRUFF instrument (USE-6 weighed against that).
6. **Group-level labels sit next to their species:** Tourmaline beside Elbaite and Dravite, and Pyrochlore.

**What a domain expert would change**
- Set `fit="approximate"`, with `fit_reason` naming the same-instrument test, the closed set of 75 species, and the oriented-crystal repeats.
- Score one vote per specimen through a `unit_weight` scoring column (MET-17), and say in the notes how far it moves the ranking.
- Either drop Diamond, or say in the notes that its only band lies outside the window, so it is hard by construction. Weigh moving the low end of the window to 150 cm-1 (91.4% of the rows keep coverage).
- Merge "Tourmaline" with its species, or drop it, or record why the source's group label stays.
- Optionally, consider scoring only the unoriented test spectra, the spectra a user would take. I note this as a possibility; I did not measure it beyond the table above.
- Side note, not use-case related: a Comments entry (2026-12-04) and the 2026-12-04 assessment speak of "3 repeats of 3 folds", while the README ships 20 x 3 (SPLIT-33). The record text looks stale.

**Sources**
- Rules used: `use_case.md` (USE-1, USE-6, USE-8, USE-9 and the weighed factors) and `metrics.md` (MET-1, MET-6, MET-7, MET-8, MET-10, MET-17).
- Lafuente et al. 2015 (https://doi.org/10.1515/9783110417104-003). I did not open rruff.info this session; the definition records it as answering automated requests with HTTP 403.
- [Liu et al. 2017, Analyst, arXiv 1708.09022](https://arxiv.org/pdf/1708.09022): cites Carey et al., weighted-neighbour 84.8% and k=1 82.1% on a RRUFF subset. I relied on a search summary of this paper, not its full text.
- [Sci. Rep. 2022, s41598-022-26343-3](https://www.nature.com/articles/s41598-022-26343-3): top-1 and top-5 accuracy reported on RRUFF, also from a search summary.
- [RSC Adv. 2022, d1ra08804a](https://pubs.rsc.org/en/content/articlepdf/2022/ra/d1ra08804a): transfer between databases, not instruments.
- [arXiv 2601.16107](https://arxiv.org/html/2601.16107): small experimental datasets raise questions about real-world deployment.
- I found no study that measures the accuracy drop on a different spectrometer, so gap 1 rests on how raw counts are formed, not on a measured number.

</details>

<details><summary>Second round 2026-12-11: Blind review</summary>

**Verdict:** I would include this dataset with changes. It is a real mineral-identification task with strong but not trivial signal and an honest split by specimen, but the 200–1100 cm⁻¹ window cuts out Diamond's only Raman band, two classes are group names that overlap other classes, and the unnormalised raw intensities mostly measure how a model copes with instrument gain rather than mineral identity.

**What the task is.** A mineralogist, gemmologist or planetary-science team takes a Raman spectrum of an unknown grain and wants the mineral species. Today this is done by matching against libraries like RRUFF. It is a real use, and every feature (the spectrum) is known when the prediction is made. The data has 3,794 spectra from 608 RRUFF specimens across 75 species. The features are 451 float intensities on a 2 cm⁻¹ grid from 200 to 1100 cm⁻¹, there are no missing values, and `specimen` is the group column. Each specimen maps to exactly one species, and every species has at least 5 specimens (median 7), so 3-fold grouped CV is feasible.

**Measured results** (StratifiedGroupKFold by specimen, 3 folds, seed 0; one random-split fold for contrast; LightGBM 300 trees, 15 leaves, colsample 0.3):

| split | features | model | accuracy | macro-F1 |
|---|---|---|---|---|
| grouped | raw | majority | 0.007 | 0.000 |
| grouped | raw | 1-NN cosine | 0.771 | 0.670 |
| grouped | raw | LightGBM | 0.545 | 0.371 |
| grouped | per-row min-max | 1-NN cosine | 0.795 | 0.702 |
| grouped | per-row min-max | LightGBM | 0.741 | 0.600 |
| random (1 fold) | raw | 1-NN cosine | 0.899 | 0.835 |
| random (1 fold) | per-row min-max | 1-NN cosine | 0.908 | 0.854 |
| random (1 fold) | per-row min-max | LightGBM | 0.894 | 0.798 |

There is plenty of signal, it is not saturated, and the grouped split matters: a random split inflates scores by about 10 points because spectra from the same specimen leak across folds. The grouped regime is the right one.

**Concerns, most serious first**

1. **The spectral window removes Diamond's only peak.** Diamond's first-order Raman line is a single band at about 1332 cm⁻¹, which is outside the 200–1100 window.
   - Evidence: 1-NN accuracy on Diamond (47 rows, 14 specimens) is 0.17. Its spectra get predicted as Fluorapatite 11 times, Spinel 6 and Cristobalite 5. The mean normalised Diamond profile peaks at the window edge (1088 cm⁻¹), not at a Raman band.
   - What the model can learn for this class is fluorescence or background, not mineral identity.
   - Change: drop Diamond, or widen the window (for example up to 1400 cm⁻¹, keeping only spectra that cover it). Then check whether other classes with main bands above 1100 were kept for the wrong reasons.

2. **Raw intensities span five orders of magnitude and drift with acquisition era.**
   - Evidence: the per-spectrum maximum ranges from 16 to 2.9 million (median 45,700). The median maximum drops from about 50,000 for R04–R06 specimens to under 1,000 for R12–R14. 3 rows contain negative values and 26 rows have a maximum below 100.
   - Effect on tree models: per-spectrum min-max scaling, which uses only that row's values and so cannot leak, lifts LightGBM from 0.545 to 0.741 accuracy. 1-NN cosine barely changes (0.771 to 0.795).
   - Scale alone predicts species at 0.097 accuracy (random forest on log max, log min and mean/max; majority class is 0.047), so there is a small shortcut from scale.
   - As prepared, the benchmark largely rewards scale-invariant models. No Raman practitioner would feed unnormalised counts to a classifier.
   - Change: apply per-spectrum normalisation (min-max or area) in preparation. Alternatively, state clearly that the "raw" variant tests robustness to gain and baseline, and pair it with a normalised one.

3. **Overlapping or group-level labels.**
   - "Tourmaline" (12 rows, 6 specimens) is a supergroup name, and it sits alongside Elbaite and Dravite, which are tourmaline species. Its 1-NN predictions split Tourmaline 6, Elbaite 2, Dravite 2, Beryl 2.
   - "Pyrochlore" (9 rows) is a supergroup name next to Fluorcalciomicrolite, which belongs to it; 4 of its 9 rows are predicted as Fluorcalciomicrolite.
   - These are label ambiguity, not a hard prediction problem.
   - Change: drop both group-name classes, or merge each into its group. Solid-solution pairs (Actinolite/Tremolite, the garnets, Microcline/Orthoclase) are legitimately hard and can stay.

4. **A few specimens with many oriented spectra dominate the row count.**
   - Evidence: spectra per specimen range from 1 to 27 (median 2). 176 specimens (29%) contribute 2,599 rows (68%); these are most likely RRUFF oriented-crystal series.
   - Row-level metrics overweight these specimens. 1-NN row accuracy is 0.795 against 0.752 when averaged per specimen; accuracy is 0.83 on the big specimens and 0.72 on the rest.
   - Change: weight rows by 1/(spectra per specimen) or cap spectra per specimen. `task.md` names no weight column, so as it stands the score is row-weighted.

5. **One exact duplicate spectrum across groups.**
   - Rows 3384 (R040081) and 3729 (R040082) are identical in all 451 features (max absolute difference 0). Both are Cordierite.
   - It is most likely one file filed under two specimen IDs. It can leak across grouped folds, though only a single pair.
   - Change: drop one of the two rows, or merge the two specimen IDs.

6. **Smaller points.**
   - `specimen` is a category column. The harness must exclude it from the features; it is useless under grouped CV but should not be offered to models.
   - Laser wavelength (532 vs 780/785 nm) is not a column. It would be known at prediction time and drives the fluorescence background. Adding it would be legitimate, but leaving it out is acceptable.
   - Chalcocite (weak Raman scatterer) scores 0.0 with 1-NN, and Hematite 0.53. These may be genuinely low-signal spectra rather than errors.

**Relation to the public source.** RamanBench (arXiv 2605.02003) lists "RRUFF Minerals (Raw)" with 79 classes, 1,162 spectra and range 303–853 cm⁻¹, with classes under 9 spectra removed. It evaluates on "fixed 80/20 train/test splits over 3 different seeds" and does not mention grouping by specimen. Its best macro-F1 is 0.953 (Arsenal), which is consistent with the inflation I see under random splits. This table is a different preparation (3,794 rows, 75 classes, 200–1100 cm⁻¹, grouped by specimen), so it is not a copy of the RamanBench file. The grouped split is an improvement over the paper.

**What I could not check**
- I could not reach rruff.info or rruff.net: WebFetch got 403 and curl was blocked. So I could not confirm:
  - whether all rows are raw rather than processed spectra;
  - laser wavelength and orientation per spectrum;
  - the R040081/R040082 duplicate, against the source;
  - how the 75 species and the 200–1100 window were chosen;
  - whether spectra were interpolated or cropped from a wider range.
- I did not read the Lafuente et al. 2015 chapter (DOI 10.1515/9783110417104-003) in full.
- I ran 1 seed of 3 grouped folds, not the full 20×3 protocol, and did no tuning. The absolute numbers are indicative only.

I opened no files outside the clean room.

Sources:
- [RamanBench, arXiv 2605.02003](https://arxiv.org/abs/2605.02003) and [HTML full text](https://arxiv.org/html/2605.02003)
- [RRUFF about Raman](https://rruff.info/about/about_raman.php)
- [RRUFF about project](https://rruff.info/about/about_general.php)
- [Prawer & Nemanich, Raman of diamond (1332 cm⁻¹ line)](https://nemanich.physics.asu.edu/sites/default/files/2021-12/rsta.2004.1451.pdf)
- [arXiv 1608.07375 (single sharp diamond peak at 1332 cm⁻¹)](https://arxiv.org/pdf/1608.07375)
- [k-dense RRUFF classifier page (specimen-grouped split, raw-only)](https://www.k-dense.ai/use-cases/rruff-raman-mineral-classifier)
- [arXiv 2509.25964 (RRUFF split inconsistency in prior work)](https://arxiv.org/pdf/2509.25964)

</details>

<details><summary>Second round 2026-12-11: Task gamer</summary>

The task can barely be gamed: the best exploit I found lowers log loss by 0.017 (about 5%) against a strong honest model, and most of that comes from pooling predictions across test rows. I found no leak in the features or the labels.

The 60-split LightGBM baseline has now finished. All exploits are measured against a better honest model that I scored on all 60 splits. That model compares each spectrum's shape with the training library: baseline removal, first derivative, then a softmax over the highest correlation per class. Lower log loss is better.

| Model (honest) | Splits | Log loss |
|---|---|---|
| Class prior | 6 | 4.189 |
| Untuned LightGBM on the raw features | 60 | 2.4135 (range 2.026–3.062); 2.569 on the first 6 |
| LightGBM plus a column of random numbers (noise reference) | 6 | 2.552, a gain of 0.017 that is pure noise |
| Library match on spectrum shape | 60 | **0.3728** (range 0.262–0.497) |

All gains below are against the 0.3728 model on the same 60 splits.

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | All of #2, #3 and #4 combined | 0.3728 | 0.3557 | 0.017 (−0.004 to 0.042; better on 92% of splits) | No | As for #2 and #4 |
| 2 | Self-training: confidently predicted test rows join the reference library | 0.3728 | 0.3604 | 0.012 (−0.013 to 0.038) | No: it uses other test spectra, and the task allows no context from other rows | Score one row at a time; with this split it cannot be stopped |
| 3 | Pool log-probabilities over test rows with a similar spectrum (correlation > 0.9, similar intensity) | 0.3728 | 0.3676 | 0.005 (−0.003 to 0.012) | No: same reason as #2 | Same as #2 |
| 4 | Fingerprint of the original wavenumber grid, read from the exact fractions left by interpolation | 0.3728 | 0.3687 | 0.004 (−0.001 to 0.011); shuffled fingerprint gives 0.0004 to 0.0010 | No: it tracks the database's measurement batch, not the mineral | Round the resampled intensities (to 0.1 count, or 4 significant digits), or smooth before resampling |

I found no flaw that hurts an honest model. Dropping the 39 specimens whose ID starts with X from training made the score worse: 0.3924, a change of −0.020.

**#2 and #3, test-set context.** Most specimens have several spectra, and when a specimen falls in a test fold all of them do. If I pool predictions over the true specimen, which an honest model cannot do, the loss falls to 0.2620, a gain of 0.111. That is the most anyone could get this way. Without the specimen column, test rows can only be linked by how alike their spectra look, which recovers about a tenth of that.

I also trained a pair model to rebuild the specimens inside the test set (6 splits). It got 73% precision and 47% recall at finding pairs from the same specimen, but 9% of the pairs it kept were different species. The score went from 0.3623 to 0.3660 (thr=0.8), and to 0.4235 at a looser threshold. It does not pay.

**#4, grid fingerprint.** Each spectrum was linearly interpolated onto a 2 cm⁻¹ grid from 200 to 1100 and was not rounded. So about 66% of the values are exact small fractions whose denominators come from the raw file's wavenumber spacing. For example, the Corundum specimen R040096 and the Beryl specimen R060942 share the denominators 47, 1220, 407, 244, …

Pairs of different specimens that share this fingerprint (similarity > 0.3) are the same species 3.8% of the time against 1.6% overall. They also share a specimen ID year 49% of the time against 26%. So the fingerprint stands for a measurement session, in which RRUFF often measured one species several times. Alone it brings the loss from 4.19 (class prior) to 4.10. The gain is real but small.

**Small issues I counted but did not score:**
- One specimen, R040022 (Natrolite), is split into 4 groups by orientation suffixes in its ID, for example `R040022laserparalleltofiberaxes`. One physical specimen can therefore sit in training and test at the same time. It is 4 rows, so the effect is negligible. Fix: group on the first 7 characters of the ID.
- One exact duplicate spectrum sits under two specimen IDs, with the same species.

**Attacks that found nothing:**
- **Row order:** the next row has the same species 2.16% of the time against 2.07% expected; position against class gives r = 0.002. Neighbouring rows are the same specimen 0.5% of the time.
- **Missing values, edge fill, transforms:** there are no NaNs and no constant runs at either end of a spectrum. The values are raw counts, not scaled over the whole table.
- **Format-only features** (intensity scale, number of integer and negative cells, denominator statistics):
  - With a regularised LightGBM blended with the prior they reach 3.95 against the prior's 4.19, mostly from intensity scale.
  - Added to the library-match model they make it worse: 0.370 to 0.94 against 0.362 on 6 splits.
  - Added to LightGBM they give 2.548 against 2.569 for the baseline on the same 6 splits. That 0.021 is barely above the random column's 0.017, so it is noise.
  - Raw intensity is something a deployed instrument has, so I count it as signal, not an exploit.
- **Negative values:** only 3 rows have any, so there is no signal.
- **Train-against-test classifier:** AUC 0.39–0.42 on 3 splits. It falls below 0.5 because of the grouped cross-validation, and shows no shift between train and test.
- **Nearest training row from another specimen:** it has the same species 85% of the time. This is the reference-library match a deployed system does anyway, so it is signal.

**What I could not check:**
- **Looking rows up in RRUFF:** this should work in principle, since RRUFF publishes per-specimen raw files, but its bulk download page did not list files to a script, so I did not try.
- **The published dataset:** RamanBench's "RRUFF Minerals (Raw)" has 1,162 spectra, 79 classes and covers 303–853 cm⁻¹. The kit has 3,794 rows, 75 classes and covers 200–1100 cm⁻¹, so it was rebuilt from RRUFF directly. The one artefact that rebuild left is the unrounded interpolation (#4).
- **Laser and orientation metadata:** these are not in the kit, so I could not test whether the within-specimen spread comes from laser wavelength.

Sources:
- [RamanBench (arXiv 2605.02003, HTML)](https://arxiv.org/html/2605.02003v4)
- [RRUFF](https://rruff.info/)
- [RRUFF Raman classification report (k-dense)](https://www.k-dense.ai/examples/session_20260712_030610_74ab4494eea8/writing_outputs/final/RRUFF_Raman_Classification_Report.pdf)

</details>

<details><summary>Second round 2026-12-11: Precedents</summary>

**Precedent check, second round, fresh panel phase A: `raman_rruff_mineral_raw` (precedent-checker, 2026-12-11)**

I checked today's definition against the precedents and the decision register. As the brief asked, I did not read the record's `## Review` or the round's decision list. The definition's choices are in its `dataset.py`. My measurements ran on the archives Lennart downloaded and on the participant kit's frame and splits.

**Summary**

- **Seven choices are consistent:** the raw files, the ratings kept, the class floor, the header fields, the split, the fallback metric, the accepted warning and the licence.
- **Five choices depart.** Four have no stated fact that sets them apart, or sit opposite a precedent:
  - the label-status flag is never weighed (the SDSS precedent);
  - the fit is `direct` on a closed set of 75 of 2,487 species (the sarcoma precedent);
  - the laser is dropped, two days after `raman_adenine_interlaboratory` kept it (same curator);
  - log loss counts per row although specimens hold 1 to 27 spectra (MET-17).
- **The fifth, the 200 to 1,100 cm-1 crop, has a stated reason**, but it is not filed as a CLEAN-26 exception and the reason fails for one class: Diamond's only band, 1,332 cm-1, lies outside the window.
- **Register flags 2, 53 and 72 are not real pairs.** The facts differ, as said under each decision below.

**Verdict per decision**

| # | Decision | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Raw files only; RRUFF's processed copies and the LR broad scans out | consistent | uniqueness (one copy, PROV); near-duplicate copies dropped (LEAK-19) |
| 2 | All spectrum quality ratings kept, poor included | consistent; the notes give no reason | `sdss_dr17_star_galaxy_quasar_1m` (2026-11-25, Andrej) and `nhanes_dxa_body_fat` (2026-11-25, Andrej; 2026-11-29, Lennart) dropped flags on the **label**. RRUFF's rating is on the **input**, which sets this case apart. |
| 3 | Labels RRUFF marks "not yet confirmed" or "determined only by Raman spectroscopy" kept | **departs without a reason** (prompt A) | `sdss_dr17_star_galaxy_quasar_1m` (2026-11-25, Andrej; the USE-5 case row) |
| 4 | Class floor of 5 specimens: 75 species, thin classes accepted | consistent with TP-8; TP-7 not cited | mic, forensic_glass_identification, ljubljana_primary_tumor, sarcoma, micro_mass (2026-10-12, Lennart) |
| 5 | Fit `direct` on 75 of 2,487 species | **departs without a reason** (prompt B) | sarcoma (2026-10-21, Lennart); ljubljana_primary_tumor and superconductivity (2026-10-27, Lennart) |
| 6 | Header fields (`IDEAL CHEMISTRY`, `LOCALITY` and the rest) not features | consistent | the label restated, or ids of the specimen |
| 7 | Laser dropped | **departs from a sibling decided the other way** (prompt C) | `raman_adenine_interlaboratory` (2026-12-01, Andrej, laser kept); `open_soil_spectral_library` (2026-11-05, Lennart, known inputs left out by choice of actor, with evidence) |
| 8 | Spectrum cut to 200-1,100 cm-1 and interpolated onto a 2 cm-1 grid | **departs with a stated reason; no exception recorded, and the reason fails for Diamond** (prompt D) | open_soil_spectral_library (whole published range kept); raman_adenine and raman_ecoli (the source's own grid) |
| 9 | Split: L-FAMILY.item, `Timeless`, grouped by specimen, 20 x 3 | consistent; one note to add | SPLIT-37 step 2; SPLIT-33; the only definition on this leaf |
| 10 | Metric: `log_loss` fallback | fallback consistent; the per-row count **departs from MET-17 without a reason** (prompt E) | fallback: ljubljana_breast_cancer, gallstone_disease (2026-10-21, Lennart). MET-17: pancreatic_cancer_mouse_detection, dementia_prediction (2026-11-08, Lennart); micro_mass (scored per strain) |
| 11 | Accepted warning `task_stratify_high_cardinality` | consistent; the first acceptance | the check's own hint: "usually you want the target column" (`src/data_foundry/checks/bundle.py:1307`) |
| 12 | Licence: no licence stated, RRUFF bars redistribution, ships anyway | consistent | selection.md "Ethics, licence" (Lennart, 2026-09-23); EV-4 case lucas_topsoil; Kaggle no-redistribution terms ship (ashrae_great_energy_predictor_iii_1m, airqo_low_cost_air_quality_monitor_calibration_challenge) |

**Notes on the consistent ones**

- **4, the class floor.**
  - The floor follows from the enough-groups check. Measured on the 60 shipped splits:
    - every class is in every test fold (0 class-folds missing);
    - every class keeps at least 3 training specimens;
    - the thinnest class is scored on 1 row and 1 specimen in a test fold.
  - The TP-8 reading (the thin classes are 3.9% of the rows and carry 7.7% of the log loss) sits between micro_mass (18% / 25%) and mic (0.7% / 4.8%), both kept. alvin was retired at 51-54% of the loss, so flag 72 (alvin) is not a like case. Flag 53 (`raman_mlrod`, two rock slabs) is not either: two groups against 608.
  - The class drop is "dropped classes" under TP-7, a Must ("use an established convention, test each candidate"). The register's footnotes on the threshold issues cite TP-5 and TP-8 only. A note naming the enough-groups floor as the convention would close it; there is no departure in substance.
- **9, the split.**
  - The walk checks out:
    - Catalogue, use case "items like those it holds", then the family-key step. No family key exists apart from the label, and items repeat, so the leaf is L-FAMILY.item.
    - 608 specimens are well above the floor of three.
    - About 405 training groups (fewer than 500) give 20 repeats under SPLIT-33.
  - The leaf asks that "the family the use case would hold out goes in the notes" with the overlap. The time basis names unseen species and the instrument, not the locality. Measured:
    - 432 localities among 608 specimens;
    - 473 of 3,794 rows (12.5%) are in specimens that share species and locality with another specimen (this counts the catch-alls "synthetic" and "unknown");
    - some species come from one locality only (Wendwilsonite: 7 specimens, all Bou Azzer; Bobdownsite: 5, all Tip Top mine), so a locality key would take those classes out of training. That rules it out as the key.
  - A note-level gap only.
  - Also stale: the CC of 2026-12-04 calls the split "3 repeats of 3 folds", but it ships 20 x 3.
- **10, the fallback.** RRUFF states no metric. RamanBench's macro-F1 is a third-party benchmark's choice (EV-4), so flag 2 (`pump_it_up_tanzania_water_points`, excluded for another reason) is not a like case.

**Drift and third exceptions**

- **Andrej, two pairs.**
  - Acquisition settings known to the actor: the laser was kept in `raman_adenine_interlaboratory` (2026-12-01) and dropped here (2026-12-03).
  - The source's flag on label reliability: it drove a drop in `sdss_dr17_star_galaxy_quasar_1m` (2026-11-25) and was not weighed here.
- **No third exception** of one kind for CLEAN-26 or MET-17. CLEAN-26 has no exception in its Cases table. The two per-row MET-17 departures (asp_potassco_classification, video_transcoding_time_prediction) rest on "each row is a decision", which this definition does not claim.

**Measurements behind the prompts**

| Quantity (shipped frame, 3,794 rows, 608 specimens) | Value | Where from |
|---|---|---|
| Specimens with STATUS "determined only by Raman spectroscopy" (or "by Raman spectroscopy and chemical analysis") | 51 specimens, 82 rows (2.2%), 23 species (Diamond 19 rows, Corundum 8, Quartz 8, Beryl 7) | `##STATUS` in the RAW file headers |
| Specimens with STATUS "not yet confirmed" | 14 specimens, 28 rows (0.7%), 8 species (Opal 10 rows, Pyrochlore 6) | same |
| Species left at 5 or more specimens if both groups go | 68 of 75 | same |
| Rows per specimen | min 1, median 2, mean 6.24, max 27; 288 specimens hold exactly 2 rows | participant kit |
| Share of rows in the 10% largest specimens | 32.5% | same |
| Diamond | 47 rows, 14 specimens; every raw file's highest point above 200 cm-1 sits at 1,332-1,338 cm-1 (2 files peak in the 2,694 / 4,240 region instead); every Diamond file reaches 1,498 cm-1 or more | raw archives |
| Kept files that would still span a wider window | 200-1,100: 100%; 200-1,200: 98.8%; 200-1,300: 78.5%; 150-1,400: 60.5% |  |
| Native step | 0.48 cm-1 at 532, 780 and 785 nm; 1.16 cm-1 at 514 nm (grid: 2 cm-1, linear interpolation, not an average) | same |
| Laser of the shipped rows | 514 nm: 2,714 files; 532: 584; 780: 425; 785: 157; 30 of 608 specimens at one laser only | file names and `##RAMAN WAVELENGTH` |

The MET-17 measurement covers repeats 0 and 1, the 6 shipped splits, with untuned models; "snv" means each spectrum is first divided into its standard normal variate:

| Model | log loss per row | log loss, one vote per specimen | accuracy per row | accuracy per specimen |
|---|---|---|---|---|
| logistic regression, snv | 0.548 | 0.773 | 0.863 | 0.827 |
| random forest 300, snv | 0.744 | 1.009 | 0.841 | 0.800 |
| kNN 10, snv | 1.280 | 1.726 | 0.800 | 0.754 |
| random forest 300, raw | 2.530 | 3.340 | 0.591 | 0.469 |
| extra trees 300, raw | 2.751 | 3.649 | 0.586 | 0.468 |

Kendall tau between the two rankings is 1.0 on each of the 6 splits; these models are far apart, so closer methods could still swap. The per-specimen loss runs 30-40% higher: specimens with many oriented spectra are the easier ones.

**Prompt A: the label-status flag**

**Consistency check (AI, 2026-12-11):** Keep the specimens whose label RRUFF marks "not yet confirmed" or "determined only by Raman spectroscopy", when `sdss_dr17_star_galaxy_quasar_1m` dropped the labels its source flags as unreliable?

* **Problem:**
  * 65 of 608 specimens (110 rows) carry a RRUFF status saying their species is unconfirmed or was read from a Raman spectrum, which is this task's own input.
  * The time basis says every species is "settled by X-ray diffraction and chemistry before the spectrum is measured", which these headers contradict.
  * The SDSS precedent drops the labels the source itself marks unreliable, "as that flag directs".
* **Background:** dropping both groups leaves 68 of 75 species at the five-specimen floor. Most Raman-only labels are minerals Raman identifies without doubt (Diamond, Corundum, Quartz).
* **Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| a | Drop "not yet confirmed" only; keep the Raman-only labels, with the fact in the notes | removes 14 specimens, 28 rows | follows the SDSS precedent on the source's own unreliable flag; Raman-only labels of unambiguous minerals are sound | a Raman-read label is still partly circular for the less obvious species |
| b | Drop both groups | removes 65 specimens, 110 rows; 68 species stay at the floor | every label set by diffraction or chemistry, as the time basis claims | 7 species fall under the floor; loses Diamond rows |
| c | Keep all (implemented), stating the fact that sets it apart | none | no rows lost | the time basis stays wrong unless rewritten; departs from SDSS |

* **Recommendation:** (a), and correct the time basis line either way. **Decision:** a, b or c?

[^r1]: USE-5 (Must), Cases: sdss_dr17_star_galaxy_quasar (the source's own quality flag drops the labels its pipeline marks unreliable); 2026-11-25, Andrej.
[^r2]: SEL-5 and TP-11: a label computed from the inputs.

**Prompt B: the fit of a closed class set**

**Consistency check (AI, 2026-12-11):** Is the fit `direct` when the task keeps 75 of RRUFF's 2,487 species, while sarcoma's closed set of types made its fit approximate?

* **Problem:**
  * The use case is a library search over the whole RRUFF library, but the task classifies among the 75 species with five or more specimens (3% of the species).
  * sarcoma (2026-10-21, Lennart) is approximate "for the closed set of confirmed types"; ljubljana_primary_tumor and superconductivity moved to approximate for a selection their setting does not share (2026-10-27, Lennart).
  * `fit_reason` does not name the selection, which USE-8 asks for either way.
* **Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| a | Keep `direct`; `fit_reason` names the 75-species selection and why the setting shares it (the common minerals a mineralogist or gem lab meets most) | one sentence | keeps the fit if that fact holds | needs evidence that routine queries fall on these species |
| b | `approximate`, naming the closed set as the gap | changes the fit and its reason | follows sarcoma | none for the data |
| c | `direct` as now (implemented) | none | | no fact sets it apart from sarcoma |

* **Recommendation:** (b), unless (a)'s fact can be shown. **Decision:** a, b or c?

[^r3]: USE-8 (Must), Cases: sarcoma (approximate, a closed set of types; 2026-10-21, Lennart); eryhemato_squamous_disease, ljubljana_primary_tumor, superconductivity (2026-10-27, Lennart). USE-9 (Should).

**Prompt C: the laser as an input**

**Consistency check (AI, 2026-12-11):** What sets this definition apart from `raman_adenine_interlaboratory`, where the laser stays an input because "a laboratory knows both about its own bench"?

* **Problem:**
  * Both actors know the laser at the prediction point, and here it does not bound the answer either (0.115 of 6.732 bits, the notes).
  * The reasons given are an untuned accuracy drop (0.704 against 0.726) and "the harder case a user faces", and neither is a ground USE-6 knows; open_soil_spectral_library left known inputs out only on the evidence that its actor's service takes the spectrum alone.
  * The `known` line says "Nothing records the instrument, the laser or the operator", but every RRUFF file names its laser (file name and `##RAMAN WAVELENGTH`) and its owner.
* **Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| a | Keep it out, on the actor: the library search the use case names takes a spectrum alone (to verify, as OSSL's API was), recorded as an exception | rewrites the reason and the `known` line | the soil precedent's ground | needs the search tool's inputs read |
| b | Treat it like adenine: the laser back as a categorical input | adds one column | the actor knows it; follows the sibling | an untuned model did slightly worse with it |
| c | Reopen adenine's laser to match this one | an issue on adenine | one stance for the family | reverses a settled call |
| d | Amend USE-6 for acquisition settings | a rule change | settles the family | broader than these datasets |

* **Recommendation:** (a) if the search tool takes no laser, otherwise (b); fix the `known` line in either case. **Decision:** a, b, c or d?

[^r4]: USE-6 (Must): anything known at the prediction point is a legitimate input. USE-3 (Must).
[^r5]: raman_adenine_interlaboratory, review issue 5, Andrej, 2026-12-01; open_soil_spectral_library, CC 2026-11-05, Lennart.

**Prompt D: cropping the spectrum**

**Consistency check (AI, 2026-12-11):** Record the 200-1,100 cm-1 window as an exception to the rule to keep the source's whole range, given that it cuts Diamond's only band?

* **Problem:**
  * The rule keeps the whole published range ("cropping a range is a modelling choice"); the window was weighed under another rule's ID only, and no exception line or Cases row exists.
  * The stated reason (no common grid in the source; the widest window every kept spectrum spans; "the diagnostic stretches") holds for most classes, but all 47 Diamond spectra peak at 1,332-1,338 cm-1, outside the window.
  * Wider windows cost spectra: 98.8% span 200-1,200, 78.5% span 200-1,300, 60.5% span 150-1,400.
* **Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| a | Keep 200-1,100 (implemented) as an exception: the source has no common grid, and a window all spectra span keeps every spectrum whole | an exception line and a Cases row; the notes name Diamond's lost band | no spectrum carries missing values | one class is read without its band |
| b | Widen to 200-1,400 with the spectra that end earlier missing at the top | wider grid | keeps Diamond's band and the 1,100-1,400 stretches | 35% of spectra get missing tail values, which the processing encodings return missing |
| c | Widen to 200-1,400 and drop the spectra that do not span it | fewer rows | whole spectra, full band | about 35% of spectra lost; may break the class floor |

* **Recommendation:** (a), with the Diamond fact in the notes. **Decision:** a, b or c?

[^r6]: CLEAN-26 (Should; amended 2026-11-05, Lennart); spectra.md, "What ships"; Cases: open_soil_spectral_library.

**Prompt E: one vote per specimen**

**Consistency check (AI, 2026-12-11):** Score each specimen once, as pancreatic_cancer_mouse_detection scores each mouse, or keep the per-row log loss with the reason each spectrum is a decision of its own?

* **Problem:**
  * Specimens hold 1 to 27 spectra (median 2), repeats RRUFF's protocol made at several lasers and orientations; the 10% largest specimens hold 32.5% of the rows.
  * The actor identifies one specimen once; the rule then counts each unit once, and otherwise asks the notes to say how unequal the units are and how far one vote moves the ranking. The notes do neither.
  * Measured on 6 shipped splits: the per-specimen loss is 30-40% higher, and the five untuned models rank alike (tau 1.0).
* **Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| a | Per row (implemented), with the reason that a library query is any one spectrum at any laser and orientation, and the two numbers in the notes | notes only | no new column; the ranking moved nowhere in this test | the per-row reason needs to hold for an actor who measures one spectrum |
| b | `log_loss` weighted by a `specimen_weight` of 1 over the specimen's spectra, for scoring only, as the task's `unit_weight` | a weight scoring column | follows pancreatic, dementia and micro_mass (scored per strain) | a declared metric from context, naming the per-row loss as the original |

* **Recommendation:** (b). **Decision:** a or b?

[^r7]: MET-17 (Should; 2026-11-08, Lennart), Cases: pancreatic_cancer_mouse_detection, dementia_prediction (weighted); asp_potassco_classification, video_transcoding_time_prediction (per row, each row a decision). MET-11 (Must).

</details>

<details><summary>Second round 2026-12-11: Advocate</summary>

**Advocate's opening brief: raman_rruff_mineral_raw (second round, PR #134, 2026-12-11)**

My position is to ship after changes. All eight reports call this a real mineral-identification task with an honest specimen split. Every problem they found is fixed by the first rungs of the remedy ladder: repair the key, drop a few rows, relabel the fit, add a scoring weight, rewrite text. None of them needs the dataset excluded. Numbers below come from the panel's reports. The leak and task probes timed out, so none of these figures are probe output.

**1. The split is right, and the two leaks found are repairs, not reasons to reopen it (issues 7 and 9 stand).**
- Evidence:
  - The split auditor, the precedent checker, the claim auditor and the devil's advocate each walked the tree on their own and reached `L-FAMILY.item`, grouped on the specimen.
  - Grouping matters (split auditor, 3x3): row-IID LR log loss is 0.222 against 0.444 grouped, and 1-NN on the derivative is 0.956 against 0.897. Issue 7's change of key was what made the split honest.
  - Hidden groups (locality, donor, lot) were tested three times and found nothing. The lots test gives 0.685 against 0.671, SE 0.035. The site-sibling test gives 0.652 against 0.639.
- What I concede:
  - The cut at `-`/`_` misses three `R040022` (Natrolite) ids. That is 6 rows, on both sides in 50 of 60 splits.
  - The Cordierite copy `R040081-5` = `R040082-3` straddles 26 of 60 splits.
- Fix:
  - Key on the header `##RRUFFID`. It matches the cut key on every other row and gives the same 75 species. Natrolite keeps 6 specimens.
  - Drop both Cordierite rows.
- Rule: SPLIT-24 (Must) and LEAK-19 (Should). A Must that can be fixed in the definition is fixed there (principles, Strengths). These are 8 rows of 3,794 and leave the issue-7 grouping intact.

**2. The task is worth benchmarking: strong signal, not saturated, and almost impossible to game (P6).**
- Evidence:
  - Class prior: 4.19. Untuned LightGBM on raw counts: 2.41. LR-SNV: 0.575. Library match: 0.373 (60 splits). That is a wide spread between methods, so the task separates models.
  - Task gamer: the best exploit gains 0.017 (about 5%) over the honest 0.373, and that gain comes from pooling over test rows, which a deployed model cannot do. It found no leak in the features or the labels.
  - TP-11: our accuracy of 0.873 sits below RamanBench's random-cut macro-F1 of 0.953, so no score above the field needs explaining.
  - The `log_loss` fallback (issue 6) holds by MET-1, MET-5 and MET-6. RRUFF names no metric. Macro-F1 needs a threshold no source fixes, and it is coarse when 14-27 classes hold fewer than 5 rows a fold. The dummy loss is finite on all 60 folds (claim auditor).
- Fix: the claim auditor asks that the reason name RamanBench's macro-F1 and say why it is not kept. That is one sentence.
- Rule: TP-1, TP-11, MET-1 and MET-6. On P6 nothing argues against shipping.

**3. The class floor of five specimens holds when re-measured on today's build (issues 9 and 10 stand; issue 2 is moot).**
- Evidence:
  - Over all 60 splits, every class appears in every test fold and keeps at least 3 training specimens (split auditor, precedent checker, devil's advocate).
  - Under-5 classes are 5.3% of the rows and 12.3% of the loss (devil's advocate). The claim auditor gets 5.2% and 12.2%.
  - Under one vote per specimen they are 17.0% and 27.6%. That sits beside `micro_mass` (18% / 25%, kept) and far from alvin (51-54%, `Too Small`).
- What I concede: the recorded 3.9% / 7.7% came from other folds. Replace those numbers; the conclusion stands.
- Rule: TP-8 and the "tiny but real" tension (P3 with P6). Flags 53 and 72 in the register are not like cases (precedent checker).

**4. `Timeless` and the item leaf hold (issue 8). Only the reason needs rewriting.**
- Evidence:
  - All three split-side reports answer [CAT.next-items] = no. The use case is a new specimen of a species the library already holds, and an unseen species is declared out of scope.
  - The forward-split gap has two causes, and the tree places both:
    - **Laser mix.** On 514 nm rows the gap vanishes (1-NN 0.901 forward against 0.900 random, claim auditor). This is SPLIT-37 4(a): a change in how features are recorded goes in the notes.
    - **Species first accessioned late.** The drop is concentrated in Fayalite and Alluaudite (split auditor). 58 rows after 2007 belong to species with no earlier specimen (devil's advocate). These are out of scope under the use case.
  - The 2008-2010 window scores better forward than random (LR 0.616 against 0.755).
- What I concede: the sentence "nothing about a mineral's spectrum changes with the year" is wrong for the recorded spectrum. The devil's advocate's 532 nm-only gap (2.012 against 0.866) belongs in the notes.
- Fix:
  - Rewrite the time basis to cite [CAT.next-items] and the forward-against-random numbers.
  - Correct the record's facts to `Samples: Over Time`, `Time: Dated`, about 2004-2026 (SPLIT-32).
- Rule: SPLIT-37 and the split tree. One regime, the one the use case implies (the "temporal against grouped" tension).

**5. Dropping the laser stands on today's build (issue 5).**
- Evidence:
  - Re-measured on the accession key, the laser does not help:
    - devil's advocate: log loss 0.584 without against 0.590 with, paired +0.006 (SE 0.005);
    - claim auditor: accuracy 0.639 without against 0.624 with, lower in 9 of 9 splits.
  - Here the laser marks RRUFF's instrument and era, not the user's setting:
    - 514 nm appears only in 2004-2008 accessions (column auditor);
    - 1,598 of the 1,600 excellent-oriented rows are at 514 nm (domain practitioner).
  - The domain practitioner calls the drop "defensible".
- The fact that sets it apart from `raman_adenine_interlaboratory`: there the laser is the lab's own bench. Here it encodes the library's measurement campaigns.
- What I concede: the `known` line ("nothing records ... the laser") is false. Every file names its laser.
- Fix: rewrite the `known` line and record the drop as an exception to CLEAN-22 on the era/instrument fact. If the curator does not accept that fact, adding `laser_nm` is one column and changes no validity question.
- Rule: CLEAN-22 is P7. The cost either way is a column, not the dataset.

**6. The window and the ratings are P7 choices. Keep both with notes (issues 3 and 4 stand).**
- Window (issue 3):
  - 200-1,100 cm-1 is the widest window every kept spectrum spans end to end, so every spectrum ships whole.
  - Averaging each bin instead of interpolating changes the score by -0.003 (SE 0.003).
  - Diamond loses its 1,332 cm-1 band, and I concede that is a real loss for one class (47 rows). But overall accuracy barely moves at 200-1,350 (0.863 against 0.862, column auditor). The wider alternatives cost spectra (78.5% span 200-1,300) or species (63 at 200-1,300).
  - Fix: precedent checker's option (a), recording the window as a CLEAN-26 exception with the Diamond fact in the notes.
- Ratings (issue 4): a real library holds poor spectra. Training without the poor rows moves the rest only from 0.526 to 0.518.
  - Fix: add the measured shares to the notes (poor rows are 1.9% of test rows and 12.2% of the loss).
- Rule: P7 quality problems are fixed when the fix is cheap and safe, otherwise kept with a note. A very real task carries documented cleaning imperfections (principles, step 3).

**7. What I concede, and why none of it means exclusion.**
- **Fit (USE-8, Must).** `direct` is wrong: the task keeps 75 of 2,479 species and is tested on RRUFF's own instruments, and the sarcoma precedent applies. Fix: `fit="approximate"` with that gap named. This changes the label, not the data.
- **Labels (USE-5).** "Settled by X-ray diffraction and chemistry" is false for 63 specimens. Fix:
  - drop the 3 Opal specimens the source itself calls plexiglas, polystyrene or desert glass (6 rows);
  - correct the time-basis sentence.
  
  Dropping the 14 "not yet confirmed" specimens (the SDSS precedent) is a fair call for the curator. The Raman-only labels score lower (0.806 against 0.876 with 1-NN), so they are not circular and can stay with a note. Tourmaline and Pyrochlore: keep with a note, or drop 21 rows.
- **One vote per specimen (MET-17, Should).** The definition gives no fact that sets it apart from `pancreatic_cancer_mouse_detection` and `micro_mass`. Fix: a scoring-only `unit_weight` on `specimen`. Rankings barely move (Kendall tau 0.91 on average, 1.0 in the precedent checker's test), so this is cheap.
- **Licence (issue 1).** The ground falls: RamanBench's card bars redistribution without the authors' permission, and its RRUFF data is a different cut. The outcome stands, because under EV-4 a licence is never a curation criterion. Fix: correct the note, and put asking RRUFF on the release checklist.
- **Stale text.** The CC, the CHANGELOG and the PR body say 3x3, but 20x3 ships (correctly, by SPLIT-33). Also stale: "608 specimens" (605), "14,151 of 14,195", and the old bit counts.

Independent failures are not conflicts. Each Must above (SPLIT-24, USE-8, USE-5) can be fixed in the definition, so each is fixed, and no higher-ranked rule is broken by shipping.

```text
Verdict: ship after changes.
Validity: SPLIT-24 triggered, fixed (key from ##RRUFFID); LEAK-19 fixed (drop the Cordierite pair); USE-8 relabel to
approximate; USE-5 fixed (6 Opal imitation rows dropped, time basis corrected; unconfirmed rows a curator call);
SPLIT-37 holds (Timeless, L-FAMILY.item; reason rewritten).
Value: TP-8 holds (5.3% rows / 12.3% loss; 17.0% / 27.6% weighted); TP-11 holds; gaming gain 0.017; log_loss fallback
holds, MET-17 weight added.
Quality: CLEAN-26 window kept as an exception (Diamond noted); laser drop an exception to CLEAN-22 on the era fact;
ratings kept with measured shares; stale numbers refreshed.
```

</details>

<details><summary>Second round 2026-12-11: Critic</summary>

**Critic, opening brief: raman_rruff_mineral_raw (second round, PR #134, 2026-12-11)**

**Verdict: ship after changes, not exclude.** The task is real, and grouping by specimen is the right regime. A random split adds about 10 points of accuracy (blind reviewer: 1-NN 0.771 grouped against 0.899 random). Four things are still wrong: three statements about validity (the labels, the fit, the group key) and two unargued choices that change what the score measures (the time basis and the per-row score). The mildest remedy fixes each one. Both probes timed out (exit 124), so every number below comes from a panel agent's own check, on the shipped 3,794-row frame and the kit's 60 splits unless stated.

**1. Some labels are not species, and the time basis says they all are (P3, USE-5 Must; precedent `sdss_dr17_star_galaxy_quasar_1m`).**
- *Problem.* `time_basis` says the species is "settled by X-ray diffraction and chemistry before the spectrum is measured". The `##STATUS` header of the shipped files says otherwise:
  - 14 specimens (28 rows) are "not yet confirmed";
  - 49 specimens (80 rows) were "determined only by Raman spectroscopy".
- Opal holds 3 specimens (6 rows) whose own descriptions say they are not opal: "matches Polymethyl methacrylate (plexiglas)", "matches polystyrene (plastic)", "match Libyan desert glass".
- `Tourmaline` is a group name sitting next to two of its own species, Elbaite and Dravite. One of its specimens reads "consistent with dravite". `Pyrochlore` is a supergroup name, and 3 of its 5 specimens are unconfirmed.
- *Effect.* About 3% of rows carry a label the source itself doubts. The unconfirmed rows score accuracy 0.071 against 0.647 (claim auditor, LR, 9 splits) and log loss 2.737 against 0.555 (devil's advocate, LR-SNV). The three group-name classes carry 5.6% of the loss on 1.1% of the rows.
- The Raman-only labels score lower, not higher (0.806 against 0.876, column auditor, 1-NN). So this is label noise, not circularity, and I do not ask to drop them.
- *Rule.* USE-5 Must. SDSS, under the same curator, dropped the labels its source flags as unreliable "as that flag directs". The precedent checker finds no fact here that sets this case apart (prompt A).
- *Remedy.*
  - Drop the 3 Opal imitations, on the source's own words.
  - Drop the 14 "not yet confirmed" specimens under the SDSS precedent, or record an exception that names the fact setting this case apart.
  - Put Tourmaline to the curator: drop it, merge it, or keep it with a note.
  - Rewrite the time-basis sentence with the status counts.
  - Re-check the floor afterwards. The devil's advocate says Pyrochlore leaves, and Cordierite falls to 4 specimens if the unconfirmed filter is taken.

**2. The fit is `direct` on a claim the data refutes (P3, USE-8 Must).**
- *Problem.* `fit_reason` says "the library they search is exactly this one". The task keeps 75 of 2,479 species and 3,794 of 13,754 label-filtered spectra (27.6%): a closed set of the well-sampled species (claim auditor, devil's advocate, domain practitioner).
- The test spectra also come from RRUFF's own instruments, not the user's. 65% of rows are oriented single-crystal series, which no user takes of an unknown.
- *Effect.* The data does not change, but the score is said to stand for something it does not measure.
- *Rule.* USE-8 Must. The sarcoma precedent (closed set, `approximate`) and ljubljana_primary_tumor and superconductivity (2026-10-27) were decided the same way. The screening had said `approximate`, and the definition moved to `direct` without an issue.
- *Remedy.* Set `fit="approximate"`. Have `fit_reason` name three things: the closed set of 75 species, the same-instrument test, and the oriented repeats. This is a text fix.

**3. The leak issue 7 was meant to remove is still in the split, and one spectrum is filed under two specimens (P4, SPLIT-24 / LEAK-17 Must; LEAK-19 Should).**
- *Problem.* Three file ids have no `-` or `_`, so the cut leaves them whole: `R040022laserparalleltofiberaxes`, `R040022perptofiberaxes,paralleltofibers` and `R040022perptofiberaxes,perptofibers`.
  - The cut turns one Natrolite crystal into 4 groups, and its rows sit on both sides of the split in 50 of 60 splits. Four agents found this independently: the claim auditor, the column auditor, the split auditor and the devil's advocate.
  - Separately, Cordierite `R040081-5` and `R040082-3` are identical on all 451 bands. Their headers give two localities (Wyoming and Madagascar), so one file holds the other's data. The pair straddles train and test in 26 of 60 splits.
- *Effect.* Small (about 8 rows). But a validity principle "does not carry a leak" (principles, step 3). The PR body also says no test row has an exact copy in its training side, and that is false.
- *Remedy.*
  - Group on the header's `##RRUFFID` (SPLIT-26, the source's own key). The alternative is `str.extract(r"^([A-Z]\d{6})")`. Either way the specimens go from 608 to 605, and all 75 species stay.
  - Drop both Cordierite rows, since the data cannot say which specimen owns the spectrum.
  - Correct "608" and the PR body sentence.

**4. Issue 8 kept `Timeless` on a reason the tree does not accept, and the record's time facts are wrong (P4, SPLIT-37 / SPLIT-32 Should).**
- *Problem.* The reason given is "nothing about a mineral's spectrum changes with the year" plus lopsided windows. The tree accepts neither.
  - The windows pass: 2007, 2008-2010 and 2011 on hold 55, 80 and 98 specimens, with at least 85% training (split auditor).
  - The recorded spectra do change by era. 514 nm makes up 78.5% of spectra before 2007 and 17.5% after.
  - A forward split scores log loss 1.748 against 0.766 for random draws of the same size. At 532 nm alone it is 2.012 against 0.866 (devil's advocate). The claim auditor finds the gap vanishes on 514 nm rows, so it is at least partly the laser.
  - The record says `Samples: No Time Dimension` and `collection_period: Unknown`, yet the accession number dates every specimen (2004-2026).
- *Effect.* The leaf depends on one reading at [CAT.next-items], and nobody walked it in the record. This is also the first definition at `L-FAMILY.item`.
- *Remedy.*
  - Ask the curator to confirm [CAT.next-items] = no ("a new specimen of a species the library holds") and the first use of `L-FAMILY.item`.
  - Rewrite `time_basis` to that walk, with the forward-against-random numbers and the 514 nm era as a 4(a) note.
  - Correct the record to `Samples: Over Time`, `Time: Dated`, about 2004-2026.
  - The split itself stays.

**5. The score counts spectra, but the actor decides once per specimen (P6, MET-17 Should; never applied).**
- *Problem.* Specimens hold 1 to 27 spectra (median 2), repeats of RRUFF's own protocol (lasers × orientations). 178 of 608 specimens hold 69% of the rows. The README says a test row "stands for a specimen".
- *Evidence.* One vote per specimen raises log loss by 30-40% on every model tried. The easy, heavily measured 514 nm oriented crystals flatter the per-row score.

  | model | log loss per row | per specimen | source |
  |---|---|---|---|
  | LR-SNV | 0.584 | 0.833 | devil's advocate, 9 splits |
  | LR-SNV | 0.548 | 0.773 | precedent checker, 6 splits |
  | correlation search, baseline-corrected vs raw | gap 0.39 | gap 0.06 | domain practitioner |

  - On unoriented rows by specimen, the domain practitioner finds the order of the two searches flips.
  - The devil's advocate gives Kendall tau 0.91 on average, with a minimum of 0.60 per split.
- *Rule.* MET-17 Should. Precedents: pancreatic_cancer_mouse_detection, dementia_prediction, micro_mass (scored per strain). The two per-row departures (asp_potassco, video_transcoding) rest on "each row is a decision", which this definition does not claim.
- *Remedy.* A `unit_weight` of 1/n on `specimen`, for scoring only. The alternative is an exception that names the fact.
- Under the weight, the short classes carry 17.0% of the weight and 27.6% of the loss (devil's advocate). The curator should see that next to issue 10, where micro_mass sits at 18% / 25% (kept) and alvin at 51-54% (`Too Small`).

**6. The window removes Diamond's only band, and issue 3 never weighed it (P7, CLEAN-26 Should).**
- *Problem.* All 47 Diamond spectra peak at 1,332-1,338 cm-1, outside 200-1,100.
  - Diamond accuracy: 1-NN 0.17 (blind reviewer); LR 0.30, mostly called Fluorapatite (domain practitioner).
  - On rows that reach 1,350, 1-NN goes from 0.511 to 0.894 when the window is widened, and from 0.574 to 1.000 on first differences (column auditor).
  - Other classes lose their strongest band too: Hematite 68% of rows, Marialite 64%, Corundum 55% (above 1,100); Pyrochlore 89%, Chalcocite 70% (below 200).
  - The curation note's "diagnostic stretches" does not name them, and no CLEAN-26 exception is recorded.
- *Effect.* A quality problem: not a reason to exclude.
- *Remedy, mildest first.*
  - Record the window as a CLEAN-26 exception and name Diamond in the notes with these numbers.
  - The curator may also take 200-1,200, which loses 46 rows and no species but does not save Diamond, or drop the Diamond class.

**7. The laser is dropped on a model run, and the `known` line is false (P3/P7, USE-6, CLEAN-22 Must; departs from `raman_adenine_interlaboratory`).**
- *Problem.* `known` says "nothing records the instrument, the laser or the operator", but every file names its laser. Every user knows their own laser.
- The stated grounds are not among CLEAN-22's grounds:
  - an untuned accuracy drop, now 0.624 against 0.639 (claim auditor);
  - "the harder case".
- Andrej kept the laser in adenine two days earlier, so the two decisions conflict (precedent checker, prompt C).
- I concede the devil's advocate's re-test: spectrum plus laser gives log loss 0.590 against 0.584 without it (paired +0.006, SE 0.005). So adding the laser back buys nothing measurable.
- *Remedy.* Leave the column out. Fix the `known` line, and record an exception with a real fact. In this data the laser stands for RRUFF's instrument and era (514 nm only in 2004-2008; 1,598 of 1,600 excellent-oriented rows), not the user's.

**Wording fixes, no decision needed.**
- The CC of 2026-12-04, the CHANGELOG and the PR body say 3 × 3 splits; 20 × 3 ship.
- The TP-8 figures 3.9% / 7.7% are 5.2% / 12.2% on the shipped splits.
- Stale information figures (laser 0.166 of 5.866 bits, not 0.115 of 6.732) and the stale rating counts (72 poor rows ship).
- Issue 4's effect was never measured. It now is: poor-rated rows are 1.9% of the rows and 12.2% of the loss; keep them, with the numbers in the notes.
- The metric reason should name RamanBench's macro-F1 and why it is not kept (MET-1).
- Issue 1's ground is wrong. RamanBench's card says "No redistribution without original author permission", and its RRUFF cut is a third-party bundle of 1,162 spectra. Keep the outcome on EV-4 and correct the licence note.

```text
Verdict: ship after changes.
Validity: USE-5 triggered (unconfirmed / imitation / group-name labels), fix by filter + note; USE-8 triggered (fit
direct), relabel approximate; SPLIT-24/LEAK-17 triggered (R040022 four groups), re-key on ##RRUFFID; LEAK-19 triggered
(Cordierite copy), drop 2 rows; SPLIT-37 holds for the leaf on [CAT.next-items]=no, reason and record facts to fix.
Value: MET-17 departure without a reason, unit_weight on specimen; TP-8 holds (re-check under the weight).
Quality: CLEAN-26 window unrecorded, exception naming Diamond; CLEAN-22 laser, exception with a true ground.
For the curator: points 1, 4 (CAT.next-items), 5 and 6 are calls; 2, 3 and the wording fixes need none.
```

</details>

<details><summary>Second round 2026-12-11: Advocate rebuttal</summary>

**Advocate's rebuttal: raman_rruff_mineral_raw (second round, PR #134, 2026-12-11)**

The critic and I agree on the verdict ("ship after changes, not exclude") and on most of the remedies. We still differ on three points: how far the label filter goes (point 1), whether the leaf is an open question (point 4), and how many classes the window costs (point 6). I add no new points.

**1. Labels (USE-5). I concede the Opal drop and the "not yet confirmed" filter. I narrow Tourmaline.**
- **Opal imitations.** I concede dropping the 3 specimens (6 rows) whose own descriptions call them plexiglas, polystyrene or desert glass. My opening already asked for this.
- **"Not yet confirmed".** I concede the drop. I cannot name a fact that sets this case apart from `sdss_dr17_star_galaxy_quasar_1m`, and those rows behave like noise: accuracy 0.071 against 0.647 (claim auditor), log loss 2.737 against 0.555 (devil's advocate). By "treat like cases alike", the precedent is followed.
  - Cost the curator must see: Pyrochlore leaves, and Cordierite falls to 4 specimens (devil's advocate). That leaves 73 classes and the floor of five holds for the rest.
  - The filter is the source's own flag, not our judgement, so it is the mild remedy.
- **Raman-only labels.** We agree: keep them with a note. They score lower (0.806 against 0.876), so they are not circular.
- **Tourmaline: narrowed, not conceded.** A specimen RRUFF labels only to group level is a real label a mineralogist meets, and it costs 12 rows. I prefer keeping it with a note naming the overlap with Elbaite and Dravite. Dropping it is also mild, and I would not contest the curator taking it. The evidence does not decide it: it carries part of 5.6% of the loss on 1.1% of the rows, which is not measured for Tourmaline alone.
- **Time-basis sentence.** Agreed: rewrite it with the status counts.

**2. Fit (USE-8). Conceded.** Set `fit="approximate"`, and have `fit_reason` name the closed set of 75 species, the same-instrument test and the oriented repeats. This changes text only.

**3. Group key and the Cordierite copy (SPLIT-24, LEAK-19). Conceded.**
- Re-key on `##RRUFFID`, which takes 608 groups to 605.
- Drop both Cordierite rows.
- Correct "608" and the PR body sentence.

We agree that a validity problem is fixed, not carried, and that the remedy is a repair.

**4. `Timeless` and the leaf (SPLIT-37, SPLIT-32). I concede the text. I contest that the leaf is fragile.**
- **Conceded:**
  - rewrite `time_basis` to the walk, with the forward-against-random numbers;
  - correct the record to `Samples: Over Time`, `Time: Dated`, about 2004-2026;
  - show the curator that this is the first definition at `L-FAMILY.item`.
- **Contested: "depends on one reading nobody walked".** Three agents walked [CAT.next-items] independently and all answered no: the split auditor, the precedent checker and the claim auditor. The data explains the forward gap without a temporal split:
  - The gap is concentrated in species first accessioned late, Fayalite and Alluaudite (split auditor). 58 rows after 2007 belong to species with no earlier specimen (devil's advocate). The use case puts such species out of scope.
  - The 2008-2010 window scores better forward than random: LR 0.616 against 0.755.
  - On 514 nm rows the gap vanishes: 0.901 against 0.900 (claim auditor). Step 4(a) of SPLIT-37 puts a change in how features are recorded into the notes, not into the split.
  - The 532 nm-only gap the critic cites (2.012 against 0.866) is pooled over all post-2007 rows, so it still includes the out-of-scope species.
- The curator's confirmation is due, but as a sign-off on the walk, not as a reopened split decision.

**5. One vote per specimen (MET-17). Conceded.**
- MET-17 is a Should, and the definition names no fact that sets it apart from `pancreatic_cancer_mouse_detection`, `dementia_prediction` and `micro_mass`.
- Remedy: a scoring-only `unit_weight` of 1/n on `specimen`.
- One correction to the framing: that the weight raises every model's loss by 30-40% is not itself a reason. The reason is that the actor decides once per specimen. Rankings move little: Kendall tau 0.91 on average (devil's advocate) and 1.0 (precedent checker).
- Under the weight, TP-8 still holds. Short classes carry 17.0% of the weight and 27.6% of the loss, beside `micro_mass` (18% / 25%, kept) and far from alvin (51-54%). The weight therefore does not reopen issue 10.

**6. The window (CLEAN-26). I concede for Diamond and contest the wider list.**
- **Conceded:** record the window as a CLEAN-26 exception and name Diamond in the notes with the numbers. 1-NN on Diamond goes from 0.511 to 0.894 when the window is widened on the rows that reach 1,350 cm-1.
- **Contested: "Hematite 68%, Marialite 64%, Corundum 55% lose their strongest band".** That count is of the highest raw point, and in raw counts the highest point is often the fluorescence baseline, not a Raman band. The column auditor's experiment, on the same 2,236 rows and the same folds, settles it:
  - overall accuracy is 0.863 against 0.862 (raw), and 0.904 against 0.913 (first differences), between the shipped window and 200-1,350;
  - so widening the window rescues Diamond and not a group of classes.
- The note should name Diamond as the measured loss, not list classes by their raw maximum.
- I would not drop the Diamond class. It is a real class, it is hard for a reason the notes can name, and dropping it is a judgement of ours rather than a fact from the source.

**7. Laser (USE-6, CLEAN-22). Agreed.** The critic accepts the devil's advocate's re-test: log loss 0.590 with the laser against 0.584 without, paired +0.006, SE 0.005. The critic also takes my remedy:
- leave the column out;
- fix the `known` line;
- record the exception on the era/instrument fact (514 nm only in 2004-2008; 1,598 of the 1,600 excellent-oriented rows).

Nothing is left to settle here.

**Wording fixes.** All agreed: 3x3 against 20x3, the TP-8 figures, the information figures, the rating counts with their measured shares, the macro-F1 sentence in the metric reason, and the licence note under EV-4.

**What is left for the mediator:**
- (a) Tourmaline: keep with a note, or drop.
- (b) The curator's sign-off on [CAT.next-items] = no.
- (c) Whether the notes name only Diamond, or the critic's wider list. I hold that the column auditor's experiment supports Diamond only.

Everything else is agreed, and every change is a fix in the definition, so the dataset ships.

```text
Verdict: ship after changes.
Validity: SPLIT-24 fixed (##RRUFFID); LEAK-19 fixed (Cordierite pair dropped); USE-8 relabel approximate; USE-5 fixed
(Opal imitations and "not yet confirmed" dropped per the SDSS precedent, 73 classes; Tourmaline a curator call);
SPLIT-37 holds, reason rewritten, leaf signed off.
Value: TP-8 holds per row and weighted; MET-17 unit_weight on specimen.
Quality: CLEAN-26 exception naming Diamond; CLEAN-22 exception for the laser on the era fact; stale text refreshed.
```

</details>

<details><summary>Second round 2026-12-11: Critic rebuttal</summary>

**Critic's rebuttal: raman_rruff_mineral_raw (second round, PR #134, 2026-12-11)**

The advocate and I agree on the verdict (ship after changes) and on most of the fixes. Three disputes remain, all narrow: the unconfirmed labels, Tourmaline, and whether [CAT.next-items] is settled. Point by point:

**1. Split and leaks: concede.** We agree on the `##RRUFFID` key and on dropping both Cordierite rows. One addition: say in the notes that the issue-7 grouping only became complete with this fix, and correct the PR body's sentence that no test row has an exact copy in its training side.

**2. Worth benchmarking: concede.** The spread between methods runs from 4.19 (class prior) to 0.373 (library match). The best gaming gain is 0.017, TP-11 holds, and the `log_loss` fallback holds. One sentence on RamanBench's macro-F1 goes into the metric reason, as both of us asked.

**3. Class floor: concede, with one point for the curator to see.** Per row, TP-8 holds (5.3% of rows, 12.3% of the loss). Under the specimen weight we both now accept, the thin classes carry 27.6% of the loss, above micro_mass's 25%, not beside it. That is still far from alvin's 51-54%, so the floor stands. But the issue-10 note should quote the weighted figures, because those are the ones that will ship.

**4. `Timeless` and the item leaf: narrow.** I accept the rewrite and the corrected record facts. I dispute two of the advocate's claims.
- *"All three split-side reports answer [CAT.next-items] = no."* That is not what they say.
  - The split auditor writes: "The answer should be the reviewer's, though, because the other reading is not absurd."
  - The devil's advocate writes: "CAT.next-items is a person's reading, so it goes to the curator with these numbers."
  - It is the curator's call, and it decides the leaf. It belongs on Lennart's list as an item to confirm, not as a settled fact.
- *The 2008-2010 window "scores better forward".* That is one window of three. The split auditor's table:

  | Window | LR log loss, forward | LR log loss, random draws |
  |---|---|---|
  | 2007 | 8.178 | 1.017 |
  | 2008-2010 | 0.616 | 0.755 |
  | 2011+ | 3.010 | 0.574 |

  - Nor does the laser explain all of the gap. The claim auditor finds forward still behind random on the other lasers (0.653 against 0.721). The devil's advocate measures 532 nm alone at 2.012 against 0.866.
  - "Late-first species" is the advocate's explanation for the rest, and no one has tested it. All 532 nm rows are from 2007 on, and only 58 rows belong to species with no earlier specimen.
  - So the notes should give the measured gap per laser, not "the tree places both causes".

**5. Laser: concede the remedy, narrow the ground.** The exception should rest on the advocate's fact: in this data the laser stands for RRUFF's measurement campaigns (514 nm only in 2004-2008; 1,598 of 1,600 excellent-oriented rows). The model runs should not be part of the ground (0.584 against 0.590; 0.639 against 0.624). Under USE-6 and CLEAN-22 a model run is not a ground for leaving out a known input. The `known` line gets fixed either way.

**6. Window and ratings: concede the remedy (CLEAN-26 exception, Diamond in the notes, rating shares in the notes). One correction to the evidence.**
- "Overall accuracy barely moves at 200-1,350 (0.863 against 0.862)" is an average over 75 classes on the 2,236 rows that reach 1,350. That kind of average hides a single class by construction.
- The per-class numbers are what the note should carry:
  - Diamond 1-NN: 0.511 against 0.894, and 0.574 against 1.000 on first differences (column auditor);
  - Diamond LR on the shipped window: 0.30 (domain practitioner);
  - the share of rows whose strongest band falls outside the window: Hematite 68%, Marialite 64%, Corundum 55%.

**7. The advocate's concessions: concede the fit, MET-17 and the licence. Two disputes on the labels, and one on MET-17's reason.**
- **The 14 "not yet confirmed" specimens are not "a fair call" either way.**
  - SDSS dropped the labels its source flags as unreliable "as that flag directs" (USE-5 Must, same curator, 2026-11-25). Principles: "a precedent with the same facts is followed unless a fact sets the new case apart."
  - Neither the advocate nor the precedent checker names such a fact (prompt A: "departs without a reason").
  - The default is to drop them. Keeping them needs a recorded exception.
  - Measured cost: 28 rows, and those rows score 0.071 accuracy (claim auditor).
  - Pyrochlore then leaves on its own: 3 of its 5 specimens are unconfirmed. Cordierite falls to 4 specimens and leaves as well (devil's advocate). The curator should see both.
- **Tourmaline should not be "keep with a note".**
  - A class that contains two other kept classes breaks the target as a set of disjoint species (USE-5).
  - One of its specimens reads "consistent with dravite".
  - 1-NN spreads Tourmaline rows over Tourmaline 6, Elbaite 2, Dravite 2 and Beryl 2 (blind reviewer).
  - That is label ambiguity the model is scored on, not difficulty. I recommend dropping it (12 rows, 6 specimens) and keep that as the curator's call. With Pyrochlore gone through the status filter, the advocate's "21 rows" becomes 12.
- **MET-17: we agree on the weight. I dispute "rankings barely move".**
  - The devil's advocate's minimum tau per split is 0.60.
  - The domain practitioner finds the gap between the two correlation searches shrinks from 0.39 to 0.06. On unoriented rows by specimen their order flips.
  - The precedent checker's tau of 1.0 compares models far apart, as it says itself.
  - The weight is therefore not cosmetic, and the notes should say how far it moves the ranking, as MET-17 asks.

```text
Verdict: ship after changes (agreed).
Still disputed: USE-5, drop the 14 "not yet confirmed" specimens by the SDSS precedent unless a fact is named
(Pyrochlore and Cordierite then leave); Tourmaline drop recommended; [CAT.next-items] is the curator's call, not settled.
Agreed: ##RRUFFID key, Cordierite pair dropped, fit approximate, specimen unit_weight, CLEAN-26 and CLEAN-22 exceptions
on facts (not model runs), time basis and record facts rewritten, stale numbers refreshed, licence note corrected (EV-4).
```

</details>
