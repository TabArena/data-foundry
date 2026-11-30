---
unique_name: maize_nam_flowering_time
name: NAM-maize-DTA (Maize Nested Association Mapping Flowering Time)
checked_by:
- AI (UNVERIFIED)
- Andrej
- Lennart
suggestion: 'Yes'
priority: 3
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
- Non-IID (Grouped)
original_source: Other
year: '2009'
collection_period: 2006-2007
domain: biology & life sciences
required_split:
- Grouped (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1126/science.1174276
- https://www.panzea.org/phenotypes
- https://cornell.box.com/s/su1vodojjq5g8wg2aw8crimdx6328px6
v2_path: datasets/_dev/tabarena-v0pt2/maize_nam_flowering_time/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public
knowledge of this dataset and from the archive's own files, NOT from a built dataset. A human must verify everything
before relying on it.**

**Screening (AI, 2026-11-26):** `TBD -> Yes`, priority 4: days to anthesis of 4,699 maize recombinant inbred lines
of the 25-family Nested Association Mapping population from 1,106 imputed linkage-map markers, the line value a BLUP
across eight environments; the genomic-selection task of `genomic_prediction_maize_flowering_time` on twelve times
the lines, with the families as a group key and the raw plot data shipped beside the line values.
- Source: Buckler et al., "The genetic architecture of maize flowering time", Science 325:714-718, 2009
  (doi 10.1126/science.1174276; the publisher refuses automated fetches, so the paper's own text is unread in this
  run). The data is Panzea's "Buckler_etal_2009_Science_flowering_time_data-090807.zip", listed on its phenotypes
  page as "Flowering time phenotypes and imputed genotypes of our maize NAM population from Buckler et al. 2009"
  and downloaded 2026-11-26 (3.76 MB, seven files). As published, counted in the files: `markergenotypes062508.txt`
  holds 4,699 lines x 1,106 markers coded 0, 0.5, 1, 1.5 and 2 with no missing cell, 1.44% of cells carrying an
  intermediate imputed dosage, and the three traits in the same table, but no line identifier;
  `NAMSum0607FloweringTraitBLUPsAcross8Envs.txt` holds 5,463 lines with the family (25 `Z` groups of 190 to 200
  lines, and 481 rows that carry none), days to anthesis 58.40 to 121.21 (mean 77.04, sd 4.20), days to silk, and
  the anthesis-silking interval; four per-plot tables of 43,459 and 43,055 rows (days to tassel, days to silk and
  the two raw dates) span 9 location-year-rep rows, the paper's 8 environments, with B73 standing in 1,993 plots as
  the check grown everywhere; `markers061208.txt` holds the 1,106 markers with chromosome and position. Target
  `days2anthesis`.
- Use case: a maize breeder, before the season, ranks unphenotyped lines of the breeding population by predicted
  flowering time and chooses which to advance (genomic selection); fit direct inside the population, approximate
  for other germplasm. Collection: one designed population grown in replicated trials over two summers, the
  genotype fixed before the season and the trait read in the field, a line's value a BLUP over its own plots
  (`Samples: No Time Dimension`, `Entities: Recur`); the plot tables date the trials to 2006 and 2007, the line
  table carries no date. Type `Experimental Results` (a closed set of lines measured by one trial protocol,
  SPLIT-34).
- Split: leaf L-EXP.kind (Grouped · `UnseenGroup`, the family) because [EXP.meets] is a line of a cross the
  training side does not hold and [EXP.kind-key] is yes (the family, 25 groups of 126 to 196 genotyped lines),
  which is the leaf `genomic_prediction_soy_yield` reached on the same shape; open: whether the breeder instead
  meets a new line of a cross already phenotyped, which is L-EXP.random, and the enough-groups check on 25
  families.
- Siblings and duplicates: `genomic_prediction_maize_flowering_time` (`TBD -> 2nd Tier`, priority 2) is the same
  trait of the same species on another population, Azodi et al. 2019's pan-genome cut of 391 lines; this record is
  the better data that screening named, and from another population it is its own record, not a duplicate (PROV-4).
  `genomic_prediction_soy_yield` (`Yes`, a built folder) is the same task shape in another crop, so a distinct task
  (PROV-7), and its decisions on the group key and the metric are the precedent here.
  `genomic_prediction_rice_flowering_time` and `genomic_prediction_switchgrass_height` are the other Azodi cuts.
  External collections: none.
- Better data: none found for this task in this round. The same source holds a far denser genotype of the same
  population (Panzea's ZeaGBS v2.7, 955,690 SNPs over 17,280 public samples, of which the NAM share is not stated
  on the page), which is more markers for the same lines rather than more units, so it is a version question for
  the curator (PROV-6) and not better data.
- Papers and pages: Buckler et al. 2009 (above); https://www.panzea.org/phenotypes; the archive at
  https://cornell.box.com/s/su1vodojjq5g8wg2aw8crimdx6328px6.
- Metric: none found at the source: Buckler et al. is a QTL-mapping paper and the Panzea page defines no task, so
  there is no deliberate choice (MET-5). The nearest named metric for this task is Azodi et al. 2019's pooled
  Pearson's r, which is context from a sibling and not this source's call. On the shipped BLUPs the between-family
  share of the days-to-anthesis variance is 0.472, so MET-18 applies as it does on `genomic_prediction_soy_yield`
  (54.3%): the metric is declared per family, the pooled score is named as the original from context, and the
  declaration reports the share and what a family-mean predictor scores. Inputs: the family, which ships.
- Risks for /add-dataset: the genotype table ships no line identifier, only the family and the three traits, so its
  join to the BLUP table is positional; checked here, every one of the 4,699 trait values matches a BLUP value of
  its own family to two decimals and the first rows align exactly, so the trait doubles as the key, but a build
  states this and asserts it (PROV-13). The genotype table holds 4,699 of the BLUP table's 5,463 lines, and which
  764 it drops is unchecked. The markers are imputed at the source and cannot be checked from the release
  (LEAK-30 at most); 1,106 markers is a coarse linkage map beside what this population now has. Panzea states no
  licence or terms of use on the pages read (EV-4, no verdict reason). The plot tables hold the check B73, which is
  not a NAM line and must not become a row of the line table. Duplicate marker profiles were checked and there are
  none.
- Priority: gap 0 (biology & life sciences has 11 accepted, thin at 6.5 or fewer, and regression 78 is not thin),
  use case + (the breeder and the selection decision are named by the task's own literature), source + (a Science
  paper, a public archive, and the raw plot values beside the line values), shape + (4,699 lines x 1,106 markers),
  no minus: the positional join is measured and settled here, and the unstated licence is no verdict reason.

CC (2026-11-26, Andrej): accepted, go to `/add-dataset`.
- The screening's verdict stands: 4,699 lines over 25 families, 1,106 markers, the target in days, and the raw plot values beside the line values.
- Priority 4 kept. Nothing was built at screening.

CC (2026-11-27, Andrej): back to `2nd Tier`, priority 1; the v2 folder leaves the working copy.
- The reason is worth, not validity. A full review panel found no leak, no copy across a split, no artefact in the target and no feature from after the prediction point, and the reading that the task has no signal across its groups was refuted by re-running it with models specified for the problem.
- What decided it: the honest unit is 25 crosses rather than 4,699 lines, the pooled headroom over a constant is about 2%, 1,106 correlated markers carry some 40 to 80 effective components, and the task is a narrow genomic-prediction problem rather than a heterogeneous tabular one.
- Nothing is lost. The definition that passed `dataset check` is in the working copy's log with the date of its removal, and every measurement the panel made is in this record's review, which keeps all five issues with their resolutions. `genomic_prediction_maize_flowering_time` keeps pointing here as its better data.

CC (2026-11-30, Lennart): issue 6 B (second round of PR #136; reverses issue 4 C, Andrej, 2026-11-27): "Bring it back and ship. and run add-datasets and make sure to review it." The withdrawal rested on no written rule: tuned methods spread (per-family r 0.26 to 0.42) and the gain changes which lines a breeder advances (about 1.0 day a cycle, 40% of a perfect ranking). The trait named in genomic_prediction_soy_yield's CC line of the same day does not keep this dataset out: flowering time is a selection trait in its own right. The folder is restored from the working copy's log and ported; issue 5 is answered with its B (the caveat bullet).
**Assessment (AI, 2026-11-30):** review panel (focused re-check: claim auditor, precedent checker, mediator): ship after changes (text only, applied); disputed: the between-family reach and the permutation null's size (EV-1, TP-2 step 1, settled by measurement), the unsigned few-groups acceptance (SPLIT-5) and the refit half of issue 5's note (no rule; Andrej's cross-dataset call); for the curator: the split and metric marks and issue 7. Priority 3: gap 0 (no thin domain, problem type or regime), use case + (a breeder's ranking inside a new cross), source + (the project's own release), shape + (1,106 numeric features, grouped), risk - (issue 7 open; the honest unit is 25 crosses).
**Assessment (AI, 2026-11-30):** TP-11, the field check: the best honest model scores 0.418 per family (ridge on family-centred inputs; the ridge at alpha 1,000 0.351) against 0.405 for a genomic BLUP on days to silking with one family held out at a time and the within-family r averaged over 24 families (Ramstein et al. 2020, Genetics 215:215-230, Table 2), which is this metric; Ogut et al. 2015 report 0.22 to 0.38 within families with 80% of each family in training. In line, nothing to explain. EV-4: no model fitted elsewhere can be scored on these parent-of-origin dosages, and the nearest cross-panel figure (Ames to NAM hybrids, days to silking 0.331) is below ours; the source's own QTL model is unmeasured. Issues 1 and 2 were closed without a choice on 2026-11-27; the definition ships option A of each, and nothing measured today bears on them.
CC (2026-11-30, Lennart): the declared split (grouped on `family`, the 25 NAM crosses, 20x3 folds, `UnseenGroup`, leaf L-EXP.kind) is checked and stays as declared, and the few-groups warning (`groups_test_groups_few`, 25 families, 8 or 9 per test fold) is accepted as written.
CC (2026-11-30, Lennart): the declared metric (`mean_group_pearsonr` on the family, from context, with the pooled correlation as the overruled original) is checked and stays as declared: "sounds good to me, but maybe then generalize the name of the metric to not contain numerai going forward?"
CC (2026-11-30, Lennart): issue 7 B: "Keep the lookup half, move the refit half to text every container carries."

## Review

**Outcome:** added: 4,699 recombinant inbred lines of the 25-family maize Nested Association Mapping population,
days to anthesis in days from 1,106 imputed linkage-map markers, whole families held out, scored by the
within-family correlation. The AI recommends shipping it as defined. Validity holds: the data and the target are the
project's own Buckler et al. 2009 release; the full panel of 2026-11-27 found no leak, no copy across a split, no
artefact in the target and no feature unavailable before the season, and refuted the reading that the task has no
signal across its families; the re-check of 2026-11-30 found no validity problem. Value: tuned models spread from
0.26 to 0.42 per family, in line with the field's own hold-out of whole families, and the worth that withdrew the
dataset (issue 4, Andrej, 2026-11-27) was settled the other way (issue 6, B, Lennart, 2026-11-30). Quality: the
re-check corrected one claim and about a dozen figures in the notes, all applied. Left for you: the split mark with
the few-groups acceptance, the metric mark and issue 7.

**Main points:** three marks, in rank order: the split (whole families held out), which also signs the few-groups
acceptance at 25 families, 8 or 9 per test fold, inside the range already accepted (9 to 39 groups on five datasets,
the soy sibling's 39 among them), since issue 3 closed without a choice when the dataset was withdrawn; the metric,
the within-family correlation; and issue 7, whether the sentence that a model fitted once on all rows scores a
perfect 1.0 leaves this definition. The AI recommends as implemented on the first two and B on issue 7. Issues 1
and 2, also closed without a choice, need no mark: the definition ships option A of each (the parent-of-origin map,
days to anthesis).
Second round (2026-11-30, for Lennart): issue 6 (the withdrawal reopened, beside the soy dataset that ships).

**Record judgment:** the screening block holds up on the data and its two open risks are closed, but one of them
was closed the wrong way round: the genotype table does carry a line identifier, as its first column, so the
"positional join" the screening worried about never existed and the definition now reads the id. The screening's
between-family share of 0.472 is wrong (0.6933 on what ships); its "27 families" are 25 families plus the IBM
population and a block of inbreds that includes B73 and the founders; and its marker-density risk is refuted, since
a tenth of the markers keeps 92% of the score. The panel's own corrections are in the definition and in the panel
block below.

**Issues for Andrej:**

1. **Ship on the parent-of-origin map, or rebuild on the population's absolute-allele genotype?**

   **Problem:**
   - The 1,106 shipped markers are coded relative to B73, so a 2 names a different founder's segment in each
     family and the features carry no absolute allele at all.
   - That is why the between-family part of the target, 69.3% of its variance, is unreachable by any model here,
     and why a dense SNP release would not be a denser version of this task but a different one.
   - The same population has a public absolute-allele release (955,690 SNPs over 17,280 public samples), whose
     overlap with these 4,699 lines is not measured.

   **Effect on the task:** under B the features change entirely, the family mean becomes partly predictable, and
   the per-family metric of issue 4 would no longer be forced; the rows and the use case are untouched.

   **Experiments:**

   | | measured |
   |---|---|
   | family-by-marker mean calls | all 25 x 1,106 lie in 0.441 to 1.581, none fixed in any family |
   | markers needed for the score | a tenth of them keeps 92% of the declared metric; ~31 markers per haplotype segment |
   | effective width | 77 components carry 90% of the marker variance, participation ratio 42.5 |

   **Options:**

   | | Option | What it does | Pro | Con |
   |---|---|---|---|---|
   | A | Keep the parent-of-origin map (implemented) | 4,699 lines x 1,106 markers, the release's own pairing | genotype and phenotype come from one release and one paper; density is saturated, so nothing is lost to coarseness | the features cannot express the between-family component, which forces the metric of issue 4 |
   | B | Rebuild on the absolute-allele release | the same lines against the dense SNP release | a model could learn founder allele effects, and a pooled score would stop being wrong | a different task, not a better version of this one; another download and join; the overlap with these lines is unmeasured |
   | C | Ship both | A now, B as a second record | the comparison becomes measurable | two datasets of one population, and the curator picks one anyway |

   **Recommendation:** A, and B as its own record if it is ever wanted. The panel's practitioner and its blind
   reviewer agree on the facts and split on the conclusion: density is saturated, so A loses nothing to the map's
   age, while B is the only route to a learnable between-family component. **Decision:** A, B or C?


   **Andrej (2026-11-27):** The dataset is not worth a slot; back to 2nd Tier.

   **Resolved (2026-11-27, Andrej):** not taken. The dataset does not ship, so this question is closed without a choice between its options; the evidence under it stands for whoever picks the record up again.

2. **Which of the three flowering traits is the target?**

   **Problem:**
   - The genotype table carries days to anthesis, days to silk and the interval between them in the same three
     columns, and the definition takes the first and drops the other two.
   - All three are measured on the same plants within days of each other, so none can be a feature for another.
   - Days to silk is the trait a drought breeder reads, and the interval is the one the source's own paper studies
     as a stress indicator.

   **Effect on the task:** the target column changes; the rows, the markers, the grouping and the metric do not.

   **Experiments:**

   | trait | within-family SD | between-family share | ridge, within-family r | within-family r with anthesis |
   |---|---|---|---|---|
   | days to anthesis (implemented) | 1.99 d | 0.693 | 0.372 | — |
   | days to silk | 2.24 d | 0.681 | 0.373 | 0.886 |
   | anthesis-silking interval | 0.79 d | 0.324 | 0.309 | 0.010 |

   **Options:**

   | | Option | What it does | Pro | Con |
   |---|---|---|---|---|
   | A | Days to anthesis (implemented) | one dataset, the pollen-shed date | the trait this population is known for, and the paper's own title names it | the other two columns are discarded |
   | B | Days to silk instead | the silking date | closer to what a drought breeder selects on | the same trait by measurement (within-family r 0.886) and predicted no better, so nothing changes |
   | C | All three as separate datasets | three folders of one population | nothing is discarded | the interval needs managed drought to mean anything, and three cuts of one table are one task |

   **Recommendation:** A. Silk is the same trait days later; the interval is a genuinely different one but these
   are unstressed summer nurseries, where the panel's practitioner says it carries little of what makes it worth
   selecting on. **Decision:** A, B or C?


   **Andrej (2026-11-27):** The dataset is not worth a slot; back to 2nd Tier.

   **Resolved (2026-11-27, Andrej):** not taken. The dataset does not ship, so this question is closed without a choice between its options; the evidence under it stands for whoever picks the record up again.

3. **Is the breeder's next cross a new one, or one already phenotyped?**

   **Problem:**
   - The definition holds out whole families, which is a breeder ranking the progeny of a cross nobody has grown.
   - A breeder who has phenotyped part of a cross and wants the rest ranked is an equally real use case, and that
     is a random split over lines.
   - The choice carries the few-groups warning with it, since 25 families give 8 or 9 per test fold.

   **Effect on the task:** under a random split every test line has full siblings in training; the family then
   becomes a legitimate input and the task is much easier.

   **Experiments:**

   | | whole families held out (shipped) | random over lines | splits |
   |---|---|---|---|
   | untuned ridge, declared metric | 0.164 | 0.188 | 60 |
   | random forest | 0.300 | 0.335 | 60 |
   | LightGBM | 0.265 | 0.301 | 60 |
   | LightGBM with `family` as a feature | not applicable | 0.517 | 15 |
   | pooled R^2, LightGBM | -0.144 | +0.226 | 60 |
   | a model fitted on two thirds of one family's own lines | 0.56 | — | 15 |

   The markers name a line's family on 50.3% of held-out lines against 4.0% by chance, so a random split hands a
   model the between-family component rather than merely adding siblings.

   **Options:**

   | | Option | What it does | Pro | Con |
   |---|---|---|---|---|
   | A | Hold out whole families (implemented), accepting the few-groups warning | 20 x 3 splits over the 25 families, 8 or 9 per test fold | the question genomic selection is bought for; the warning is inherent to it and the signal across families is measured | 25 groups is few and the repeats reuse them, so the honest unit is the family |
   | B | Random split over lines | siblings of a test line are in training | more folds, no few-groups warning | a breeder ranking a new cross does not have its siblings; `family` would have to become a feature, and the score mostly measures family membership |
   | C | Both, as two datasets | A and B as separate folders | both use cases served | two datasets of one table, and the easier one would read as the better result |

   **Recommendation:** A, with the warning accepted as the definition writes it. The split auditor ran the
   alternatives and found none better; the practitioner, playing the breeder, calls A their own decision.
   **Decision:** A, B or C?


   **Andrej (2026-11-27):** The dataset is not worth a slot; back to 2nd Tier.

   **Resolved (2026-11-27, Andrej):** not taken. The dataset does not ship, so this question is closed without a choice between its options; the evidence under it stands for whoever picks the record up again.

4. **Is the headroom this task offers worth a benchmark slot?**

   **Problem:**
   - The panel's blind reviewer, judging without our notes, would not benchmark on it: model families are hard to
     separate on a pooled score, and the effective sample is 25 crosses rather than 4,699 lines.
   - Read on the declared metric the same data separates models cleanly, from 0.05 for the best single marker to
     0.42 for the best honest model, with a dummy at 0.
   - The two readings disagree because a pooled score is mostly a test of predicting an unseen cross's mean, which
     these features cannot carry and which the breeder reads off the parents anyway.

   **Background:** an earlier version of this issue asked whether the dataset has any signal across its groups, on
   the ground that every model scored below the training mean there[^s28]. That premise was tested again with
   models chosen for the problem and does not hold, so there is no Must to answer and the question is the narrower
   one above.

   **Effect on the task:** the whole dataset, but as a judgment of worth rather than of validity.

   **Experiments:** pooled R^2 on unseen families, over 21 of the shipped splits:

   | model | pooled R^2 | folds above 0 | per-family r |
   |---|---|---|---|
   | training mean | 0.0000 | 0 of 21 | undefined |
   | ridge, penalty by inner cross-validation | +0.0445 | 20 of 21 | 0.369 |
   | ridge on markers centred inside each family | +0.0569 | 21 of 21 | 0.424 |
   | shrunk LightGBM | +0.0559 | 19 of 21 | 0.298 |
   | random forest, 300 trees | +0.0468 | 19 of 21 | 0.291 |
   | HistGradientBoosting | +0.0269 | 16 of 21 | 0.260 |
   | PLS, 8 components | -0.0066 | 10 of 21 | 0.342 |
   | an under-regularised ridge, and the group probe's defaults | -0.84 to -0.136 | 0 | 0.164 |

   The field's own GBLUP was attempted and the implementation was mis-scaled, so it is not reported. On the
   declared metric a within-family label permutation null over 200 runs has mean 0.0005 and SD 0.0068, putting the
   observed 53 SDs above it, and the breeder's realised gain is about 1.0 days per cycle at a fifth selected, 40%
   of a perfect ranking, positive in 94% of crosses.

   **Options:**

   | | Option | What it does | Pro | Con |
   |---|---|---|---|---|
   | A | Ship as defined (implemented) | the dataset enters with the per-family metric | signal confirmed on both metrics once the model fits the problem; the metric is realised gain up to a constant; a real decision with a real actor | the pooled headroom is small, and the honest unit is 25 crosses |
   | B | Ship with the family-centred deviation as the target | the task becomes within-family transfer explicitly | every metric then agrees and a leaderboard reads straight | the target stops being the source's published value, which is what keeps this dataset clear of the rule the sibling needed an exception to[^rows] |
   | C | Do not ship | back to 2nd tier | spends no slot on a narrow genomic-prediction task | the outside objection rests on a pooled score the task does not declare, and the blind reviewer did not have the metric in its kit |

   **Recommendation:** A. The blind reviewer's verdict is the one piece of the panel worth weighing against
   shipping, and it was reached without the declared metric, which its own report notes was missing from its kit.
   On the metric the dataset declares, models separate across the full range and the signal survives a permutation
   null by 53 standard deviations. **Decision:** A, B or C?

   [^s28]: the split rule that a regression whose models all score below the mean on unseen groups has no signal
       across groups. Its trigger is not met here once the models are specified for the problem.
   [^rows]: the split rule that a dataset ships the source's own rows; the sibling
       `genomic_prediction_soy_yield` computes its line value from the plots and files an exception for it,
       while this dataset ships the published line value and needs none.


   **Andrej (2026-11-27, C):** Honestly, I think the dataset sucks. Put it back to 2nd Tier.

   **Resolved (2026-11-27, Andrej):** C. The dataset does not ship. Nothing in the panel's validity findings drove this: no leak, no copy across a split, no artefact in the target, no feature from after the prediction point, and the no-signal reading was refuted. The decision is the one this issue asks, whether the headroom is worth a benchmark slot, and the answer is no: the honest unit is 25 crosses rather than 4,699 lines, the pooled headroom over a constant is about 2%, the effective width is some 40 to 80 components of 1,106 correlated markers, and the task is a narrow genomic-prediction problem rather than a heterogeneous tabular one. The record goes to `2nd Tier` at priority 1 and the v2 folder leaves the working copy; the definition stays in the log of that copy, and the panel's measurements stay here.

5. **Does the benchmark have to enforce the per-split refit, and record the public lookup?**

   **Problem:**
   - The participant kit ships `days_to_anthesis` for all 4,699 rows, test rows included, and nothing makes a
     participant refit per split, so one model fitted on every row and scored on all 60 splits reaches a perfect
     1.0 against an honest ceiling of 0.421.
   - The source file the task card links is a single unauthenticated download holding the identical 4,699 rows
     with the identical labels, so a join on the genotype vector also reaches 1.0.
   - Neither is a flaw in the task's design: the panel's gamer found no exploit in the features, the label, the row
     order, the split or the metric.

   **Effect on the task:** none on the data. It decides whether a number from this dataset is verifiable.

   **Experiments:** fit once on all rows, score all 60 splits: 1.000 (LightGBM) and 0.636 (ridge at alpha 0.1),
   against an honest 0.421. Marker pre-selection over all rows before fitting on the training side: +0.031, still
   below the honest ceiling. Every other attack returned nothing.

   **Options:**

   | | Option | What it does | Pro | Con |
   |---|---|---|---|---|
   | A | Nothing; the harness already refits per split for our own runs (implemented) | no change | the collection fits its own models, so the exploit is not a route a scored model has, which is the standing decision on public lookups | an outside leaderboard built on this folder reports unverifiable numbers |
   | B | Record both in the definition as a caveat | one bullet naming the two and what they cost | a reader knows what a score here means | a published note tells a participant where to look |
   | C | B, plus ask the framework to hand a model only its training rows | a change to the harness, not to this dataset | closes the one exploit that is ours to close | a framework change for a problem no shipped collection has |

   **Recommendation:** B. The lookup is the same question you settled on 2026-11-26 for a public derived copy, and
   the answer there was that the collection fits its own models; what is new here is the refit, which is cheap to
   state and would be cheap to enforce later. **Decision:** A, B or C?


   **Andrej (2026-11-27):** The dataset is not worth a slot; back to 2nd Tier.

   **Resolved (2026-11-27, Andrej):** not taken. The dataset does not ship, so this question is closed without a choice between its options; the evidence under it stands for whoever picks the record up again.

6. **Bring maize back beside the soy dataset that ships, or keep it at 2nd Tier with a written reason?**

   * **Problem:**
     - Issue 4 withdrew this dataset on worth (Andrej, 2026-11-27: 25 crosses as the honest unit, a pooled headroom
       of about 2%, 40 to 80 effective components, a narrow genomic-prediction problem), while its sibling
       `genomic_prediction_soy_yield`, which has the same traits, ships (Lennart, 2026-11-30, second review of PR #136).
     - No written rule carries the withdrawal: the rules keep a task whose tuned methods spread and leave a
       retirement on worth to a gain too small to change the decision[^m6a], and on the within-family metric both
       datasets declare this one is the stronger.
     - The fact Lennart named as setting soy apart is the trait (yield, what the selection is for, against flowering
       time here), so the question is whether that fact keeps this dataset out.
   * **Reopens:** issue 4, settled by Andrej on 2026-11-27 as option C (do not ship, back to 2nd Tier).
   * **Background:** the two datasets on the points of the withdrawal, as each record measured them.

     | | maize_nam_flowering_time (2nd Tier) | genomic_prediction_soy_yield (ships) |
     |---|---|---|
     | crosses, the honest unit | 25 | 39 |
     | within-family r, ridge | 0.369 (penalty by inner cross-validation) | 0.218 (fixed penalty) |
     | within-family r, best honest model | 0.424 | 0.296 |
     | within-family permutation null | 53 SDs above | 41 to 78 SDs above |
     | breeder's realised gain | about 1.0 day a cycle at a fifth selected, 40% of a perfect ranking | 93 kg/ha at the top 10%, 24% of a perfect ranking |
     | target | the line value the project publishes | a line value we compute (an exception to keeping the source's rows) |
     | trait | days to anthesis (flowering time) | yield |

   * **Effect on the task:** the whole dataset. No validity finding is in doubt: issue 4 records no leak, no copy
     across a split, no artefact in the target and no feature from after the prediction point.
   * **Consistency:** Lennart's worth calls keep a task whose gain changes the decision (consumer_complaints,
     2026-11-26; deafness_gene_carrier_hearing_loss, 2026-11-29) and retired forest_fires only when the gain was too
     small to change it[^m6b]. Flowering time is a trait breeders select on to fit a variety to its latitude
     and season, so a better ranking of it changes which lines advance, if less directly than yield does.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep at 2nd Tier, with the trait as the written reason (implemented) | the record stays `2nd Tier`; a CC line names flowering time against yield as what keeps it out, in place of the unwritten worth call | consistent with the soy call on the fact Lennart named; nothing to rebuild | the written rules keep a task like this one, so the reason stays a judgment of worth no rule holds |
     | B | Bring it back and ship | the definition returns from the working copy's log (the parent of commit cffb7210), ported to today's package; `dataset check`, the probes, and issue 5 answered | follows the rules as written; the stronger of the two on the metric both declare | reverses Andrej's call of three days earlier; a port, a download and a fresh check before it can ship |
     | C | Amend the worth rule first | write a worth test into the task-probe rules (a floor on honest units, or the trait's place in the decision) and decide both datasets by it | the call becomes a rule, not two judgments | reaches shipped datasets too and needs both curators; the slowest |

   * **Recommendation:** B. Under the written rules this dataset has what keeps soy: a real signal across tuned
     methods and a gain that changes which lines a breeder advances, and it is the stronger of the two on the metric
     both declare. The trait is a fair difference, but flowering time is a selection trait in its own right, so A
     rests on a worth call the rules do not make. A if both curators hold that only the selection target itself earns
     a slot. **Decision:** A, B or C?

   **Notes for the AI:** on A, one CC line naming the trait as the reason, with both curators' names; nothing else.
   On B, restore `datasets/_dev/tabarena-v0pt2/maize_nam_flowering_time/` from the parent of cffb7210, port it
   (imports from `data_foundry.definition`, the merged check slugs), download its raw files as its
   `download_description` says, run `dataset check` and the task, leak and group probes, answer issue 5 (its
   recommendation B, the caveat bullet), set the record to `Yes` with `v2_path`, add a CHANGELOG entry, and a CC line
   naming Andrej's decision it reverses. On C, a draft of the amended worth rule for both curators before anything else.

   [^m6a]: **TP-3** (Must): "If tuned methods spread, keep the dataset." **TP-2** (Should), step 2: "The curator may,
     case by case, retire a task whose real gain is too small to change the decision the use case makes ... Before
     retiring, check whether a metric closer to the decision would show a larger gain."
   [^m6b]: forest_fires (Lennart, 2026-11-11): "the signal on unseen days is real, but too small to change the use
     case's decision"; consumer_complaints (Lennart, 2026-11-26): kept as shipped under TP-3, the tuned
     configurations spreading; deafness_gene_carrier_hearing_loss (Lennart, 2026-11-29): kept on step 2 of TP-4.

   **Lennart (2026-11-30, change):** Option B: Bring it back and ship. and run add-datasets and make sure to review it

   **Resolved (2026-11-30, Lennart):** B, reversing issue 4 C (2026-11-27, Andrej). The folder is restored from the
   working copy's log and ported (imports from `data_foundry.definition`; the splits comment drops the folds the
   build now writes); the record reads `Yes` with its `v2_path`. The three raw files downloaded today match the
   archive's checksums. Issue 5 is answered with its B: a bullet records the two routes to a perfect score, the
   refit on all rows and the public lookup. `dataset check`: 0 errors, 0 warnings over 29 checks; today's leak,
   task, group, time and dtype probes flag nothing (random forest 0.303 per family, ahead of the dummy on all 30
   splits the task probe runs). A focused re-check panel (claim auditor, precedent checker, mediator) found no validity problem and
   corrected the notes: the between-family part is nearly, not wholly, out of reach (which cells hold an imputed value
   rather than a call identifies the family), the observed score is about 24 SDs above a null refitted on shuffled labels, not 53, the split costs and recipes are
   re-measured, and the field check now stands in the metric reason (our best 0.418 against Ramstein et al. 2020's
   0.405 for the same question). Three points go to you: the split mark, which also signs the few-groups acceptance,
   the metric mark, and issue 7. Not built.

7. **Keep the per-split refit sentence in this definition, or move it to text every container carries?**

   * **Problem:**
     - Issue 5's B, applied with your issue 6 B, records two routes to a perfect score: a model fitted once on all
       rows, test rows and their labels included, and scored on every split, and a lookup of each row's marker vector
       in the source archive, which holds the labels.
     - The refit route holds for every container whose rows ship with their labels, and no other definition says
       it, while Andrej's cross-dataset call of 2026-11-26 holds that the collection fits the models itself on the
       shipped splits[^r7a].
     - The lookup half has a precedent in the sibling, where Andrej recorded a public file holding the labels with
       its measured size[^r7b], so the question is mainly the refit half, though the file here is the source archive
       the definition itself reads, where the sibling's is a second derivation it does not read.
   * **Reopens:** issue 5, settled by Lennart on 2026-11-30 as option B, with issue 6 B.
   * **Effect on the task:** none on the data or on a score the collection reports; it decides where a caveat that
     holds for every container is written.
   * **Experiments:** measured on the 60 shipped splits by the claim auditor and the mediator; the within-family
     correlation, higher is better.

     | Route | Score on the declared metric |
     |---|---|
     | the honest best (ridge at alpha 3,000 on family-centred inputs, fitted per split) | 0.418 |
     | LightGBM fitted once on all rows, 2,000 trees / 100 trees | 1.000 / 0.785 |
     | ridge at alpha 0.1 fitted once on all rows, family-centred markers / as shipped | 0.636 / 0.451 |
     | a lookup on the marker vectors of the archive's genotype table | 1.0 |

   * **Consistency:** your call of 2026-11-08 put a line that holds for every container with a weight (a test row's
     weight is for the scorer only) into every README and `describe()`, not into one definition[^r7c]. The lookup
     half follows the sibling. Issue 5's recommendation of 2026-11-27 read the halves the other way round (the
     lookup as settled by Andrej's call, the refit as new): his call was on public copies, and its reason covers
     the refit.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both halves (implemented) | the bullet stays as written, the refit as a finding about this dataset | keeps issue 5's B, which your issue 6 B carried; the size is measured here | a caveat of every container reads as a property of this one, and no other definition carries it |
     | B | Keep the lookup half, move the refit half to text every container carries | the refit sentences leave the bullet; every generated README and `describe()` gain a line that a score counts only from a model fitted on each split's training rows; the hand-off list gains a guard that the adapter hands a model only its training rows' labels, with this dataset's 1.000 as the example | matches Andrej's reason and your placement of the weight line of 2026-11-08; an outside user of any container reads it | this dataset's measured size leaves its notes, kept only as the hand-off example |
     | C | Drop the bullet | the two-routes bullet leaves the notes, both halves; nothing is added elsewhere | one stance for every definition but the sibling; follows Andrej's cross-dataset call on both halves | the sibling keeps its note on the same shape, so the two differ |
     | D | Reopen the cross-dataset item | a rule on when a public copy or a refit is recorded, decided by both curators | the call becomes a rule | needs Andrej; reaches every definition whose source or a derived file of it is public |

     B needs one generated line in the README writer and in `describe()`.

   * **Recommendation:** B. Andrej's reason, that the collection fits the models itself on the shipped splits,
     speaks to the refit directly, and a line that holds for every container belongs where every container's reader
     finds it; the lookup half keeps the sibling's practice of recording a public label file with its size. C if you
     read Andrej's call as covering a lookup in the source too, since most datasets' sources are public.
     **Decision:** A, B, C or D?

   **Notes for the AI:** on A, a CC line recording the keep as an exception to Andrej's cross-dataset call, with its
   fact (the size measured here: 1.000 against an honest 0.418). On B, remove the refit sentences from the "Two
   routes" bullet of `curation_comments` (it becomes "A route to a perfect score"); add the generated line to the
   README writer (`src/data_foundry/definition/report.py`) and `describe()` (`src/data_foundry/schema.py`) beside the
   weight line; add a guard item to `datasets/_dev/tabarena-v0pt2/BENCHMARK_CHANGES_TODO.md` (one fit on all rows
   reaches 1.000 here against an honest 0.418); re-run `dataset check`; a CHANGELOG entry and a CC line. On C, remove
   the bullet and say so in a CC line, with a CHANGELOG entry.
   On D, a draft rule for both curators before anything changes.

   [^r7a]: The working copy's cross-dataset review (removed from the working copy when main was merged; in the git
     history at commit 0289fdcb), item on recording a public derived copy, Andrej (2026-11-26, A): "There is nothing
     to do here since searching the web is not an option for the benchmarks we build." Resolved: "No rule, no
     sentence in the definitions and no probe: the collection fits the models itself, on the shipped table and the
     shipped splits."
   [^r7b]: `genomic_prediction_soy_yield`, issue 7, Andrej (2026-11-26, change): "Record it in the notes and the
     record, with the measured size." The sibling's file is a second derivation its definition does not read, so it
     fell under **PROV-15** (Must): a problem of another copy is noted in the record of the dataset it concerns. The
     archive here is this dataset's own source.
   [^r7c]: `sample_weight` in the definition fields: "The test-row values of a weight scoring column ... are for the
     scorer only: never read them when predicting a test row (LEAK-41; the README and `describe()` say so, Lennart,
     2026-11-08)."

   **Lennart (2026-11-30, change):** Option B: Keep the lookup half, move the refit half to text every container
   carries.

   **Resolved (2026-11-30, Lennart):** B. The bullet keeps the lookup (now "A route to a perfect score") and drops
   the refit sentences, ending on a pointer that the refit holds for every container. The line for every container
   (the README's Splits section and `describe()`: a score counts only from a model fitted on each split's training
   rows) and the matching guard in the benchmark hand-off list are a separate change to the package, outside this
   dataset. `dataset check`: 0 errors, 0 warnings. Not built.

**Review panel:** ship after changes, text only, now made (re-check mediator, 2026-11-30). Re-check of 2026-11-30 on
the restored definition (focused: claim auditor, precedent checker, mediator; the sections marked "re-check"
below): no validity problem; 33 claims tested, one narrative refuted (the family means "not reachable at all") and
about a dozen figures or recipes corrected, all applied; consistent with the soy sibling on every substantive
decision; to the curator: the unsigned few-groups acceptance (split mark), the metric mark and the refit half of the
two-routes note (issue 7). The first panel: full tier, seven evidence roles, run 2026-11-27 on the definition as
committed that morning. Two
caveats on how it ran: the roles were not available as registered agent types, so each read its own role definition
instead; and the blind reviewer and the task gamer were sandboxed by instruction rather than by the hook, with both
reporting what did and did not reach them. The blind reviewer disclosed that the repository's `CLAUDE.md` reached
its context through the harness.

<details><summary>Claim auditor</summary>

31 claims tested, 26 held. It confirmed the marker order with a test the definition did not
have, comparing observed recombination fractions against the map's distances in sequence (Spearman 0.936
forward against 0.049 reversed, in all ten chromosomes), and the line-id recovery against the file's own ids
(4,699 of 4,699). It refuted four statements: the genotype table does carry the line id; "ridge" meant an
undisclosed alpha of 1,000 where the probe log in the same folder prints 0.165; the LightGBM figures did not
reproduce; and two probe claims asserted checks that had not run.

</details>

<details><summary>Column auditor</summary>

No column fails its dtype or its availability at the prediction point, no marker encodes
the family (largest between-family share 0.037), and neither sibling trait survives anywhere in the frame. It
found the imputation understated roughly fivefold and the value 1 described as a call, with the ladder across
recombination breakpoints as the evidence, and it identified the IBM population and the inbred block.

</details>

<details><summary>Split auditor</summary>

"Right with notes; nothing needs re-splitting." It walked the tree to the same leaf, ran
the alternatives (random over lines, a founder's half-sib group, a map-keyed split inside families,
leave-one-germplasm-group-out) and found none better, measured the split's cost on both metrics, and raised
the rule collision that is issue 4.

</details>

<details><summary>Domain practitioner</summary>

Fit approximate, metric kept, with the breeder's equation showing the declared metric
is realised gain up to a constant. It measured the founder's own flowering date as the thing a pooled score
would reward (r 0.965 to the family mean), struck the marker-density gap from the fit reason, and showed the
task delivers a ranking rather than a date.

</details>

<details><summary>Blind reviewer</summary>

Would not benchmark on it as prepared: the honest headroom is 2% of pooled RMSE, model
families are statistically indistinguishable while the regularization strength moves the score five times
further, and the effective sample is 25 crosses. It verified the table against the public source, endorsed
the grouped split and the dropped sibling traits, and proposed the family-centred target that is issue 4
option B.

</details>

<details><summary>Task gamer</summary>

No exploit in the features, the label, the row order, the copies, the metric or the field
design; the framing "holds up against everything I could test". Its two findings are the container's, and
are issue 5.

</details>

<details><summary>Precedent checker</summary>

Consistent with the sibling on the per-group metric, on shipping the source's own line
value and on the public second copy; departing on the few-groups evidence, which has since been measured to
the sibling's standard and is in the accepted warning.

</details>

<details><summary>Mediator (re-check 2026-11-30)</summary>

Mediator report: maize_nam_flowering_time, focused re-check, 2026-11-30

Tier: focused (claim auditor, precedent checker, mediator; the editor next). The column auditor, split auditor and task gamer were not run: since the full panel of 2026-11-27 the port changed only the import path, the first sentence of the splits comment and one new bullet; no feature, target or split changed.

1. Judgment record

Verdict: ship after changes (text only: no change to the data, the split or the metric).
Validity: SEL holds; USE-1 holds (approximate fit); LEAK-10 holds (days to silk and the interval dropped); LEAK-17 holds (no shared profile; the 7 near-copies sit inside one family); LEAK-30 at most weak, its hedge relabelled as a `Potential leak, kept on purpose:` note; SPLIT-5 holds (L-EXP.kind, UnseenGroup on the family; split mark pending); SPLIT-26 holds (the source's published line value); PROV-13 holds (marker order verified on the data).
Value: TP-2 step 1 holds (a refit on shuffled labels puts the observed 0.351 about 24 SDs above the null, not 53); TP-3 holds (tuned methods spread, 0.26 to 0.42), which Lennart's issue 6 B follows; TP-11 holds but was unrecorded (best 0.418 against the field's 0.405, Ramstein et al. 2020); MET-18 conditions 1 and 2 hold, origin context (MET-11), metric mark pending; EV-4: no outside model excludes the dataset, and the source's own QTL model is unmeasured.
Quality: EV-1/EV-7: one refuted narrative (the between-family part "not reachable at all", "models get them backwards") and about a dozen figures or recipes to correct; one 164-character line.
Weighed: worth settled by the curator (issue 6 B, Lennart, 2026-11-30); not reopened.
For the curator: (1) the split mark with the few-groups acceptance; (2) the metric mark; (3) the refit half of the issue 5 bullet, a consistency question against Andrej's cross-dataset call of 2026-11-26.

2. Agreed facts

- 4,699 lines in 25 families (126 to 196 each), 1,106 markers; 60 splits (20 x 3), 8 or 9 families and 1,442 to 1,729 lines per test fold, each family tested 20 times, no family on both sides, training sides overlapping at a mean Jaccard of 0.498; no exact copy across the split (0 of 93,980 test rows).
- The target is the source's published BLUP (line ids and all three traits match the line table); the marker order is confirmed; days to silk correlates 0.886 with the target within a family.
- 69.3% of the variance lies between families; the within-family SD is 1.99 d; a family-mean oracle scores pooled r 0.793 and 0 within a family; the founder's own date predicts the family mean at r 0.965.
- Per-family scores over 60 splits: ridge alpha 1,000 0.351 (SE 0.005 over splits, 0.030 over families; positive on 60/60 splits and in 24/25 families); random forest 0.300 (0.303 in today's probe); LightGBM 0.256 to 0.265; best honest model 0.418 (ridge alpha 3,000 on family-centred inputs; 0.4255 on the first 21 splits); dummy 0.
- TP-11: Ramstein et al. 2020, Genetics 215:215-230, Table 2 hold out one family at a time and average the within-family r over 24 families, this metric exactly; a genomic BLUP scores 0.405 for days to silking on testcrosses to PHZ51. Ogut et al. 2015 report within-family 0.22 to 0.38 with 80% of each family in training. Our 0.351 and 0.418 are in line.
- Today's probes: leak none; dtypes 0 of 1,106; task: random forest beats the dummy on 100% of 30 splits (+0.3026, SE 0.0087); group learnability ridge -0.500, RF -0.036, LightGBM -0.025, 5-NN -0.222.
- Worth decided by Lennart (issue 6 B, 2026-11-30), reversing Andrej's issue 4 C; the reversal follows TP-3, no drift (two curators).

3. Changes to make now (no decision needed; text in dataset.py)

1. "What a marker column is": replace the "not reachable at all" consequence with the measured reach (predicted family means span about one day against a true 70.2 to 82.9; LightGBM's squared error on those means 8 to 10% below the training mean's, a random forest's 2%, a ridge's 0%, much of it from the non-call pattern); the metric is per family because the breeder ranks inside one cross (MET-18), not because the family means are out of reach. Re-run: between-family R^2 against the training mean +0.084 (LightGBM defaults), +0.095 (probe config), +0.018 (RF), +0.0003 (ridge alpha 1,000).
2. The non-call bullet: the non-call pattern fingerprints the family (LightGBM names a held-out line's family on 84% of a random third from it alone, 42% from the calls, 4% by chance; a family's non-call share 6.8% to 8.5% correlates -0.55 with its founder's days to anthesis; under the grouped split its family offsets correlate +0.68 with the true means); set at genotyping from no phenotype, so founder information, not a leak; the LEAK-30 hedge relabelled as a `Potential leak, kept on purpose:` note (PROV-13).
3. The family bullet: the family shows only in the joint non-call pattern, which the grouped split keeps from naming a test family.
4. Splits comment, last paragraph: rewritten on the measured reach; the raw negative correlation (-0.68 ridge, -0.69 RF) comes from the split (the training mean alone correlates -0.83 with the true family means), offsets from the training mean point the right way (LightGBM +0.53, RF +0.34, ridge +0.02); the refit null on labels shuffled inside each family (100 runs, 60 splits) has mean 0.001, SD 0.015, max 0.040, about 24 SDs below the observed (the claim auditor's run: SD 0.0117, about 30 SDs); the untrue "The curator signs that reading off" sentence goes.
5. Accepted warning: "undefined per family" becomes "scores 0 by the metric's convention"; the refit null as in 4.
6. Metric reason: the original named as the pooled correlation (Azodi et al. 2019 on another maize panel); Ramstein et al. 2020 added as the field check (0.405 against our best 0.418, TP-11); 0.421 to 0.418; the selection sentence re-measured (0.95 d ridge, 0.82 RF, 1.18 best; 37% and 46% of the 2.57 d a perfect ranking returns; positive in 95% of crosses); optional: alpha 1,000 fixed, inner-CV ridge 0.370 (21 splits).
7. Splits comment, paragraph 1: cite Ogut et al. 2015 for the field's random holdout; the family-naming clause re-measured (42% from the calls, 84% from the non-call pattern, 4% by chance; LightGBM pooled R^2 +0.231 against +0.037); Ramstein et al. 2020 hold out one family at a time; the port's line break rejoined.
8. Splits comment, paragraph 2: split costs 0.022 / 0.035 / 0.041 on the declared metric, 0.194 / 0.112 / 0.031 on a pooled R^2; the unreproduced paired clause dropped; "markedly harder" to "harder".
9. Splits comment, paragraph 3: RF learnability -0.036; "0.424 (0.418 over all 60 splits)".
10. Time basis: germplasm holdout drops the ridge at alpha 1,000 from 0.351 to 0.283 (0.115 at alpha 1), a random forest from 0.300 to 0.225; the sweet-corn group negative on average for every model; "harder".
11. Grouping definition: the `all_rows` sentence kept to the linear case (a per-family shift a correlation inside the group does not see).
12. LEAK-10 bullet: "a ridge predicts it about as well (within 0.006 of the target at fixed penalties)".
13. The issue 5 bullet: recipes named (1.000 LightGBM at 2,000 trees, 0.785 at 100; 0.636 ridge at alpha 0.1 on family-centred markers, 0.451 as shipped; against the honest 0.418); the lookup is on the marker vectors of the archive's genotype table (the line table has 5,463 rows and no markers); the source's own QTL model named as another public carrier of the labels, unmeasured (EV-4).
14. Record and working copy: a dated CHANGELOG entry; issue 6's Resolved turn with issue 5 answered B; Assessment lines for TP-11 / EV-4 and for issues 1 and 2 (closed without a choice, the definition ships option A of each, nothing measured today bears on them); the priority reset by the selection factors; the metric and split marks for the curator.

4. For the curator, ranked

1. Split mark, with the few-groups acceptance (SPLIT-5, L-EXP.kind; TP-5 and definitions.md "groups_test_groups_few"; `accepted_check_warnings` is filled by the curator). Never signed: issue 3 was closed "not taken" and the AI wrote the acceptance. For signing as written: 25 families is inside the accepted range (soy 39, huesken 30, airfoil 33, open_university 22, gse40279 9 plates; covertype 3 refused), the signal is per family (24/25 positive, SE 0.030). Against: the honest unit is 25 crosses (Andrej's issue 4 point), a worth argument the curator has settled. Recommendation: accept as written, in the split mark's CC line.
2. Metric mark (MET-18 conditions 1 and 2; MET-11 origin context). Never signed. The conditions hold, the declaration reports the share and the oracle against named models, and the field's work on this population uses this metric exactly (Ramstein 2020). Recommendation: as implemented, with item 6.
3. The refit half of the issue 5 bullet (no written rule; principles "Consistent judgement"). The bullet says nothing makes a participant refit per split, which holds for every container, and no other definition says it. For keeping: Lennart's issue 6 B answered issue 5 with B; the size is measured here. For moving: Andrej's cross-dataset item (resolved A, 2026-11-26): "No rule, no sentence in the definitions and no probe: the collection fits the models itself, on the shipped table and the shipped splits"; and Lennart's 2026-11-08 precedent that a container-wide matter goes to the README, `describe()` and BENCHMARK_CHANGES_TODO.md, not one definition. The lookup half follows soy's issue 7 B. Options: (a) keep both halves; (b) keep the lookup half and move the refit half to BENCHMARK_CHANGES_TODO.md; (c) drop the bullet; (d) reopen the cross-dataset item. Recommendation: (b).

5. Disputed points

1. "The between-family part is not reachable from the features at all"; "models get them backwards": refuted by measurement (the training mean alone correlates -0.833 with the true family means; offsets from it LightGBM +0.53, RF +0.34, ridge +0.02; between-family R^2 for LightGBM +0.08 to +0.095; the non-call pattern's offsets r +0.683). The reach is small, so "nearly out of reach" stays true. Text fix only.
2. The null's size: the definition's 53 SDs does not reproduce from its stated recipe; TP-2 step 1 prescribes a refit on shuffled labels, which gives about 24 SDs (mediator) to 30 (claim auditor). The conclusion stands.
3. The few-groups acceptance and the refit half: the curator's calls (section 4).
4. The task gamer did not run in this tier; the full panel's exploits map as known (the refit on all rows; the public lookup, whose note named the wrong file; marker pre-selection over all rows, +0.031). New since then: the non-call fingerprint (handled by the grouped split; not a leak) and the source's QTL model (EV-4; unmeasured; cannot change a decision since the lookup already bounds the score at 1.0).

6. Consistency

Followed: soy (per-family metric from context; L-EXP.kind on the family, 20 x 3; the public lookup recorded with its size); the `all_rows` grant declared for the use case (huesken, protein_model_quality_rf_pcp, sat11_hand_algo_runtime, soy); LEAK-10 on the sibling traits; SPLIT-26 (the source's line value, needing no exception); TP-3 and TP-2 step 2 keeps (consumer_complaints, deafness_gene_carrier_hearing_loss), set apart from forest_fires (the gain changes which lines advance) and from telemonitoring_parkinsons (SPLIT-28: the decision is made inside the family, where the signal is far above a refit null). Departures without a distinguishing fact, both to the curator: the unsigned few-groups acceptance and the refit half against Andrej's cross-dataset A. Cross-dataset follow-ups: soy's `all_rows` wording (measure on soy first), soy's missing SPLIT-26 Cases row, Cases rows for MET-18, TP-11 and TP-2/TP-3 after the curator's marks, and the no-signal item (SPLIT-28) as a GitHub issue.

</details>

<details><summary>Claim auditor (re-check 2026-11-30)</summary>

Claim audit (focused re-check), maize_nam_flowering_time, 2026-11-30. Nothing edited in the repo.

VERDICT: no validity problem (P1-P5). Split, target, features and metric stand. Two narrative claims refuted outright; about ten figures or recipes need correcting. TP-11 holds (in line with the field).

Places: DC = curation_comments, SC = splits_comment, MR = metric reason, TB = time_basis, AW = accepted warning, GR = grouping.definition, TS = task_summary. Numbers over all 60 shipped splits unless noted.

| # | claim | where | result | measured | rule |
|---|---|---|---|---|---|
| 1 | 25 families, 126-196 lines | TS/DC/GR | holds | 25; 126 (pop 13)-196 | SPLIT |
| 2 | 8 or 9 families and 1,442-1,729 lines per fold; each family tested 20x; 60 distinct training sides; Jaccard 0.498 | AW/SC | holds | exact; no family on both sides | SPLIT-5 |
| 3 | 69.3% between-family variance | MR | holds | 0.6933 | MET-18 |
| 4 | within-family SD 1.99 d | MR | holds | 1.991 (mean of family SDs) | MET-18 |
| 5 | family-mean oracle pooled r 0.793, within 0 | MR | holds | 0.7925 / 0.0 | MET-18 |
| 6 | ridge a=1000: 0.351, SE .005 splits / .030 families, SD .150, 24/25, -0.043 (P39) to .506, 60/60, pooled r .209 | MR/AW/SC | holds | 0.3511, .0048, .030, .150, 24/25, -0.043 to .506, 60/60, .2091 | TP-2 |
| 7 | untuned LightGBM 0.265, pooled r 0.245 | MR | holds | .2653/.2451 with the probe's config (300 trees, lr .05); LightGBM defaults .256 | TP-1 |
| 8 | ridge a=1 0.164; family-centred inputs lift it to 0.278 | MR/GR | holds | .1640; .2793 | |
| 9 | RF 0.303; beats dummy on 100% of 30 splits by +.3026 (SE .0087) | AW/SC | holds | today's probe exact; .3003 over 60 | TP-1 |
| 10 | best honest = ridge a=3000 on family-centred inputs, 0.421 (0.424 on 21 splits) | MR, DC, SC | 0.421 off by .003 | .4183 over 60 in every variant tried; .4255 on first 21 | |
| 11 | founder's own DTA predicts family mean r=.965; pooled r .764 against the markers' .225 | MR | holds | .9648; .764 | MET-18 |
| 12 | within-test-family permutation null 200 runs, mean .0005, SD .0068, 53 SDs | SC/AW | number refuted, conclusion holds | not reproducible from the stated recipe: one permutation per run over all splits SD .0124 (28 SDs); a fresh permutation per split SD .0031 (113 SDs). Refit on shuffled labels, 100 runs: within-family SD .0117, max .032, about 30 SDs; global SD .0179, max .047. No run near .351 | TP-2 step 1 |
| 13 | earliest fifth: about 1.0 d ridge, .77 RF, 40% of perfect, positive in 94% of crosses | MR | holds roughly | ridge a=1000 .95 d, 37% (perfect 2.57 d), 95% positive; RF .82 d | |
| 14 | family x marker means .441-1.581, 93.5% in .8-1.2, none fixed; 7.71% non-call; max marker between-family share .037 | DC | holds | exact | LEAK-30 |
| 15 | marker order and map (1,399 cM, about 25 breakpoints per line) | DC | holds | exact; 1,399.3 cM; 23.3 breakpoints | PROV-13 |
| 16 | a tenth of the markers keeps 92% | DC | holds, conservative | 96-97% | |
| 17 | 7 pairs >95% identical, all inside one family; no shared profile | DC | holds | 7/7 within family; 0 exact | LEAK-17 |
| 18 | line table 5,463; 764 with a value and no markers | DC | holds | exact | PROV |
| 19 | DTS r .886 within family; predicted equally well (.373 vs .372) | DC | holds in substance | .886; the model behind .373/.372 is not named; at fixed alphas DTS beats DTA by .005-.006 | LEAK-10 |
| 20 | field design: 9 families miss Columbia MO 2006; env effects span 26 d; r .976; between-family share .605/.635 | DC | holds | same nine; 26.7 d; .975; .613/.638 | SPLIT-26 |
| 21 | germplasm holdout .116 ridge / .202 RF; sweet group negative for every model | TB | holds only for an unnamed penalty | .116 is the untuned ridge a=1; the a=1000 ridge gives .263; RF .202; sweet negative for all three | writing |
| 22 | markers name the family on 50.3% of held-out lines (4.0% chance); pooled R2 +.220 vs +.051 | SC | holds roughly, model unnamed | LightGBM multiclass 46.3%; LightGBM pooled R2 .231 random vs .037 grouped | SPLIT-5 |
| 23 | split cost on declared metric .024/.035/.036; on pooled R2 0.370 | SC | 0.370 refuted | declared .022/.035/.041; pooled R2 cost .194 (LightGBM), .112 (ridge), .031 (RF) | EV-1 |
| 24 | probe learnability: ridge -.500, RF -.028, LGBM -.025, 5-NN -.222 | SC | stale | today RF -.036; the other three unchanged | EV-2 |
| 25 | "between-family part not reachable from the features at all"; "no model predicts an unseen cross's mean"; "models get them backwards, -.72 ridge / -.78 RF" | DC bullet 2, SC last paragraph | REFUTED | (a) the backwards correlation is the grouped split's training-mean shift: the constant training-mean prediction correlates -0.833 with true family means. (b) Models' own family offsets from the training mean point the right way: LightGBM +.527, RF +.343, ridge a=1000 +.024. (c) The family is encoded in which cells hold imputed non-call values: on a random split, LightGBM on those indicators alone names the family on 84.6% of held-out lines; under the grouped split their family offsets correlate +.683 with true means. Known at genotyping, uses no phenotype: not a leak | EV-1, SPLIT-5, MET-18 |
| 26 | fit once on all rows: 1.000 (LightGBM), 0.636 (ridge a=0.1) | new DC bullet | holds only with unstated recipes | ridge a=0.1 on the markers as shipped .4505; .6364 needs family-centred inputs; LightGBM .785 defaults, .878 probe config, 1.0000 at 2,000 trees | EV-6 |
| 27 | the line table the task card links holds the same 4,699 lines; a join on the genotype vector reaches 1.0 | new DC bullet | right in substance, wrong file | the line table has 5,463 rows and no marker vectors; the genotype table in the same archive (markergenotypes062508.txt) holds the 4,699 vectors with all three traits; a lookup on the vector matches 100% | EV-2 |
| 28 | all_rows grant worth nothing: test-family centring gives identical scores | GR | linear models only | LightGBM on family-centred inputs, 15 splits: test centred on its own family .253, on the training mean .340 | |
| 29 | "training mean is undefined per family" | AW | refuted | the metric's convention scores a constant 0; the probe's dummy reads 0 on every fold | MET-13 |
| 30 | metric: mean_group_pearsonr from context; original = "the pooled correlation the field reports" | MR | holds; attribution can be sharper | MET-18 conditions 1 and 2 hold; Ogut 2015 reports within-family first; Ramstein 2020 Table 2 scores the mean over populations of the within-population r, the declared metric exactly | MET-11, MET-18 |
| 31 | info task_metric_input_is_model_input | check | right and harmless | `family` is the group column, not among the features | MET-2 |
| 32 | features known at the prediction point, no copy across the split, split fits the use case | - | holds | non-call pattern fixed at genotyping; 0 exact copies over 93,980 test rows | P4 |
| 33 | Buckler 2009 QTL model / denser releases | DC scope | untested | science.org refuses automated fetches | EV-4 |

TP-11 (added 2026-11-29, after the 11-27 panel). Ours: .351 (ridge a=1000), .370 (ridge, inner-validated penalty, 21 splits), .418 (best, centred ridge). Field: Ramstein et al. 2020, Genetics 215:215-230, Table 2 (PMC7198274): one population held out at a time, genomic BLUP, NAM RILs x tester PHZ51, trained on the other 23 families; days to silking 0.405, the average correlation over the 24 populations. Ogut et al. 2015, Heredity 114:552-563 (PMC4434247): within-family Ra2 0.22-0.38 over six traits with 80% of each family in training. Riedelsheimer et al. 2013 and Lehermeier et al. 2014 on half-sib transfer. Finding: holds; the best .418 is in line with the field's .405 for the same question.

EV-4 outside-model clause: nothing excludes the dataset; no model fitted elsewhere can be scored on these parent-of-origin dosages, and the nearest cross-panel figure (Ames to NAM hybrids, DTS 0.331) is below ours.

What I would change, ranked (all text in dataset.py; no change to data, split or metric): 1. rewrite the "not reachable" bullet and the splits comment's last paragraph (row 25); 2. record TP-11 (Ramstein 0.405, Ogut) and that EV-4's outside clause has no applicable model; 3. replace the 53-SD null with the refit-on-shuffled-labels null (about 30 SDs); 4. the new bullet: name the recipes and the file; 5. the numbers of rows 10, 21, 23, 24, 28, 29, 19; 6. (optional) the metric's original stated more sharply (Ramstein Table 2); 7. cosmetic: one 164-character line, and the port's line break.

</details>

<details><summary>Precedent checker (re-check 2026-11-30)</summary>

Precedent check: maize_nam_flowering_time as it stands (2026-11-30)

Verdict: the definition is consistent with its sibling and the precedents on every substantive decision, and Lennart's B is the call the written rules support. Two decisions need the curator: the few-groups acceptance, which no curator has signed, and the per-split refit caveat, which departs from Andrej's cross-dataset call. Several records need bringing up to date. One blocker came first: the record's Outcome line still read "not added", so the review parser rejected the review and the register dropped all six maize issues (fixed by the main session).

(1) The two datasets side by side

| Point | maize | soy (the precedent) | Finding |
|---|---|---|---|
| Per-group metric (MET-18) | `mean_group_pearsonr` on the family, from context; the original is the field's pooled r | the same; Azodi's pooled r named as the overruled original (Andrej, 2026-11-26, issue 6 C) | Consistent. Maize's source declares no metric (Buckler 2009 maps QTL; Ogut 2015 reports within- and across-family results side by side), so conditions 1 and 2 settle it, as at protein_model_quality_rf_pcp, huesken_sirna_efficacy and wadden_sea_sibes_macoma_abundance; condition 3 is not a gate here. Optional: add the inner-CV ridge figure (issue 4: pooled R^2 +0.0445) beside the oracle's comparison. |
| Few groups: 25 families, 8 or 9 per fold, against 39 and 13 | accepted text in the definition | accepted by Andrej, 2026-11-26, issue 3 B | Substance consistent, sign-off missing: 25 lies inside the accepted range (soy 39, gse40279 9 plates, huesken 30, airfoil 33, open_university 22; covertype 3 refused), but no curator signed maize's acceptance (issue 3 closed "not taken"); the house rule requires the curator's word and a CC date. Prompt 1. |
| Public lookup | issue 5 B bullet: refit per split plus a join to the source file | issue 7 B (Andrej): a derived public copy recorded with its size | The lookup half follows soy. The refit half departs from Andrej's cross-dataset call of 2026-11-26 (in git history at 0289fdcb, REVIEW.md): "A, left as is. No rule, no sentence in the definitions and no probe: the collection fits the models itself." No other definition carries a refit caveat. Prompt 2. |
| Target | the source's published line value (a BLUP over 8 environments) | a value we compute; Exception to SPLIT-26 (Andrej, 2026-11-26) | Consistent: SPLIT-26 holds for maize and needs no exception. Soy's SPLIT-26 Cases row is still missing in splits.md. |
| Split and leaf | L-EXP.kind, `UnseenGroup` on the family, 20 x 3 | the same; Andrej's split sign-off CC (2026-11-26) | Consistent (same leaf, same count under SPLIT-33). Maize has no split or metric sign-off yet: give it both marks. |

(2) The definition's other decisions
- L-EXP.kind against SPLIT-5: consistent in the decision, short in the citation: the splits comment calls the field's random holdout a habit (SPLIT-5) without citing a paper; the source prescribes no split.
- The `all_rows` context grant: consistent with huesken (Lennart, 2026-11-05: "the context follows the use case, not the gain"), protein_model_quality_rf_pcp, sat11_hand_algo_runtime and soy. A factual clash: maize measures that test-side centring changes nothing for a linear model under a within-family r, while soy credits the grant with +0.078 for ridge; for ridge test-side centring shifts every prediction in a family by one constant, so maize is right and soy's wording should be corrected after a measurement on soy (EV-1).
- The other flowering traits dropped: consistent with LEAK-10 and PROV-6.
- Marker coding: consistent with CLEAN-14; "LEAK-30 at most" is a hedge: say the imputation is per line, or use the kept-leak label.
- Wording: the accepted text calls the training mean "undefined per family" where the metric scores a constant 0; the splits comment's "The curator signs that reading off in the record's review" is not true yet.

(3) The reversal
- Consistent with the written rules: TP-3 keeps a task whose tuned methods spread (per-family r 0.260 to 0.424); TP-2 step 2 retires only a gain too small to change the decision (here about 1.0 day a cycle, 40% of a perfect ranking, positive in 94% of crosses). Lennart's own worth calls agree (forest_fires retired; consumer_complaints and deafness_gene_carrier_hearing_loss kept). Andrej's C was the call with no rule behind it; different curators decided, so no drift.
- Lennart's soy CC of the same day names the trait as what sets soy apart; after B it no longer separates the outcomes. Write that down so the soy line is not cited as a standing reason to keep flowering-time tasks at 2nd Tier.
- A comparable pooled score decided differently, with the reason on record: telemonitoring_parkinsons was retired under SPLIT-28 and TP-2 (Lennart, 2026-10-02) at a pooled R^2 of about +0.037; maize's tuned pooled R^2 is +0.045 to +0.057. What sets maize apart: the decision is made inside the family (MET-18), where the signal is far above a permutation null; the clinician needs a new patient's level.
- `priority: 1` came with Andrej's 2nd Tier CC; before it was 4.

Prompts for the curator
- Prompt 1: accept the few-groups warning at 25 families as written, inside the range already accepted? (drafted as a new issue: a accept as written, b accept after measuring to soy's standard, c do not accept; recommendation a)
- Prompt 2: keep the per-split refit caveat, when Andrej's cross-dataset call of 2026-11-26 left public lookups out of every definition? (a keep both halves, b keep the lookup half and take the refit half to the framework, c drop the bullet, d reopen the cross-dataset item; recommendation b)

What should be written down: a CC line naming the reversal; the Outcome and Main points; issue 6's Resolved turn carrying issue 5 B; `checked_by` and the AI tags once Lennart signs; the priority; a soy Assessment that the trait no longer separates the outcomes; a CHANGELOG entry; Cases rows (MET-18 for maize; TP-2/TP-3 for the keep as the counter-case to forest_fires; the principles' tension "The right split against the score"; SPLIT-28 set apart from telemonitoring_parkinsons; soy's missing SPLIT-26 row); and the open cross-dataset item on the no-signal rule (SPLIT-28) as a GitHub issue.

</details>
