# Sources, duplicates and evidence

Part 5 of the curation rules, under P5 (Faithful, unique data) in [principles.md](principles.md). The rules of earlier
parts win over this file's rules in a conflict; within this file a rule wins over the rules below it of the same
strength. How to weigh, exceptions and amendments: [principles.md](principles.md).

Where a dataset first came from, whether it is a duplicate, how to cite the evidence, and how to tell whether the
data is real. Whether generated data is in scope is decided by SEL-16 in [selection.md](selection.md); how to detect it
is here (PROV-3).

## Rules

### Known and real data

**PROV-1 (Must).** The data comes from a known source, so we can tell what it is. A working download link is not a
known source: when following every link ends at an anonymous re-upload with no documentation and no traceable upstream
(paper, competition, institution, an identifiable first uploader), the origin is unknown. A dataset that still lacks
the information needed to decide after a thorough search is `No`, and that is the curation team's call; only the end
of a search counts ([selection.md](selection.md), "Unknown or unclear source"). PROV-2 keeps, case by case, a sound
upload whose first platform cannot be traced but that has a source to point to (amended 2026-10-21, Lennart). Marker:
`Missing source information`. Cases: water_quality_and_potability,
3d_estimation_using_rssi_of_wlan_dataset_complete_1_target, calendardow.

**PROV-2 (Should; narrows PROV-1).** A source that is plausible but unclear in a detail stays, with a note of what to
clarify. A bare record of a known origin (a link, no description) is no lack of information either. An upload whose
first platform cannot be traced is kept for now, case by case, when the data looks sound (it passes PROV-3) and there
is a source to point to: the first upload, or a named course or teaching platform. The gap is written as an
approximate fit (USE-8) with a note of what is unknown, and the risk is taken knowingly (Lennart, 2026-10-21: "if the
data looks good enough even without a good source but there is a source, we want to keep it for now and risk it";
this widens the amendment of the same day for a named platform). Cases: bad_customer_detection (Lennart, 2026-10-14),
tour_travels_churn, mobile_churn, credit_card_customers, bank_customer_churn (tour_travels_churn, credit_card_customers
and bank_customer_churn were later retired under PROV-3).

**PROV-3 (Must).** The data is real: not generated, and not a real table someone reworked (relabelled, columns renamed,
values replaced). A table that looks clean and scores well can still be either. Generated data is `No`; the scope rule
is SEL-16 in [selection.md](selection.md), the detection is the nine tests under Methods, "Is the data generated?".
Marker: `AHDS`, usually with `Missing source information`, and `Data Quality Issue` when a real table was manipulated.
Values the data owner perturbed for privacy (disclosure control on a real cohort) are no rework when no test under
Methods measures damage: the data stays, with a note saying what was checked and what cannot be (Lennart, 2026-10-21;
framingham_heart_study_fhs). Without a source statement or a generator, measured marks are judged case by case: either
calibrated marks from at least two of the tests under Methods, or marks linked to the label (test 5 or 7), can be strong
enough. The marks count on the columns we ship; marks found on the file as published count when they extend to the
shipped version, which is again case by case (amended 2026-10-21, Lennart: "either might be strong enough; on the
columns we ship, and if the marks on the published file leak/extend to the shipped version (which is again
case-by-case)"; prompted by credit_card_customers, stroke_prediction and hepatitis_c_egypt). Cases:
customer_satisfaction_in_airline, ecommerce_shipping, homeq_default_prediction, video_game_fps_prediction,
framingham_heart_study_fhs, water_quality_and_potability, credit_card_customers, hepatitis_c_egypt,
bank_customer_churn, santander_customer_transaction_prediction, food_delivery_time.

### Duplicates

**PROV-4 (Must).** A dataset enters once: two records that end at the same original source are duplicates, even when
their direct links differ. The reliable signal is the original source, not the data layout: two uploads of one
dataset can look very different (column names, dtypes, row counts, preprocessing), and similar-looking tables can be
different datasets. Test: trace each candidate back to where the data first came from rather than diffing tables
(Methods, "Tracing a duplicate"). Marker: `Duplicate`.

**PROV-5 (Must).** Confirm the source before marking a duplicate. Cases: colleges (Lennart, 2026-10-12).

**PROV-6 (Must).** Different versions or cuts of one underlying dataset are duplicates too when neither adds a
distinct task: a swapped target, another slice of the same cohort, added or dropped rows or columns. Marker:
`Duplicate`. Cases: arsenic_male_lung.

**PROV-7 (Must; narrows PROV-4 and PROV-6).** Records that share a source but give different tasks are not
duplicates. The comments say why they are distinct, ideally each with its own DOI. Cases:
parkinsons_biomedical_voice_measurements, amex_iid, lung_adenocarcinoma_metastasis (lung_cancer's arrays).

### The source is the first publication

**PROV-8 (Must).** The source of a dataset is where it was first published: the competition, the paper or its
supplement, the institution's release, the first upload. A Kaggle, OpenML, UCI or Hugging Face re-upload of a
government survey, a paper's repository or a company release takes the original's source. Kaggle is the source only
when the data first appeared there or no other source can be found (Lennart, 2026-10-12). Where we download the files
can differ from the source: the download instructions name the copy, and say which original it copies.

**PROV-9 (Must).** The year is the year of that first publication: a competition's launch, a dataset's release (UCI's
"donated on", a Kaggle dataset's first version), the online date of the paper or supplement that holds the rows, the
first commit that shares them. A figure that shows every measured value holds the rows, together with the columns
the publication's own formulas compute from them: a file digitised from it later is a copy, and takes the figure's
publication as its source and year. Not the collection period, not the year of a paper
that only analysed the data, not the BibTeX year of a later citation, not the date of the copy we download (Lennart,
2026-10-12 and 2026-10-14; figures: Lennart, 2026-10-20, airfoil_self_noise). A source that grows over time (a public
register, a scraped site, a monthly archive) takes the year of the snapshot we pin. A Kaggle upload that grew over its
versions is one publication and takes the year of its first version (melbourne_housing_market, 2017; Lennart,
2026-10-22). The year is always a year. When the first publication cannot be pinned, take the best guess the evidence
gives and say in the notes that it is a guess and why; never `Unknown` or `Unverified`, and never an accepted year
warning (Lennart, 2026-11-04, on eucalyptus: "it should pick the best guess and maybe add a comment about this but it
should be a year in the end"). A definition whose publication `year` is not a year does not load.

**PROV-10 (Must).** The citation is the work that published the data, not a paper that used it.

**PROV-11 (Must).** A dataset we rebuild from other sources has those as its origin, not the file it replaces. Cases:
corporate_issuer_credit_rating (Lennart, 2026-10-16).

**PROV-12 (Must).** Links to related work (another competition on similar data, a paper that used it) are not
sources; they go into the comments. Cases: nyc_taxi_trip_duration, melbourne_housing_market (moved 2026-10-12).

### Repair or rebuild before keeping damaged data

**PROV-13 (Must).** When a release is damaged (rows of another patient, units mixed across sites, values scaled over
all rows, labels taken from the wrong rating), check whether the origin has the clean data before keeping the damage
or retiring the dataset, and repair or rebuild from the origin when it has them. Scaling over all rows is a weak leak:
LEAK-30 in [leak_checks.md](leak_checks.md). Cases: SUPPORT2, ashrae, coad_colon_adenocarcinoma,
corporate_credit_rating, lung_cancer.

**PROV-14 (Must).** A repair stays under its record: the same units and the same features, with the damaged values
restored from the origin (PROV-13), even when the table then differs from the release. Only a rebuild from other
sources (new data, new units or new columns, PROV-11) is a new dataset with its own record (Lennart, 2026-10-21;
framingham_heart_study_fhs). Cases: SUPPORT2 (2_month_survival_rate_prediction), cirrhosis_patient_survival_prediction,
framingham_heart_study_fhs (repairs); corporate_credit_rating, rebuilt as corporate_issuer_credit_rating.

### Problems of third-party copies

**PROV-15 (Must).** Copies on OpenML, Kaggle or in other benchmarks often carry their own errors. Note such a problem
in the record of the dataset it concerns, as a problem of that copy, so it can be reported to the maintainers later.
Raise it as an issue only when it changes one of our decisions. Another collection's version of the data, pretraining
overlap and other benchmarks' scores never do: they are no evidence ([evidence.md](evidence.md), EV-4). Name another
collection's version only for provenance or a duplicate. A published model, rule or set of coefficients that another
party fitted on this dataset's own rows and labels is not such a case and does change a decision: its gain is measured
on our shipped splits against a control fitted elsewhere and declared in a `Potential leak, kept on purpose:` note,
and it never excludes the dataset. Only the other direction does: a model or rule fitted on other data, which never
saw this dataset, that scores better on it than the models we fit, because then the task adds nothing (EV-4).
Cases: OpenML 43838, SUPPORT2, OpenML 46372, gse40279_methylation_age.

### Citing papers

**PROV-16 (Must).** Any claim attributed to a paper comes with a text reference: the section, table or page, and the
load-bearing sentence quoted, from text you read (not the title, the abstract or a recollection of the field). Write
it as `Sec. 6.1, p. 12: "..."`. A dataset's paper is often the decisive evidence, and the reference lets the next
curator check it in one step. It prevents two real traps: a paper can refute the claim you were about to make, and a
paper's own framing can decide the verdict. Cases: kddcup99, intrusion_detection.

**PROV-17 (Must).** When a paywalled paper turns out to matter and no free copy turns up (Methods, "Finding a paper's
text"), ask the curator for the PDF. If you go on without it, say so and mark the claim as unverified rather than
paraphrasing the abstract as if it were the text.

### Competition pages are claims

**PROV-18 (Must).** A competition or dataset page is a claim about the data; the discussion threads and the public
notebooks are where the problems surface. Before triaging anything from Kaggle or a similar platform, skim both (by
votes), and write what you find with the thread or notebook link. What to look for: Methods, "Reading a
competition's threads and notebooks". Cases: pkdd-15-taxi-trip-time-prediction-ii.

## Weighed factors

* **Clear provenance** (+): clear provenance is a strong sign of a good dataset (PROV-1).

## Patterns

Quick ways to apply the rules; a pattern never overrides a rule, and the dataset at hand wins over the pattern.

* Duplicates can have a very different structure but almost always share the source. A structural diff is weak
  evidence; shared provenance is strong evidence (PROV-4).
* Suspect generated data when there is no traceable first source, a data card names only "a company" or "an airline",
  "where is this from?" threads stay unanswered, the data is course or competition material, scores look too good (F1
  0.97 on a survey), or distributions look too even. Then run the tests under Methods, "Is the data generated?"
  (PROV-3).

## Methods

### Tracing a duplicate

Trace each candidate back to where the data first came from (PROV-4):

* Compare all links of the candidate records: OpenML ids, Kaggle pages, UCI or DOI, GitHub, the paper. Overlap in any
  canonical link is a strong signal.
* Follow each link to its origin. A Kaggle or OpenML page usually references an upstream source (a paper, a UCI
  entry, an earlier uploader); two records that end at the same source are duplicates even when their direct links
  differ.
* Spot-check by name and rough field structure against datasets you know, to recognise a re-upload under a new name
  and to rule out a false match.

### Is the data generated?

The detection for PROV-3. Run these tests, cheapest first, on the earliest version you can find:

1. Trace the uploads and compare every version. Download each upload in the chain, every file of each, match the rows
   by id or by columns that should stay fixed, and list what changed. For changed labels, fit a shallow tree on the
   original features to see whether a rule picked the changed rows. customer_satisfaction_in_airline: one upload holds
   two files with the same 129,880 ids; in the derived file 8 of 14 rating columns sit under the wrong name, distances
   were replaced, and 14,659 labels were flipped one way by a rule (Female, Personal Travel, wifi at most 3, delay at
   most 130 min) that uses a column the shipped file then drops.
2. Look for row-counter patterns. Sort by the id or the file order, cross-tabulate each categorical column against the
   id modulo k for k up to a few hundred, look at run lengths and at the target rate in blocks of ids.
   ecommerce_shipping: `Warehouse_block` is the id modulo 6 and `Mode_of_Shipment` a 137-id cycle, with no exception
   in 10,999 rows; the target is 100% one class for the first 3,135 ids.
3. Look for copied columns: for every pair of columns on one scale, the share of rows with equal values, overall and
   within each segment. More than about 90% agreement between unrelated items is a copy rule (the airline file: wifi
   equals gate location in 95% of one segment's 39,191 rows). A real survey stays well below (the Brazilian airport
   surveys never exceed 68%, even for near-synonyms).
4. Look for marginals that are too even: categories with identical counts (1,833 rows per warehouse block), ratings
   spread evenly over 1-5 inside a "satisfied" class.
5. Look for class-conditional generation: a correlation between two features that differs strongly by class or
   changes sign, a label-free nearest-neighbour distance that predicts the label, number formats that differ by class
   (homeq_default_prediction: near-copy clusters pure in the label, distance alone AUC 0.92).
6. Look for structure the world would show: units that ought to cluster (passengers of one flight), units that
   ought to keep their attributes (a courier's age and vehicle), physical constraints (arrival delay against departure
   delay), impossible combinations (children on business trips), known reference values. This also shows which parts
   are real: the airline distances spike on actual route lengths (337 mi LAX-SFO, 2,475 mi JFK-LAX), so only the
   passenger part is synthetic. food_delivery_time: none of 1,320 courier IDs keeps one age, rating or vehicle (medians
   of 17 ages and 3 vehicle types over 41 orders).
7. Look for a deterministic target: a near-perfect fit from a simple formula or lookup is `Trivial` and often `AHDS`
   (video_game_fps_prediction: log FPS = game + CPU + GPU, R^2 0.99998).
8. Shuffle within each class: permute the values of a column among the rows of the same class and train a classifier
   to tell the real rows from the shuffled ones, for each column and for all columns at once. ROC AUC near 0.5 means
   the column holds nothing beyond the label, as when a generator draws each column from the label alone; the columns
   of a real table of the same kind stay above. santander_customer_transaction_prediction: 0.49 for all 200 columns at
   once, against 1.0 on Santander's real customer table (santander_customer_satisfaction); bank_customer_churn: seven
   of ten columns 0.48-0.53, against 0.54-0.76 for every client column of bank_marketing. The pairwise form counts the
   column pairs dependent within each class against the rate chance gives (santander: 5.1% outside the 95% band and
   0.1% outside the 99.9% band, against 53% on the real table).
9. Look at the fine structure of the target: a target drawn in two steps, a coarse level the features follow and a
   remainder that is uniform and that no feature predicts, while the other columns change only at the level's edges.
   food_delivery_time: the delivery time is a 5-minute block plus a uniform minute (19.6% to 21.2% of the orders on
   each minute of a block; LightGBM R² -0.074 on the minute against -0.075 for shuffled minutes), and of the courier
   age's variance across delivery minutes 0.0006 of 0.103 lies within blocks.

Calibrate before concluding: run the same statistic on a real dataset of the same kind, since a selection on the label
also changes correlations. Report which columns look real and which look generated, with the decisive test first.
When you can, write the generator down: that settles it, and it leads the report. bank_customer_churn: churn drawn
first, every other column given churn and at most two other columns, tenure, salary and the card flag as noise; this
class-rooted Bayes net, used as a classifier, beats all 40 benchmark methods. The automated marks of generated data and
their calibration are in [task_probes.md](task_probes.md), "Generated data".

### Finding a paper's text

When the publisher's copy is paywalled, spend a short search on a free copy (PROV-17): Unpaywall, Europe PMC, arXiv,
Semantic Scholar, the authors' or institution's pages, and a web search for the exact title in quotes plus "pdf" (with
and without the quotes, and with the first author's name). Copies often sit on PDF mirrors (ResearchGate, SciSpace,
oa.mg, CORE, Academia.edu). When nothing turns up or a mirror cannot be fetched, ask the curator for the PDF as soon
as the paper turns out to matter, with the exact query (a Google search for the title plus "pdf" usually finds it).

### Reading a competition's threads and notebooks

Skim the discussion threads and the public notebooks by votes (PROV-18) for leak threads and "hack" baselines (a
trivial rule that scores near the top), disputes about the test set (random or temporal, ground truth recoverable from
a public upstream), duplicated or mislabelled rows, a column that is the target in disguise, and the uploader's answers
about where the data came from.

## Cases

Precedents: how a rule was applied. They never change a rule; an exception is listed with the fact that set it apart.

| Rule | Dataset | Decision (date, curator) | Kind |
|---|---|---|---|
| PROV-1 | water_quality_and_potability, 3d_estimation_using_rssi_of_wlan_dataset_complete_1_target, calendardow | every link ends at an anonymous re-upload: `Missing source information`, `No` ([selection.md](selection.md), "Unknown or unclear source"). water_quality_and_potability was rejected in the v1 workbook for the source alone (the curator then judged its features free of group or time structure), with no PROV-3 test on record; under PROV-2 as amended (2026-10-21) no recorded fact sets it apart from mobile_churn, so it is due a re-check; re-checked 2026-10-21: the first upload (adityakadiwal, 2021) calls itself "Synthetically generated" and TDS is about 50 times the conductivity, so it stays `No`, with `AHDS` added (2026-10-22, Lennart) | applied |
| PROV-2 | bad_customer_detection | a plausible source unclear in a detail: kept, with a note of what to clarify (2026-10-14, Lennart) | applied |
| PROV-2 | credit_card_customers, bank_customer_churn | a named first platform (Analyttica's LEAPS teaching case 11, offline; a named data-science course) counts as a known source when the data shows no PROV-3 marks; PROV-2 amended (2026-10-21, Lennart); credit_card_customers was later retired under PROV-3 (2026-10-26, row below) | applied |
| PROV-2 | tour_travels_churn | a bare Kaggle upload with no named origin, kept for now: the data passes PROV-3 and the upload is the source to point to; the gap is in the approximate fit (2026-10-21, Lennart; PROV-2 amended); later retired as generated data under PROV-3 (2026-11-06, Andrej) | applied |
| PROV-2 | mobile_churn | every link ends at an anonymous Kaggle upload (2019, empty description); no PROV-3 flag and the data look like a system export: kept, with the unknown operator and churn rule in the approximate fit (2026-10-21, Lennart; PROV-2 amended) | applied |
| PROV-2 | credit_card_customers, bank_customer_churn | covered by the wider amendment as well (a named platform is a source to point to) (2026-10-21, Lennart); credit_card_customers was later retired under PROV-3 (2026-10-26) | applied |
| PROV-3 | customer_satisfaction_in_airline | tests 1, 3 and 6: a derived file with rating columns under the wrong name, replaced distances and 14,659 labels flipped by a rule; the passenger part is synthetic, the route distances real; retired | applied |
| PROV-3 | ecommerce_shipping | tests 2 and 4: `Warehouse_block` is the id modulo 6, `Mode_of_Shipment` a 137-id cycle, 1,833 rows per warehouse block; retired | applied |
| PROV-3 | homeq_default_prediction | test 5: near-copy clusters pure in the label, distance alone AUC 0.92; retired | applied |
| PROV-3 | credit_card_customers | calibrated marks without a label link (a 12-month count that equals Q4 + Q1 in 10,127 of 10,127 rows, spend and inactivity unrelated as in no real credit table, a profile column a classifier cannot tell from a shuffle) and an offline source: enough to retire as `AHDS` (2026-10-26, Lennart) | applied |
| PROV-3 | santander_customer_transaction_prediction | calibrated marks tied to the label: the 200 columns independent within each class at the chance rate (5.1% and 0.1% of pairs outside the 95% and 99.9% bands), real rows not told from rows shuffled within class (ROC AUC 0.49; tests 5 and 8), against 53% and 1.0 on Santander's real customer table; naive Bayes, right by construction, matches TabPFN-3.5: retired as `AHDS`. Disputed as the owner's anonymization and confirmed (2026-11-12, Lennart): the Kaggle model over each value and its count beats both (ROC AUC 0.905 to 0.910) but is still a sum of one-column terms, and whether a value is unique in its column is independent across columns within each class too | applied |
| PROV-3 | hepatitis_c_egypt | marks without a label link: the columns are independent (21 of 406 pairs pass the 95% noise band, 20 by chance; AST-ALT r 0.04, the same HGB in men and women) and the stage is not predictable (macro ROC AUC 0.48-0.50 with all 28 features): left out with `AHDS` and `Data Quality Issue` (2026-10-26, Lennart) | applied |
| PROV-3 | bank_customer_churn | a course table whose generator was written down: a class-rooted Bayes net (churn first, each column given churn and at most two other columns, three columns pure noise) that beats all 40 benchmark methods; the calibrated within-class shuffle test (test 8) agrees (seven of ten columns 0.48-0.53 against 0.54-0.76 on bank_marketing); retired as `AHDS`, which ends the earlier keep of a named course as a source | applied |
| PROV-3 | food_delivery_time | tests 6 and 9, tied to the label: the delivery time a 5-minute block plus a uniform minute that no feature predicts, the other columns changing only at the block edges, courier IDs that keep no age, rating or vehicle, and a courier's age that follows the delivery time (4.2 years below the courier's mean at 10-14 minutes, 3.0 above at 50-54); the delivery points were already known to be the restaurant plus one of 12 equal offsets, and the 20-column upload it was cut from shows the same marks, so a rebuild from it is no way out: retired as `AHDS` | applied |
| PROV-3 | tour_travels_churn | test 2 and the program written down: in the file's own row order every column but age, the label included, is a rule of the row number (22 rules of the kind "every n-th row", age the only random draw), reproducing all 5,724 non-age cells; the program's optimal model beats all 40 benchmark methods on 30 of 30 splits; retired | applied |
| PROV-3 | water_quality_and_potability | the first upload (adityakadiwal, 2021) names its source "Synthetically generated"; TDS about 50 times the conductivity (Spearman 0.021), 1,277 of 1,278 potable rows above 1,000 mg/l: `No`, with `AHDS` added to `Missing source information`; PROV-2 as amended does not keep it (2026-10-22, Lennart) | applied |
| PROV-3 | video_game_fps_prediction | test 7: log FPS = game + CPU + GPU, R^2 0.99998, `Trivial` and often `AHDS`; retired | applied |
| PROV-3 | framingham_heart_study_fhs | BioLINCC's teaching data, anonymised by undocumented methods ("permutations and/or random visit selection", Nahhas, App. A.6): no test fires (digit preference intact, systolic BP ends in 0 for 22.5% of readings; within-person r 0.90 and 0.71 six years apart; per-sex baseline tables match the documentation); kept with a note of what was checked; PROV-3 amended (2026-10-21, Lennart). stroke_prediction, the other candidate (about 1,029 more patients aged 78 to 82 than the trend gives), was retired on its label (SEL-7, 2026-10-26) with `Data Quality Issue`, so it is no case | applied |
| PROV-4, PROV-5 | colleges (OpenML 42727) | marked a duplicate of college_scorecard only after its named original (a Colleges.txt file, still online) proved to be the College Scorecard file of 2013-14: all 7,804 institution ids in it, and faculty salary, size and admission rate agreeing for 97-99% of the colleges (2026-10-12; Lennart asked for that check) | applied |
| PROV-6 | arsenic_male_lung | the lung-cancer version of the same exposure data as arsenic_male_bladder: a duplicate ([selection.md](selection.md), "Duplicates and versions") | applied |
| PROV-6 | heart_disease_cleveland, heart_disease_hungary, heart_disease_va_long_beach, heart_statlog | three hospital files of one study (Detrano et al. 1989), one protocol and label, merged into heart_disease and retired as its duplicates: a model from the other hospitals ranks each hospital's patients nearly as well as one trained there; heart_statlog's 270 rows are Cleveland rows (2026-10-27, Lennart, confirming Andrej's merge of 2026-10-21) | applied |
| PROV-6 | hiva_agnostic, nci_aids_antiviral_screen | a challenge's fingerprint build of a public screen against the screen's own structure release: HIVA's 4,229 labelled rows link to NSC numbers by their bits (97% with confidence) and every label agrees with the NCI file, and its three parts are 42,678 against the screen's 42,682 structure-bearing compounds, so it adds no compound and no label; what it adds is one 2006 ChemTK representation nobody can recompute, which CLEAN-24 as amended drops everywhere else. The structure release wins over the fingerprint build of the same rows: the same shape as ames_mutagenicity / tdc_ames, astrazeneca_chembl_logd74 / tdc_lipophilicity_astrazeneca and bbbp_martins / tdc_bbb_martins, flagged 2026-10-31 (2026-11-02, Lennart) | applied |
| PROV-7 | parkinsons_biomedical_voice_measurements, telemonitoring_parkinsons_biomedical_voice_measurements | one source, two tasks: the first detects a disorder, the second tracks its progression ([selection.md](selection.md), "Duplicates and versions") | applied |
| PROV-7 | amex_iid, amex_non_iid | the IID and grouped versions of one competition ([selection.md](selection.md), "Duplicates and versions") | applied |
| PROV-7 | lung_cancer, lung_adenocarcinoma_metastasis | one study's arrays, two tasks: lung_cancer's histology (retired 2026-11-10) and the study's flag of a possible metastasis from another organ, a new record with its own rows and target (2026-11-11, Andrej); the rebuild from the study's GEO deposit (one MAS5 array per specimen instead of Dataset A's MAS4 means) was a repair under lung_cancer (PROV-13, PROV-14). Cited as PROV-14 until the review of 2026-11-11 (Lennart) | applied |
| PROV-8, PROV-9 | airfoil_self_noise | 1989 and NASA RP-1218, not UCI 2014: the report's Figs. 11-43 show every measured value (the scaled target and the thickness are the report's formulas of them), and UCI's file was digitised from them (Lau, López and Oñate, CIMNE PI-335, Sec. 4.1), so it is a copy; the report's tables do not list the levels (2026-10-20, Lennart; PROV-9 amended) | applied |
| PROV-9 | first_principles_tully_fisher | 1977 and Tully and Fisher (A&A 54), not PMLB: its 18 rows were read off the paper's Fig. 5(a); real measurements, so not `AHDS` (2026-10-20, Lennart) | applied |
| PROV-9 | nikuradse_1, nikuradse_2 | 1933 and Nikuradse's VDI-Forschungsheft 361, not PMLB or the 1950 NACA translation: its Tables 2-8 hold the 362 measurements (2026-10-20, Lennart) | applied |
| PROV-11 | corporate_issuer_credit_rating | a rating history rebuilt from the agencies' SEC Rule 17g-7(b) disclosures and SEC EDGAR has them as its source, not the Kaggle file it replaces (2026-10-16, Lennart) | applied |
| PROV-12 | nyc_taxi_trip_duration | listed the Porto PKDD-15 competition as a source; moved to the comments (2026-10-12) | applied |
| PROV-12 | melbourne_housing_market | listed two Airbnb datasets as sources; moved to the comments (2026-10-12) | applied |
| PROV-13, PROV-15 | SUPPORT2 | the copy's phase II physiology held rows of the wrong patient; restored from the study data (ICPSR 2957) | applied |
| PROV-14 | SUPPORT2 (2_month_survival_rate_prediction), cirrhosis_patient_survival_prediction, framingham_heart_study_fhs | repairs: the same units and features, damaged values restored from the origin, kept under their records (framingham: 4,240 participants matched row for row on 15 features, 249 labels turned from Yes to No, 16 rows dropped); PROV-14 amended (2026-10-21, Lennart) | applied |
| PROV-11, PROV-14 | corporate_credit_rating | a rebuild from other sources (the agencies' rating histories, SEC EDGAR): a new record, corporate_issuer_credit_rating (2026-10-16, Lennart) | applied |
| PROV-13 | ashrae | the readings put in kWh from the data owners' raw files | applied |
| PROV-13 | coad_colon_adenocarcinoma | retired for a rebuild from the GDC's per-sample files | applied |
| PROV-13 | corporate_credit_rating | retired for a rebuild from the agencies' own rating histories | applied |
| PROV-15 | OpenML 43838 (account debt) | the label columns shipped as features: a problem of that copy | applied |
| PROV-15 | OpenML 46372 | a generated table made from the book's 197 rows, posing as real: a problem of that copy | applied |
| PROV-15, EV-4 | TabSTAR's version of a dataset | another collection's columns or labels are no reference for ours; named only for provenance or a duplicate (2026-10-15, Lennart) | applied |
| PROV-15, EV-4 | any dataset | whether a dataset is in some model's pretraining data does not change any decision (2026-10-12, Lennart) | applied |
| PROV-15, EV-4 | gse40279_methylation_age | a third party's published clocks, fitted on these rows' own ages (Hannum, Lin, cAge; Zhang 2019 likely), beat the honest models, cAge on every split (MAE 2.262 against 3.851 over the 60 shipped splits, measured 2026-11-30): declared as a kept leak, no reason to exclude. The clocks that never saw the series do not win: Horvath 2018's skin and blood clock ties (3.875), Horvath 2013 loses (4.489), so the dataset is kept under the clause as written (2026-11-30, Lennart); how a tie is read is put to both curators | applied |
| PROV-15, EV-4 | scores from TALENT and leaderboards | scores other benchmarks published are no evidence: their random splits are wrong for most of our tasks (2026-10-15, Lennart) | applied |
| PROV-16 | kddcup99 | the simulation-artifact critique (Mahoney & Chan, RAID 2003) looks like it condemns KDD, but Tavallaee et al. (CISDA 2009, Sec. III) state that the artifacts "do not affect the KDD data set since the 41 features used in KDD are not related to any of the weaknesses mentioned": the paper refuted the claim about to be made | applied |
| PROV-16 | intrusion_detection | the BCCC/NTLFlowLyzer paper (Shafi et al., Computers & Security 148:104160, 2025) says in Sec. 6.1 "our focus is on developing a profiling system, not a detection system", so its headline ">99.8%" is profile coverage, and the release ships no target, split or baseline: `No Good Target / Scientific Discovery` | applied |
| PROV-18 | pkdd-15-taxi-trip-time-prediction-ii (Porto, ECML/PKDD 2015) | a public snippet predicting `max((len(POLYLINE) - 1) * 15, 660)` scores well, not because test data leaks but because the test polylines are truncated prefixes of the trips (de Brebisson et al. 2015: "The testing dataset is composed of 320 partial trajectories, which were created from five snapshots taken at different timestamps"), so the elapsed time is a lower bound on the target. The competition predicts the remaining travel time from a partial trajectory, a trajectory task; only the notebooks make that visible | applied |

## In Data Foundry

The record fields for source, year and links, the `_duplicate` naming and how to note a third-party problem:
[records.md](../../knowledge-data-foundry/references/records.md). The definition's `sources` (the publication with
its platform, link, license, year and BibTeX; the copies and parts) and `download_description`:
[definitions.md](../../knowledge-data-foundry/references/definitions.md). The
Kaggle command line and other access recipes:
[sources_access.md](../../knowledge-data-foundry/references/sources_access.md).
