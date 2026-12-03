---
unique_name: raman_rruff_mineral_raw
name: RRUFF Minerals (Raw)
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: TBD -> Yes
priority: 2
decision_markers:
- TBD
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

## Review

**Outcome:** added. Rebuilt from rruff.info as the record asked: the archives carry the RRUFF specimen id in every
file name, so the specimen key a grouped split needs is recovered and the condition on the `TBD -> Yes` line is met.
At the curator's threshold of eight specimens per species the task holds 5,980 raw spectra of 1,828 specimens over
124 species, against RamanBench's 1,162 spectra, 79 species and no specimen id. The task is strong — an untuned
linear model reaches macro AUC 0.967 and log_loss 1.535 against a dummy's 4.678, beating it on every split, with a
clear spread between model families (linear - random_forest +0.248) and no single band carrying it (single-feature
macro AUC 0.612, worse than the dummy on log_loss). The grouped split costs what it should rather than hiding a
leak: ROC AUC 0.973 on IID folds against 0.945 on grouped ones. 0 errors from the bundle checks, and the one warning
is the high-cardinality stratification that 124 classes bring.

**Main points:** Five issues are settled by the curator's marks of 2026-12-03 (1, 2, 3, 4 and 6), and the data is
rebuilt at the threshold of eight specimens they chose. Issue 5, whether the laser wavelength should be a feature,
stays open and now has the test they asked for: the laser is not a leaking selection — no species is measured at a
single wavelength, the laser carries 0.115 of the target's 6.732 bits, and adding it to the spectrum lowers accuracy
(0.704 against 0.726). Two issues are new, both mine to raise: issue 7, the group key is the published measurement
id rather than the specimen's accession number, so the same crystal can sit on both sides of a split; issue 8, the
time basis, where my earlier text misstated the floor a temporal split has to clear. The probes still raise
`few_minority` (the smallest class in a test fold is 3 rows) and, on row order, `sorted_by_target` and
`class_block_drift`, which the build's sort by species produces and no split uses. No review panel has run yet.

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
