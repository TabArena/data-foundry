# Changelog: TabArena v0.2 working copy

## 2026-12-16, third-round decisions applied to eight datasets, two containers built

The curator's answers to the third review round of the wide and many-class batch, applied to the definitions, the
records and, for one metric, to the shared metric library. Two decisions change what a method gets, so the
curator asked for those two containers: `fpa_fod_wildfire_cause_1m` is built as
`01a27e55-4c32-73a5-8382-0742b43d22ef` (checksum `v2:8ce2f2da8ea8`, 0 errors, 0 warnings, 4.6 GB peak) and
`sorel_malicious_pe_1m` as `01a27e6d-04ab-7a95-8284-ae72c4854931` (checksum `v2:c980c786b134`, 0 errors, 0
warnings, 334 GB peak, 42 minutes); both reload with the stored checksum, and both were built from a clean tree at
`b646d5b9`. The six other datasets change no row, fold or value, so no container of theirs is rebuilt.

The task probe was re-run on both containers. `sorel_malicious_pe_1m` flags `solved` again, on the plain ROC AUC
(LightGBM 0.996), which is the flag the declared metric already answers: up to a 0.1% false positive rate the
families spread 0.924, 0.892, 0.565 and 0.549 for the best single feature. `fpa_fod_wildfire_cause_1m` flags
`one_feature` for the first time (`nwcg_reporting_unit_id` on all three splits, skill +0.187 against +0.183 for
untuned LightGBM), and the flag is the probe's 200,000-row cap: on the whole training sides the unit's shrunk
class rates give log loss 1.5022 / 1.5275 / 1.4796 against 1.4051 / 1.4415 / 1.3747 for LightGBM tuned on an inner
time-ordered validation, the model ahead on 3 of 3 splits by 0.0960 (sd 0.0095), 22% of its margin over the class
shares. Both are kept with no change to the definition, and both answers are in the records and in the task-probe
reference's cases.

- `fpa_fod_wildfire_cause_1m`: the use case leads with the discovery-time use, the one the split tests, and names
  the retrospective attribution of the fires whose record carries no cause as the same model applied later (issue
  12, b). The record carries `Class-dependent Recording` with the one note the rule asks for: the hour's
  missingness per window (0.0% to 30.6% in 2022, 0.0% to 27.9% in 2024, against the 2.8% to 21.5% pooled), the
  county code missing only in training, the land owner, and what the recording alone gives away once the reporting
  unit is in the model (unit-conditioned Cramer's V 0.057 to 0.090; a format-and-missingness model 1.85973 against
  the class shares' 1.83804) (issue 13, b). `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` are
  stripped and upper-cased in cleaning: 22 levels collapse, 4,718 rows (0.43%) change value, 189 of them in a test
  window, and no collapsed group carries more than one unit name (issue 14, b).
- `sorel_malicious_pe_1m`: the three windows keep the reason that does not depend on our sample size, the
  release's own test set, with the note that the training floor bounds nothing at this size (issue 10, A); the ten
  hashed bins that hold one flag name each ship as named yes/no categories, under the sibling's names, with the
  hashed-block note rewritten and its cancelling bins corrected against LIEF 0.9.0's lists (issue 12, B). The
  metric reason now states a resolution measured on the windows that ship instead of the earlier sample's: a
  bootstrap SE of 0.0012 to 0.0022 per tree family and 0.0061 to 0.0079 for a linear model, and the same figures
  when the near-copy groups of our own five-column key are resampled in place of single files, the release
  labelling no family (issue 11, C).
- `smartshark_release_defect_prediction`: the declared Popt reads a submission by the score per logical line.
  `mean_group_popt` takes a `rank_by` parameter (`score`, the default, or `score_per_effort`) with its tests, and
  the definition declares the new key (issue 12, A).
- `tcga_pancancer_tumor_type`: the keep of the non-poly-A rows covers all seven, six of which no field marks
  (issue 16, a); the splits comment states what the 34-tumour bile-duct class carries of a fold's loss, with the
  random-patient control beside it (issue 17, b).
- `cns_tumor_methylation_classification` and `sarcoma_methylation_classification`: the short-class keep stays a
  recorded exception, restated on the shipped sets (4.4% of the scored tumours carrying 16.3% of the best family's
  loss; 3.8% carrying 11.1%), filed in the rule's Cases table for both (sarcoma issue 13, b, which decides the
  pair). The CNS merge criterion is corrected to the one that was applied, so the WHO 2016 variants that reach the
  floor as their own diagnosis stay (cns issue 18, a); `material` stays dropped on the cohort tie and the chordoma
  class keeps the source's value (sarcoma issues 14 and 15, a).
- `cesnet_quic22_service_classification_1m`: no `Selection Bias` marker, with the distinguishing fact written into
  the rows bullet (issue 13, A).
- `ember2024_malware_detection_1m`: the question drops "alone", so the text no longer contradicts a feature set
  that holds the arrival time (issue 8, B).

## 2026-12-15, `cesnet_quic22_service_classification_1m`: third review round (no container built)

A full panel on the definition as it stands, eleven documents. No defect, no leak, and nothing in the rows, the
features, the folds or the metric changes; the round is text. Nineteen corrections are made and three questions go
to the curator.

The round was convened on the task probe's `few_minority` flag. Four panelists counted the shipped folds
independently: all 102 services are present in every 500,000-row test window, the rarest holding 9, 18 and 6 flows,
and no class is under 5 in any window. The flag describes the probe's own unstratified 200,000-row test-side cap,
not the folds.

The two heavy bundle checks, which the cell budget has always skipped here, were run outside the bundle on all
18,350,075,070 cells of the shipped frame and come back empty: no duplicate column, no column all missing, no
duplicate row over the 135 columns or over the 134 features. Both answers are now recorded in
`accepted_check_warnings` with the frame they were measured on, as `gse40279_methylation_age` does. A sample would
have answered the column question wrongly: on the first 2,097,152 rows `psize_bin1` and `psize_bin1_rev` read as an
exact copy pair, because their 16 and 79 non-zero flows are spread over the month.

- The overrunning flows are 133 of the 140,473,648 service flows and 131 of the shipped frame, not 112, which is
  the count on no frame; the millisecond rounding explains the 30.5% that exceed `duration` by at most a
  millisecond, not these.
- The whole-flow gain is 0.013 to 0.018 by its own numbers, which excluded their own middle window, and 0.018 to
  0.020 on a fresh 200-tree fit. The first-30-packets arm is named as a lower bound rather than the cost of a
  pre-close prediction point: `ppi_len` is min(`packets` + `packets_rev`, 30) on every test flow and the missing
  pattern of the 88 per-packet columns repeats the counts, so such a frame cannot be built by dropping columns.
- The copies across the split are restated with their frames and the equality relation each belongs to: 635 pairs
  of the frame's rows and 785 of the release's are equal without `time_first`, compared bit for bit and then read
  value by value, and 826 under a hash that treats a stored -0.0 in `duration` or `ppi_duration` as 0.0. At most 6
  of a window's 500,000 test flows have such a copy anywhere in its train side, and none once the start time
  counts. The range of 20 to 64 that stood here counts the whole test day before the stratified draw, and "at most
  0.001%" was wrong on its own terms (64 of 500,000 is 0.013%).
- The pure-value sentence is re-run on the shipped frame: eight values, not seven, the eighth `ppi_size_03` = 114
  bytes on 1,403,074 `apple-privaterelay` flows. Both the level counts (19,046 addresses and 1,250 networks on the
  release, 18,859 and 1,230 in the frame) now name their frame.
- The difficulty note is rewritten. The probe's linear model and its default LightGBM are saturated rather than
  weak: with 102 classes the multiclass hessian is about 0.02 a row, so an unbounded leaf runs the margins away
  within a few rounds and the default fit reaches 19% accuracy on its own training rows; the same model and tree
  count give macro ROC AUC 0.504 as released and 0.9957 with a hessian floor. Reference points are given so a
  diverged run can be told from a bad one.
- `time_first` is named as a model input, which it is at the export point. Handed to a tree as a raw epoch second
  it costs 0.0006 to 0.0024 log loss on the three windows, reversing the sign the first round recorded, because
  under a temporal split every test value lies beyond the training range.
- Where the unlisted flows would land is measured: 63.7% of the release's 12,752,625 background flows go to a
  server address that also serves a listed service, so the misattribution is concentrated. Scaled to the network,
  it raises the reported byte volume of `google-services` by 150% and of `google-play` by 44%, against +5.0% over
  all 102.
- The fold spread is a spread across kinds of day, and the three 1M training draws share 62% to 84% of their rows
  because the sampler permutes the frame once with one fixed seed for every fold.
- The comparison the field rule asks for is on the page, quoted from the source's own Table I: its best model
  reaches 80.87% accuracy against 97.5% here, and the difference is the four identity columns the paper leaves out
  and a one-day horizon against its three test weeks, not a better model.
- Smaller: the gap's export counts (3,387 / 3,318 / 2,012, mapped to the right windows), the rounding behind "21 of
  the 102 services", the statistic behind "about 1.7 times" that no natural measure reaches, the capture end as a
  start time, the row budget's train-side ground, the score's per-flow weight against the report's per-byte weight,
  and the nearest opposite precedent named.

The stale figures this dataset's row carries in the use-case rule file are corrected in the same change.

## 2026-12-15, `ember2024_malware_detection_1m`: third review round (no container built)

A full panel on the definition as it stands, eleven documents. No Must is breached and no agent asks for a different
split, metric or window. The two heavy checks the cell budget skips were run at full size and pass (0 duplicate
column pairs of 2,543; 3, 1 and 1 exact copies among the 539,925 scored rows, all same-label), the authors'
extractor was read in full and reads no network, clock or trust store, and the split rebuilds to the row. Nothing in
the rows, the features, the folds or the metric changes; twenty-two corrections are made and three questions go to
the curator.

The panel's two largest measurements:

- Every collection shortcut and every transductive channel is worth nothing where the task is scored. The DLL bit
  alone is full ROC AUC 0.829 and 0.503 in the scored region, the signature bit 0.722 and 0.501, the whole
  submission-clock channel 0.710 and 0.50166. A bound at 0.5% of the benign files cannot be reached by a binary
  feature that only sorts inside its own block.
- The one gain that clears the noise trains on rows the fold's own train index withholds. The kit hands out one
  table with all three folds, so crossing the 91-day gap is worth +0.01449 at 200,000 training rows and +0.01249 at
  the shipped million, and a model trained only on rows after the test window beats an honest one on two of three
  folds. The benchmark's protocol already excludes it; whether the notes say so is issue 9.

The corrections, in short: the source citation named a sentence the paper's first section does not contain; the
benign side discards the grey zone rather than holding "only clear cases" (9, 13 and 40 of a test window's roughly
90,000 benign files carry any engine detection, against 43% to 46% in the sibling, whose own control moves the
score +0.003 to +0.016 for tree families and +0.03 to +0.07 for an MLP, with the family order unchanged); 66 parser
warnings ship, not 87; 59 files carry the extra static analysis in both copies; the time column's separation is
0.548 to 0.579 on the full curve and 0.4997 to 0.5005 in the scored region, and the recorded +0.003 is the gain
from *adding* derived calendar features on top of the raw timestamp, which re-measures at +0.00005 (z 0.07); the
near-copy bullet described the release's twelve test weeks rather than the shipped windows and its AUC pair does
not reproduce, so it is rewritten on the shipped windows with the nearest-neighbour baseline named; a new bullet
says what the 0.5% false positive rate averages over, with a carrier-aware drop (-0.0032, -0.0006, -0.0037)
replacing one that left three carrier columns in the table; the oldest window lies inside the release's own
training period, so the authors' 14 published models have seen every file of it; the newest window scores above the
older two because about 12% of its malicious files are one wave of malformed PE droppers; two check warnings gain
acceptance entries; the sentinel reason named only the section bins and over-stated one group; the metric reason
was wrong about the sibling, since both papers name the same rate and what differs is what a window resolves (about
90 false positives bound the region at 0.1% here against 214 to 254 there); the gap's written basis was the
authors' query date, not when a verdict existed; two week-numbering bases are told apart; and the label filter
leaves the week of 23 June 2024 at 31.0% malicious against 50.0% elsewhere, at the middle train side's edge.

## 2026-12-15, `tcga_pancancer_tumor_type`: third review round (no container built)

A full panel on the definition as it stands, eleven documents. No validity failure: the column audit over all
457,197,440 cells found 0 duplicate rows, 0 duplicate columns and 0 pure feature values, the leak probe finds 0 exact
copies among the 155,380 test rows, and the 60 splits reproduce from the definition to the row. No row, feature, fold
or metric changes. One code line, one record field, one source link and a set of page facts measured before the
second round's drops are corrected; two weighing calls go to the curator (issues 16 and 17).

- `_decisions` counted the group column as a feature, so the generated decision table printed 2,345 genes dropped and
  58,315 kept while the same page declares 58,314 features. The count is `df.shape[1] - 2` (the frame also holds the
  target and the group column).
- `required_split: [Grouped (NON-IID)]` is added to the record, which both methylation siblings carry and this one
  did not.
- The GDC mRNA analysis pipeline, which produced the shipped `tpm_unstranded` values, is named in the source bullet
  and added to the record's `source_links`. Both links the record and the definition offered for the shipped values
  pointed at the PanCanAtlas page, which publishes the EB++ batch-adjusted 20,531-gene matrix the definition
  deliberately does not use.
- The site-against-random cost sentence read its two numbers in the reverse order of its own subject.
- The route's localisation was measured with the glioblastomas that were dropped on 2026-12-07. On the rows that
  ship, the read-layout route is in every gene family (ROC AUC 1.00 from the non-polyadenylated small RNAs alone,
  1.00 from the 51,569 columns outside them, 0.98 to 0.99 from the protein-coding genes alone), so no gene-set cut
  removes it. The sentence claiming a cut would is replaced.
- "Pathology-confirmed" is replaced: the source ships an exclusion file, so a kept row means the review did not
  reject it.
- The centre-and-library clause is false for the one total-RNA re-sequenced lung adenocarcinoma, which is a test row
  in 20 of the 60 splits; it now carries that exception in all three places it appears.
- The colon-and-rectum cost is the pre-merge task's. Merged, those rows carry 0.0 to 1.8% of a fold's loss.
- The group key is not simply one institution's submissions to one study: 16 institution-and-type pairs sit on two
  site codes (738 rows, 9.4%), four of them inside one study, so 7.0% of test instances have a submission batch of
  their own institution in training. The clause is corrected in five places and in the `GROUP` docstring.
- The plate pair is the weaker of the two batches (0.70 against the site batch's 0.77), and against a matched control
  that removes as many random same-class rows it is worth about 0.05 log loss and 1.2 accuracy points, not the 0.016
  measured without a control. The keep itself stands: plate and site together leave one connected component of 8,191
  rows, and purging the test plates leaves 201 to 542 training rows with 6 to 10 of the 27 classes empty.
- TCGA-05-4245's own figures are restored. The route bullet quoted misc_RNA 52%, protein-coding 36% and "about
  2.6 times lower than its class"; those are the mean of that row and TCGA-21-1070, the second total-RNA row, which
  the same round dropped. The row alone is misc_RNA 68.4% (0.2% on average in the poly-A lung adenocarcinomas) and
  about a quarter on protein-coding genes (86%), so about 3.5 times lower than its class.
- The kidney proportions were inverted, "a TCGA project" was described wrongly, and nine counts were stale.
- A per-row transform cannot align the two sequencing protocols: the route is in which gene types the library
  captures, not in a per-sample scale, so no rescaling of a row's values recovers the poly-A composition.

The task gamer's two largest gains read other test rows and are outside the benchmark's protocol, which lets a fit
read only a split's training rows and each test row's own features: the membership signatures of the 60 splits
rebuild all 618 sites exactly, every site holds one class, 98.08% of test rows have a same-site sibling in their own
test fold, and pooling an honest model's probabilities inside the recovered sites takes the log loss from 0.1416 to
0.0086, while caching each row's label across the 60 splits scores 0.0000. The ruling of 2026-12-12 on the same kind
of channel stands; both are recorded in the record against the larger measurement.

## 2026-12-15, `fpa_fod_wildfire_cause_1m`: third review round (no container built)

A full panel on the definition as it stands. No validity failure: three independent attacks (the column audit column
by column with the codebook open, the split audit, and a task gamer told to win with no rules) found no leak, no test
fire has a feature copy on its own training side, the split reproduces from the definition to the row, and the task
probe's `one_feature` flag clears on measurement (a tuned honest baseline beats the single best column by 0.166 log
loss). Nothing in the data, the split, the target or the metric changes here; everything below is text, and three
questions go to the curator (the prediction point, the `Class-dependent Recording` marker, and whether the
whitespace and case variants of the two unit codes and `state` are normalised before the first container is built).

- The row count is corrected to 1,094,292. The known-cause filter leaves 450 fires of 2020-2021 in no window (38 of
  2020 and 412 of 2021, whose cause reached the national record in 2024, 2025 or 2026; Nebraska 248 and North Dakota
  110, debris burning 230 and natural 91), and a row no split uses is not kept. The train-side shares (84.3%, 87.8%,
  92.6%) are the same on either count, and the clause claiming the train sides keep every fire since 2005 up to the
  gap goes with it.
- The noise floor is re-measured with the configuration behind the quoted scores (300 rounds, learning rate 0.08, 63
  leaves, 0.8 row and column sampling), over 5 seeds on the whole shipped train sides: 0.031 (2022), 0.101 (2023, one
  seed at 1.5054) and 0.016 (2024), standard deviations 0.012, 0.042 and 0.006. The band the record carried
  (0.009-0.027) was measured on 300,000-row training samples and is 3 to 10 times too small; two seeds give
  0.0002-0.0088 and miss the tail entirely. Every comparison that leaned on the floor now carries the band and its
  configuration, the single-seed triples whose configuration is not recorded are struck, and the differences the
  start-year and recent-history sentences rest on are stated as inside the spread. The decisions do not move: they
  rest on the collection break, not on the scores.
- The interagency shares are restated from the shipped splits: the training sides are 2.7% (2022), 6.5% (2023) and
  11.4% (2024) interagency, not "5.3% to 14%", and 88.6% to 97.3% of the training fires come from the older systems,
  not 86-95%. The correction runs the way the two sentences warn: the known-cause filter removed the newest
  interagency rows, so the reporting shift from training to test is larger after it, not smaller.
- The domain practitioner's nine wording corrections are applied: what the undetermined value holds (418,586 fires
  the release classifies `Human` with no general cause and 270,796 with no cause information at all, none `Natural`);
  why "Other causes" is near-empty before 2021 (the legacy residual was crosswalked into the undetermined pool, so
  leaving the class out is what keeps the training and test populations comparable across the break); the standard's
  12 named general causes, with `Natural` rather than a lightning class; the target as the cause the record carries
  at the edition's extraction rather than a value fixed once; `source_system` as the compilation's field rather than
  the fire report's; the pool as the fires whose record names none rather than those whose cause is never found; the
  land owner dropped as a reason for the 2005 start, which the hour and the collection break carry; and the note that
  every row is a closed report, since a fire enters the release only with a discovery date, a final size and a
  survey-precise point.
- The protocol line now covers training on rows the fold withholds, measured at -0.0367 log loss on the 3-split mean,
  and its own figure is restated at the third round's 0.0115 for the same channel. The known-cause filter is named as
  a selection on who reports (state and local reports take 93-96% of every window's removals against 75% of the
  eligible rows; Indiana loses 59.7% of its 2024-window training fires), and a clause at the head of the split
  comment says which use the windows, the gap and the filter serve.
- Nine counts measured wrong are replaced: the hour's post-change range (2020 is 35.3%, the 4-16% holds from 2021);
  the land owner's range over the kept fires (16.7-43.2%, against 37-64% over the raw records); Florida's coordinate
  precision, whose example was wrong and is struck; the number format's leak-probe score (0.506); "Other causes" read
  off the state and the date, re-measured per window and stronger than written (0.805 / 0.767 / 0.799 against 0.807 /
  0.790 / 0.668); the three states' never-coded causes ("never" holds for firearms in all three and throughout for
  Georgia only); the states reporting without a time (5 of 55 have none, the median state 3.1%); the 2020-start
  counterfactual (57,500 of 229,751, 25.0%); and the logistic regression that prefers keeping the reporting fields,
  marked as measured before the train filter of 2026-12-12. Two notes are added: the three-month fallback decides for
  5,108 of the 36,876 fires in the 2024 window's last nine months, and the 2022 window ends on 30 December because
  the release holds no record dated 2022-12-31.

## 2026-12-14, `sarcoma_methylation_classification`: third review round (no container built)

A third panel on the definition as it stands. No validity failure: no column leaks, the shipped probe set is GEO's
408,768 CpG probes minus the authors' two applicable lists exactly, the five centre sets reproduce from the
definition to the row and reach the analytic ceiling of 711 scored tumours, no exact feature copy crosses the split,
and no attempt to game the task beat a tuned honest model by more than a fifth of the gap between two model
families. Nothing in the data, the split, the target or the metric changes; everything below is text, and the README
is regenerated from it.

- The short-class share is re-measured on the sets that ship: the 13 scored diagnoses of 7 to 9 tumours hold 31 of
  the 711 scored tumours (4.4%) and carry 16.3% of the best family's log loss, 9.2% of a linear model's and 6.5% of
  a random forest's, and training without the 23 short diagnoses lowers the other diagnoses' loss from 0.1109 to
  0.0755. The figures the note carried (40.4% on 11.9%) are the 863-tumour sets' and go, with the clause that
  claimed the share was larger than the short-class rule's kept cases reach; the recorded exception itself is left
  as it stands until the curator answers issue 13.
- Four statements measured on the retired sets are restated on the shipped ones. The never-tested tumours are the
  harder ones by 0.153 log loss against 0.074 under random folds, with the hardness in the 152 whose diagnosis is
  thin (0.209) rather than in the 156 of the single-centre diagnoses (0.099); the rank transform is a loss and not a
  gain (0.475 to 0.651, against 0.480 for dropping the probes with a missing value and 0.478 for the array as a
  feature); the recurrences score +0.057 log loss (SE 0.080) like the primaries of the 18 diagnoses that hold both,
  where the note had -0.118; and the random-fold pair of the array-route control, which nothing on file measures on
  the shipped sets, is struck rather than carried over.
- The array route's four control numbers are the shipped sets' own: EPIC tumours put 0.121 of their probability on
  EPIC-only diagnoses and 450k tumours 0.069, while on 450k-only diagnoses the two sides are level (0.045 against
  0.048), so only the EPIC-only direction shows a gap. The sentence on the array mix now carries it: the EPIC share
  of the held-out rows is 0.33, 0.75, 0.38, 0.87 and 0.42 against 0.61, 0.51, 0.60, 0.46 and 0.58 in training.
- The within-diagnosis centre separation is restated with the preprocessing written down: a multinomial logistic
  regression on 10,000 random probes at C=0.05, missing values filled with the training mean and no scaling, tells
  one centre's tumours from the others' at a median ROC AUC of 0.78 over the same 46 diagnosis-centre pairs (0.46
  permuted) and 0.68 within one diagnosis and array type (0.45). The pair counts, the diagnoses and the permuted
  nulls were already right; the sizes were 0.92 and 0.82. A closing sentence says how every model figure in these
  notes was fitted and that the probe sample draws no clinical column.
- The missing-value figure is corrected and the reason the gaps are harmless is stated: the missing pattern alone
  reaches macro ROC AUC 0.554 on the centre sets, at the level of the array type alone (0.563) and against 0.999 for
  10,000 betas, where the note said 0.81; the exact 0 and 1 pattern reaches 0.718 and is the stronger of the two.
  The gaps are GEO's own `NA`, written with the same constant detection p-value as every other value, and a probe's
  missing rows sit on one chip 27 times as often as chance and on one array date 14 times, against 7 for the
  diagnosis and 2.9 for the centre.
- Both shipped clinical columns are described as they ship: `site` leaves 184 places (173 in the kept rows) and 102
  kept tumours missing, which are the 87 the source leaves blank, the 10 blood controls and the 5 impossible places;
  `site_tissue` has six levels (soft tissue 479, bone 216, visceral 131, skin 49, intracranial 45, lymph node 2) and
  97 missing rows, the five impossible places keeping the tissue they name. The task summary's input sentence names
  the same six levels.
- The question and the use case stop describing a narrower task and a one-sided validation: the question is a tumour
  sent for sarcoma typing, of bone or soft tissue and also of skin, viscera, an intracranial site or a lymph node
  (227 of the 1,019 rows), and the use case adds that 26 of the 59 discrepant cases kept the histological diagnosis
  and 4 of the classifier's calls were judged misleading beside the 29 revised in its favour.
- The reasons for the two drops become statements about these cases. The 19 BCOR and CIC rows are dropped because
  both classes were built from round-cell-NOS and Ewing or Ewing-like histology and the fusion is asserted for the
  class rather than per case, so for those rows alone the diagnosis carries the class's wording; the 14 "not
  otherwise specified" are all intracranial tumours sent by neuropathology departments, 13 in one provisional class
  of the source's own. What the drop costs is written in full: the round cell differential is the commonest reason
  the array is ordered and is not tested here, and a model trained on these rows will answer Ewing confidently for a
  CIC- or BCOR-rearranged tumour.
- The batch control covers the array date as well as the slide, which is the larger route: removing a scored
  tumour's same-diagnosis training batch-mates and refitting costs 0.013 log loss by slide (SE 0.015) over the 4.1%
  of scored tumours that have one and 0.009 (SE 0.009) by array date over the 8.9% that do, beyond removing as many
  training tumours of that diagnosis from other batches — together under 1% of the score, with neither key shipped.
  The sentence also says that the arrays were not run at the sending centre, and that a few rare diagnoses admit no
  matched control at all.
- The split notes say what the headline number is a number about, what the published scoring rule hands everyone and
  what the score never covers: the same model scores 0.183, 0.137, 0.074, 0.174 and 0.064 on the five splits, the
  largest sender of a set carries 57% to 83% of its loss and a single scored tumour 5.1%, so the spread is case mix
  and not an estimate of the error, while the family ranking is the same in all five; moving probability mass off
  the diagnoses a split cannot score is worth 0.006 log loss (SE 0.0015) to every participant alike; and 4 of the 28
  control samples are ever scored, all of them blood, as skeletal muscle and reactive tissue are two of the 17
  diagnoses one centre sent alone.
- Smaller text: the chordoma class gets the source's own class table beside its name (median age 7, range 1 to 17, a
  recurrent SMARCB1 deletion and INI-1 loss in every case, the WHO poorly differentiated chordoma rather than the
  adult dedifferentiated one), the classes whose counts differ by one case are three and not four, the closest pairs
  of tumours are 0.994 to 0.996 and not 0.98 to 0.99, the plain grouped alternative's seed-dependent figures are
  given over three seeds (about 12 unseen-class test rows, folds of 29 to 481), and the download recipe adds GEO's
  two series matrices (65 KB), which carry the per-sample material the clinical note compares with the case list's
  and which the definition does not read.
- In the record: the two checks skipped for width are recorded as run on the 1,019 shipped rows and all 405,844
  feature columns (0 duplicate columns exact and at four decimals, 0 duplicate rows, 0 pure feature values) rather
  than on the 1,077 cases; `site` and `site_tissue` are rested on this dataset's own measurement instead of on the
  CNS sibling, which dropped its clinical columns five days earlier; and the record judgment drops the sentence that
  still read open on the recurrences, which the same day's decision settled.

Open for the curator: whether the exception recorded against the short-class rule is withdrawn, now that the figures
it was recorded on are known to be the retired sets' (issue 13; 4.4% of the scored tumours and 6.5% of a random
forest's loss, inside the rule's kept band), whether `material` stays dropped on the reason that holds — the
material is the sending cohort here, 70 of 84 frozen samples from one trial cohort and 44 of 84 rhabdomyosarcomas —
or is measured and shipped as the sibling ships it (issue 14), and whether the chordoma class keeps the source's
value with the clinical reading as a clause or is renamed (issue 15). No container is built: nothing in this round
changes the data.

## 2026-12-14, `cns_tumor_methylation_classification`: third review round (no container built)

A third panel on the definition as it stands. No validity failure: no column leaks, the probe set is the array's CpG
probes minus the authors' four exclusion lists exactly, the three source sets reproduce from the definition to the
row, no exact feature copy crosses the split and no missing-indicator or number-format channel shows, and sixteen
attacks by a participant with the data in hand failed. Nothing in the data, the split, the target or the metric
changes; everything below is text, and the README is regenerated from it.

- The chip sentence is corrected on the sets that ship: 62% of the tested samples have no training sample on their
  chip (68%, 60% and 59% per split) and 5 to 9% have a same-diagnosis chip-mate there, where the text said about two
  thirds and 2 to 9%. The parenthesis that went with it (log loss 0.78 against 1.04 within the diagnosis) is a
  91-class figure that was never re-run and is struck, and so is the claim that a route test on the processing date
  shows no pull towards a date-mate's class: that test was run on the retired target and the retired sets.
- The chip note's label now matches what it measures. The sentences measured before the re-target keep that label;
  the shipped-split sentences move into a second note, the array batch on the shipped target and sets, with the 240
  of 541 chips that hold samples of several sources, the corrected figures above, and the 590 of 2,389 tested
  samples (23%, 26% and 26% per split) that have a training sample of their own diagnosis on their processing date.
  Neither the chip nor the date is shipped.
- The record's outcome and record judgment stop describing the retired 91-class task, and the material's
  justification is re-measured on the shipped target: the material alone scores a log loss of 3.96 against 3.69 for
  the training-side class shares (the old pair pointed the other way), it is worth 0.0013 (SE 0.0004) beside the
  betas on the scored samples, and 37 of the 74 diagnoses are FFPE only (634 samples).
- The accepted few-groups reason counts the sources a set scores, not those it holds out: 7, 20 or 24 of 52, because
  the commercial supplier's 19 normal-tissue rows are held out in one set and scored in none.
- The splits comment says what the headline number is a number about: the same model scores 0.370, 0.706 and 0.610
  on the three splits, one sender carries 73.5% of the third split's scored samples and 83.5% of its loss and
  another 47.5% and 46.4% of the second's, so the spread between the splits is case mix and not an estimate of the
  error. It also says why three sets and not five: each split already scores about 796 samples.
- What the score never covers is written down: 3 of the 72 normal-tissue samples are ever scored, as the commercial
  supplier's 19 rows (12 of the 13 normal cortex and 7 of the 8 normal cerebellum cortex samples) are scored in no
  split; the 393 samples that are never scored are the easier ones, not the harder (0.321 against 0.396 for the
  2,389 scored, under random folds); and the public scoring rule lets any participant move probability mass off the
  diagnoses a split cannot score, worth 0.005 to 0.007 log loss, under 1% of the score, for everyone alike.
- The time basis's "Not tested" list names two channels the source hold-out leaves open: an array run in another
  laboratory, the cohort's arrays having been generated at two core facilities rather than at the sending centre,
  and the labelling practice, 2,006 of the 2,782 cases having been centrally reviewed at one institution and sitting
  in all three sets.
- Four claims the data does not support are repaired: the class description names the alteration for three of the
  four molecularly defined classes, with the WNT class's monosomy 6 plus CTNNB1 quote added for the fourth; the
  melanoma sentence becomes the fact that all 12 malignant melanoma rows here are named metastases in the case list,
  where it claimed melanoma reaches the brain only as a metastasis; the families quote is restored the right way
  round, the distinction without clinical impact being the one between the classes inside a family; and the material
  note drops a contrast against random folds that does not reproduce (+0.0013, SE 0.0004, on the source sets against
  +0.0013, SE 0.0006, under random folds).
- The use case says what the array settles and who writes the diagnosis: the classification settles the molecular
  part of the integrated WHO diagnosis and the lab writes that diagnosis with the slide beside the array, which no
  longer contradicts the fit reason two lines below. The metric reason carries the sign-out threshold sentence
  again: the source's calibrated score of 0.9 decides whether a case gets a class at all, not which class, so it
  fixes no threshold metric.
- Smaller text: the material bullet is renamed to the class-dependent recording convention and records that 35 of
  the 52 sources sent one material only while the 17 that sent both hold 1,933 of the 2,782 rows, so the column is
  no coarsening of the group key; and the clinical-fields note adds the case list's tumour-purity column, computed
  from these same methylation values (the 72 normal-tissue samples, which hold no tumour, get 0.43 to 0.66), left
  out with the rest.

Open for the curator: whether the array-batch channel is kept with its size on file or closed by re-splitting
(issue 16; removing a scored sample's same-diagnosis training batch-mates costs 0.093 log loss by processing date
and 0.121 by chip beyond a matched random removal, 4.1% of the score, and neither key is shipped), whether the short
classes' share is filed with the keep or the keep recorded as an exception as the sibling's was (issue 17; 11.1% of
the loss on 3.8% of the scored samples, against the sibling's 40.4% on 11.9%), and whether the merge criterion the
definition states reaches the WHO 2016 variants that ship as their own diagnosis (issue 18; pilomyxoid astrocytoma,
8 samples, 3.8% of the whole score at accuracy 0). No container is built: nothing in this round changes the data.

## 2026-12-14, `sorel_malicious_pe_1m`: third review round (one name list changed, no container built)

A third panel on the definition as it stands. No validity failure: every feature comes from the file's bytes at the
first sighting, the three windows reproduce row for row with no training file first seen at or after its window, and
no attack from the participant kit beat the refit noise inside a fold. Nothing in the data, the split, the target or
the metric changes. One name list does change, which renames two levels of a decoded column, so the container has to
be rebuilt before it ships; everything else is text, and the README is regenerated from it.

- The near-copy share is re-measured on the shipped sample, by the bullet's own recipe, against both training pools:
  14.2%, 15.0% and 13.6% of the test files (newest window first) have a look-alike within distance 0.5 in the million
  a benchmark fits on, and 17.6%, 18.7% and 16.3% in the whole train side, with the same label in 99.6 to 99.9% of
  cases. The figures the bullet carried were measured on an earlier, four times smaller sample; the with/without
  scores of the same bullet stay and are labelled as that sample's.
- The splits comment gets the protocol line for the rows the split withholds, with what reading them is worth:
  training on the gap rows at equal training size is +0.0315, +0.0165 and +0.0147 partial ROC AUC (newest window
  first) and the rows after the window another +0.0171 and +0.0236, against a refit-noise range of 0.0041 and 0.026
  between the best and second-best model family.
- The train sampler is described as it ships: a million of each side, drawn at random from the newest year before the
  window and stratified on the target, not "a random million". The oldest window's newest year holds about 1.95M
  files at about 62% malicious, against 65.9% for the whole side.
- Four counts are corrected to the shipped build: 4,876,749 files are prepared, of which 4,465,222 are rows; the
  table is 51.72% malicious (2,309,301) against 50.83% of the sampled files, because the gap months that fall out of
  every split are the benign-heavy ones; the files in the gap are in no split and in no table; and the exact copies
  across the split are 6, 15 and 4 test files (newest first, 25 of 1,052,185 test rows), where the text said none.
- The gap's cost and the first sighting's worth are restated at the shipped size: no gap at all is +0.0215, +0.0254
  and +0.0374 partial ROC AUC and a 30-day gap +0.0152, +0.0197 and +0.0230; dropping the first sighting costs
  0.0068, 0.0042 and 0.0176 (oldest window first), against the same refit noise of 0.0041.
- The metric reason says what each number is measured on: the 0.942 to 0.979 spread is the earlier sample's, the
  three windows that ship give 0.923, 0.897 and 0.563 against ROC AUC 0.996, 0.993 and 0.974, and no bootstrap of any
  kind has been run on the shipped windows.
- The window length's two bounds are written down: 30 days is the longest length that gives three windows above the
  training floor (45-day windows leave 64.8%, 53.0% and 41.2%) and the shortest that keeps a few hundred false
  positives in each window's scored region (14-day windows halve them).
- `header_coff_machine`'s name list becomes the parser's own: `ARM64` is dropped, as the parser's version has no such
  name and 321,885 rows (7.2%) read "AMD64 / ARM64" because of it, and `RISCV128` is added, so the 243 files in that
  bin read "R4000 / RISCV128". This is the change that needs the rebuild.
- Smaller text: Berlin and Saxe (2016), the paper the source cites for its time split, is quoted for the gap's length
  ("several months (e.g. 100 days)"); the `Selection Bias` bullet contrasts the two malware sets' benign sides (one
  vendor flag here against zero detections after a 30-day rescan); the download description documents the
  `baselines/` folder and the two data-directory fields whose names do not say what they hold; the repair bullet
  states that the five yes/no flags of the 489 unparsed files read "No" for the same reason as the rest of those
  rows' 1,701 parse-dependent values, which stay as the authors wrote them; the label delay reads "about 20 months
  after the newest file was first seen and longer for every other file"; the volume and intake anomaly is restated on
  the shipped sample; and the limit on the sample's size is stated as a property of the build, without naming the
  machine it was measured on.

Open for the curator: a fourth test window from 13 December 2018 under an exception to the training floor (issue 10),
the resolution the metric reason states and the unit it is measured on (11), and the ten hashed columns that are one
PE flag each (12). The container is not rebuilt here: the machine name list and whatever the curator decides on
issues 10 and 12 belong in one rebuild.

## 2026-12-14, `smartshark_release_defect_prediction`: third review round (no container built)

A third panel on the definition as it stands. No validity failure: the features are all pre-release, the cohort cut
is label-free, the split is the source's cross-project design and reproduces row for row, and no attack from the
participant kit found a channel a deployed model would lack. Nothing in the data, the split, the target or the
metric changes; everything below is text, and the README is regenerated from it.

- The protocol bullet states the sat-out releases' channel in the declared metric: matching a test row to a later
  release of its project on a 66-column syntax-tree and size profile and adding that row's label gains
  +0.073 ± 0.018 Popt (8 of 9 splits) on the 40% of test rows that find a match, where the bullet named
  +0.018 ROC AUC, measured under the retired metric, before the release filter and on the mildest form of the
  exploit.
- The repeats exception is restated in the declared metric, in the splits comment, in both accepted warnings and in
  the repeats rule's cases row: in 2,000 draws of 10 of the 20 repeats no pair of rankers more than 0.019 Popt apart
  changed its 60-split order (the largest gap that flipped is 0.0128, a random order against file size, in 0.4% of
  draws), and the 30 shipped splits give the 60-split order for every pair measured. The record's exception line
  says half the compute (19 minutes against 37), not a third.
- The splits comment and the never-tested warning give the coverage in the metric's own unit: the 30 splits score
  141 of the 192 releases the filter admits (183 of them at 60 splits), each 1.55 times on average, and
  six projects hold no release that passes it, so they are tested but never scored.
- Two facts of the 2026-12-12 scoring choice are written down: the filter is the source's rule read on our label,
  so 192 of 279 releases pass against 213 on the source's, and a mean 26.8% of a split's test rows lie in releases
  the filter scores nothing on.
- The metric reason no longer claims the source reports recall and precision but no F1: all three are computed only
  in the replication package.
- Four numbers corrected: the median fix delay in the record (232 days), the median project (5.5 releases), the
  defect rate before 2017 ("4-9% from 2003 on"), and the group probe in the few-groups acceptance
  (0.801 ± 0.031). The record judgment counts 2,769 `SM_*` columns, 2,716 of them aggregates.
- The size note names the baselines that win under the declared key: file size falls below a random order, while
  `MOSER_revisions` (0.565) and `MOSER_authors` (0.558) rank at or above untuned LightGBM (0.554). It also says
  what these splits separate: model families from the simple orders, and not tuning (600 trees against 200 is
  +0.0000 ± 0.0021 Popt over 60 splits, where the same pair is +0.0230 ± 0.0014 ROC AUC within release).
- The anomaly bullet covers all four dispersion families, not `_gini` alone: `_shannon_entropy` (171 columns) sums
  `p^2 ln p`, `_generalized_entropy` (214) and `_theil` (205) divide by the floored mean (202 generalized-entropy
  columns hold negative values), and one `_hoover` column leaves [0, 1] on the signed maintainability index. The
  values stay as published, and the bullet says that 0 is also these statistics' undefined return.
- The two notes the second round decided and never wrote are in: the `REFACTOR_*` counts are the commit's whole
  refactoring list counted once per tracked file, and `MOSER_weighted_age` is -1 to -3 months in 213 rows.
- The time basis names where the label still moves with time: 0% defective in the 2002-2003 releases against 2.3%
  to 5.3% from 2005, and the cohort's two cuts are recording cuts.

Open for the curator: whether the metric ranks by the model's probability or by its probability per logical line
(issue 12; the same model gains +0.040 ± 0.006 Popt by dividing, the key orders model families almost independently
of how well they predict, and a training-side-selected single column matches the fitted methods under it), and
whether the restated protocol line is remedy enough for a channel now measured at +0.073 Popt or the test sides
should keep only each held-out project's latest release (issue 13).

## 2026-12-14, three datasets: the second round's last decisions (no container built)

The curator's decisions of 2026-12-14.

- `cns_tumor_methylation_classification` and `sarcoma_methylation_classification`: the rows the sources name as
  recurrences stay (87 and 72), with cns's 20 named metastases, under the test "drop if there is a leak and keep if
  otherwise". No leak shows: each source gives one row per patient, the closest pair of rows holding a recurrence
  stays inside the band same-type tumours reach (0.9907 against a 99th percentile of 0.9925; 0.979 against 0.992 to
  0.996 for the control pairs), almost every close pair sits inside one held-out place set, and neither source records
  a carried-over diagnosis or treatment between two specimens. The findings and the reason go into the label and row
  notes; no row, feature or split changes, so the place sets of both stand.
- `cns_tumor_methylation_classification`: a sample is tested only where its diagnosis keeps five or more training
  samples once its tissue source is held out (`MIN_TRAIN_PER_DX`), and the three held-out source sets are searched
  again under that floor (issue 13, c): 2,389 of the 2,782 samples are tested (796 / 796 / 797, 64 diagnoses) against
  training sides of 1,832 / 1,937 / 1,795, and 393 are never tested (the 128 of the 10 diagnoses one source sent
  alone, and 265 below the floor). 2,389 is the most any assignment can test under the floor. What the earlier sets
  measured beyond these was the starved training sides, not the source: on the samples both test they give a log loss
  of 0.581 against 0.579, while the source shift stays (0.579 against 0.389 under random folds). The splits comment,
  the task summary, the group definition, the accepted warnings and the material and clinical-field notes are
  rewritten on the new sets. The 20 rows named metastases stay, with the reason in the label-origin note (15, a). No
  row and no feature changes; `dataset check` 0 errors, 0 warnings.
- `smartshark_release_defect_prediction`: the 10 repeats and 30 splits stay (issue 10, A), with the reason restated:
  each repeat draws a new partition of the 38 projects and scores 5 to 11 releases per split, 141 over the 30, and in
  2,000 draws of 10 repeats every pair of methods more than 0.018 apart keeps the order it has over 60 splits, against
  a frame of 112,388 rows by 3,231 features. Definition text only.
## 2026-12-14, the last four containers for the dev registry rc8 (193 containers built)

- Built with the same setup from their manual downloads, each file at the checksum its definition states:
  bcsc_risk_estimation (risk_dataset_v2.zip), danish_ed_triage_30day_mortality (the Dryad zip, its two R files
  exported to CSV with pyreadr as the download notes say), geoai_ground_level_no2_estimation_challenge (the Zindi
  archive) and ga_merchandise_store_sessions (ga_sessions_cut.csv from the GA360 query; no pinned hash). On the Hub as
  `TabArena/TabArena-v0.2-dev@2026.12.0-rc8`; against rc7, 4 added and 189 the same. Every v0.2 definition is built.

## 2026-12-14, three more containers for the dev registry rc7 (189 containers built)

- Built with the same setup as rc6: economic_well_being_prediction_challenge (raw files from the public copies, all
  four checksums match), gse40279_methylation_age (loads with the raised footer limit) and
  sdss_dr17_star_galaxy_quasar_1m (SkyServer answered on the retry). On the Hub as
  `TabArena/TabArena-v0.2-dev@2026.12.0-rc7`; against rc6, 3 added and 186 the same.
- Still not built: bcsc_risk_estimation, danish_ed_triage_30day_mortality,
  geoai_ground_level_no2_estimation_challenge and ga_merchandise_store_sessions (raw files behind logins or a
  BigQuery project).

## 2026-12-14, every definition rebuilt from main for the dev registry rc6 (186 containers built)

- All 193 definitions built with `build_all.py` at main `6f5006b8` (pandas 2.3.3, scikit-learn 1.7.2, pyarrow 20.0.0):
  186 containers, each reloaded against its checksum; `compare_builds.py` finds no new warning against the committed
  READMEs. The READMEs are the reports of these builds. The containers are on the Hub as
  `TabArena/TabArena-v0.2-dev@2026.12.0-rc6` and the dev collections pin them.
- Against rc5 (45 datasets): 141 added, 42 cosmetic, 3 refit (aeolus_rebuilt_1m, heart_disease, mortgage).
- Not built: bcsc_risk_estimation (registration form), danish_ed_triage_30day_mortality (Dryad login),
  geoai_ground_level_no2_estimation_challenge (Zindi login), ga_merchandise_store_sessions (a BigQuery query under a
  Cloud project), sdss_dr17_star_galaxy_quasar_1m (SkyServer did not answer during the build),
  gse40279_methylation_age (its container did not load back: the 109 MB schema in the parquet footer is above
  pyarrow's default limit of 100 MB; the loaders now raise the limit) and economic_well_being_prediction_challenge
  (raw files missing; the public copies the definition names match its pinned checksums).

## 2026-12-13, `sorel_malicious_pe_1m`: four sixteenths of the release (no container built)

- Sample (Andrej, review issue 9, b): the sample grows from one to four sixteenths of SOREL-20M, the files whose
  SHA-256 starts with 0, 3, 8 or a (4,876,749 files, 50.83% malicious against the release's 51.16%). It is the largest
  sample that builds with its checks and probes here: the probe step peaks at 611 GiB against the largest node's
  739 GB, so the whole release does not fit. Prefixes 3 and a sit closest to the median prefix month by month (0.93
  to 1.14 times it); prefix 1 was not taken, as it shares prefix 0's benign batches.
- The folder is renamed `sorel_malicious_pe_1m`: every train side now passes the 1M-row budget (2,598,196 /
  2,994,046 / 3,413,037 files, 53 to 70% of the rows), and the test windows hold 305,132 to 396,553 files, each
  under the 500,000-row test budget. About 214 to 254 benign test files fall above the metric's 0.1% false positive
  rate, so the partial ROC AUC is read on more files than before.
- Marker (Andrej, review issue 8, B): `Selection Bias`, with `ember2024_malware_detection`. Both releases keep only
  clear cases, dropping the files in a grey detection band (2 to 4 detections here, 1 to 4 in EMBER2024); those
  files have a true class and reach a deployed detector.
- Gap (Andrej, review issue 7, A): the 90-day gap stays, its cost now stated in the declared metric (0.010 to 0.033
  partial ROC AUC) together with the 43.9% of rows an earlier window or a 120-day gap would leave for training.
- Every count naming the sample is recounted in the definition's notes, the splits comment and the task summary;
  counts measured on the first sixteenth are labelled as such. `dataset check`: 0 errors, 0 warnings. Leak probe
  clean (best single feature 0.838, no exact copy across a split); task probe: LightGBM partial ROC AUC 0.923.

## 2026-12-13, fourteen datasets: second review round (no container built)

A second review of the datasets of this batch, with a fresh panel per dataset; the curator's decisions of 2026-12-12
and 2026-12-13. Still open: `cns_tumor_methylation_classification` issues 13 to 15, `sarcoma_methylation_classification`
issue 10 and `smartshark_release_defect_prediction` issue 10; `sorel_malicious_pe` follows in its own entry.

- `aegis_bronchial_airway_lung_cancer`: each replicate patient keeps its last array, which removes the link between
  class and scan day (issue 9, B); the two AEGIS-1 windows stay out on the 50% floor, not on their score (10, A).
- `alfa_bank_credit_history_default_1m`: the repeat-client key drops the twice-recoded credit type and links from 5
  products (issue 10, B); the gap is 670,000 applications, the label delay's estimate (about 5 months), and every
  window trains on half the rows or more (67.5 / 58.8 / 50.0%), so the floor exception is gone (11, B).
- `cesnet_quic22_service_classification_1m`: the packet directions `ppi_dir_02` to `ppi_dir_30` ship as categories in
  words (issue 9, B); the whole-flow columns stay with the potential-leak note at the shipped-frame gain of 0.013 to
  0.017 log loss (10, A); the stratify warning on the target is no longer raised (8, A); model figures re-measured on
  the shipped frame, stale counts corrected.
- `ember2024_malware_detection_1m`: each train side keeps only files last analysed before its window's start (34,071 /
  34,004 / 35,039 fewer; train sides 72.3 / 61.3 / 50.3%; issue 5, B); the Capa drop is reasoned as a one-class
  recording, `Class-dependent Recording` (6, B) and `Selection Bias` (7, B) added; metric, sentinel, time and copy
  notes corrected - the 0.5% bound is the tuning helper's as context only, not a rate the authors tune by (the
  2026-12-02 entry below says otherwise).
- `fpa_fod_wildfire_cause_1m`: each training fire enters only once its cause reached the national record (approval
  date, else the InFORM record's creation, InFORM snapshot of 2026-12-04), on top of the 3-month gap (issue 11, b);
  train sides 922,491 / 960,911 / 1,014,087; the short-December warning accepted.
- `kumc_inpatient_aki_prediction`: pulse and temperature ship as ordered bands, their order read from the admission
  types (issue 8, B); the reason for keeping repeat stays restated as not recoverable, with a potential-leak note on
  the later-stay channel (7, B); both blocks kept (6, A).
- `sarcoma`: the random split over patients kept for a reference centre typing its own patients, with the institution
  cost stated (+0.09 forest / +0.15 logistic log loss, of which +0.03 / +0.06 beyond the class mix; issue 8, B); the
  source's preprocessing over all patients accepted with its measurement (9, B); `Class-dependent Recording` added
  (10, B).
- `sarcoma_methylation_classification`: the floor of seven tumours a diagnosis stays, the source's own floor for a
  class, recorded as an exception to the short-class rule (issue 9, reply a), and the held-out centre sets are
  searched again so that a tumour is scored only where its diagnosis keeps five training tumours in that split: 711
  scored of 1,019 (141 to 145 per set), against 863 with 163 below five; `site` and `site_tissue` are missing for the
  10 blood controls, whose `Blood` level is their class (11, b), and the 4 femurs and the thigh listed under the
  upper limbs are missing rather than read as lower limbs, with two site synonyms merged (12, reply b).
- `smartshark_release_defect_prediction`: the metric is the mean Popt within release on the source's release filter
  (at least 100 files and 5 defective; effort in logical lines), with a new library metric `mean_group_popt` and an
  `effort` metric-input role (issue 8, C); the few-groups warning accepted (11, B); the protocol line names the
  held-out projects' other releases left in the table and the +0.018 ROC AUC a link to them would gain (9, B).
- `tcga_pancancer_tumor_type`: the source's quality flags apply per tumour sample (7,846 to 7,840 rows; issue 13, B);
  site OR (71 adrenocortical carcinomas) trains in every split (12, B); the split basis is rewritten as site-and-study
  batches, the institution in training for about 80% of test tumours (11, B); TCGA-05-4245's total-RNA scale noted
  (15, B); no protocol line for the test fold's class mix, which only a method reading other test rows can use (14,
  A).
- `treehouse_pediatric_tumor_type`: the patient's age restored in whole years, blanks missing, sex left out (issue 12,
  A'); `lymphoma` and the supratentorial embryonal class kept with their ICD-O facts (13, a); the ribo-depletion-like
  rows kept, their shortcut measured on never-scored rows (11, b); stale counts corrected.
- `uniform_soybean_tests_yield`: stays retired (issue 5, A); the record corrects two grounds of the retirement.
- `wioa_employment_after_exit`: the use case is the local board's planning at exit, with a note on exit-timing gaming
  (issue 9, B); PIRL 935 code 1 kept with its distinguishing fact written (7, A); three windows kept (6, A); the
  occupation and industry codes kept at the public file's detail with a potential-leak note on DOL's disclosure
  shortening (8, A).
- Knowledge files: case rows for `sarcoma` (split by institution declined; preprocessing kept with a note) and for
  `Selection Bias` on the two malware datasets.

## 2026-12-12, `alfa_bank_credit_history_default_1m`: the train sampler for an order without a calendar; constant-column warning accepted (no container built)

- Framework (Andrej, review issue 5, a, implementing C): a numeric time column without `time_unit` whose windows count
  rows (`TemporalSplits(unit="rows")`) is an order without a calendar. The unit guard accepts it, and the default
  train sampler (`sample_train_positions`) takes the newest N rows of a train side on a numeric time column without a
  unit, where it stopped before; the splits comment and the README say so. No change to the container schema; tests
  for both; definitions.md names the case. A version that forgot its unit on a real time column still stops.
- The definition builds: a benchmark trains on the newest 1M applications of each train side, the draw every unit gave
  here (no unit's year holds 1M ids).
- Accepted warning (Andrej, review issue 8, A): `dataset_constant_column` on `pre_loans3060__4`. Its only non-zero
  application, 2,004,475, lies in ids 1,880,000-2,099,999, which no window trains or tests on, so it leaves the container
  and the column is 0 in every shipped row. The column stays as the organiser encoded it.

## 2026-12-09, the four tumour-type datasets: last open review issues decided (no container built)

- `cns_tumor_methylation_classification`:
  - Features (Andrej, review issue 11, e): age, sex and location are dropped, reversing issue 8 (b). Their gain came
    only from blanks that follow the source and through it the diagnosis (log loss −0.0069 against the same columns
    with blanks imputed); their values add nothing beside the betas (+0.0011, SE 0.0011).
  - Text (Andrej, review issue 7, b): the protocol line on rebalancing a test fold's probabilities is dropped; on the
    held-out source sets neither pulling predictions to the training shares nor adapting them to the test set's own
    class mix pays (log loss 0.632 to 1.773 and 2.182).
  - Definition (Andrej, review issue 2, a, re-deciding b1): `FAMILY` is dropped and no family column or score ships.
    Capper et al. 2018 report their eight methylation class families beside the classes (error 1.14% against 4.28%),
    never weighted against them, and under the diagnosis target four of the families are one diagnosis each; the
    17-chapter mapping had no source basis. No data change.
- `sarcoma_methylation_classification`:
  - Notes (Andrej, review issue 3, a): both array types ship with no extra preprocessing; the curation notes give the
    array route on the centre sets (0.126 against 0.039 of the probability on EPIC-only diagnoses) and show that no
    harmonisation within a tumour removes it.
  - Decision (Andrej, review issue 4, b): ships as is; the model families spread widely on the centre split (0.313 to
    1.582).
  - Accepted warnings (Andrej, review issue 5, A): `task_stratify_high_cardinality` and `groups_test_groups_few`.
- `tcga_pancancer_tumor_type`:
  - Decision (Andrej, review issue 8, c): confirmed as built (the clear-cell and papillary kidney tumours of the 2011
    50 bp runs stay dropped).
  - Notes (Andrej, review issues 9 and 10, a): the 603 single-end endometrial and colorectal tumours, the plates and the
    50 bp lung squamous and breast batches are kept with the marker; the curation notes and the splits comment give
    their numbers.
- `treehouse_pediatric_tumor_type`:
  - Reason (Andrej, review issue 10, A): the class floor of 10 donors stays, with a measured reason: on the hospital
    split, lower floors would give the rarer diagnoses 22% to 62% of a linear model's log loss on 4% to 19% of the
    tested rows and raise the common classes' log loss.
- No rows or splits change except the three CNS columns.

## 2026-12-09, `cns_tumor_methylation_classification`: three sets of tissue sources held out (no container built)

- Split (Andrej, review issue 12, b): one repeat of three splits instead of random folds stratified by diagnosis.
  The 52 tissue sources form three fixed sets (885, 884 and 885 tested samples), as the source is readable from the
  profile and models gain from it (log loss 0.37 on random folds against 0.81 on held-out sources). The 128 samples
  of the 10 diagnoses held by one source alone train and are never tested. Leaf `L-PLACE.sets`, time basis
  `UnseenGroup`; the group basis is dropped.
- Classes (Andrej, review issue 9, a): the merges and the diagnoses left out below the source's minimum of 8 cases
  stand as built; 74 diagnoses on 2,782 samples.

## 2026-12-09, `sarcoma_methylation_classification`, `treehouse_pediatric_tumor_type`: the split tree's place-set leaf (no container built)

- Leaf (Andrej): both splits, fixed sets of whole places held out with the classes one place holds alone always
  training, now have their own leaf in the split tree, `L-PLACE.sets`, shared with
  `cns_tumor_methylation_classification`; their departure rows are removed. No rows, classes or splits change.

## 2026-12-07, `sarcoma_methylation_classification`: `manifestation` dropped (no container built)

- Features (Andrej, review issue 8, b): `manifestation` no longer ships. No rows, classes or splits change.

## 2026-12-07, `tcga_pancancer_tumor_type`: glioblastomas and the 2011 50 bp kidney runs dropped (no container built)

- Rows (Andrej, review issue 7, c): the 284 glioblastomas are dropped, as their sequencing route follows the class.
- Rows (Andrej, review issue 8, c): the 466 kidney tumours of the 2011 50 bp runs (453 clear-cell, 13 papillary) are
  dropped, the read length taken from the source's read groups, as models read the class from the run.
- 27 classes and 7,846 rows ship over 618 sites and 58,314 genes.

## 2026-12-06, predict_students_dropout_and_academic_success: the year column states its unit (container rebuilt)

- `Temporal(..., time_unit="years")`: one step of `enrolment_year` is a year, so the horizon and the gap have a
  calendar, and the info `meta_time_horizon_unit` is gone. The data and the split table are the same as in the build
  of 2026-11-26; the task metadata gains `time_unit`, which changes the checksum. Built as
  `01a24b30-39b5-7d74-9c37-5f3ed9ad7211`; `dataset build` 0 errors, 0 warnings, 1 info
  (`splits_feature_rare_rate_shift`, a check newer than the last build).

## 2026-12-04, seven datasets: decisions of 2026-12-04 (no container built)

- `aegis_bronchial_airway_lung_cancer`: no gap on the scan order, which is the processing order of two finished trials,
  not the time a patient is seen (Andrej, review issue 8, A as implemented). No change.
- `alfa_bank_credit_history_default_1m`:
  - Rows (Andrej, review issue 8, B): the newest 150,000 applications (ids from 2,850,000) are dropped, as their
    default rate (2.79%) falls below every earlier period and immature labels cannot be ruled out. The windows move
    back (test ids 2,100,000-2,849,999); the oldest trains on 48.3%, accepted as the curator's floor exception.
  - Text (Andrej, review issue 9, B): a protocol line for a client's later application, which may list a test
    application's loan and carry its outcome: each test row is predicted from the training side and its own features.
  - Kept (review issue 7, A): the organisers' interval codes, with the note. Split and metric signed off.
- `fpa_fod_wildfire_cause_1m`: Split (Andrej, review issue 10, b): a 3-month gap, so each window trains on the fires
  discovered by 30 September of the year before (the final report is approved a median 67 to 78 days after discovery);
  86.6%, 90.9% and 95.0% of the kept fires train the 2022, 2023 and 2024 windows. Split signed off.
- `kumc_inpatient_aki_prediction`: split (IID, 3 x 3 stratified folds) and metric (ROC AUC) signed off. No change.
- `smartshark_release_defect_prediction`: Split (Andrej, review issue 7, B): 10 repeats of the 3 project folds (30
  splits) instead of SPLIT-33's 20, the curator's exception: each repeat scores one release per project, so more repeats
  only draw other releases of the same projects, and the ranking of methods is stable from 30 splits; 57 releases (22.6%
  of the rows) are never tested. Split and metric signed off.
- `sorel_malicious_pe` (renamed from `sorel_20m_malicious_pe_1m`; the task holds a sixteenth of the release, 1,251,351
  files, not its 20 million):
  - Split (Andrej, review H, D): the 90-day gap stays, as antivirus detections arrive over weeks to months.
  - Metric (Andrej, review issue 2, b): partial ROC AUC up to a 0.1% false positive rate (`partial_roc_auc`,
    `max_fpr` 0.001), the range the paper names; the ROC AUC ranks the non-linear families on the third decimal.
  - Accepted warning (Andrej, review issue 5, A): `dataset_missing_value_sentinel`; the -1 values are signed counts of
    EMBER's hashing.
  - Text (Andrej, review issue 6, C): near copies across the windows stated as natural, with their share (a fifth of
    each window's test files; leaving them out costs under 0.001 ROC AUC).
  - Kept (review issues 1, 3, 4): the SHA-256 prefix 0 sample, the first sighting to the minute, the plain hashed blocks.
- `wioa_employment_after_exit`: Split (Andrej, review issue 5, D): the gap rises from nine to twelve months, the
  outcome's delay (DOL's two-quarter lag after the outcome quarter); the windows stay April to December 2024, and April
  to June 2024 trains on 43.6%, the curator's floor exception. Split signed off.

## 2026-12-04, `sarcoma_methylation_classification`: referring centres held out (no container built)

- Split (Andrej, review issue 2, d): one repeat of five splits instead of 10 x 3 random. The test sides are the 29
  referring centres and studies (`Supplier`, now the group column `centre`, no feature) in five fixed sets, searched
  so that every tested diagnosis keeps a training tumour from another centre: 164, 175, 175, 178 and 171 tested
  tumours. The 156 tumours of the 17 diagnoses one centre sent alone train in four splits and sit out the fifth.
- Time basis (Andrej, review issue 6, c): `UnseenGroup`, a tumour from a centre the classifier was not built from;
  `split_leaf = "L-PLACE.random"`, listed in the split tree's table of definitions that ship another split. The use
  case names such a centre.
- Accepted warnings: `splits_rows_never_tested`, `splits_class_missing`, `splits_dimensions_off_protocol`.
- Task probe on the new splits: log loss 0.310 (linear on selected probes) to 1.58 (random forest), dummy 4.29.

## 2026-12-04, `treehouse_pediatric_tumor_type`: `Selection Bias` marker, use case names the sending hospital (no container built)

- Marker (Andrej, review issue 6, b): the class floor drops 116 of the 416 partner-hospital datasets (28%) against 95
  of the 3,061 research datasets (3%), and every label is settled. `fit_reason` names the 27 common classes; the
  curation notes give the label's source as the descriptor states it.
- Use case: the tumour is sent by a hospital the model has not seen, as the split tests it.
- No rows, classes or splits change.

## 2026-12-03, six datasets: decisions of 2026-12-03 (no container built)

- `aegis_bronchial_airway_lung_cancer`: Split (Andrej, review issues 4, 6 and 7): forward windows on the scan order
  stay; five windows of whole scan days, all testing patients of the later trial (cutoffs 2013-11-20 to 2013-12-10).
  The two windows of the earlier trial were dropped, as every model scored them near chance; the window of 2013-11-20
  trains on 46.6%, the curator's floor exception. Split and metric signed off.
- `alfa_bank_credit_history_default_1m`:
  - Split (Andrej, review H, C): windows of 250,000 applications after a gap of 720,000 (about 6 months, the default's
    delay), in place of the competition's 500,000 with no gap.
  - Time column (Andrej, review issues 2 and 6, B): `time_index` orders and splits the rows and is no model input.
  - Build (Andrej, review issue 5, C): the benchmark's train sample is to come from a sampler for an order without a
    calendar, a framework change; no nominal time unit is set, so the definition does not build until then.
  - Kept (review issue 1, A): the data read as anonymised bureau records, with `Anonymized`.
- `fpa_fod_wildfire_cause_1m`:
  - Rows (Andrej, review issues 1, d, and 5, b): the training history starts in 2005: 1,094,742 fires, training sides
    953,494 to 1,048,035. All history since 1992 made LightGBM and the linear model worse.
  - Kept as implemented (review issues 2 to 9): "Other causes" out, the reporting fields,
    the map-service download, the 2022-2024 test windows (now with the reason in the splits comment), the discovery
    hour and county code with their gaps. Metric signed off.
- `kumc_inpatient_aki_prediction`:
  - Features (Andrej, review issue 2, B): BMI, diastolic and systolic blood pressure ship as ordered bands with the
    labels of the authors' earlier study; pulse and temperature stay codes.
  - Features (Andrej, review issue 3, B): race decoded into White, African American, Asian and Other.
  - Kept (review issues 1, 4, 5): the diagnosis groups and comorbidities, the forced random split, a patient's repeat
    stays on both sides.
- `smartshark_release_defect_prediction`:
  - Features (Andrej, review issue 3, B): the 25 `ISSUE_*` counts are dropped, as they sort the issues by the priority
    and type Jira held at the 2018-2019 collection, not at the release.
  - Metric (Andrej, review issue 4, B): the mean ROC AUC within each test release (`mean_group_roc_auc`, group
    `release`), as the team ranks one release's files.
- `wioa_employment_after_exit`: split and metric signed off. No change.

## 2026-12-03, `sarcoma_methylation_classification`: the diagnosis as the target (no container built)

- Target (Andrej, review issue 1, e): Supplementary Data 1's `Diagnosis` instead of the methylation class, which the
  source drew by clustering these profiles. Dropped: 14 "not otherwise specified", 19 BCOR or CIC diagnoses that may
  follow the class, 25 tumours of diagnoses under 7 cases; 59 diagnoses, 1,019 of 1,077 tumours.

## 2026-12-03, `treehouse_pediatric_tumor_type`: partner hospitals held out (no container built)

- Split (Andrej, review issue 1, D): one repeat of five splits instead of 10 x 3 grouped by patient. The research
  studies (TARGET, St. Jude, TCGA, the Treehouse `THR*` studies; 2,956 datasets) always train; the test sides are the
  11 clinical partner hospitals in five sets of at least 33 datasets (TH40 79, TH27 74, TH03 54, TH02 + TH34 57,
  TH06 + TH38 + TH16 + TH04 + TH44 + TH46 36). No test patient has a dataset outside the held-out hospitals.
- Time basis (Andrej, review issue 7, c): `UnseenGroup`, a new hospital's tumour; `split_leaf = "L-PLACE.units"`,
  listed in the split tree's table of definitions that ship another split.
- Accepted warnings: `splits_rows_never_tested` (the research datasets), `splits_dimensions_off_protocol` (fixed
  sets, nothing to repeat), `splits_class_missing` (each set holds 9 to 19 of the 27 classes).
- Task probe on the new splits: log loss 0.492 (linear on selected genes) to 0.808 (random forest), prior 3.029.

## 2026-12-03, `smartshark_release_defect_prediction`: one release tested per held-out project (no container built)

- Split (Andrej, review issues 6 and 2, D): the project folds stay (3 x 3); each test side keeps one release of each
  held-out project, chosen per repeat from a fixed shuffle of the project's releases, and the project's other releases
  sit that fold out, as the source tests one release at a time (Herbold et al. 2022, Sec. 5.9). Testing all releases
  of a held-out project together put each file's next release, whose change and issue counts fall in the label
  window, in the same test side: linking the two gained +0.019 ± 0.003 ROC AUC, now -0.008 ± 0.004.
- Accepted warning: `splits_rows_never_tested` (64.5% of rows; three repeats test up to three releases per project).
- The frame is unchanged (112,388 rows); the release is kept as a number for the split only.

## 2026-12-03, `uniform_soybean_tests_yield` retired as `No Good Target (yet)` (folder removed)

- `genotype_cluster` dropped as a leak (Andrej, review issue 2, b): the authors' K-means ran on each line's
  relatedness to all 5,839 lines, the later-tested lines included, and breeders cross the lines that yielded well, so
  the clusters can reflect yields recorded after the test season; they cannot be refit on earlier lines only
  (LEAK-30 gains the case).
- Retired (Andrej, review issue 4): in a decision test on the 7 windows (the top 20% of each test's entries picked by
  each predictor), no model picked better lines than each line's own earlier yields (1.30 bu/acre over the test's
  mean, 17% of the ceiling; models -0.10 to -0.96), and every gain on the lines new to a season came through the
  dropped cluster. The weather adds nothing measured. The record holds the measurements; the folder is removed.

## 2026-12-03, `cesnet_quic22_service_classification_1m`: three diverse one-day windows (no container built)

- Split (Andrej): three one-day test windows, each after a one-day gap, in place of the twelve days of 16 to 27
  November 2022: Thursday 17 November (the public holiday), Tuesday 22 November (a working day) and Sunday 27
  November (a weekend day, the newest); train 59.7% to 96.4% of the service flows (83.8M to 135.4M rows), test 500k
  each. 26 November lies in no split, so the frame holds 135,926,482 rows.
- Kept as implemented (Andrej): plain log loss; the whole-flow columns at the export point.

## 2026-12-02, `ember2024_malware_detection_1m`: label-delay gap, spread windows, partial ROC AUC (no container built)

- Split (Andrej): three windows of four release weeks, from 11 Aug, 29 Sep and 17 Nov 2024, each after a 13-week
  (91-day) gap, the shortest whole number of weeks covering the authors' label pull 90 or more days after a file's
  first submission; train 51.6% to 73.4%. Files that fall in no window (first seen 8 to 28 Sep and 27 Oct to 16 Nov
  2024) leave the container: 2,609,925 of 2,879,940 rows.
- Metric (Andrej): partial ROC AUC up to a 0.5% false positive rate (McClish-standardised), the rate the authors tune
  for, in place of the ROC AUC; new library metric `partial_roc_auc` (`max_fpr` required).
- Accepted warnings: `dataset_missing_value_sentinel` (the -1 values are signed hashing counts, Andrej) and
  `dataset_constant_column` (`strings_pattern_start_process`, constant once the files in no window leave; constant
  columns are judged over all task rows, Andrej).

## 2026-12-02, `aegis_bronchial_airway_lung_cancer`: fRMA per array and forward windows (no container built)

- Expression rebuilt from the CEL files with fRMA, one array at a time (R `frma` with the `hugene.1.0.st.v1frmavecs`
  frozen vectors, core level), in place of the source's per-cohort RMA (Andrej); 32,641 transcript clusters, values
  rounded to 5 decimals.
- Split: forward on the arrays' scan order, four windows of whole scan days, trained on 54.5% to 89.0% of the patients
  (Andrej); the stationary-relation test reads "not flat" (the benign share moves 7-fold between scan periods).
- `Class-dependent Recording` marker (Andrej): the scan batch is strong within a class, but under the forward windows
  neither the scan date nor the most batch-tied clusters move the score.

## 2026-12-02, `smartshark_release_defect_prediction`: a cohort cut that does not read the label (no container built)

- Each project now starts at its first release with a linked issue in the `ISSUE_*` counts (Andrej), in place of its
  first linked bug fix, which read the label: 8 releases come in (744 rows, none defective, their label year closed
  before the project's first linked fix) and 9 go out (1,422 rows, 29 defective). 279 releases and 112,388 rows
  (was 280 and 113,066), 4,045 defective (3.6%).

## 2026-12-02, `wioa_employment_after_exit`: codes decoded (no container built)

- Occupation (PIRL 403, 1306, 1311, 1316), industry (404 to 406) and field-of-study (1305) codes are decoded into
  "title [code]" (Andrej), from the official SOC 2018, NAICS 2022 and CIP 2020 tables shipped beside the definition
  (the editions the codes in the files belong to; the record layout names older ones). A coarsened code reads as its
  parent; a code no table holds keeps "[code]" (730 occupation and 3,861 CIP exits).
- The constant-column warning on PIRL 913 is accepted: blank is the "not served" level. Kept as implemented (Andrej):
  age and disability and the items that reveal them stay out; three windows, April to December 2024.

## 2026-12-02, `tcga_pancancer_tumor_type`: Selection Bias and the split's basis (no container built)

- `Selection Bias` marker (Andrej): the rows are confirmed primary tumours (394 metastatic files dropped, 368 of them
  melanomas), while the use case types cancers of unknown primary.
- The split's basis is declared as a tumour from another hospital and laboratory (Andrej): place leaf, with a group
  basis naming the tissue source site and the sequencing centre and why neither is held out yet; 2.5% of test tumours
  come from a site not seen in training. The folds are unchanged.
- Kept as implemented (Andrej): colon and rectum merged into colorectal; samples excluded by either quality flag stay
  out.

## 2026-12-02, `milk_nir_composition`: six test windows (no container built)

- Split: six test windows instead of four (Andrej): week 4 (from 2017-06-08, train 47.8%) and week 3 from its second
  day (from 2017-06-03, train 30.6%) join weeks 5 to 8, under the curator's exception for a training share under
  half, as the source trained on week 1 alone; each window stays three days long with the laboratory's three-day gap.
- The raw count blocks of the sensor stay out (Andrej): the shipped spectrum is the one rebuilt from each milking's
  own readings.

## 2026-12-02, `milk_nir_composition`: answers, no change

- The rebuilt 256-column spectrum uses only each milking's own readings (rebuilt alone, it matches the shipped row
  exactly); TabPFN v3.5 is also worse with the raw count blocks. The horizon's scheme with the most windows under the
  rules is offered for the curator's confirmation.

## 2026-12-02, `cesnet_quic22_service_classification_1m`: the full release and daily windows (no container built)

- The full release, no sample before the split (Andrej): the definition reads all 140.47M service flows instead of a
  fixed 1-in-20 hash sample; the train sides keep every earlier flow (76.5M to 135.4M) and the benchmark's common
  sampler draws its million at fit time; each test window keeps 500k flows. The shipped frame has 136,426,482 rows.
- Split: twelve one-day test windows (16 to 27 November 2022), each after a one-day gap, in place of three four-day
  windows without a gap: the monitor holds a flow's label only at export, up to about six minutes after its start, so
  the old windows trained on 1,783 to 3,915 flows per window whose labels were not yet out. The windows cover weekend
  days, the 17 November holiday and working days; every window trains on 54.4% to 96.4% of the service flows. Open for
  the curator's confirmation.
- The smallest size bins of both packet histograms ship (`psize_bin1_rev`, 79 non-zero flows; `psize_bin1`, 16):
  134 features.
- Kept as implemented (Andrej): the server's address and network as inputs (a row in the use-case Cases table), the
  closed world of 102 services, and the stratify warning left unaccepted.

## 2026-12-01, `milk_nir_composition`: the curator's first decisions (no container built)

- `cow_id` stays a feature and the 59 samples of the five fresh cows stay, both as implemented (Andrej); the notes
  name the decisions. No data, split or metric change.
- The split and the metric are checked: the declared `rmse` of fat in % w/w is the source's RMSEP on each window (test
  residuals combined into a root-mean-square error, no bias correction, no SEP); only the average over four windows
  instead of one pooled test set is the benchmark's.
- Record: `domain`, `required_split` and `tag` set to the definition's values. Still open: the raw count blocks
  (models reading them, measured on the four windows, are worse or equal) and the horizon (with the 30% floor at most
  six windows: week 4 and week 3 from its second day added).

## 2026-12-01, 15 wide and many-class datasets of the large add run, ported onto main (no container built)

The definitions, records and reviews of 15 datasets of the large add run (2026-11-09, Lennart), taken unchanged from
its branch and brought to main's definition API and record rules, so they can be curated on their own:
`aegis_bronchial_airway_lung_cancer`, `alfa_bank_credit_history_default_1m`,
`cesnet_quic22_service_classification_1m`, `cns_tumor_methylation_classification`, `ember2024_malware_detection_1m`,
`fpa_fod_wildfire_cause_1m`, `kumc_inpatient_aki_prediction`, `milk_nir_composition`,
`sarcoma_methylation_classification`, `smartshark_release_defect_prediction`, `sorel_20m_malicious_pe_1m`,
`tcga_pancancer_tumor_type`, `treehouse_pediatric_tumor_type`, `uniform_soybean_tests_yield`,
`wioa_employment_after_exit`.

- Each folder's review moved into its record's `## Review`; imports from `data_foundry.definition`; `sources` in place
  of the single source fields; `split_leaf` on every definition and `time_basis` on the splits that are not temporal
  (kumc's `ForcedIIDFromTemporal` tag becomes its time basis).
- The `_1m` versions keep every training row: `version_of` and their own row budgets go, and
  `alfa_bank_credit_history_default_1m`'s own `_make_splits` becomes a declared `Temporal(...,
  exclude_test_entities_on="client_key")` with the same positions. The texts that said a random million per train side
  now say the benchmark samples the train sides.
- Records: collection type, collection facts and `collection_period` set from each source; the claim copy leaves the
  records (the claims board holds them); `WIP (DF)` becomes `DF: Yes`.
- New issues in the reviews, each one decision for the curator: the horizon sign-off of the temporal ones, the forced or
  open split leaves (aegis, kumc, alfa_bank), and points where a rule amended since 2026-11-09 bears on an open issue.
- Not checked: the raw files are not in this worktree's warehouse, so no `dataset check` ran and the READMEs are those
  of 2026-11-09. `alfa_bank_credit_history_default_1m` needs a `time_unit` decision (its review) before it builds, and
  its README fails the row-budget test until it is rebuilt.

## 2026-12-01, danish_ed_triage_30day_mortality: the 2010 cohort as training rows (no container built)

- The 2010 cohort (5,634 rows) trains in every split and is never tested; the 2013 cohort stays the test data
  with the same random 3 x 3 folds (custom `_make_splits`); `triage_system` (HAPT or DEPT) is a new column. 11,471
  rows, 16 features. README regenerated; `dataset check` 0 errors, `splits_rows_never_tested` accepted.

## 2026-12-01, pips2_clinician_survival_predictions: the FPN prediction leaves the features (no container built)

- `fpn_survival_30d`, the Feliu Prognostic Nomogram's predicted 30-day survival, joins the dropped columns as a
  fitted model's prediction, under the same reason as PiPS-A and PiPS-B: 37 features. README regenerated;
  `dataset check` 0 errors, 0 warnings.

## 2026-12-01, second-round marks (Lennart) on PR #169's five datasets (no container built)

- international_stroke_trial_outcome: `country` stays a feature (Andrej's decision confirmed), its note extended
  (worth 0.02 log loss, 84% on the dependency boundary); `use_case` corrected (the randomisation program computes the
  subtype); the trial's selection named; the false quote in `grouping.definition` replaced by the paper's line; stale
  numbers corrected; the Anomaly bullet removed. Rows, split and metric unchanged; `dataset check` 0 errors, 0 warnings.
- nhamcs_ed_death_after_triage: a sixth test window, 2017, on 39.5% of the rows by a second SPLIT-14 exception
  (windows 2017-2022); the 22 chronic-condition boxes and their count leave the inputs (LEAK-10: no source places
  them at the triage desk), 27 inputs; "Cardiopulmonary resuscitation" added to the arrest reasons, truncated reason
  labels carry their code, temperatures of 107 F or more set missing; source year 2017. Rows unchanged (112,603, 408
  deaths); logistic regression 21-33% below the triage level's rates in log loss on six windows; `dataset check`
  0 errors, 3 warnings as before.
- ed_uti_urine_culture_prediction: `Selection Bias` and `Data Quality Issue` removed from the record; `ams` ships as a
  present-only flag, its "0" stops being recorded inside the test period; registration codes "Unknown" and "Patient
  Refused" set to missing; the agreed text corrections. `dataset check` 0 errors, 0 warnings; task probe ROC AUC 0.889.
- pips2_clinician_survival_predictions: the landmark moves from day 3 to day 4; the join places patients 828, 909 and
  449 by two new rules (identical release rows, a single-field near match), and the ambiguous pair 406 / 512 is kept
  with the two joined inputs missing (USE-7): 1,722 rows, bands 296 / 601 / 825. Published scores have one reason:
  bedside points scores (PaP, FPN, PPI) in, fitted models' predictions (PiPS-A, PiPS-B) out (CLEAN-6). Log loss
  declared the fallback (same score); what UCL holds and was not requested stated in `splits_comment` and `fit_reason`;
  logistic regression 0.757 against 0.831 for the clinician-only fit, 30 of 30 splits. `dataset check` 0 errors,
  0 warnings.
- danish_ed_triage_30day_mortality (rows downloaded by hand from Dryad, hashes as recorded): ships the 2013 TRIAGE
  cohort only, after the 2010-to-2013 stationary-relation test read not flat in log loss for LightGBM, logistic
  regression and TabPFN v3.5 (gaps 19, 35 and 25 floors; about two thirds the base rate) and 2010's latest-admission
  selection measured at an estimated 12-45% of the death-rate gap. Patients with at least two of the eight blood
  tests, one prediction point once the panel is back: 5,837 rows, 233 deaths, random 3 x 3 folds; `cohort_year` and
  the 2010-only steps gone, sodium rounding kept, impossible cells set missing (CLEAN-11), the record's `Selection
  Bias` marker removed. Logistic regression 21-29% below the triage levels' rates on 9 of 9 splits; `dataset check`
  0 errors, 0 warnings; leak, task and hidden-groups probes clean.

## 2026-12-01, review marks: ed_uti_urine_culture_prediction issue 1 (no container built)

- The 26% cut stays; the rows bullet names the early extraction defect and its measured size (record marker
  `Data Quality Issue`). README regenerated; `dataset check` 0 errors, 0 warnings.

## 2026-12-01, review marks: ed_uti_urine_culture_prediction (no container built)

- `UTI_diag`, the provider's diagnosis, is no longer an input: the prediction point is the urinalysis result, the
  paper's task. 177 features. README regenerated; `dataset check` 0 errors, 0 warnings.

## 2026-11-30, review marks, round 5: international_stroke_trial_outcome (no container built)

- The six-month outcome has three ordered classes, dead, dependent and independent (not recovered and recovered
  merged), with `country` kept; the notes' model numbers recomputed. README regenerated; `dataset check` 0 errors,
  0 warnings.

## 2026-11-30, review marks, round 4: danish_ed_triage_30day_mortality (no container built)

- The 1,565 presentations with an incomplete blood panel are added, their missing tests missing: 12,430 rows, 574
  deaths. `cohort_year` stays a feature, its note now naming the triage system and the limitation. README
  regenerated; `dataset check` 0 errors, 0 warnings.

## 2026-11-30, review marks, round 3: nhamcs_ed_death_after_triage and pips2_clinician_survival_predictions (no container built)

- `nhamcs_ed_death_after_triage`: five yearly test windows, 2018-2022; the 2018 window trains on 49.996% of the
  visits by the curator's exception (accepted `splits_train_under_half`).
- `pips2_clinician_survival_predictions`: a 72-hour landmark (patients alive on day 3; 76 earlier deaths leave) and
  the target `survival_band` (days 3-13, weeks 14-55, months or more), multiclass, log loss: 1,748 rows. README
  regenerated; `dataset check` 0 errors, 0 warnings.

## 2026-11-30, review marks: nhamcs_ed_death_after_triage (no container built)

- The 3,128 visits transferred to another or a psychiatric hospital (`TRANOTH`, `TRANPSYC`) leave the task as outcome
  unknown: 112,603 visits, 408 deaths. Counts, target note, TP-4 figures and the 2018 train share rewritten;
  `dataset check` 0 errors, the same 3 warnings.

## 2026-11-30, review marks: danish_ed_triage_30day_mortality and pips2_clinician_survival_predictions (no container built)

- `danish_ed_triage_30day_mortality`: metric log loss from context instead of the ROC AUC fallback (the triage
  decision acts on absolute risk bands); README regenerated.
- `pips2_clinician_survival_predictions`: metric log loss from context instead of the ROC AUC fallback; the forced
  random split's limitation written into `splits_comment` and the summary; two inputs, `on_anticancer_treatment` and
  `agreed_survival_estimate`, joined by content from the PiPS2 validation release (doi:10.5522/04/13117589, a new
  `part` source and raw file), 5 patients who cannot be placed dropped: 1,824 rows, 38 features. `dataset check`
  0 errors, 0 warnings for both.

## 2026-11-30, danish_ed_triage_30day_mortality: download recipe without a local path

- `download_description` (and the README) name the browser's download folder as `<download folder>` instead of one
  machine's path. Definition otherwise unchanged; no container built.

## 2026-11-30, ed_uti_urine_culture_prediction added (no container built)

- New folder `ed_uti_urine_culture_prediction`: the minimal data set of Taylor et al. 2018 (PLOS ONE supplement on
  figshare, CC BY 4.0), 57,861 adult ED visits with a urine culture at four EDs of one US health system (2013-2016),
  predicting a positive culture (27.5%) from the provider's UTI diagnosis (the input the task corrects), the
  urinalysis, symptoms and exam, vitals and labs as the authors' five-level codes, past diagnoses and outpatient
  medication classes; nine windows of 3,200 visits on a visit order rebuilt from the file (L-ORDER.windows, the
  ICD-9 to ICD-10 switch as a dated check), ROC AUC from the source. Dropped: the treatment, disposition and
  outpatient anti-infective columns, the identifiers (`PATID` keys no patient), the identical vital copies, 1,624
  exact duplicates and the first 26% of each block, whose culture labels are incomplete. Record set to
  `Time: Inferred` and `Non-IID (Temporal)`. Reviewed by the full panel; six issues and the horizon for the curator
  (the row cut, the diagnosis as input, the rebuilt order, the medication classes, the metric, `Selection Bias`), in
  the record's `## Review`.

## 2026-11-30, nhamcs_ed_death_after_triage added (no container built)

- New folder `nhamcs_ed_death_after_triage`: NCHS's National Hospital Ambulatory Medical Care Survey, emergency
  department public-use files 2014-2022 (US federal data, NCHS use restrictions), 115,731 visits with a triage level
  (1-5) predicting death in the ED or in this hospital (408 deaths, 0.35%) from the triage nurse's level (the input the
  model corrects) and the other triage-time items: first vital signs, pain score, five reasons for visit, demographics,
  arrival, payer and the 22 chronic-condition boxes; every post-triage item left out. Visits dead on arrival, admitted
  visits with an unknown discharge status and visits without a triage level dropped; transfers to another hospital
  count as alive under the stated target. Zero vital signs outside arrest and vitals typed into the wrong field set
  missing; missing vitals kept with `Class-dependent Recording` on the record. Four yearly test windows 2019-2022
  (L-ORDER.windows), log loss declared from context. Reviewed by the full panel; three issues for the curator (the
  transfers, the chronic block, a 2018 window by exception) and the horizon, in the record's `## Review`.

## 2026-11-30, pips2_clinician_survival_predictions added (no container built)

- New folder `pips2_clinician_survival_predictions`: the Prognosis in Palliative care Study II file of Stone et al.
  2021 (UCL Research Data Repository, CC0), 1,829 adults with incurable cancer newly referred to 27 palliative care
  services in England and Wales (2016-2018), predicting death within 30 days of entry (39.3%) from the clinician's
  own survival estimate (the input the model corrects), the findings at referral and three published prognostic
  scores (PaP, FPN, PPI); random patients on the forced leaf L-PLACE.random (sites and dates not in the file), ROC
  AUC as the fallback metric. Three patients without an estimate and one censored on day 4 dropped; three
  impossible LDH values, their FPN survival and a white count of 0 set missing; the blood gap and bloods drawn up to
  72 hours after entry kept with a note and `Class-dependent Recording` on the record. Reviewed by the full panel;
  four issues for the curator (the bloods, log loss over ROC AUC, the 30-day horizon, the forced split and a request
  to the data owner), in the record's `## Review`.
- `split_tree.md`: pips2_clinician_survival_predictions added as the third example of L-PLACE.random.

## 2026-11-30, danish_ed_triage_30day_mortality added (no container built)

- New folder `danish_ed_triage_30day_mortality`: Kristensen et al. 2017 (Dryad, CC0), 10,865 presentations to the
  emergency department of Nordsjaelland University Hospital in two cohorts (2009-10 and 2013) with 30-day death from
  the civil registry (4.6%), from the triage level, age, sex, four vital signs, the eight-test routine blood panel and
  the cohort's year; the paper's analysis set (2010 rebuilds exactly, 2013 has 5,494 of the paper's 5,738 rows); stay,
  intensive care and readmission are non-features; 2010 potassium and creatinine and all sodium rounded to the
  laboratory's resolution (`Class-dependent Recording`); random 3 x 3 folds tagged forced from temporal
  (L-FORCED.random), ROC AUC as the fallback. Record set to `Time: Dated` and `Dated Event Log`. Reviewed by the full panel; three issues for the
  curator (`cohort_year` a feature or not, log loss from context, the forced split's questions for a person), in the
  record's `## Review`.

## 2026-11-30, international_stroke_trial_outcome added (no container built)

- New folder `international_stroke_trial_outcome`: the International Stroke Trial (IST-1) corrected file, 19,285
  patients randomised 1991-1996 at 464 hospitals in 36 countries, with the six-month outcome in four ordered classes
  (dead, dependent, not recovered, recovered) from the 27 fields of the randomisation form; split by whole hospitals
  (3 x 3, `UnseenGroup`), log loss as the fallback metric. The 14-day and six-month forms and the trial's predicted
  probabilities are left out; the infarct on CT is missing without a CT; `Outdated` on the record (care before
  thrombolysis and thrombectomy). Reviewed by the full panel; one issue for the curator (four classes or
  dead-or-dependent), in the record's `## Review`.
## 2026-11-30, later rows that tell a test row's label: the LEAK-9 sweep (issue #164; no container built)

- A new probe, `data-foundry probe later-rows`, reads each temporal dataset's shipped frame with no model: does a
  unit's later row (by its id, or a key rebuilt from stable fields) exist where the label decides it, or record the
  label? It ran on the built containers (the definition's frame where none is built) of the temporal datasets with
  local data.
- Six hits, each a hazard of the frame and not a leak of the split. `mortgage` (later quarters say a loan is still
  active), `african_credit_scoring_challenge` (a later loan of the customer says the loan was repaid),
  `spanish_homeowners_motor_insurance_2010_2014` (the next year's `prev_home_claim_cost` is the label) and
  `wisconsin_local_government_property_insurance_fund` (the next year's `prev_year_claims`) get the LEAK-9 protocol
  line in their notes; `rain_in_australia` and `bias_correction_r_bias_correction_r_2` had it since 2026-11-27. No
  split, frame or README changes; each record has a dated Assessment line, and LEAK-9 a case row.

- Lennart's sign-off on the sweep (2026-11-30): one frame per temporal dataset stays, with the protocol line (no
  frame per split); mortgage keeps the line against Andrej's D of 2026-11-27; african_credit gets the line only; the
  probe's thresholds stand. LEAK-9 notes that the finding is prose for now and may become structured container
  metadata in a later refactor.

## 2026-11-30, the per-group correlation metric described without a tournament's name (no container built)

- `mean_group_pearsonr` keeps its name and its `method` option; its description and reference now name the plain
  per-group Pearson correlation, with the optional transform following a tournament's correlation, on Lennart's note
  when he signed off maize_nam_flowering_time's metric. The description is stored in the task metadata, so the five
  definitions that use the metric get new checksums with no data change: huesken_sirna_efficacy,
  numerai_v5_2_1m and protein_model_quality_rf_pcp need a rebuild to match their built containers (Lennart: keep it,
  rebuild later); genomic_prediction_soy_yield and maize_nam_flowering_time are not built. maize's README is
  regenerated; the others show it at their next `dataset check`.

## 2026-11-30, every container says a model is fitted per split (no container built)

- Lennart's mark on `maize_nam_flowering_time` issue 7 (B): the caveat that holds for every container moves out of
  one definition. The README's Splits section and `describe()` now say that a score counts only from a model fitted
  on each split's training rows, since every row ships with its label; the READMEs show it at their next
  `dataset check`. The benchmark hand-off list gains the matching guard under item 14 (one fit on all rows scores
  1.000 on maize against an honest 0.418).

## 2026-11-30, maize_nam_flowering_time signed off (no container built)

- Lennart's marks: the split as declared, which accepts the few-groups warning at 25 families; the metric as
  declared; issue 7 B, so the definition's note keeps the public lookup and drops the per-split refit, which holds
  for every container and goes into the package's generated text instead. Verdict ship by default; nothing open.

## 2026-11-30, small text fixes from the second review (text only, nothing built)

- astrazeneca_chembl_logd74: its SPLIT-26 exception is restated in the record and in the rule's Cases table as the
  drop of the ten merged activities; the averaging it described was replaced on 2026-11-26.
- genomic_prediction_soy_yield: its SPLIT-26 exception gets the Cases row its record asked for, and the metric
  reason's "six times" becomes "about sixty times" (a margin of about 0.46 against a range of 0.0075).
- The open cross-dataset item on the no-signal rule (SPLIT-28) is GitHub issue #177.

## 2026-11-30, maize_nam_flowering_time back in the working copy on Lennart's call (no container built)

- Lennart reversed Andrej's withdrawal of 2026-11-27 (the record's issue 6, B, reopened from the second review of
  genomic_prediction_soy_yield): the withdrawal rested on worth, and the written rules keep a task whose tuned
  methods spread and whose gain changes the decision. The folder is restored from the log (the parent of the
  withdrawal commit) and ported to today's package; the record reads `Yes`, priority 3. The three raw files,
  downloaded again, match the archive's checksums.
- Issue 5 is answered with its B: a bullet records the two routes to a perfect score (one fit on all rows, and a
  lookup in the public archive), with the recipes and the file. Whether the refit half moves to the benchmark's
  hand-off list is the record's issue 7.
- A focused re-check panel (claim auditor, precedent checker, mediator) found no validity problem and corrected the
  notes: the between-family part is nearly, not wholly, out of reach (which cells hold a non-call fingerprints the
  family; the negative raw correlation with family means is the grouped split's training-mean shift), the
  permutation null is about 24 SDs on a refit rather than 53, the split costs, the germplasm hold-out, the selection
  gain and the best honest model (0.418) are measured again, and the field check is recorded (Ramstein et al.
  2020's 0.405 for the same question).
- `dataset check`: 0 errors, 0 warnings over 29 checks. Leak, task, group, time and dtype probes: no flags. The split
  and the metric go to the curator as marks on the review page, the split mark also signing the few-groups
  acceptance at 25 families.

## 2026-11-30, second review of the three TabBench-Bio datasets: Lennart's marks (no container built)

A second round of `/review-added-datasets` on the datasets Andrej settled in PR #136 (Lennart reviewing): agents
re-read each record against today's rules and reopened four decisions as new issues; the issues, the curator's turns
and the closing turns are in each record's `## Review`.

- astrazeneca_chembl_logd74, issue 8 B (reverses issue 4 C, Andrej, 2026-11-26): the four activities ChEMBL
  re-pointed onto a hydrate after the deposit ship the parent's structure, read from ChEMBL's record of each parent
  (`RESTORED`, four raw files with their checksums); on all four it is the structure MoleculeNet's 2015 copy carries.
  Theophylline's hydrate record drew it as another tautomer, so it now shares a scaffold with its xanthine series:
  2,410 groups (was 2,411) and folds drawn anew, with the regime and the key unchanged. The close-analog share is
  measured again (23.0% against 45.4% for random draws), the figures measured on the old folds are dated, and the
  notes' statement that MolLogP is not the strongest single feature is corrected (the probes pick it on every split).
  Task, leak and group probes: no flags (LightGBM RMSE 0.696 against the dummy's 1.203).
- astrazeneca_chembl_logd74, issue 9 C (reverses issue 5 B, Andrej, 2026-11-26): the metric is the regression
  fallback, `rmse`, instead of TDC's `mae` from context, since both later definers say their metric follows a
  convention. The rule for two later definers who disagree goes to both curators as a cross-dataset item.
- genomic_prediction_soy_yield, issue 9 (ship beside the maize NAM withdrawal): after a consistency check, c: it
  ships, set apart from `maize_nam_flowering_time` by the trait (yield, what the selection is for), with 39 crosses
  against 25 as support. Nothing changed in the definition. The maize withdrawal (Andrej, 2026-11-27) is reopened as
  issue 6 of that record's review (bring it back, or keep it at 2nd Tier with the trait as the written reason).
- gse40279_methylation_age, issue 6 (the published clocks the panel left out), c: measured on the 60 splits in MAE,
  Horvath's 2018 skin and blood clock, which never saw the series, ties the best honest model (3.875 against 3.851
  years), so the dataset ships under the outside-model clause as written; cAge and Zhang 2019, fitted on these rows,
  beat it on every split. The kept-leak note names them with the measured floor (cAge MAE 2.262), the outside
  clocks and the tie, and the gse40279 Cases rows of the evidence and provenance rules are reworded to match. A
  draft of the clause (how close is "better", against which model, recalibration, missing inputs) waits in the
  issue for both curators. The README is regenerated for the first time since the port of 2026-11-28 (the checksum
  takes the merged warning acceptance; rows, missing and distinct counts unchanged).
- The five ChEMBL activity pages, downloaded again on 2026-11-30, match the checksums of 2026-11-25. `dataset check`
  on astrazeneca_chembl_logd74 and gse40279_methylation_age: 0 errors, 0 warnings, 0 info over 29 checks.
  genomic_prediction_soy_yield was not checked: its raw files are not in this warehouse.

## 2026-11-30, fugaku_hpc_job_failure_1m: the one-day gap is the label's delay (no container built)

- Lennart's call on issue #170 for fugaku (option A): the one-day gap stands for the label's delay, not a data
  snapshot, so the split keeps `label_known_by` at its default (a job trains when it ended before the window starts)
  and no row changes. The splits comment and the comment on `WINDOWS` no longer give "the lag between building a
  model and applying it" as the reason. Read as a snapshot, the gap would have dropped 2,383-11,783 training rows
  and kept only 43-86% of the newest training day's jobs.

## 2026-11-30, meituan_food_delivery_time declares its split (no container built)

- `meituan_food_delivery_time` drops its custom `_make_splits` for the declaration `Temporal(on="accepted_at",
  splits=TemporalSplits(window=None, unit="days", cutoffs=TEST_DAYS, gap=3, gap_unit="hours"),
  label_known_on="delivered_at", label_known_by="train_end")`, which `label_known_by` (#174, issue #170 B) makes
  possible: a training order needs its delivery before the 21:00 snapshot, not only before the window's midnight.
  On the data the splits and the frame are identical to the custom version (train 494,654 / 416,321 / 338,395, test
  67,411 / 77,719 / 77,637). `delivered_at` is no longer typed as a feature; the split reads it and drops it.
  `definitions.md` takes meituan off the list of splits still custom. The splits comment's count of orders
  undelivered at the 23 October snapshot is corrected to 1,326 (the split reads `delivered_at`).

## 2026-11-30, papyrus_bioactivity dates a compound by its first document (no container built)

- Lennart's decision (review issue 2 B, a second round on PR #59; it changes Andrej's issue 1 C of 2026-11-24): a
  compound's `entry_year` is its first document year, not its last, so a test window holds only compounds new to the
  catalogue; a training row also needs its own label final before the window, `Temporal(label_known_on="label_year")`
  with the last document behind its mean. Keyed on the last document, the newest window held 18.8% of rows whose
  measurements were all published before 2022 (13.8% five or more years before), 24.7% from compounds first
  documented three or more years earlier, and those pairs never trained. Andrej's windows and horizon stay.
- `dataset check`: 0 errors, 0 warnings, 2 info. The windows test 31,892 / 37,279 / 38,422 rows (was 44,132 / 43,716
  / 42,209), train on 94.8% / 89.1% / 83.2% of the rows and leave out 3,875 / 6,422 / 8,558 training rows in flight;
  3,012 rows (0.4%) are in no split. README regenerated.
- SPLIT-37 step 4 and the tree's `[CAT.entry-date]`, both added in this PR, are amended: with labels revised later
  the split keys on the item's first date and the date each label is final filters the training rows; keying on the
  label's final date moves an old item measured again into the window.

## 2026-11-30, fugaku_hpc_job_failure_1m declares its split; a `_1m` version may not build its own (no container built)

- Lennart's decision on PR #59: main's refusal of a custom `_make_splits` on a version with a row budget stays (the
  PR had removed it), and `fugaku_hpc_job_failure_1m` declares its split, `Temporal(on="adt",
  splits=TemporalSplits(window=4, unit="months", n_windows=3, gap=1, gap_unit="days", min_train_fraction=0.5),
  label_known_on="edt")`. The prepared frame carries the end time `edt`, which only the split reads, in place of
  the lineage columns; the selection report in `selection.json` reuses the declaration. On the full-source metadata
  (25,866,900 rows) the old custom selection and the declaration keep the same 24,025,345 rows and the same three
  splits. The full `dataset check` did not fit on a 121 GB machine (killed at 117 GB after the preparation); the
  split step costs one copy of the frame in both versions (measured on a synthetic frame of the same shape), so the
  check and the build need a larger node.
- Whether a gap like fugaku's or meituan's bounds the labels too (a deployment snapshot) or only the time key (the
  label's delay, SPLIT-10's wording and the framework's reading) is issue #170.

## 2026-11-30, PR #59 on the definition API: splits comments as reasons, papyrus's windows declared (no container built)

- The splits comments of `fugaku_hpc_job_failure_1m`, `meituan_food_delivery_time`, `papyrus_bioactivity` and
  `economic_well_being_prediction_challenge` keep the reasons only: the window dates, test and train rows, train
  shares and fold counts that the build generates are gone. fugaku_1m keeps its sampling sentence, since the generated
  text of a custom split has none.
- `papyrus_bioactivity`: the curator's windows (2022 with 2023, then 2021, then 2020) are declared,
  `TemporalSplits(window=None, unit="unique", cutoffs=(2022, 2021, 2020))`, in place of `_make_splits` and
  `TEST_WINDOWS`. On the data the splits and the frame are identical.
- `meituan_food_delivery_time` keeps its custom windows. Declared as `TemporalSplits(window=None, unit="days",
  cutoffs=(...), gap=3, gap_unit="hours")` with `Temporal(label_known_on="delivered_at")`, the test sides are the same,
  but the framework checks a label against the window's start, not the 21:00 snapshot Andrej signed off, so each train
  side would gain the orders still undelivered at 21:00 (1,556 / 1,326 / 1,301 for 22 / 23 / 24 October). The reason is
  in `_make_splits`, and `definitions.md` lists it (and economic's nine country folds) among the splits still custom.
- `dataset check` on both (raw data fetched into the warehouse): 0 errors, 0 warnings; papyrus has one info
  (`splits_feature_rare_rate_shift` on `protein_variant`). Their READMEs are regenerated; the other five of the PR
  still carry the pre-restructure text until their data is checked.

## 2026-11-30, breast_cancer_prediction retired as `Trivial` (folder removed)

- `breast_cancer_prediction` is retired with `Trivial`, Lennart's and Andrej's decision after a second round (review
  issue 3). The decision after the read, refining the radiologist's BI-RADS read with the woman's other data to set
  her follow-up, is a real use case and the read a valid input for it; this file cannot measure it. On log loss no
  model beats the read's category rates (0.0261 against 0.0263, ahead on 17 of 30 splits); on ROC AUC the models gain
  0.017 by ordering women inside a category, where the file holds only nine coarse risk factors and few cancers. A
  flattening learning curve says more rows of this kind would not change it. The question before the read stays with
  `bcsc_risk_estimation`.
- `task_probes.md`: a TP-4 case row and the TP-11 case row of breast_cancer_prediction; `selection.md` and
  `principles.md` say the dataset was retired on another ground than the readings' scope.

## 2026-11-29, second review of the two Shaktah datasets applied (no container built)

A second full review panel on both definitions (Lennart reviewing PR #135); the round-2 issues, the curator's turns
and the panel's reports are in each record's `## Review`.

- pheochromocytoma_paraganglioma_metastasis (Lennart, issues 4 B, 5 A, 7 A, 8 A; issue 6 moot): the 221 patients who came
  in with an earlier tumour are dropped with `previous_ppgl`, reversing the keep of 2026-11-26 (Andrej): the paper's
  appendix counts metastases from the first tumour on and draws plasma at presentations "with primary, recurrent
  and/or metastatic PPGL", so a recurrent row's label can predate it. The task is the source's first diagnosis: 567
  patients, 67 metastatic, 20 x 3 folds. Age is rounded to whole years (the converted-plasma rows' last mark),
  tumour category "S" reads "solitary", and the metric reference, the risk count (the field's 5 cm cutoff, four
  factors), the volume, time-basis (with the facts for and against a stable relation), group-basis, double-entry and
  cohort notes are corrected. Issue 8 A: the task is kept on step 2 of the
  trivial-task rule (logistic regression beats the field's count by +0.023 on 56 of 60 splits; task_probes.md TP-4
  case row). SEL-7 is amended (Lennart): it now covers any label already known when the features are recorded, not
  only a respondent's answer in the same interview; it retires a dataset when no feature can be dated before the label,
  drops a group of rows the source names (here the recurrent presentations), and does not apply when the source leaves
  the timing unstated. Its case rows are rewritten for pheochromocytoma_paraganglioma_metastasis and dated for
  stroke_prediction and wild_type_attr_cardiac_amyloidosis.
- deafness_gene_carrier_hearing_loss (Lennart, issues 8 B, 9 A, 10 B): the agreed fixes are applied (use case at
  prenatal or recurrence-risk counselling, fit reason, `known`, the selection, block and community-screening notes,
  the transfer sentence and the overlap left, the metric reason, the three warnings accepted with reasons); the time
  basis becomes `ForcedIIDFromTemporal`. The dataset is kept on step 2 of the trivial-task rule, its gain over the
  field's graded reading stated by group (task_probes.md TP-4 case row). The two certain alias sets are merged by the
  maximum per person into `GJB2_c.512insAACG` and `SLC26A4_c.917insG` (123 sites, 335 genotypes; cleaning_features.md
  CLEAN-12 case row), which reorders the rows and so changes the shipped folds; the figures in the notes are measured
  again. leak_checks.md gains a LEAK-39 case row for the 53-carrier block.
- Both READMEs are regenerated on the current package; new checksums, nothing built.

## 2026-11-29, the review of the 33 unreviewed datasets: Lennart's sign-off (no container built)

- ames_housing: the accepted window-count reason names the five windows beyond the 13 correctly, March-April 2008
  back to July-August 2007 (46.8% down to 33.6% training share); it had named them from January-February 2008. Text
  only.
- numerai_v5_2's issue 13 is resolved: the exact copy of 2026-10-06 is on hand and backed up by the curator; the
  definition stays.
- The three cross-dataset items of this review (Lennart, 2026-11-29):
  - rows after an inner test window: LEAK-9 says the protocol reads only a fold's train side and each test row's own
    features, so the rows after a window too; the benchmark guide says so; the sweep over the temporal datasets is
    #164;
  - zero-coded columns recorded less often: a new info, `splits_feature_rare_rate_shift`, and the README's window
    table names the numeric features whose drift a PSI cannot measure (`drift_not_measured`); both show at the next
    `dataset check`, with no acceptance needed;
  - the Zindi download instructions stay as they are.

## 2026-11-29, home_credit_default_stability_1m prepares its input under polars 2 (no container built)

- The loader stopped under polars 2, which removed two things it used: `scan_parquet(..., rechunk=True)` (the
  concatenation now rechunks) and the cast of a date string to a date (a string column now goes through
  `str.to_date()`). The entry of 2026-11-26 below found the first.
- Checked on the prepared input (`merged_input_data.parquet`, 1,526,659 rows x 718 columns), rebuilt from the raw
  tables into a scratch folder: under polars 1.41 the new code gives a file identical to the old code's; under polars
  2.2 it differs in 30 values of two standard-deviation columns, in the last bit (at most 1.7e-16), which is polars'
  arithmetic, not the code. Today's polars 1.41 also differs from the file prepared on 2026-10-06 in 36 values of
  one of those columns, in the last bit, so a rebuild may give another checksum for that reason alone.
- The changed code re-runs the preparation at the next `dataset check`. No container built.

## 2026-11-29, second round of the review of the better-data datasets (Lennart; no container built)

Lennart re-reviewed the datasets of this branch that Andrej had settled; 12 issues were opened on 9 records for him.
- nhanes_dxa_body_fat (issue 6, B): 2005-2006, the cycle the relative fat mass equation was validated on, is a fifth
  test window, training on 1999-2004 (43.6% of the people), the curator's exception under the half-the-data floor; it
  is the only window that tests people aged 60-69 (428 of its 4,875). `splits_train_under_half` is accepted and the
  window count reads 5 of 9. The 893 scans with an invalid region stay dropped (issue 7, A).
- craigslist_used_vehicles_f150 (issue 4, B): the drop of a relisted truck's earlier copies from the whole file is
  replaced by a filter per window (`truck_key`, `exclude_test_entities_on`); the rows grow from 97,291 to 105,134,
  every window scores its whole scrape, and the mean untuned LightGBM RMSLE goes from 0.321 to 0.317. The Mar 2020
  window now trains on 48.8%, kept as the curator's exception as the only pre-COVID test market
  (`splits_train_under_half` accepted).
- qsar_biodeg (issue 6, B): retired as replaced by a larger set for the same task, without the `Duplicate` marker.
- heart_disease: log loss from context, Andrej's change of 2026-11-25, confirmed (issue 1, A, in a review added for
  the second round); `metrics.md`'s MET-6 case list follows.
- aquatic_toxicity_lunghini_consensus (issue 3, B, confirmed after a consistency check): the file's Daphnia 48-hour
  and algae 72-hour values ship as two numeric inputs (`EC50 - DAPHNIA`, `EC50 - ALGA`), shifted by +3 like the target
  and missing where the file has none (47.1% and 31.3%, 55.5% with at least one), following qsar_bioconcentration's
  measured logKOW; untuned LightGBM RMSE 0.719 to 0.694, no new flag, rows and splits unchanged. The precedent is a
  USE-6 Cases row; qsar_fish_toxicity's retirement keeps its marker with a new reason (its task on the structure alone
  leaves the benchmark).
- sdss_dr17_star_galaxy_quasar (issue 4, a): no gap, as implemented; `task_summary.split` and the splits comment say
  the classifier is refit at the start of each window, not at a data release (text only).
- Kept as decided: gusto_i_mi_mortality's log loss, phreshphish_phishing_pages' metric, ga_merchandise_store_sessions'
  masked Referral visits and eight windows (now for the holiday month and the lowest buy rate), aquatic's fit
  `direct`. Nothing is left open.

## 2026-11-28, the data and split changes of 2026-11-27 ported to the restructured package (no container built)

- `lt_vehicle_loan_default_prediction` accepts its 5-of-9 window count under the merged slug
  `splits_dimensions_off_protocol` (was `splits_below_target`); the reason is unchanged.
- `2024_lusaka_mobility_prediction_hackathon` drops the `splits_dimensions_off_protocol` acceptance of 2026-11-26:
  it was for three four-day windows, and the nine one-day windows reach the target. Its `splits_comment` and that of
  `nyc_taxi_trip_duration_1m` lose the sentences that only restated the windows, their sizes and the train sampling,
  which the generated description of the splits now gives; every reason and attribution stays.
- The rows, splits and metrics of the six datasets are those of 2026-11-27. The README of nyc_taxi_trip_duration_1m
  is the one of 2026-11-27; the others change at the next rebuild.

## 2026-11-28, the better-data work ported to the restructured package (no container built)

- Main (the codebase-review stack #138 to #161) merged into this branch. The nine new definitions import
  `data_foundry.definition` (`data_foundry.definition.splits` for gusto_i_mi_mortality's grouped k-fold,
  `data_foundry.special.chemistry` for ready_biodegradability_huang_zhang's RDKit pin, also named in its notes and
  aquatic_toxicity_lunghini_consensus's), and fiat_500 and heart_disease keep main's imports and declarations with
  this branch's changes on top.
- Accepted `splits_below_target` is `splits_dimensions_off_protocol` in craigslist_used_vehicles_f150,
  ga_merchandise_store_sessions, nhanes_dxa_body_fat and phreshphish_phishing_pages; the reasons are unchanged.
- sdss_dr17_star_galaxy_quasar_1m: a `_1m` version may not split in `_make_splits` any more, so its three windows are
  declared, `TemporalSplits(window=None, unit="years", cutoffs=WINDOWS)` with `(start, end)` pairs, a form new in
  `TemporalSplits` for windows that end where they say (here 2019 to the end of the data, 2016 and 2013); the test
  sampling is the build's own, stratified by the target as before. The paragraph of its splits comment that
  restated the window sizes and the train sampling is dropped, since the generated description gives both. Not checked
  on the data (`dataset check` not run): the positions should be identical, and the next check confirms them.
- The new records drop `claimed_by` and the `WIP (Triage)` status (claims live on the board). The cross-dataset
  `REVIEW.md` stays deleted; its item on new metrics was resolved and lives in `metrics.md` and the entry "PhreshPhish
  metric and the new-metric rule" below. `BENCHMARK_CHANGES_TODO.md` takes main's rewrite and gains the
  `average_precision_at_base_rate` row; its dataset lists still date from 2026-11-25.
- No rows, splits or metrics changed; the generated READMEs of the nine new datasets, fiat_500 and heart_disease are
  this branch's and change at the next `dataset check`.

## 2026-11-28, the working copy is built with pandas 2 (no container built)

- A pandas 3 build of 15 definitions gave three other checksums than the pandas 2 rebuild of 2026-11-26:
  - coffee_rating_prediction: under pandas 3, `.map` of a column parsed with the `string` dtype is Arrow-backed
    (`double[pyarrow]`). The definition framework now stores Arrow-backed columns in the dtype pandas 2 gives
    (`canonical_dtypes`), and the pandas 3 build matches.
  - fiat_500 and airqo_low_cost_air_quality_monitor_calibration_challenge: pandas 3 parses a CSV's floats exactly
    where pandas 2 rounds some in the last bit (468 of fiat_500's 1,538 latitudes), so their containers differ under
    pandas 3 for that reason alone.
- The working copy is built with pandas 2, as the `.venv` does; the README's Rebuild section, `rebuild.md` and
  `working_copy.md` say so, and `compare_builds.py` names a pandas version mismatch between two builds.
- No container changes: with the new code, a pandas 2 build of 16 definitions (chicago_traffic_crashes, which reads
  its CSV as `string[pyarrow]`, among them) gives the checksums of 2026-11-26.

## 2026-11-28, the TabBench-Bio branch ported to the restructured package (no container built)

- main merged into this branch. astrazeneca_chembl_logd74, genomic_prediction_soy_yield and
  gse40279_methylation_age import `data_foundry.definition` (and `data_foundry.special.chemistry`) instead of
  `data_foundry.v2`. gse40279_methylation_age's acceptance of `task_group_count_low`, now part of
  `groups_test_groups_few`, joins that entry with its reason word for word. genomic_prediction_soy_yield's splits
  comment loses its opening sentence, which only restated the folds and repeats the build now writes before the
  reason; every reason stays. Rows, splits and metrics are unchanged; the three READMEs change at the next
  `dataset check`.
- The 40 TabBench-Bio records lose `claimed_by` and the `WIP` values of `data_foundry_status` (claims live on the
  board). The branch's section of the cross-dataset `REVIEW.md` ("From the TabBench-Bio review panels of
  2026-11-25" and "From the maize NAM review panel of 2026-11-27") leaves with the file, as main removed it; it is
  in the git history of this branch (`git show 0289fdcb:datasets/_dev/tabarena-v0pt2/REVIEW.md`). Its settled
  items are in the knowledge skills; the open ones (the no-signal rule's model clause, the metric in the blind
  reviewer's clean room, and the read of an extremely wide container) wait to become GitHub issues.

## 2026-11-27, breast_cancer_prediction: the radiologist's assessment dropped (task change; container not rebuilt)

- `breast_cancer_prediction` drops `birads_assessment`, Andrej's decision (review issue 2, B): the assessment is the
  follow-up decision through which most cancers are found (women read 0, 4 or 5 hold 87% of them), so as a feature it
  made the score the read's accuracy (ROC AUC 0.93). The task is now the risk at the screening visit, before the read,
  as in `bcsc_risk_estimation` on other exams; fit approximate. Untuned task probe: linear ROC AUC 0.580, ahead of the
  dummy on every split. README regenerated.

## 2026-11-27, bcsc_risk_estimation added (new dataset; container not built)

- `bcsc_risk_estimation`: the BCSC Risk Estimation Dataset (Barlow et al. 2006), the one-exam-per-woman file:
  1,007,660 women, 7,319 cancers within one year after the exam, twelve risk factors known at the screening visit
  before the radiologist assesses the mammogram (density is read from it). Aggregated cells expanded by their count;
  `invasive` and the source's 75/25 `training` flag dropped; code 9 missing, except the age band 75-79 and a "not
  menopausal" level for surgical menopause and hormone therapy. Random 3-fold IID splits, `ForcedIIDFromTemporal`
  (leaf `L-FORCED.random`); metric ROC AUC (the paper's c statistic); fit approximate. Full review panel: ship after
  changes, applied; three questions in the record's review.
- Andrej's decisions (2026-11-27): the forced time tag stays; `Outdated` as a note in the record; the BibTeX note
  also carries the main page's required citation sentence (P01CA154292, download date).

## 2026-11-27, data and split changes from the review of the 33 unreviewed datasets (containers not rebuilt)

- `aeolus_rebuilt_1m` gains nine airport-traffic inputs known at the prediction point: flights scheduled at the
  origin and destination in the coming hour, and the departures and arrivals of the hour before with their mean
  delay and share late. +0.0061 ROC AUC on average over the three windows (untuned LightGBM, 1M training rows); the
  same columns read one hour later score higher, so the honest ones use nothing after the prediction point. Rows and
  splits unchanged.
- `mortgage`: interest rate, maturity, credit score, LTV and property type take each loan's first recorded value
  (33,457 rows differed).
- `2024_lusaka_mobility_prediction_hackathon`: nine one-day windows (23 to 31 January, days from 03:00, gap one day),
  a daily refit, in place of three four-day windows; training share 0.666 to 0.936.
- `lt_vehicle_loan_default_prediction`: five whole-week test windows (27 September to 31 October 2018, 112,550 test
  rows, oldest training side 51.73%) in place of nine four-day windows; the 5-of-9 count warning accepted.
- `medical_facility_operational_data`: the newest 14-day window ends at the last arrival; no visit is left out of
  every split (12,435 test visits); the splits comment explains the falling target level across the windows.

## 2026-11-27, nyc_taxi_trip_duration: rebuilt from the TLC's open-data release (task change; container not shipped)

- `nyc_taxi_trip_duration_1m` reads NYC Open Data's "2016 Yellow Taxi Trip Data" (one CSV per pickup day, 21 April
  to 30 June 2016, 26,818,607 trips) instead of the Kaggle competition's sample of 1,458,644 trips: every train side
  now holds over 1M trips (13.3M to 23.3M; the April window of the sample held 766,626).
- `ratecodeid` is a new feature (the TLC's rate code, named as in its data dictionary; the code 99 is missing).
- The windows are 24-30 June, 27 May-2 June and 10-16 June; the April week is outside the period. Each test window
  keeps a random 500,000 trips; the container holds 23,784,905 rows.
- The filters stay (the 120 km/h filter of the entry below drops 644 trips here); the daylight-saving fix and the
  Kaggle id are gone. 26,131,305 trips after cleaning; README regenerated.

## 2026-11-27, nyc_taxi_trip_duration: trips faster than 120 km/h dropped (task change; container not rebuilt)

- `nyc_taxi_trip_duration_1m` drops the 32 trips whose straight line from pickup to drop-off implies more than
  120 km/h (up to 1,408 km/h): a broken clock or GPS fix makes the target impossible. Same constant as
  pkdd_15_taxi_trip_time_prediction_ii_1m and 2024_lusaka_mobility_prediction_hackathon. 3 of the rows were in a test
  window. 1,442,619 trips after cleaning; README regenerated.

## 2026-11-27, nyc_taxi_trip_duration: the one-day gap's reason (no data change)

- `nyc_taxi_trip_duration_1m`'s `splits_comment` gives the latency of a weekly refit as the reason for the one-day
  gap, and says the label delay alone (trips of at most 3 hours) would need a gap of 3 hours. The gap, the windows and
  the frame are unchanged; README not regenerated.

## 2026-11-27, review of the 33 unreviewed datasets: Andrej's marks applied (containers not rebuilt)

- The split rule on a row's own entity now asks for a measured link rather than an asserted absence, and its case row
  for `lt_vehicle_loan_default_prediction` is corrected (the dataset's window change is in its own pull request).
- `g_research_crypto_forecasting_1m` declares the ordinary windows leaf; the crash window stays as a window choice.
- Text only, no data or split change: `ames_housing` prices a recorded sale given its type and condition (its
  13-window warning accepted); `bias_correction_r_bias_correction_r_2` names the next-day-row channel with a protocol
  line and keeps its newest-summer windows as an exception; `churn_telco_south_asia` corrects its Decision on the
  September columns; `college_scorecard` gets the `Selection Bias` marker and a narrower actor; `house_sales` softens
  "declared by the parties" and fixes two stale counts; `pkdd_15_taxi_trip_time_prediction_ii_1m` restates its
  one-day gap as the refit's latency; `rain_in_australia` adds a protocol line against reading other test rows and
  names the three stations that stop reporting; `chicago_traffic_crashes` states the collision type's share in the fit
  reason and the corridor ranking in the metric's reason; `perth_house_prices` says what a missing garage count means
  before and after October 2019.
- Shipped as defined with their metric and split checks: brazilian_ecommerce, diabetes_3,
  differentiated_thyroid_cancer_recurrence, distribution_transformers_at_cauca_department, expresso_churn_prediction,
  fraud_detection_in_electricity_and_gas_consumption, huntprohibited, melbourne_housing_market, mobile_churn,
  onlinenewspopularity, tunisian_fraud_detection_challenge, bemtpl97, caracas_cervical_cancer, college_scorecard,
  numerai28_6; zillow_prize kept as it is.

## 2026-11-27, curation rules: MET-18 reworded, split in two and hardened (Andrej's decision; no dataset changed)

- The rule adopted on 2026-11-26 was one sentence carrying three nested conditions, two cross-references and a
  double negative, and the curator could not read it back. It now opens with the rule in a line, names the case it
  is for, and sets its conditions out as a list. The substance of that part is unchanged.
- Laying it out showed the three conditions are not the same kind of thing, and the rule is split accordingly.
  Conditions 1 and 2, that the rows fall into groups and the actor works inside one group at a time, are facts
  about the data and the use case; they alone settle the metric where the source names none, which is the case of
  `protein_model_quality_rf_pcp` and `huesken_sirna_efficacy`. Condition 3, that a group-mean predictor beats the
  models under the pooled score, is now required only to overrule a metric the source deliberately chose, which so
  far is `genomic_prediction_soy_yield` alone. That keeps the strong move, second-guessing a field's stated
  criterion, behind the strong evidence, which is what MET-4 and MET-5 exist for.
- Condition 3 is also hardened: at least one of the models the group mean is compared against must have its
  capacity or penalty chosen on the training side. An untuned baseline does not meet it, because a model worse
  than it should be makes any group mean look strong, and the test would then measure our modelling effort rather
  than the task. The declaration now also names the models and how their capacity was set.
- `genomic_prediction_soy_yield` is the one case that needs condition 3, so its declaration is brought to the new
  requirement. Its ridge's penalty is not chosen by inner cross-validation, but the score is flat across it, 0.2180
  at the penalty used against 0.2255 at ten times it, while the family-mean oracle's margin over it is six times
  that whole range; the metric reason now says so and names the untuned LightGBM beside it. `dataset check`: 0
  errors, 0 warnings, 1 info over 28 checks; README regenerated. No value, split or metric changed.
- The walk option C asked for was then done, on the curator's ask. All 51 grouped datasets of the working copy
  were read for the shape, which is the actor working inside one group rather than choosing between groups. One
  was already an application and becomes the rule's fourth Cases row:
  `wadden_sea_sibes_macoma_abundance`, whose per-group metric was declared from context on 2026-11-10, sixteen
  days before the rule, for its reason exactly, and whose source names no metric, so conditions 1 and 2 settle it
  without the third. Two have the shape and need no change: `asp_potassco_classification` and
  `sat11_hand_algo_runtime` hand the actor one problem instance to rank solvers for, but the source's own PAR-k
  already scores the selected algorithm per instance, with the instance as a scoring column, so there is nothing
  to narrow. The other 46 are grouped to keep a leak out, with the actor working across the groups.
- Three records outside the working copy carry the shape with no definition to change:
  `genomic_prediction_maize_flowering_time`, `genomic_prediction_rice_flowering_time` and
  `genomic_prediction_switchgrass_height`, all `2nd Tier` cuts of the Azodi compilation screened with a pooled
  Pearson's r before the rule existed. Each would need condition 3 at `/add-dataset`, since that metric is a
  deliberate choice of the source, and each record now says so.

## 2026-11-27, gse40279_methylation_age: the deferred check ran, and its README is current again (nothing built)

- The folder's `dataset check` had been deferred since 2026-11-25 on the belief that a frame of this width could
  not be read. That was a confusion between the check and a build: the check assembles the frame in memory and
  never goes through the container's parquet reader, which only a build does. It ran here against the merged main
  and passed, so the generated README stops disagreeing with the definition and now carries `mae` from context
  rather than the `rmse` fallback it had shown for two days.
- Two warnings surfaced because the check finally ran, and both are answered. `task_summary.fit_reason` ran to 134
  words against the limit of 70 and is cut to 64, the detail it carried being already in the notes.
  `dataset_duplicates_skipped` is accepted with its reason: 310,312,272 cells against the checks' budget of
  50,000,000, so the duplicate-row and duplicate-column passes do not run, which follows from the width that is
  the dataset. What they would look for is answered by the platform instead, since every row is one person's array
  among the series' 656 distinct samples and every column is a fixed position on the 450K chip, read once from the
  manifest in order.
- `dataset check`: 0 errors, 0 warnings, 0 info over 28 checks, 3 accepted warnings ignored. Still nothing built;
  saving a container of this width remains blocked on the read, which is the open cross-dataset item.

## 2026-11-27, maize_nam_flowering_time removed: back to 2nd Tier on the curator's decision (nothing was built)

- Andrej, 2026-11-27: "the dataset is not worth a slot; back to 2nd Tier." The folder added on 2026-11-26 leaves
  the working copy and the record goes to `TBD -> 2nd Tier` at priority 1. No container was ever built, so nothing
  downstream changes.
- The reason is worth, not validity. The full review panel of 2026-11-27 found no leak, no copy across a split, no
  artefact in the target and no feature from after the prediction point, and the reading that the task has no
  signal across its groups was refuted the same day. What decided it: the honest unit is 25 crosses rather than
  4,699 lines, the pooled headroom over a constant is about 2%, 1,106 correlated markers carry some 40 to 80
  effective components, and the task is a narrow genomic-prediction problem rather than a heterogeneous tabular
  one.
- Where the work lives now. The definition that passed `dataset check` with 0 errors and 0 warnings is in this
  log's history, at the commit that added it and the two that corrected it. Every measurement the panel made is in
  `curation/records/maize_nam_flowering_time.md`, whose review keeps all five issues with their resolutions and
  the panel block. `genomic_prediction_maize_flowering_time` still names this record as its better data, so a
  later round finds it.
- Two findings outlive the dataset and are in this directory's `REVIEW.md` as cross-dataset items: whether the
  no-signal rule should require a properly specified model before it fires, since on this dataset it fired on an
  under-regularised ridge and every model chosen for the problem beat the baseline; and whether the blind
  reviewer's clean room should carry the task's metric, since without it that reviewer judged on a pooled score
  and reached the opposite verdict from the one the declared metric supports.

## 2026-11-27, maize_nam_flowering_time: the review panel, and a dozen corrections to its notes (nothing built)

- A full panel ran on the definition as committed: claim auditor, column auditor, split auditor, domain
  practitioner, blind reviewer, task gamer and precedent checker. It found no leak, no copy across a split, no
  artefact in the target and no feature unavailable at the prediction point. What it did find was a dozen
  statements in the notes that the data contradicts, all now corrected.
- The three that matter most. The features are not SNP calls: every marker is coded relative to B73, so a 2 names
  a different founder's segment in each family, which is why the between-family part of the target is unreachable
  by any model here. The genotype table does carry the line id, as its first column, so the "positional join" the
  screening treated as a risk never existed and the definition now reads the id and checks it against the line
  table. And 7.71% of marker cells are not a call rather than the 1.44% the notes said: the value 1 is another
  6.27%, and it is the source's posterior across a recombination breakpoint, not heterozygosity, since every run
  of 0.5 is flanked by a 0 and a 1, every run of 1.5 by a 1 and a 2, and 79.6% of the runs of 1 by a 0 and a 2.
- The rest. "Ridge" meant an undisclosed alpha of 1,000, where the probe log in the same folder prints 0.165 for
  the untuned one, and the penalty is now named wherever the number appears; the LightGBM figures are re-measured
  over all 60 splits (0.265 per family, 0.245 pooled); the grouped split's cost is given on the declared metric
  (0.024 to 0.036) beside the pooled one (0.370 over 60 splits, where the quoted 0.186 came from three folds);
  the few-groups acceptance carries the spread over the 25 families (SD 0.150, SE 0.030, positive in 24) and a
  within-family permutation null at 53 SDs; `context="all_rows"` is recorded as worth nothing measurable, since a
  per-family shift cannot change a within-family correlation, while centring the training families is worth
  +0.114 and needs no grant; two probe claims that asserted checks which had not run are gone; the marker-order
  evidence is restated in its decisive form, including the directional test the panel added; the fit reason loses
  the marker-density gap, since a tenth of the markers keeps 92% of the score; and `pop` 17 and 27 are named as
  the IBM population and a block of inbreds holding B73 and the founders, rather than as families.
- Two facts added that the notes did not have: the markers name a line's family on 50.3% of held-out lines against
  4.0% by chance, which is what makes the grouped split load-bearing; and the non-recurrent founder's own days to
  tassel predicts its family's mean at r = 0.965, so the pooled ranking the metric declines to score is one the
  breeder already holds.
- A correction to the panel's own framing, made the same day on the curator's challenge that a no-signal reading
  should be tested with a better model. It should, and it was: over 21 of the shipped splits a ridge whose penalty
  is chosen by inner cross-validation scores a pooled R^2 of +0.044 on unseen families (positive on 20 of 21
  folds), a shrunk LightGBM +0.056, a random forest +0.047, and a ridge on markers centred inside each family
  +0.057, positive on 21 of 21 and the best model found on the declared metric too, at 0.424. The -0.84 to -0.136
  figures came from an under-regularised ridge and the group probe's defaults, and the series climbs toward zero as
  the penalty rises, so the rule's trigger is not met and there is no Must to answer. The field's own GBLUP was
  attempted and the implementation was mis-scaled, so it is not reported. What remains unreachable is only the
  unseen cross's mean, which is the reason for the per-family metric rather than a defect.
- The record's review now carries five issues. Two are new: whether the headroom is worth a benchmark slot
  (the one piece of the panel that argues against shipping, from the blind reviewer, reached without the
  declared metric in its kit); and whether the benchmark must enforce the per-split refit, since the kit
  ships every label and a model fitted once on all rows scores a perfect 1.0 against an honest ceiling of 0.421.
- `dataset check`: 0 errors, 0 warnings, 1 info over 28 checks; README regenerated. Nothing built.

## 2026-11-26, deafness and pheochromocytoma review decisions (no container built)

- deafness_gene_carrier_hearing_loss (Andrej, review issue 3 c): the 53 carriers that open the discovery file, none
  with p.V27I, p.E114G or p.I203T recorded, are dropped in `_clean` (asserted as the whole carrier run at the file's
  start); marker `Class-dependent Recording`. 1,725 people, 78.5% patients. Issue 6 A: the variant alias sets are
  listed in curation_comments, not merged. Counts, notes and README updated.
- pheochromocytoma_paraganglioma_metastasis (issue 3 A): every patient kept; use case, row, known and the
  prediction-point note reworded to presentation with a first or a recurrent tumour; the probable double entry (raw
  IDs 468 and 475) named in a note. selection.md gains SEL-7 cases rows for this keep and the amyloidosis retirement.

## 2026-11-26, wild_type_attr_cardiac_amyloidosis retired (no container built)

- Removed from the working copy (Andrej, review issue 3 d): an undated past diagnosis, as stroke_prediction. Each
  patient's ICD-10 codes are an unordered set over the whole claims history, so no history can be cut before the
  amyloidosis code; without the work-up and disease-course flags 0.79 ROC AUC remains with no proven timing. The
  record keeps its review; marker `No Good Target / Scientific Discovery`. split_tree.md drops it from the examples of
  L-PLACE.random.

## 2026-11-26, notes on three definitions of the BeyondArena set after a second reading (no container built)

The curator's decisions on a second reading of `climate_model_weather_forecasting_1m`, `delivery_eta_1m` and
`home_credit_default_stability_1m` against their source files. No row, column, split or metric changes, so the
containers are untouched; each definition gains what the data showed.

- `climate_model_weather_forecasting_1m`: `task_summary.row` says a row is one forecast, not one measurement, and
  names the 1,948 stations the data hold in place of 1,864, a count left over from the superseded build. A
  `Repeated measurements:` bullet gives the structure: 95.7% of rows share a station and a measurement time,
  5,141,583 measurements behind 16,951,828 rows, one target value in all but 63 of the 4,412,203 repeated groups,
  98,285 / 94,935 / 90,882 measurements in the scored windows, no measurement spanning a train side and a window,
  and the inner folds cut by the time column.
- `delivery_eta_1m`: the quantile-transform bullet names the fit set, TabReD's own training period (the orders
  before 11 December 2023), measured from the marginals, with what it means per window; the sentence that waited for
  the TabReD authors is gone.
- `home_credit_default_stability_1m`: the no-gap reason no longer argues from the labels looking final. It gives the
  undocumented observation span, the one-year horizon of the bureau score `riskassesment_302T` that 21 months of
  applications cannot hold as a gap, the labels being final at release, and what the newest labels add at equal
  training size (0.8251, 0.7947, 0.7814 against 0.8214, 0.7856, 0.7433). A `Repeat applicants:` bullet gives the
  recovered client key, the 29,764 of 566,701 keyed applications it matches, the 3.2% to 4.5% per window, the label
  evidence and the verdict that the temporal split already treats it.
- `dataset check` passed for `climate_model_weather_forecasting_1m` (0 errors, 0 warnings, duplicate checks skipped
  over the cell budget) and `delivery_eta_1m` (0 errors, 0 warnings, the accepted
  `splits_feature_missing_in_test`), and regenerated both READMEs, which until now described the builds of
  2026-10-06: the pages now carry the current windows, the gap and the frame (16,807,722 rows for the weather set,
  whose station column reads 1,948). Both builds stay stale, as no container was built.
- `home_credit_default_stability_1m` could not be checked: its `read_tables` helper calls
  `pl.scan_parquet(..., rechunk=True)`, an argument polars removed in 2.0, and every environment here runs polars
  2.x. The failure is in code this entry does not touch (its edits are comment text), and it reproduces on the
  unmodified definition, so the loader needs a polars 2 migration of its own before the dataset can be rebuilt.

## 2026-11-26 (late), loose ends of the better-data work

- ready_biodegradability_huang_zhang and aquatic_toxicity_lunghini_consensus: the notes name qsar_biodeg and
  qsar_fish_toxicity as retired `Duplicate`s of these sets, not as siblings with an open decision.
- nhanes_dxa_body_fat: `task_time_on_few_unique` accepted (eight survey cycles, the release's only time key).
  Check 0 errors, 0 warnings.
- sdss_dr17_star_galaxy_quasar: the DESI consistency question is closed as not pursued (record only).
- seismic_bumps, lung_adenocarcinoma_metastasis: their metric precedent lists note heart_disease's move to log loss.

## 2026-11-26 (late), polish retired, fiat kept

- polish_companies_bankruptcy retired (`No (Retired)`, `Class-dependent Recording`, `Selection Bias`; issue 4, B):
  replaced by `american_companies_bankruptcy` (one extraction for both classes, a dated split); the 27-ratio rebuild
  of the same day left the record formats told apart at 0.81 to 0.84 within a class. Issue 7 (B, forced from
  temporal) recorded, moot. Folder removed, `v2_path` cleared.
- fiat_500 kept and ships next to `craigslist_used_vehicles_f150` (issue 7, A; issue 4 closes with it); record only.

## 2026-11-26 (evening), retirements for better data, and fiat and polish decisions

Retired (verdict dont), folders removed, `v2_path` cleared:
- body_density_prediction (`No (Retired)`, no new marker): replaced by `nhanes_dxa_body_fat` (38,708 people with a
  measured DXA scan against 252 men of 1985; the target is DXA percent fat instead of density by underwater weighing).
- qsar_biodeg (`No (Retired)`, `Duplicate`): `ready_biodegradability_huang_zhang` holds 1,011 of its 1,055 chemicals and
  gives 976 the same class, with 5.8 times the chemistry.
- qsar_fish_toxicity (`No (Retired)`, `Duplicate`): `aquatic_toxicity_lunghini_consensus` holds 808 of its 908
  compounds at the same values and adds 1,392 more.
- sdss_17 (`No (Retired)`, `Duplicate`): a 100,000-row cut of the DR17 query `sdss_dr17_star_galaxy_quasar_1m` builds
  in full.
- mic (`No (Retired)`, `Class-dependent Recording`): blank fields follow the outcome through how the file was filed
  (blanks alone 0.78 ROC AUC on death); `gusto_i_mi_mortality` ships in its place (its issue 2, B).
- online_shoppers_purchasing_intention_dataset (`No (Retired)`, `Class-dependent Recording`, `Not Representative`):
  page values credited by the buyers' own purchases in February-May, and rows that sum up the finished visit;
  replaced by `ga_merchandise_store_sessions`.
- website_phishing (`No (Retired)`, `Data Quality Issue`, `Selection Bias`): `phreshphish_phishing_pages` carries the
  phishing task.
- web_page_phishing_detection (`No`, `Selection Bias`, `Class-dependent Recording`): removed before shipping.

Changed:
- fiat_500: one row per car on trim, engine power, age and mileage (1,420 rows); the 56,779 km mileage kept as
  recorded; the split is random grouped by car (`car_id`, 1,406 cars), leaf `L-FILL.unit`. Check 0 errors, 0 warnings.
- polish_companies_bankruptcy: the bankrupt and operating companies came from separate extraction runs whose
  conventions models recognised (10 label-free run flags alone ROC AUC 0.964); 27 ratios are rebuilt from one set of
  amounts per statement by one label-free rule, the other 37 dropped, values rounded to 4 significant digits; ROC AUC
  0.797 / 0.811 (LightGBM / logistic regression). `Class-dependent Recording` added. Check 0 errors, 0 warnings.
- phreshphish_phishing_pages and gusto_i_mi_mortality: verdict ship, nothing open.

## 2026-11-26 (evening), PhreshPhish metric and the new-metric rule

- phreshphish_phishing_pages: the metric is `average_precision_at_base_rate` with `base_rate` 0.01, new in the metric
  library (average precision with the benign pages weighted so that phishing pages are 1% of each window), a stand-in
  for the source's average precision on test subsets at fixed phishing rates of 0.05% to 5%, replacing the fallback
  ROC AUC (issue 1, c). Untuned LightGBM scores 0.782 / 0.662 / 0.794, newest window first. The split is checked;
  nothing open. Check 0 errors, 0 warnings, 4 accepted.
- Rules: a metric that scores something no metric of the library scores counts for it, and its work counts against no
  option (MET-10); a stand-in is the closest metric computable on our data, implemented or not (MET-11); an option's
  work is an effort note, never a con, in review options tables (cross-dataset item, adopted).

## 2026-11-26 (afternoon), curator's third round of marks on the better-data datasets

- phreshphish_phishing_pages: the page's HTML `<title>` ships as a text column (`title`), read the same way from both
  classes in the definition's own pass over the HTML, with no brand list (issue 3, e); missing for 2.4% of benign and
  4.0% of phishing pages. Untuned LightGBM's partial ROC AUC up to a 1% false-positive rate rises from 0.832 / 0.798 /
  0.843 to 0.848 / 0.799 / 0.858. The metric (issue 1) stays open with a recommendation. Check 0 errors, 0 warnings.
- nhanes_dxa_body_fat: the four one-cycle windows kept after the stationary-relation test (issue 5, a);
  `splits_comment` notes it (flat on the three newest cycles, not flat across the 2011 scanner change). The split is
  checked and nothing is open. Check 0 errors, 1 warning.
- craigslist_used_vehicles_f150: the declared metric (rmsle) and split (five scrape windows) checked; record only.

## 2026-11-26 (later), curator's second round of marks on the better-data datasets

- craigslist_used_vehicles_f150: no test truck in training any more: a truck relisted in a later scrape, linked by
  VIN or by title, model year and mileage, keeps only its copies from its last test scrape on (7,843 rows dropped,
  97,291 left; issue 2, c). The advert's title from the url ships as text (`advert_title`) with every number of
  1,000 or more that is no model year and every "<n>k" removed, asserted in `_clean` (issue 1, b). The five one-scrape
  windows are signed off unchanged (H), training on 52.0% to 87.7%. Untuned LightGBM RMSLE 0.302 against 0.314.
  Check 0 errors, 0 warnings.
- nhanes_dxa_body_fat: metric checked, verdict ship; the stationary-relation test reads flat on the three newest
  cycles and not flat across the 2011 scanner change, so the four temporal windows stay; whether to note it in the
  splits comment is open (issue 5).
- phreshphish_phishing_pages: issue 3 answered: the hand brand list's gain is one campaign of the test windows
  (Robinhood); lists fixed before the windows add little; the page title as a text column encoded on each training
  side is recommended. Issue 1 records the curator's note on new metrics. Both open.
- aquatic_toxicity_lunghini_consensus and ga_merchandise_store_sessions: split (and metric) checked, verdict ship.
- REVIEW.md: a cross-dataset item on counting a new metric as a gain for the collection (rule wording).

## 2026-11-26, curator's marks on the better-data datasets

- nhanes_dxa_body_fat: the sagittal abdominal diameter dropped again (issue 4, B, superseding issue 2's d): every
  2017-2018 test row lacks it, and there it worsened LightGBM's RMSE (3.405 against 3.350); back to the eleven
  measures every cycle shares, `splits_feature_missing_in_test` no longer accepted. Check 0 errors, 1 warning.
- phreshphish_phishing_pages: horizon signed off (three four-week windows, one-day gap) and the canonical URL kept as
  a text input (issue 2); `splits_below_target`, `task_label_time_gap`, `dataset_pure_feature_value` and
  `dataset_identifier_column` accepted. The metric (issue 1) and a brand feature (issue 3) are answered with
  measurements and stay open. Check 0 errors, 0 warnings.
- craigslist_used_vehicles_f150: the earlier-scrapes split kept (issue 3, a); `task_summary` names the use case as
  ours (a price guide refit once per scrape) and `splits_comment` records what the same-scrape design would score.
  The title (issue 1) and the relisted trucks (issue 2) are answered and stay open. Check 0 errors.
- aquatic_toxicity_lunghini_consensus: `rmse` recorded as the source's criterion (issue 2, b); no row or score
  changes. Check 0 errors, 0 warnings.
- Record-only: ga_merchandise_store_sessions keeps eight windows (issue 2, b); fiat_500's time basis settled as
  `RetrospectiveFillIn` (issue 6, B, already declared); thyroid_discordant_archive kept as the better data (issue 2,
  A) and shipped; gusto_i_mi_mortality, sdss_dr17_star_galaxy_quasar and ready_biodegradability_huang_zhang have
  their split (and metric) checked and verdict ship.

## 2026-11-26, maize_nam_flowering_time added: flowering time of the maize NAM population (no container built)

- New folder. The maize Nested Association Mapping population as its own project released it for Buckler et al.
  2009: 4,699 recombinant inbred lines of 25 families, each a cross of B73 with one other founder, 1,106 imputed
  linkage-map markers, and days to anthesis as the published line value across eight environments, 66.02 to 91.23
  days (mean 77.16, SD 3.68). Grouped 20x3 splits holding out whole families (60 splits, 8 or 9 families and
  1,442 to 1,729 lines per test fold), leaf `L-EXP.kind`, `UnseenGroup`. The metric is `mean_group_pearsonr` on the family from context under
  the per-group rule adopted earlier today: 69.3% of the target's variance lies between the 25 families, and a
  predictor given each test family's true mean scores a pooled r of 0.793 against ridge's 0.209 and an untuned
  LightGBM's 0.231, while scoring exactly 0 within a family. Per family the same two score 0.351 (SE 0.005,
  positive on 60 of 60 splits) and 0.258.
- Two facts were measured rather than assumed, and both are asserted in `_clean`. The genotype table's marker
  columns are unnamed (`i0` to `i1105`); the released marker list's fourth column is the global index, a
  permutation, and sorting on it gives linkage order, which the data confirms, since adjacent columns correlate at
  a median |r| of 0.980 within a chromosome and 0.014 across the nine chromosome boundaries, against 0.035 under a
  random reordering. The markers therefore ship under the source's own names with chromosome and map position. The
  genotype table also carries no line identifier; within a family its rows are an in-order subsequence of the line
  table's and hold its exact values, so a greedy in-order match names all 4,699, with 4,678 of the values already
  unique inside their family. The id is recovered, checked and then dropped as an identifier.
- What leaves and what is left out: days to silk and the anthesis-silking interval sit in the same three columns,
  measured on the same plants within days of the target, so both go (LEAK-10). The archive's four per-plot tables
  are not read, since the source publishes the line value itself. The line table holds 5,463 lines over 27
  families against the genotype table's 4,699 over 25: families 17 and 27 have no genotype row at all, and within
  the others 126 to 196 of each family's 190 to 200 lines are genotyped.
- The calls are the source's imputation and cannot be checked from the release: no cell is missing and 1.44% carry
  an intermediate dosage where that imputation is uncertain. No two lines share a marker profile.
- Probes, all clean: no test row has an exact feature copy in training over 60 splits, the 1-NN R^2 is -0.756 for
  the closest tenth and -1.009 over all, the best single marker is worth 0.050 on the declared metric against a
  random forest's 0.303, a random forest beats the dummy on 100% of the splits by +0.3026 (SE 0.0087), no column
  is flagged by the dtype probe, and the generated-data probe finds identity at 5.0% against 5.0% shuffled.
- The group probe, run after the rest over nine of the sixty splits (three of the twenty repeats): an untuned
  LightGBM scores a pooled R^2 of 0.233 on folds of random lines and 0.047 on folds of whole families, a gap of 0.186, and the learnability figures across
  unseen families are negative for every model tried (ridge -0.500, random forest -0.028, LightGBM -0.025, 5-NN
  -0.222). That is the between-family component, not an absence of signal: 69.3% of the variance sits between the
  families, no model predicts an unseen cross's mean from markers alone, and the declared metric does not ask it
  to, while ridge scores 0.351 per family over all 60 splits and a random forest 0.303 over the 30 the task probe
  runs. The split comment now says so, because a reader who scores this
  dataset with a pooled R^2 would conclude the task is unlearnable.
- A correction made the same day, before the review panel: the first version of this entry, the split comment and
  the review said the dataset ships 3 repeats of 3 folds and quoted every model figure as measured on those nine
  splits. It ships 20 repeats of 3 folds, 60 splits; the figures were measured on a split set built by hand with
  the recommended dimensions rather than on the definition's own. Re-measured on the shipped splits the numbers
  move little (ridge per family 0.348 to 0.351, LightGBM 0.256 to 0.258, the oracle's pooled r 0.814 to 0.793),
  so nothing it argued changes, but every count and figure now names the splits it was measured on.
- `accepted_check_warnings` carries `groups_test_groups_few` with that evidence: 25 families is few, and it is
  inherent to the split the use case asks for.
- `dataset check`: 0 errors, 0 warnings, 1 info over 28 checks; README generated. Nothing built. The record's
  review carries three issues for the curator (the genotype to ship on, which flowering trait, and whether the
  breeder's cross is new), and the review panel has not run.

## 2026-11-26, astrazeneca_chembl_logd74: every measured number re-run under one recipe (text only, nothing built)

The notes quoted figures from three different measurements, two of them taken before the five merged compound
pairs were dropped, and a reader could not tell which recipe produced which. One run on the shipped 4,190
compounds and the shipped nine folds now produces all of them, and the recipe is written into the notes: an
untuned LightGBM at its defaults on the recommended encoding of the SMILES column, the training mean of the same
fold and a 1-NN over Morgan fingerprints (radius 2, 2,048 bits) as the baselines, a close analog at Tanimoto 0.7,
and R^2 against that training mean.

Three claims changed. The assay's noise floor keeps its value and gains its estimator: a single measurement's SD
from duplicate pairs is the SD of their differences over root two, which is what AstraZeneca's published 0.07 to
0.10 reports, and that is 0.106 over the 47 stereocentre-inverted pairs the shipped compounds hold with the one
1.55 pair excluded that the stereoisomer decision argues is a label error (0.191 with it); the notes had 0.11
from 43 pairs and did not state the exclusion. MolLogP is no longer called the task's strongest single feature,
because alone it loses to the training mean on all nine folds (R^2 -0.165); the multi-fragment bullet keeps the
point it needed, that the descriptor is computed on the substance rather than the compound. The fold figures and
the split counts are restated on the shipped data, where the split bullet still carried the pre-drop 2,413
scaffold groups over 4,195 compounds against the 2,411 over 4,190 that ship: RMSE 0.711, MAE 0.542, R^2 0.650
against a training mean of 1.202, 1-NN 1.243, close analogs 22.7% against 45.9% over random draws, RMSE 0.747
without a close analog against 0.570 with one.

`dataset check` passes with 0 errors and 0 warnings over 28 checks, and README.md is regenerated. No container was
saved and no field, split or metric changed.

## 2026-11-26, genomic_prediction_soy_yield: the metric overrule recorded, the metric and the split signed off, verdict ship (text only, nothing built)

- `genomic_prediction_soy_yield`, the metric overrule (issue 6, change to C: record the exception and amend the rule
  in the same change). The rule was amended earlier the same day, under the cross-dataset decision covering the
  three datasets of this shape, so the record carries the application of the new per-group rule rather than a
  standing exception: a standing exception would file a departure from a rule we now follow, and the rule already
  lists this dataset among its cases as applied. The overrule itself is recorded in the open, because the source
  does name a metric: Azodi et al. 2019's Pearson's r pooled over the held-out lines, "the standard metric for GP
  performance", is the overruled original, and the measurements that carry it are the ones the rule asks to be
  reported — on the values that ship, 55.7% of the line-value variance lies between the 39 families, a family-mean
  oracle scores a pooled r of 0.69 (RMSE 234 kg/ha) against ridge's 0.23 (360) and exactly 0 within a family, and
  the non-recurrent parent's own trial yield predicts its family's mean at r 0.94 over the 38 families, so the
  family ranking costs the breeder nothing. The rule's cases row is brought to those figures, where it had the ones
  measured before the 19th environment went in (54.3%, 0.683, 0.236 and 0.937). `dataset.py` is untouched: the
  declared metric stays `mean_group_pearsonr` on the family, from context, and its reason already names the original
  and reports both measurements.
- `genomic_prediction_soy_yield`, the sign-off. The declared metric and the declared split are checked as they
  stand and the verdict is ship: every issue is resolved, no record field disagrees with the definition and nothing
  is parked. The record carries the two sign-off lines (the metric; the split, grouped on `family` over the 39
  biparental crosses, 20x3 folds, `UnseenGroup`, leaf L-EXP.kind) and the verdict. Nothing built, and no
  `dataset check` was run, since no definition changed.
- `genomic_prediction_soy_yield`, corrected wording in the review (no decision). The dependency passage shared by
  issues 5 and 6 had made the metric what keeps the blank marker cells harmless and called a restored pooled metric
  a question about what was recorded. It now separates the three: the blanks are no leak, since the pattern names
  the cross and a breeder facing a new cross knows its parents (inference, for a cross not yet genotyped); the
  split is what keeps a genuine leak out, because under a random split the missingness points a test line at its
  own siblings in training; and the metric keeps out a score paid for a family ranking the breeder already holds,
  so restoring a pooled metric would reopen a question of task validity, the footing the blind reviewer's exclusion
  vote was measured on. The measurement tables, the options, the recommendations and the issue numbers are
  unchanged.

## 2026-11-26, astrazeneca_chembl_logd74: the five "twice-measured" compounds are merged pairs and are dropped (4,195 -> 4,190; nothing built)

- `astrazeneca_chembl_logd74`, the rows. The five ChEMBL ids that carry two activities each are not one compound
  measured twice. In CHEMBL_20 each was two separately registered compounds, a stereo-defined form and an undefined
  or differently defined one, with its own measured value: clemastine defined (3.48) and undefined (3.04,
  CHEMBL315157), quinine (2.16, CHEMBL97) and quinidine (2.26, CHEMBL522505), the nomifensine racemate (2.08) and
  one enantiomer (2.11, CHEMBL51697), timolol undefined (-0.35, CHEMBL173706) and (S) (-0.22), atropine fully
  undefined (-0.09, CHEMBL9751) and its tropane-defined form (-0.66). MoleculeNet's copy of that release still
  carries both members of every pair, under the two ids and with the two structures, and holds 4,200 rows with
  4,200 distinct ids and 4,200 distinct structures, which is how the pairing was read: for each merged id the
  partner is the member of its 2D structure group that no longer carries an activity of its own, and every pairing
  is confirmed by an exact value match. ChEMBL has merged each pair onto one id and one structure since, so the
  download no longer says which value belongs to which compound.
- `astrazeneca_chembl_logd74`, what the change moves. All ten activities are dropped (`MERGED_IDS`, asserted in
  `_clean`), so the set is 4,190 compounds instead of 4,195. The averaging decided earlier is withdrawn: it built a
  row for a compound that was never measured and gave quinine quinidine's value, and it contradicted the
  stereoisomer decision, which keeps stereo variants as distinct compounds. The merge did not take in every
  stereoisomer, so nomifensine's other enantiomer (CHEMBL400964) and a third cinchona alkaloid (CHEMBL1294) keep
  their own row. The split is unchanged in kind: 2,411 scaffold groups instead of 2,413, the largest still the bare
  benzene ring at 76 compounds (1.8%), 1,863 groups of one, five compounds without a ring. The stereo groups are 77
  over 168 compounds (from 79 over 172), and all 4,190 InChIKeys are distinct. The metric stays `mae` and loses
  from its reason the clause about "the assay's own repeats", a spread that is stereochemistry between two
  compounds rather than assay repeatability. `_clean` also names `standard_type` and `parent_molecule_chembl_id` in
  `drop_columns`, which the removed groupby had dropped implicitly, and resets the index, which the splits require.
- `astrazeneca_chembl_logd74`, left open (issue 7). Three numbers in the notes do not reproduce or predate the
  drop: the noise floor of about 0.11 from "43 enantiomer pairs" (31 pairs and SD 0.211 on the shipped data, about
  0.12 only if the 1.55 label-error pair is excluded), MolLogP's R^2 of 0.134 (-0.167 against the training mean),
  and every fold figure, which re-measures in the same range but not on the same values (RMSE 0.698 -> 0.710, MAE
  0.528 -> 0.542). None is read outside the notes and none changes a decision.
- `dataset check`: 0 errors, 0 warnings, 28 checks; README regenerated. Not built.

## 2026-11-26, genomic_prediction_soy_yield: the Purdue trial's IN_2014 joins the correction, with three more review decisions (every target value changes; nothing built)

- `genomic_prediction_soy_yield`, the data (issue 4). The definition now reads the package's third release object,
  the Purdue trial `soyin`, and takes its IN_2014 as a 19th environment: 5,549 line yields converted from bu/ac at
  67.25 kg/ha, the bushel-per-acre constant, which the plots the two releases share confirm (5,199 matched IN_2013
  yields, median ratio 67.250, least-squares slope through the origin 67.249, r 0.9916). It goes in because all six
  of the common checks stand in every one of its 160 blocks (629 check plots, 3 to 16 a block), so the environment
  effect and the field-block effect are built there exactly as for the other 18 and no line plot sits where the
  checks of the adjustment were not grown. IN_2015 stays out on data quality: 1,680 yields over 840 lines and not
  one check plot, so neither correction can be built there. IN_2013 stays out as the plots the quality-assured table
  already holds, and after the change the line table repeats no (environment, line) pair it did not repeat before
  (572, every one inside the quality-assured release). `gen.in` stays unread, MaCH-imputed and recovering no line:
  of IN_2014's 5,549 strains the 416 the shipped frame does not already hold have no `gen.qa` row either, so the
  frame keeps its 5,143 rows and 4,312 markers.
  `RAW_FILES`, `_load_raw` and the download instructions gain the two Purdue phenotype tables with their checksums.
- `genomic_prediction_soy_yield`, what the change moves. Every target value is measured again on more of the
  source's own plots: 62,478 line plots over 19 environments, 1,867 blocks and 7,923 common-check plots, against
  56,929 over 18, 1,707 and 7,294; 12 plots a line against 11; 46 check strains with 40 family founders among them
  against 45 and 39. The line values run 2,101 to 4,603 kg/ha (mean 3,582, SD 352, 235 within a family) against
  2,029 to 4,584 (3,578, 354, 237) and agree with them at pooled r 0.9862 (Spearman 0.9828), within-family 0.9696
  (lowest family 0.938), difference SD 59 kg/ha and 56 within a family. The environment effects span 2,979 kg/ha
  against 2,972, the shrunken block effects have SD 317 against 318, the entry-mean heritability rises to 0.797
  from 0.789 (0.822 published), and the between-family share of the variance to 55.7% from 55.3%. On the 60 shipped
  splits the declared metric moves by at most 0.007 — ridge 0.2167 to 0.2180, GBLUP 0.2253 to 0.2259, untuned
  LightGBM 0.2045 to 0.1996, ridge on family-centred markers 0.2971 to 0.2961 — where a fold moves it by 0.02 to
  0.03, so the change settles no decision and overturns none. The record's `collection_period` becomes 2011-2014,
  and the scope, row and time-basis sentences 19 environments; both decision tables, the notes and the accepted
  few-groups text carry the re-measured figures, and the model scores that were not re-run are labelled as
  predating the change. `dataset check`: 0 errors, 0 warnings, 1 info over 28 checks. Nothing built.
- `genomic_prediction_soy_yield`, the blank marker cells (issue 5, change to B). The cells stay blank and the
  justification is replaced in the `_clean` comment, the missing-calls note and the missing-share decision. A
  marker is blank exactly where the cross does not segregate, so the donor parent carries the common parent's
  allele and the design determines the value — the breeder does know it — and it is kept blank because the shared
  allele cannot be read from the shipped matrix: the common parent has no genotype row, and all 500 markers that
  segregate in two or more families carry both homozygotes in every such family. A fill would be our inference
  rather than the source's call, and it buys nothing: within a family the indicators score -0.028 against the
  calls' +0.213, and a family-mean fill moves the declared metric by +0.0009. The refuted sentence ("imputing would
  invent the call a breeder does not have either") is gone, and the note now says that a breeder meeting the same
  pattern in a new cross is inference rather than measurement. No data changes.
- `genomic_prediction_soy_yield`, the public companion file (issue 7, change to B). A new note under the version
  bullet records the exposure with its measured size: the linked CC0 deposit carries a second, independently
  derived yield for these lines, 4,230 of our 4,312 markers are shared so a participant matches a published line by
  genotype alone for 91.9% of test rows, its values correlate 0.63 row-wise and 0.30 within a family with ours, a
  blend with the best honest model lifts the declared metric from 0.30848 to 0.399, and a join on the published
  line ids reaches about 0.9 within a family against the honest 0.308. The note says plainly that no remedy removes
  it — the markers are the features and the line identifiers are in the public file too — and that it is recorded
  so a reader knows the bound: honest models still rank honestly, while a leaderboard open to the web can be topped
  by a lookup.
- `genomic_prediction_soy_yield`, the computed line value (issue 8, as implemented). The target stays and the
  departure from keeping the source's rows is written down as an exception in the record's comments and the
  definition's notes, updated for IN_2014: 62,478 plot yields over 19 environments, 1,867 blocks, the 40 family
  founders left out of the check set, an environment span of 2,979 kg/ha and a block SD of 317 against a line SD of
  352, values 2,101 to 4,603 kg/ha at an entry-mean heritability of 0.797, agreeing with a plain mean of a line's
  raw plots at r 0.945 pooled and 0.904 within a family. The rule's own Cases table is untouched by this change and
  still needs the row.

## 2026-11-26, genomic_prediction_soy_yield and the cross-dataset items: the metric carries the blank marker cells, and the marker scope (text only, nothing built)

- `genomic_prediction_soy_yield`, the review. Issue 6, the metric exception, gains a `Depends on:` passage that
  writes down what the panel measured but never stated as a coupling: the blank marker calls name the cross exactly
  (clustering on the missing-value mask alone recovers the 39 families at adjusted Rand 1.0000, and all 4,185
  distinct patterns over the 5,143 lines lie inside one family), pooled that mask is worth R^2 +0.163 against the
  genotype values' +0.002 and predicts a held-out family's mean at r 0.665 against 0.346 from the mean genotype,
  while within a family it scores r -0.028 against the calls' +0.213 and a family-mean fill moves the declared
  metric by +0.0009. So the declared per-family metric is what keeps issue 5 a question about what the notes claim
  rather than about what was recorded, and restoring the source's pooled metric reopens issue 5 and the blind
  reviewer's exclusion vote, both measured on that pooled footing. Issue 5 gets the one-line pointer back. No
  option, recommendation or issue number changes, and nothing in the data, the definition or the splits.
- The cross-dataset file. A new item at the end of the TabBench-Bio section asks whether the
  `Class-dependent Recording` marker should widen from classes to a grouping that carries the target: the rule on
  gaps filled from neighbouring rows already describes the shape ("the missing values then mark a class"), but
  marker and rules are written about classes, so the soy case cannot be stated and is re-derived each time. It
  names the two neighbouring cases that mark the edges of the test, `gse40279_methylation_age` (a feature that was
  an exact coarsening of the group key, dropped) and `gse147221_schizophrenia_methylation` (cases as EDTA whole
  blood, controls as blood-donor buffy coat, with no metric choice that defuses it), and offers leaving the marker
  as it is, widening its wording with the test that decides it, or a second marker for the grouped case; the
  recommendation is to widen. The 13 records that carry the marker today are all classification tasks, so no
  marked dataset changes under any option. No rule file is touched.

## 2026-11-26, astrazeneca_chembl_logd74 and genomic_prediction_soy_yield: the logD metric and the soy few-groups warning (Andrej's review decisions, no container built)

- `astrazeneca_chembl_logd74`, the metric. The declared metric becomes `mae` in log units with the origin `context`,
  in place of the regression fallback (which happened to be `rmse`). The deposit defines no metric, and the two
  benchmarks that made a task of it declare different ones; the one taken is TDC's, the definer whose task design
  this definition follows (the Bemis-Murcko scaffold hold-out and one prediction per compound), while MoleculeNet's
  RMSE is paired with the random split over its own reprocessed copy, both rejected here. The reason names both
  definers, says why the tie breaks that way, and keeps the measurement: over eight candidate models the ranking is
  identical under MAE, RMSE, median absolute error, the share within 0.5 and within 1.0 log, Spearman and a 3-band
  accuracy (per-fold Kendall tau 1.00 on 7 of the 9 folds, 0.929 on the other two), and an L1-trained LightGBM does
  not win on MAE either (0.552 against 0.528). `dataset check` ends at 0 errors, 0 warnings and 0 info over 28
  checks, and the README is regenerated on the new metric. The errors in log units elsewhere in the notes were
  measured as RMSEs over the nine shipped folds and are labelled as such; the one bound stated in the metric's own
  units, the six multi-fragment rows, now reads about 0.0014 on the declared MAE per fold.
- `astrazeneca_chembl_logd74`, the averaging. The five compounds the assay measured twice keep shipping as one row
  each, holding the mean, and the departure from the rule that keeps the source's rows is now written down: an
  exception line in the record and in the notes, and an exception row in the splits rules' Cases table. The three
  facts that set it apart from `superconductivity`, which weighted its repeats instead: 0.12% of the deposit against
  40% of the rows there, true protocol replicates inside one document and one assay, and no split consequence, both
  rows of a pair carrying the same structure and scaffold. Nothing in the data changes.
- `genomic_prediction_soy_yield`, the few-groups warning. `accepted_check_warnings` now carries
  `groups_test_groups_few` with its measured reason, so `dataset check` ends at 0 errors, 0 warnings and 1 info over
  28 checks (1 warning before), the warning ignored rather than raised. Every figure in the reason depends on the
  target, so all were measured again on the values the rebuild of the same day ships, over the 60 shipped splits:
  39 families, 13 per test fold, 1,642 to 1,776 lines scored per fold; GBLUP, ridge, random forest and LightGBM each
  beat the dummy on 60 of 60 folds; per-family r has SD 0.09 to 0.10, a standard error of 0.015 to 0.017 against a
  mean of 0.18 to 0.23, 12 to 16 standard errors from zero; 38 of the 39 families score positive under ridge and all
  39 under the other three; and a null that shuffles the labels inside each test family (500 runs, each scored over
  the 60 folds) gives mean +0.0001, SD 0.0031, max 0.0089, with the measured score 68 null SDs above it at the
  p = 0.002 floor of 500 runs. No data, target, split or metric change.
- The records. logD's issues 2 and 5 are resolved and its review has nothing open; soy's issue 3 is resolved, its
  issue 1 is closed as void for the superseded target and asked again as issue 8, for the construction that ships
  now, with the rebuild's measurements and an options table (keep the computed line value and record the exception,
  ship the plot rows, or ship a plain per-line mean). `gse40279_methylation_age` gets the sign-off lines for its
  declared metric and split and the ship verdict; its own check stays deferred, so its README is still stale against
  its definition.

## 2026-11-26, curation rules: the per-group metric, a measured third-party model, and a coarsening of the group key (Andrej's decisions on the cross-dataset items, no dataset changed)

- The metric rules carry a new rule, MET-18, beside the two it narrows (a competition's and a paper's metric): when
  the scored rows fall into groups the actor does not choose between, and a predictor that knows nothing but each
  group's mean beats the models under a pooled score, the metric is declared per group and the pooled score is named
  as the original from context, whether or not it is the source's. The declaration reports the between-group share of
  the target's variance and what the group-mean predictor scores against the models. Its Cases rows are the three
  datasets that took this call: protein_model_quality_rf_pcp and huesken_sirna_efficacy, whose rows move from
  exceptions to the paper-metric rule to applications of the new one, and genomic_prediction_soy_yield (54.3% between
  families, a family-mean oracle at pooled r 0.683 against ridge's 0.236 and exactly 0 within a family), the first
  case where the clause overrules a source's deliberate choice. The metric patterns table and the source-metric
  tension in the principles name the new rule.
- The evidence and provenance rules say what a third party's published model does to a decision. One fitted on this
  dataset's own rows and labels is no longer waved past as pretraining overlap: its gain is measured on our shipped
  splits against a control fitted elsewhere and declared in a `Potential leak, kept on purpose:` note, and it never
  excludes the dataset. Exclusion runs the other way only, when a model or rule fitted on other data, which never saw
  this dataset, scores better on it than the models we fit, because the task then adds nothing. The Cases row in both
  files is gse40279_methylation_age: over its 60 shipped splits the two clocks fitted on these rows gain 0.633 years
  RMSE (5.279 to 4.645) while three clocks fitted elsewhere gain 0.115 together (5.163) and the best external clock
  alone loses to the baseline (5.976), so the external route is worse and the dataset stays.
- The rule that keeps a group id out of the features gets its Cases entry: a column that is a deterministic function
  of the group key is treated as the key and left out too, the test being whether the feature varies within a group.
  The case is gse40279_methylation_age, where each of the nine assay plates holds exactly one ethnicity, so that
  column is an exact coarsening of the key and is dropped, while both sexes occur on every plate (female share 0.312
  to 0.728) and `sex` stays. The rule's own sentence is unchanged.
- Two cross-dataset items changed no file. A public derived copy of a rebuilt dataset's target gets no rule and no
  probe: the collection fits the models itself, so looking a label up on the web is not a route a scored model has.
  The wide-table item stays open and still blocks that dataset's build: the curator asked for a memory-, runtime- and
  token-efficient treatment of very wide tables rather than only raising the parquet thrift limits, and the item now
  puts that question with seven options (raising the limits, column-subset reads, a kernel path, another layout, a
  feature budget or a reduced sibling, sampled-column probes) and what each costs.

## 2026-11-26, genomic_prediction_soy_yield: the line value from the common check plots alone (Andrej's decision, no container built)

- The target. Each plot is now corrected for its environment and for its field block, both measured on the check
  plots alone, and a line's value is the mean of its own corrected plots; before, the environment effects were
  fitted over all 56,929 line plots and the field block entered as one slope on an index of all 45 check strains.
  That is model 1 of Diers et al. 2018, with the block effects shrunk by `vb / (vb + ve / n)` (0.43 to 0.92 over
  the 1,707 blocks), and it is how Lennart's build of this dataset computes the value. No line's yield enters
  another line's value any more, so the `Potential leak, kept on purpose:` note is gone.
- The checks of the correction are the six grown across the trial (IA3023, the common parent, with U06-100052,
  LD04-11056, LD04-13265, IA2094 and U09-215057): 7,294 plots that fill all 1,707 blocks. The other 39 strains of
  the check table are the families' own founder parents, 38 standing only in their own family's blocks and
  LD02-4485 fathering family 12 while serving as a general check in 18 families. Taking the founders in as well
  moves the line values by 27.8 kg/ha SD and the declared metric 0.005 up for ridge and 0.001 down for LightGBM.
- What moved: line values 2,029 to 4,584 kg/ha (mean 3,578, SD 354) against 2,099 to 4,602 (3,607, SD 353), the two
  correlating 0.9925 pooled and 0.987 within a family (lowest family 0.956, difference SD 44 kg/ha and 39 within a
  family); the entry-mean heritability 0.789 against 0.809, with 0.822 published by Diers et al.; the between-family
  share 55.3% against 54.3%; the plain mean of a line's plots now correlating 0.937. Over 3 grouped folds the
  declared metric moves from 0.207 to 0.198 (ridge by eigendecomposition) and from 0.223 to 0.229 (untuned
  LightGBM), inside a fold-to-fold spread of 0.03 to 0.06. `dataset check` is unchanged at 0 errors, 1 warning
  (`groups_test_groups_few`) and 1 info over 28 checks.
- The notes: the target, check-plot and plain-mean bullets are rewritten on the new construction, a bullet records
  what the change moved, the maturity figures are re-measured (within-family r 0.266 with an R8 line value built the
  same way; ridge 0.198 falling to 0.182 when the maturity component is taken out), and `_decisions` compares the
  shipped value with the founders taken in, with the environment-only value and with the plain mean.
- The record: issue 2 of its review is resolved with the measurements, the founder-parent point of the column audit
  closes with it, issues 1, 4 and 7 get a turn naming the figures that were measured on the superseded values, and
  the panel's summary line says which two points the change closed.

## 2026-11-26, every definition rebuilt on the restructured package (174 containers)

- All 174 definitions were rebuilt at the top of the codebase-review stack (#138 to #149). The generated READMEs now
  name `data-foundry probe group` instead of `group_probes.py` (airfoil_self_noise and sat11_hand_algo_runtime keep
  the script name in their dated notes), carry the splits reason and the merged check slugs, and every container
  writes its `benchmark_task.json`. All 174 build, reload and match their stored checksums; container format 2.
- Raw files fetched for the three definitions whose inputs were not in this warehouse, as their
  `download_description` says: gossis_icu_hospital_mortality (Kaggle, widsdatathon2020), thyroid_discordant_archive
  (UCI, thyroid0387) and kdd_cup_09_appetency (the large training data's five chunks and its labels, kdd.org).
- Rows or splits differ from the committed READMEs in 22 datasets, all from changes on main since those READMEs were
  last built: the 15 `_1m` versions keep every training row (2026-11-10; a benchmark samples them by
  `train_sampling`), and acquire_valued_shoppers_challenge, airqo_low_cost_air_quality_monitor_calibration_challenge,
  chicago_traffic_crashes, huesken_sirna_efficacy, mortgage, onlinenewspopularity and rain_in_australia get the
  windows and repeats of the split rules of 2026-11-24. Main's own `dataset check` gives the same rows and splits for
  those seven and for sepsis_prediction_1m, fraud_detection_in_electricity_and_gas_consumption_1m,
  nyc_taxi_trip_duration_1m and expresso_churn_prediction_1m.
- Warnings new against the committed READMEs, none from this rebuild:
  - apistox and thyroid_discordant_archive (`splits_below_target`) and loan_default_prediction_imperial_college
    (`dataset_sequential_id_column`) show the merged slugs, `splits_dimensions_off_protocol` and
    `dataset_identifier_column`;
  - 2024_lusaka_mobility_prediction_hackathon, ames_housing, brazilian_ecommerce, college_scorecard,
    numerai_v5_2_1m and sf_permit_time get SPLIT-15's window count (`splits_dimensions_off_protocol`), which their
    READMEs predate; main's check gives it for lusaka, college_scorecard and sf_permit_time as well;
  - numerai_v5_2_1m's committed README was never from a build. Its build adds `task_feature_looks_like_exposure`
    (the name heuristic reads "swept" in the anonymised `feature_swept_irrespirable_grillade`) and
    `task_target_value_dominant` (the five-level target is 0.5 on half the rows).
  - Accepted (Lennart, 2026-11-26): `splits_dimensions_off_protocol` in those eight definitions, each acceptance
    naming SPLIT-33's target, the windows reached and what stops more (SPLIT-15); the splits comments of
    2024_lusaka_mobility_prediction_hackathon and numerai_v5_2_1m now name the target as well. numerai_v5_2_1m also
    accepts its two new warnings. A CC line in each record; the eight datasets were rebuilt.
- Open warnings after the acceptances: 27 in 17 datasets. `dataset_constant_column` (aps_failure,
  asp_potassco_classification, labour_inspection_compliance, mercedes_benz_greener_manufacturing,
  pva_revenue_prediction_kddcup98, sat11_hand_algo_runtime); `dataset_conflicting_duplicate_rows`
  (asp_potassco_classification, blood_transfusion, hr_analytics, ljubljana_primary_tumor, superconductivity,
  website_phishing); `dataset_duplicate_rows` (blood_transfusion, concrete_compressive_strength, hr_analytics,
  ljubljana_primary_tumor, website_phishing); `dataset_pure_feature_value` (amazon_employee_access, aps_failure); one
  each of `task_feature_looks_like_exposure` (early_learning_predictors), `task_target_value_dominant`,
  `dataset_missing_value_label` and `meta_license_unknown` (pva_revenue_prediction_kddcup98),
  `dataset_identifier_column` (loan_default_prediction_imperial_college), `dataset_duplicate_columns`
  (mercedes_benz_greener_manufacturing), `dataset_missing_value_sentinel` (musk) and `splits_test_minority_few`
  (seismic_bumps).
- Inputs: the build traced 2,658 raw files (107.3 GB), and a check-only rebuild from links to those files alone gives
  every checksum again. The tracer missed SQLite reads (aeolus_rebuilt_1m's `stations.db`,
  noaa_afsc_bottom_trawl_survey_cpue's strata GeoPackage): `build_one.py` now notes `sqlite3.connect`, both were
  rebuilt with the same checksums and reproduce. `minimal_inputs.py links` copies a traced `.prepared_raw_files.json`
  instead of linking it, and `compare_builds.py` reads a README's front matter up to its closing line (a splits
  reason may hold a table).
- Task probes (`data-foundry probe task --built`) on the 22 datasets whose rows or splits changed. Flags with a
  decision already: numerai_v5_2_1m and g_research_crypto_forecasting_1m (no_signal, drift_baseline, unstable: R^2
  of untuned models under a correlation metric, as their records say), expresso_churn_prediction_1m (one_feature,
  kept 2026-10-07). New flags, each kept as shipped (Lennart, 2026-11-26, on a review page; CC lines in the
  records and rows in task_probes.md's cases):
  - maps_router_eta_1m, one_feature (TP-4): `num_18` alone reaches skill 0.761 against the random forest's 0.800
    (RMSE 0.183 against 0.168; the constant 0.375), and all 21 BeyondArena configurations beat it;
  - consumer_complaints_1m, no_spread (TP-3): LightGBM log loss 0.403, random forest 0.413, linear 0.569 (paired SE
    0.19); the tuned configurations spread from 0.410 to 0.565;
  - acquire_valued_shoppers_challenge, drift_baseline beside its decided no_spread (TP-1, TP-2): the newest rows'
    class shares have log loss 0.623 against the random forest's 0.615, but ROC AUC, the metric, ignores them, and
    all 21 tuned configurations beat 0.5 in 5 of 5 folds.
  On the `_1m` containers, which now hold every training row, the task probe loads the whole container before it
  caps the sides: 490 GB peak for maps_router_eta_1m and 634 GB for numerai_v5_2_1m, so they run one at a time.
- The superseded containers were deleted from the local warehouse (Lennart, 2026-11-26): 276 of the working
  copy's datasets, 80 GB, none a README's current build or a UUID pinned in the collections registry. The 103
  containers in the folders of datasets outside the working copy were left alone.
- Group probes re-run (`data-foundry probe group`, mean of three splits each) for the four definitions with a unit
  weight, whose runs before 2026-11-09 read the unit column as a feature (only boreal had been measured again):
  boreal_postfire_lichen_biomass R^2 0.408 on random folds against -0.035 on grouped ones (gap 0.443, as on
  2026-11-10); dementia_prediction ROC AUC 0.864 against 0.785; pancreatic_cancer_mouse_detection ROC AUC 0.676
  against 0.634 (across groups, the linear model 0.645, permutation p 0.03); superconductivity R^2 0.915 against
  0.909. No split changes: each grouping follows its use case, as its record says.

## 2026-11-26, leave one group out is a declaration; group bases carry their attribution (no container built)

- `leave_one_group_out = True` became `grouped_splits = GroupedSplits(kind="leave_one_group_out")` beside the
  `grouping`, and the split checks accept one fold per group without an acceptance. heart_disease and
  online_shoppers_purchasing_intention_dataset declare it and drop their `splits_dimensions_off_protocol` acceptance;
  their repeats, folds, train and test positions, frame and splits comment are identical on the real data.
- bioresponse and covertype moved "ForcedIIDFromGrouped (Andrej, 2026-11-16)" out of the `GroupBasis` reason into
  `set_by` and `on`; the README's `Group basis:` line now names the tag itself, so the line reads as before.

## 2026-11-26, split declarations replace nine custom splits; the splits comment is generated first (no container built)

- New declarations (`data_foundry.definition`): `TemporalSplits(window=None, cutoffs=...)` runs each window to the next
  start; `Temporal(label_known_on=...)` trains only on labels known before a window;
  `Temporal(exclude_test_entities_on=...)` leaves out the training rows of the entities a window tests;
  `leave_one_group_out = True` holds out one group per fold. Nine custom `_make_splits` became declarations, each
  with identical repeats, folds, train and test positions
  and frame on the real data: bank_marketing, sdss_17 and 2_month_survival_rate_prediction (windows to the next start),
  brazilian_ecommerce and sf_permit_time (labels known), lending_club and alfa_battle_2_0_task_2 (entities of the
  window), heart_disease and online_shoppers_purchasing_intention_dataset (one group out). Six stay custom:
  african_credit_scoring_challenge, chicago_traffic_crashes, home_credit_default_risk, hotel_booking_demand,
  medical_facility_operational_data and predict_students_dropout_and_academic_success.
  The `splits_rows_unused` acceptances of brazilian_ecommerce, lending_club and alfa_battle_2_0_task_2 are not kept:
  rows a temporal split leaves out are an info since the overlapping checks were merged.
- The splits comment of a container and its README is now the generated description of the splits (the windows with
  their times and sizes, the folds and repeats and the units that set them, the gap, the budget and the train
  sampling), then the definition's `splits_comment` as the reason; the description replaces "Default splits.".
  The `splits_comment` of 55 definitions lost the 72 sentences that only restated it (window dates and sizes, fold and
  repeat counts, the budget and sampling text); every reason, decision and attribution stays word for word. The other
  metadata of all 174 definitions is unchanged (compared). The generated `README.md` files change at the next rebuild.

## 2026-11-26, a weight is declared once and the time basis is data (no container built)

- A weight is declared on its scoring column alone (codebase review of 2026-11-25): `ScoringColumn(..., fit=True)` is
  the training weight and `ScoringColumn(..., unit="<unit column>")` a unit weight, and the metric's `inputs` are
  derived from the scoring columns' roles. The class attributes `sample_weight` and `unit_weight` are gone; the task
  metadata still stores both, unchanged. 18 definitions changed their declaration only, with the same task metadata:
  asp_potassco_classification, australian_vehicle_insurance_2004_2005, bemtpl97, boreal_postfire_lichen_biomass,
  dementia_prediction, frempl_french_motor_personal_line, fremtpl2, g_research_crypto_forecasting_1m,
  liberty_mutual_fire_peril_loss_cost, noaa_afsc_bottom_trawl_survey_cpue, noaa_storm_events_damage,
  pancreatic_cancer_mouse_detection, pricing_game_2016_french_fleet, sat11_hand_algo_runtime,
  spanish_motor_insurance_coverage_level_2022_2024, superconductivity, wadden_sea_sibes_macoma_abundance and
  wisconsin_local_government_property_insurance_fund.
- The time basis and the group basis are stored in the dataset metadata (`time_basis`, `group_basis`) instead of a
  bullet rendered into `curation_comments`; the README shows the same line under the curation notes. A rebuilt
  container of the 106 definitions with a time basis carries the field and no bullet.
- Regime tags in `data_tags` are refused: amex_non_iid_1m, electric_motor_temperature_prediction and
  sepsis_prediction_1m listed `Non-IID` and `Grouped` by hand and now get the derived tags, `GroupedTemporal` in place
  of `Grouped`, since each orders the rows inside a group (`grouping.time_on`), as
  force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition already does. Their splits are
  unchanged.

## 2026-11-26, GETTING_STARTED.md brought up to date (no container built)

- `GETTING_STARTED.md` no longer says the folder's `README.md` lists the datasets (it has no table), names the skills
  folder by what it holds instead of retired skill names, drops the date from "the recommended workflow", lists the
  task gamer and the review editor among the review panel, and explains the row budget in one sentence with a link to
  `split_protocol.md`. No definition changed.

## 2026-11-26, the probes run as `data-foundry probe` (no container built)

- The probes moved into the package (`data_foundry.probes`) and run as one command,
  `data-foundry probe {leak,task,group,hidden-groups,time,dtypes,generated} NAME...` (codebase review of 2026-11-25);
  the skill scripts `*_probes.py`, `hidden_groups.py` and `dataset_io.py` are gone. The README of this folder names the
  command; the generated `README.md` of 48 grouped datasets still points to `group_probes.py` until its next `dataset
  check`, since a generated README is never edited by hand. No definition changed: the dated notes of airfoil_self_noise, sat11_hand_algo_runtime and infrared_thermography_temperature still
  name the scripts they ran then.

## 2026-11-26, overlapping checks merged; accepted slugs renamed (no container built)

- One finding per cause (Lennart, 2026-11-26): the checks that reported one cause under several slugs are merged, 177
  slugs to 165 (`check_slugs.md`). In `accepted_check_warnings`, `splits_below_target` is now
  `splits_dimensions_off_protocol` (17 definitions), `splits_test_class_missing` is `splits_class_missing`
  (cardiotocography, ecoli_proteins, force_2020_...), `groups_labels_constant` is `task_group_labels_mismatch`
  (allstate_claim_prediction_challenge_1m, emscad). bank_marketing's acceptance of `dataset_sequential_id_column` is
  removed: it had not fired since `time_index` stopped being a model input (2026-11-21). `task_group_count_low` is part of `groups_test_groups_few`: in heart_disease,
  lung_cancer_epithelial_genexp, online_shoppers_purchasing_intention_dataset and sendy_logistics_challenge its
  reason joins that entry.
- `splits_rows_unused` is an info on a temporal split (the gap, history no window trains on), so its acceptance is
  removed from the 13 temporal definitions that had one; their READMEs list it as an info at the next rebuild.
- `dataset check` on 60 definitions (30 temporal, 17 grouped, 13 IID) before and after: every finding maps to one
  after, none lost. The READMEs change at the next rebuild.

## 2026-11-26, the benchmark hand-off names the task view (no container built)

- `BENCHMARK_CHANGES_TODO.md` names the task view (`container.task()`, `data_foundry.task`) where it named the helpers:
  `task.X` / `task.features`, `task.split_columns`, `task.folds()`, `task.train_weight`, `task.validation_weights`,
  `task.unit_column`, `task.grouping` and `task.score`. Item 3 records that the optimum per metric and the row positions
  from a pandas `y_true` are done; decision B that `task.error` raises for its two metrics until it is decided. The
  content is otherwise unchanged. A rebuilt container also writes `benchmark_task.json`, its task view, next to its
  metadata (outside the checksum).

## 2026-11-25 (night), three datasets of the Shaktah et al. 2026 clinical benchmark added (no container built)

- pheochromocytoma_paraganglioma_metastasis (new): Zenodo 7749613 (Pamporaki et al. 2023, Lancet Digit Health; CC BY
  4.0), 788 patients of seven centres, metastatic disease (223, 28%) from ten preoperative features, SDHB status with
  "not tested" as its own value (Andrej, issue 1 A). The 24 specialist ratings, the PMT investigator's prediction, the
  patient ID (sorted by outcome) and the cohort flag are dropped; plasma values rounded to whole pg/mL, as 14
  metastatic patients carried values converted from nmol/L (`Class-dependent Recording`). Repeated 3-fold CV over all
  patients on the leaf L-PLACE.random (Andrej, issue 2 A); ROC AUC, the paper's metric; the cohort kept as a
  provenance column, no feature. Check 0 errors, 0 warnings.
- wild_type_attr_cardiac_amyloidosis (new): Huda et al. 2021 (Nat Commun 12:2725), the IQVIA validation file of its
  Source Data (Andrej, issue 2 c): heart-failure patients, label an E85.4 or E85.82 code; the source's case exclusions,
  intracranial haemorrhage included, applied to both classes (13,454 patients, 6,899 cases); 1,695 ICD-10 presence
  flags (categorical) built with Huda's map and 2% case rule; every E85 code, the source's two leak flags, the
  code-first amyloid manifestation flags (J99) and heart-transplant status removed. Random 3 x 3-fold on
  L-PLACE.random; ROC AUC (the paper's metric). Check 0 errors, 0 warnings.
- deafness_gene_carrier_hearing_loss (new): Mendeley 6mh8mpnbgv v1 (Luo et al. 2021, EBioMedicine; CC BY 4.0): 1,778
  carriers of GJB2, SLC26A4 or MT-RNR1 variants from both files (the file a provenance column, no feature), 126
  allele-count sites (16 constant and 2 copy columns dropped), hearing loss (76%). Every person kept as a row (Andrej,
  issue 1 A); 10 x 3 random CV on L-PLACE.random (Andrej, issue 2 A); ROC AUC fallback. Check 0 errors, 3 warnings to
  accept (duplicate and conflicting genotype rows, c.235delC homozygous all patients).
- split_tree.md: L-PLACE.random names the three as its examples.

## 2026-11-25 (night), phreshphish_phishing_pages: added (no container built)

- New folder: PhreshPhish v1.0.1 (Dalton et al. 2025, Hugging Face, CC BY 4.0), the dated phishing task decided in
  website_phishing's review (issue 10, B): 348,287 web pages of Aug-Oct 2024 and 1 Jun-7 Sep 2025 (21% phishing), 50
  URL and HTML counts of ours plus the language and the canonical URL as text; fallback roc_auc (original: average
  precision at 0.05-5% base rates). Three four-week windows, 16 Jun-7 Sep 2025, a one-day gap, training 63.3-85.5%.
- Class-dependent recordings removed for both classes: the URL form (query, scheme, host case, default port,
  characters stored for phishing only), one row per URL, Oct-Nov 2025 (HTML capture form) and a 10,000-character page
  floor the release applied to benign pages only. Data end 2025-09-07, before the source's pruned test split. Fit
  approximate; `Selection Bias` and `Class-dependent Recording` markers; a protocol line for same-day bursts.
- Full review panel: ship after changes. Open for the curator: the horizon (H), roc_auc or partial ROC AUC at a false
  positive rate up to 1% (issue 1), the `url` warning (2), a brand-against-host feature (3). Check 0 errors, 4 warnings
  (proposed, not accepted).

## 2026-11-25 (late evening), better-data replacements: the curator's second and third marks (no container built)

- american_companies_bankruptcy (Andrej): verdict ship, metric and split checked; the anonymised company id ships as a
  categorical input; the protocol line for the next-year rows stays. Check 0 errors, 0 warnings.
- ga_merchandise_store_sessions (Andrej): eight monthly windows, December 2016 and January 2017 as the curator's
  exception (training shares 35.7% and 46.0%), a one-day gap before each window, the metric checked; six or eight
  windows asked again and answered (issue 2, open).
- gusto_i_mi_mortality and heart_disease (Andrej, decided together): log loss from context for both; heart_disease's
  source (Detrano 1989) scored calibration and accuracy over thresholds, never ROC AUC.
- nhanes_dxa_body_fat (Andrej): `Selection Bias`; year 2008; the horizon signed off; the 893 newer-scanner scans
  with an invalid region dropped (38,708 people); the sagittal abdominal diameter an input again, its cost on the
  newest window raised as issue 4 (open).
- sdss_dr17_star_galaxy_quasar_1m (Andrej): the imaging pipeline's type and the extinction as inputs (log loss 0.255
  to 0.247); three test windows, one per targeting era (2019-2020, 2016, 2013), the count an IID split of 4.2M objects
  would get.
- ready_biodegradability_huang_zhang (Andrej): 19 structures repaired from ECHA's dossiers, 4 rows dropped, the
  licence warning accepted (5,714 chemicals). aquatic_toxicity_lunghini_consensus: the prediction point settled; the
  metric's origin answered (open).
- craigslist_used_vehicles_f150: the split and the source's use case answered (issue 3, open). phiusil_phishing:
  reopened and kept retired. website_phishing: PhreshPhish to be added as a dated phishing task (issue 10, B).
- Review page: a temporal README's per-window table no longer counts as splits.

## 2026-11-25 (late night), better-data replacements: the curator's first marks (no container built)

- american_companies_bankruptcy (Andrej): the horizon signed off (one-year windows, annual refit, no gap); nine
  windows, 2008 and 2018 kept and the two years with the fewest bankruptcies (2017, 2009) left out. The next-year-row
  question answered (no leak inside a split) and the company id raised as an input (issue 3). Check 0 errors, 0
  warnings.
- gusto_i_mi_mortality (Andrej, issue 1 B, issue 4 A): one round of 8-fold grouped cross-validation over the 16
  regions, two per test fold, `splits_dimensions_off_protocol` accepted; the ages 108 to 110 stay with a note. The
  metric question answered (the source scores calibration and discrimination side by side; log loss recommended),
  open. Check 0 errors, 0 warnings.
- sdss_dr17_star_galaxy_quasar_1m (Andrej, issue 1 B, horizon A): every spectrum DR17's pipeline flags
  (`zWarning` not 0) dropped, following the source's own quality flag: 368,771 spectra, 4,249,921 objects left
  (galaxy 61.60%, star 20.73%, quasar 17.68%); LightGBM log loss 0.255 in the task probe. The one-year, no-gap
  horizon signed off. Whether `type` and extinction are inputs answered (available at train and predict time;
  adding both recommended), open. Check 0 errors, 0 warnings. A USE-5 case added.
- ga_merchandise_store_sessions: the two questions answered, open (the window target is 9, since two thirds of
  305,819 visits fall under SPLIT-33's 250,000 step; a one-day gap costs nothing measurable and is recommended).

## 2026-11-25 (night), better-data replacements: nine datasets added (no container built)

Each is the candidate replacement for a v0.2 dataset (the old dataset's review decides), built from the record's
screening, attacked by a full review panel, its review in the record. Open questions stay for the curator.

- american_companies_bankruptcy (for polish_companies_bankruptcy): 78,682 firm-years of US listed companies
  (Lombardo et al. 2022); the decimal points the 2024 release lost restored and asserted against the July 2022 release;
  target the failed company's last fiscal year (609 events); eleven one-year windows 2008-2018, no gap; roc_auc; a
  protocol line for the next-year rows. Check 0 errors, 0 warnings.
- nhanes_dxa_body_fat (for body_density_prediction): NHANES whole-body DXA percent fat from tape-and-scale measures,
  39,601 people of 1999-2006 and 2011-2018 (measured scans only); four two-year cycles as windows, no gap; fallback
  RMSE. Check 0 errors, 1 warning.
- web_page_phishing_detection (for website_phishing): 11,430 pages of Hannousse and Yahiouche's dataset B, 81 URL,
  page and look-up features, forced split grouped by registered domain; pages and look-ups dated to late July to early
  August 2020; roc_auc fallback. Check 0 errors, 3 warnings (proposed, not accepted).
- ga_merchandise_store_sessions (for online_shoppers_purchasing_intention_dataset): Google's GA360 sample, one row per
  visit cut at its third pageview before checkout (305,819 visits, 3.7% buy), the visitor's history as inputs, masked
  traffic sources missing; six monthly windows February-July 2017; roc_auc fallback. Check 0 errors, 3 warnings.
- gusto_i_mi_mortality (next to or for mic): the GUSTO-I trial, 40,826 patients, death by day 30, grouped by 16
  regions; `ttr` (after treatment), `tpa` and `height` (imputed fills mark deaths) dropped; roc_auc fallback. Check 0
  errors, 0 warnings (one accepted).
- craigslist_used_vehicles_f150 (for fiat_500): Ford F-150 asking prices from nine Craigslist scrapes (2018 to May
  2021, 105,134 trucks), one row per truck across sites, a seller input; five one-scrape windows March 2020-May 2021,
  no gap; RMSLE from context. Check 0 errors, 0 warnings (four accepted).
- sdss_dr17_star_galaxy_quasar_1m (for sdss_17): DR17's primary spectra with their photometry, 4,599,104 objects, the
  PSF magnitudes added and the spectra from fibres with no light dropped; eight yearly windows 2012 to 2019-2020; log
  loss. Check 0 errors, 0 warnings.
- aquatic_toxicity_lunghini_consensus (for qsar_fish_toxicity): the fish 96-hour LC50 of Lunghini et al. 2020, 2,186
  chemicals, the structure the only feature, scaffold groups; three two-formula substances repaired from the registry;
  record fact `Time: Dated`; rmse. Check 0 errors, 0 warnings.
- ready_biodegradability_huang_zhang (for qsar_biodeg): Huang and Zhang 2022's classification set, 5,719 chemicals on
  the structure copy key, the structure the only feature, scaffold groups; the 10-day window named in the fit;
  roc_auc fallback. Check 0 errors, 1 warning (left for the curator).
- The better-data items of the old datasets, the review-page issues that never reached their records (mic,
  polish_companies_bankruptcy, website_phishing) and the parked issues reopened are in those records' reviews.

## 2026-11-25, gse40279_methylation_age added: chronological age from whole-blood methylation (no container built)

- New folder. Hannum et al.'s GEO series GSE40279 as deposited: 656 whole-blood 450K samples, one person each,
  473,034 average-beta probes, chronological age 19 to 101. The authors' KNN imputation is undone from the origin by
  reading BeadStudio's signal file, whose `max(B, 0) / (A + B + 100)` reproduces the deposit to 3.14e-07 over all its
  cells, so 430,448 cells (0.139%) go back to missing. Grouped 20x3 splits holding out whole assay plates (9 plates
  of 17 to 92 samples, leaf `L-PLACE.groups`, `UnseenGroup`), scored by the regression fallback, rmse in years. No
  container is built: the written frame cannot be read by the plain `pd.read_parquet` the container loader uses, which
  is the cross-dataset framework item below.
- After the review panel (full tier, 11 roles), the changes it settled without a decision: `ethnicity` is dropped from
  the features, because each of the nine plates holds exactly one ethnicity, so the column is a deterministic
  two-level coarsening of the group key, while both sexes occur on every plate and `sex` stays; the use case,
  `fit_reason` and the prediction-point bullet are rewritten on the clock builder who chooses a model by its held-out
  error in years, with the forensic estimate named as the decision the clock serves and the aging rate as a purpose
  rather than an actor (the fit stays `direct`); and the metric reason now says where we looked and weighs the
  field's absolute-error practice against the fallback, which stands.
- The splits comment: the grounds for rejecting the site key (the number of distinct partitions and the fold sizes)
  are replaced by the experiment that decides the key, plate labels permuted inside cells of ethnicity by age
  quintile, which splits the plate split's +1.79 years over random people into +1.5 for plate membership and +0.25
  for cohort composition; added are the 41 distinct training sides and test sets of the 60 splits, 0.0% of test rows
  keeping their own plate against the site key's 32.3%, the 8 Sentrix lots of which 4 cross a plate (a lot-held-out
  split is easier, clock 5.93 against 6.12), the place the leaf means (the assay batch), the distance behind the
  nearest-neighbour figure (Euclidean, 60.4% by sample correlation), the two untested transfers with UCSD's 100%, and
  the two-component split (UCSD against the rest) as the bound on what the shipped split cannot test. The pair-key
  sentence is corrected: the 12-group key is the weakest of the three, not the stricter option.
- Also written: `accepted_check_warnings` for `task_group_count_low` and `groups_test_groups_few`, with the evidence
  that now exists (four model families beating the dummy on 60 of 60 splits and shuffled ages on 0 of 60 over three
  seeds, per-split RMSE 4.62 to 6.66 with a fold-to-fold sd of 1.24, plates of 17 to 92 samples), and the clause that
  304 of the 430,448 restored cells are measured rather than imputed.
- The record: the panel's eleven reports and five open decisions in its `## Review` (how far the published-clock
  contamination is declared, the `ethnicity` drop, the group key's departure, the metric, and the two warning
  acceptances), the assessment line, and `priority` 2 confirmed. Two items went to this directory's `REVIEW.md`
  instead: the amendment of the rules that say another party's model and pretraining overlap never change a decision,
  and the wide-parquet reader fix in `src/data_foundry/`, which blocks any build of this folder. A third item there
  proposes the Cases row that a deterministic function of the group key is treated as the key.

## 2026-11-25, genomic_prediction_soy_yield added: SoyNAM genomic selection for yield (no container built)

- New folder. 5,143 recombinant inbred lines of 39 biparental families from the SoyNAM project's own release, read
  from the CRAN package (`soybase`: `data.line.qa`, `data.check.qa`, `gen.qa`), not from the benchmark's standardized
  cut. The features are 4,312 quality-assured SNP calls (0/1/2, 25.65% not scored by the design of a nested
  association panel); the target `yield_kg_ha` is ours to fit, the line effect of `yield = mu + b * block index +
  environment + line` by least squares over the 56,929 plot yields, with the block index from the check plots alone
  so no line's yield enters another's. Grouped 20x3 splits holding out whole families (leaf `L-EXP.kind`,
  `UnseenGroup`, `context="all_rows"`), scored by `mean_group_pearsonr` on the family. `dataset check` 0 errors, 1
  warning (`groups_test_groups_few`, for the curator) and 1 info over 28 checks; the probes raise no flag (four model
  families beat the dummy on 100% of the 60 splits, a within-family permutation over 500 runs gives p = 0.002, 0 of
  102,860 test rows have an exact feature copy in training, 1-NN R^2 -0.42).
- Prose, after the review panel (full tier, 11 roles; no data changed, the frame and both decision tables are
  identical before and after): the target fit is attributed to the package's own `BLUP()` and the two real departures
  from Diers et al. 2018 are named (two stages with block BLUPs from 10 check varieties; the entry random and no
  environment term), with the planting-date departure recorded as immaterial since the covariate is absent from the
  quality-assured release and is constant within an environment. The fit statement is rewritten on the germplasm with
  its measured direction (the breadth costs about 0.06 of within-family ability rather than flattering the score),
  keeping `fit="approximate"`, with the measurement in the notes. Corrected: the single-marker sentence (the 0.145 is
  the missingness, a label of the cross, not a QTL), "45 check cultivars" (4 near-ubiquitous checks, 3 covering 18
  families, 38 family founders, with the 38 kg/ha and -0.005 to -0.007 sensitivity), the heritability (0.808, with
  Diers' 0.822 beside it) and three slips (19 Zenodo files, 401 lines, 43.2%).
- New in the notes and the comments: the dropped plot traits' worth (+0.391 against the markers' +0.213, stacked
  +0.12), `set` as considered and rejected with the load-bearing seed-42 shuffle, the block structure of the
  missingness with the pooled-against-within-family numbers, the maturity paragraph, the licence clause (the data is
  the GPL-3 package's, the CC0 record is the derived cut we do not read), the parent-yield fact (r = 0.937) in the
  metric reason, the departure from the source's split on the declared metric (0.036 to 0.117, not the 0.309 in
  R^2), the context gain (+0.0795) in the splits comment and the grouping definition, and the half-sib limit accepted
  inside the time-basis text.
- The record: the panel's reports and seven open decisions in its `## Review` (the exception for a target we fit, the
  check-only environment fix, the few-groups acceptance, the unread `soyin` object, the blank marker cells, the
  metric exception, and a public companion file that recovers the target), the assessment line, and `priority` 4 to
  3. Two items went to this file instead: the amendment of the source-metric rule, which spans three datasets, and
  how to record a public derived copy of a rebuilt dataset's target.

## 2026-11-25, astrazeneca_chembl_logd74 added: AstraZeneca's shake-flask logD7.4 assay (no container built)

- New folder. 4,195 compounds of ChEMBL assay CHEMBL3301363 (document CHEMBL3301361, AstraZeneca's 2015 deposit of
  publicly disclosed compounds), read from the ChEMBL activity endpoint in five pages of 1,000. The structure is the
  one feature, a `SMILES` special feature in RDKit's canonical form with every fragment and the stereochemistry kept;
  the target `logd74` is the measured value as deposited, with the five twice-measured compounds averaged. Grouped
  3x3 splits on the Bemis-Murcko scaffold (2,413 groups, leaf `L-EXP.kind`, `UnseenGroup`), metric `rmse` as the
  regression fallback. `dataset check` 0 errors, 0 warnings over 28 checks; the task, leak and group probes raise no
  flag (LightGBM R^2 0.659 against the dummy on 9 of 9 splits, 0.0% of test rows with an exact feature copy in
  training, 1-NN R^2 0.032 on the closest tenth, IID-against-grouped gap 0.057).
- The group key is the structure without its common salts and solvents and without repeated identical fragments
  (`group_structures`), not the shipped SMILES. On the shipped SMILES one record, levofloxacin hemihydrate written as
  its parent twice plus a water, had the parent's scaffold string twice and grouped apart from the same chemical,
  landing on the other side of 6 of 9 folds. `FragmentRemover` alone does not fix it (it keeps both parent copies,
  which is why the check run against it reproduced the old 2,414 groups); the two steps together give 2,413 groups,
  change that one row's group and leave every other row where it was.
- The download is pinned by the sha256 and byte size of each of the five pages, and `_clean` asserts the six
  activities whose `parent_molecule_chembl_id` differs from their `molecule_chembl_id`, so a further re-pointing
  fails the check instead of changing a structure unseen. The download description now says that the deposit is
  CHEMBL_20 while the endpoint answers from CHEMBL_37, and names the four activities ChEMBL re-pointed onto hydrate
  records since.
- Prose, after the review panel: the fit statement names the disclosure population and the end-of-range shrinkage
  (the measured numbers moved to the notes to keep the summary short); the time-basis reason replaces "no clock
  orders the rows" with the recoverable disclosure order and the control that rules a temporal split out; the
  stereoisomer decision no longer reads its 1.55 spread as a floor (it is an enantiomer pair, a label error, and the
  real bound is 0.5 or less); the analog shares are the shipped folds' 22.9% and 46.0%; the group counts, the
  dropped-field sentence and the identifier rule citation are corrected; and new bullets record the raw file's sort
  by the target with the load-bearing seed-42 shuffle, the publicly recoverable labels and the measured
  ranking-invariance of the metric.
- The record: the panel's reports and five open decisions in its `## Review` (the fit grade and the marker, the
  written exception for the averaging, the collection facts, whether to repair the four re-pointed rows, and a cases
  row in the metric rules), the assessment line, and `priority` 3 to 2.

## 2026-11-25, every definition imports `data_foundry.definition` (no container built)

- The package's `v2/` moved into the package proper (codebase review of 2026-11-25): the definition API is
  `data_foundry.definition`, the metrics `data_foundry.metrics`, the train sampler `data_foundry.sampling`, special
  features `data_foundry.special` and the encodings `data_foundry.encodings`. All 174 definitions and the template
  changed their import lines; the nine SMILES definitions (apistox, drug_induced_autoimmunity_prediction,
  nci_aids_antiviral_screen and the six qsar_*) also name the encoder's new module in their notes. Nothing else of the
  metadata changed (compared on all 174). `data_foundry.v2` is gone: a definition on an open branch changes its
  imports when it is rebased, by this table:

  | Before | Now |
  |---|---|
  | `from data_foundry.v2 import ...` (the definition API) | `from data_foundry.definition import ...` |
  | `data_foundry.v2.dataset`, `preprocessing`, `registry`, `report`, `splits`, `windows`, `workbench`, `cli` | `data_foundry.definition.<same name>` |
  | `data_foundry.v2.metrics` (`scorer`, `score`, `Metric`) | `data_foundry.metrics` |
  | `data_foundry.v2.splits.subsample_train`, `sample_train_positions` | `data_foundry.sampling` |
  | `data_foundry.v2.special`, `chemistry`, `spectra` | `data_foundry.special`, `data_foundry.special.chemistry`, `data_foundry.special.spectra` |
  | `data_foundry.v2.encodings` | `data_foundry.encodings` |
  | `data_foundry.v2.task_checks`, `group_checks`; `bundle_checks`, `dataset_checks` | `data_foundry.checks.task`, `checks.groups`, `checks.bundle`, `checks.tables` |
  | `data_foundry.schema.DatasetMetadata`, `PredictiveMLTaskMetadata` (format 1) | `data_foundry.v1` |

## 2026-11-25, the cross-dataset REVIEW.md removed; the benchmark hand-off rewritten (no container built)

- `REVIEW.md` deleted: its 37 items were all settled, their decisions in the knowledge skills, the definitions and
  the entries below. An item that spans datasets now becomes a draft rule in the knowledge skills or a GitHub issue
  (Lennart, 2026-11-25); the review page of `/review-added-datasets` has no across-datasets tab any more.
- `BENCHMARK_CHANGES_TODO.md` rewritten as the hand-off to the TabArena refactor: the changes in the order an adapter
  meets them, the open decisions apart, and every dataset list recomputed from the 174 definitions (the metric table
  of 2026-10-21 was out of date: 26 metric names in use, 19 tasks on `rmsle`).

## 2026-11-25 (evening), fugaku_hpc_job_failure_1m: every source row prepared (no container built)

- The preparation writes every source row and `_make_splits` caps the test windows at 500,000 rows, so the training
  floor counts the full source without `SplitPlan.before_sampling`, which the framework drops. The shipped rows, split
  roles and window counts are unchanged (compared row by row). The accepted thin-newest-period warning no longer fires
  and is removed. Check 0 errors, 0 warnings; peak 90.9 GB.

## 2026-11-25 (afternoon), economic_well_being_prediction_challenge: every country tested once (no container built)

- The split is whole countries in 9 folds, one repeat (seven folds of 3 countries, two of 2, the framework's grouped
  k-fold with its fixed seed), replacing leave one country out over the 16 countries surveyed in 2014-2016, which
  never tested 9 of the 25 countries (Andrej). Chosen over 3 x 3 on a measurement of 20 draws per design against leave
  one country out over all 25 (record CC line). Check 0 errors, 0 warnings; accepted warnings rewritten, the one on
  never-tested rows removed.

## 2026-11-25, PR #59 review: the curator's marks of the night (no container built)

- duolingo_spaced_repetition_recall_1m (Andrej, issues 10 B, 11 B, 13 B, 9 D; 8 and H as implemented): the session's
  exercise count is dropped (known only when the session ends); the label is the source's round(p), more than half
  right, scored by the source's pooled ROC AUC; the learner id is an input; the published delta is replaced by the time
  from the word's last practice to the end of the learner's previous lesson, known at the lesson's start. Check 0
  errors, 0 warnings.
- fugaku_hpc_job_failure_1m (Andrej, issue 7 D): a one-day gap with the label filter replaces the exception; training
  shares 65.3 / 80.3 / 90.9%. Verdict ship.
- economic_well_being_prediction_challenge (Andrej, issue 9 b): Zindi's Test.csv joins with labels recovered from the
  pinned source table where the match is unambiguous (7,164 of 7,194 rows); 28,618 rows in 25 countries; leave one
  country out over the 16 countries surveyed in 2014-2016. Verdict ship.
- chromophore_optical_properties_db, geoai_ground_level_no2_estimation_challenge, meituan_food_delivery_time: verdict
  ship; chromophore's score stays per row (issue 4, as implemented).
- fugaku_hpc_job_failure_1m, text only: the maturity note no longer reads as if no gap had been chosen; it names
  the one-day gap. Duolingo, economic, fugaku and chromophore records: the review's Outcome states the final task.

## 2026-11-24 (evening), PR #59 review: the curator's marks of the afternoon (no container built)

- duolingo_spaced_repetition_recall becomes `duolingo_spaced_repetition_recall_1m` (Andrej, issue 12 B): training sides
  hold every earlier session (86.5 / 78.3 / 70.8%) and a benchmark samples 1M; test windows are capped at 500k by the
  collection's budget, replacing the fixed 1M / 111,111 draw; standard declared windows, one-day gap kept; the test
  pinning the old draw is removed. Check 0 errors, 0 warnings. Issue 11 answered (why binary, not regression).
- fugaku_hpc_job_failure becomes `fugaku_hpc_job_failure_1m` (Andrej, issue 5 C): every training row after the label
  filter, test windows capped at 500k; the preparation reads with Arrow's `self_destruct` and writes rows in time
  order; the thin-newest-period warning, which the test-window sample makes, is accepted. Framework changes for it,
  meant for their own PR: `order_rows` does not copy a frame already in order, the data summary counts duplicate rows
  by row hashes, and a `_1m` version may build its own splits. Check peak memory 58.9 GB.
- meituan_food_delivery_time (Andrej, H and issue 5 B): a 3-hour gap before each test day (training data taken at
  21:00), windows training on 59.5 / 73.2 / 87.0%; the newest window's length accepted; `split_leaf` set. Check 0
  errors, 0 warnings. Verdict ship.
- geoai_ground_level_no2_estimation_challenge (Andrej, issue 2 B and issue 3 b): `TimeBasis("RetrospectiveFillIn")`
  and `split_leaf = "L-FILL.whole"`; the use case ends "to map daily exposure between monitors". Checked on the code
  only (no data on this machine). Verdict ship.
- The split tree's catalogue entry-date question and SPLIT-37 step 4 accept a final date rebuilt from the data and
  checked (cross-dataset decision, B); papyrus_bioactivity's split walk follows it.
- economic_well_being_prediction_challenge (Andrej, issues 4/5 use case b, 10 B, 9 B): the prediction point is today, an
  agency mapping past survey years with today's layers; the construction masks are removed, the four land-cover
  columns restored, population density and night lights kept (16 inputs); the licence records the DHS terms and
  non-commercial academic use. Recovering the 7 test countries' labels reached 97.43% on Train.csv, under the 99.9%
  bar, so 18 countries still ship (issue 9 reopened with options). Random forest RMSE 0.110 over the 10 splits.
- papyrus_bioactivity (Andrej, issue 1 C and the Horizon's windows): expanding windows on `entry_year`, the year a compound's
  measurements end (the newest document year behind its means, taken per source connectivity so aliases share one
  year), in place of the three scaffold folds: the curator's windows 2022 with 2023, then 2021, then 2020,
  training 93.6 / 87.3 / 81.2% of the rows, no gap, `split_leaf = "L-CAT.entry-date"`. One `TemporalSplits` window
  length cannot state a two-year window beside one-year ones, so the windows are built in `_make_splits` from the
  constant `TEST_WINDOWS`, and the declared horizon is the newest window's two years. No training label is in flight at any cut,
  which the first-document year could not give (0 against 0.7-1.7% of the training rows). The `scaffold` column
  leaves with the grouping (it was the group key, never a model input); the 1,667 compounds with no dated document
  take the earliest year and always train. Check 0 errors, 0 warnings, 1 info (a horizon in years cannot be
  cross-checked against an integer year column); 692,017 rows and the same 7 inputs, test windows of 44,132 /
  43,716 / 42,209 rows. The windows are signed off (Horizon item H, option D): no rule asks for windows of one
  length, the rule on small windows asks for the wider window that absorbs the cut-short 2023, the horizon check
  measures the newest window, and ten temporal definitions of the working copy build their windows in
  `_make_splits` as this one does.
- chromophore_optical_properties_db (Andrej, issues 3 B, H B, 5 B): six one-year windows 2015-2020 on each dye's first
  publication year (Crossref years pinned in a small CSV), scaffold grouping removed, the betaine dye's extrapolated
  gas row dropped (17,509 rows); `split_leaf` L-CAT.entry-date. Check 0 errors; 6 windows against a target of 9 and
  the SMILES column accepted.

## 2026-11-24, PR #59 review aligned with the latest split rules (no container built)

- Text only, after the latest split rules (structured time basis, the split tree's step IDs and leaves, the
  person-only gap questions) were merged: the splits comments and review items of chromophore_optical_properties_db,
  duolingo_spaced_repetition_recall, economic_well_being_prediction_challenge, fugaku_hpc_job_failure and
  meituan_food_delivery_time name the tree leaf they reach and quote the current rule text; geoai's issue 2 asks for
  the structured time basis. duolingo's `task_summary.known` is shortened below the summary length limit. No split,
  feature or target changed; `dataset check` gives 0 errors on all six.
- fugaku_hpc_job_failure (Andrej): the definition names its split-tree leaf, `split_leaf = "L-ORDER.windows"`; the
  other six PR #59 definitions set theirs with their open split decisions.
- The seven PR #59 definitions give their walk through the split decision tree as a curation bullet ("Split walk"),
  step by step to the leaf, and say where the shipped split departs from it (chromophore, economic, papyrus's
  open alternative). Text only; the READMEs follow at the next `dataset check`.
- economic_well_being_prediction_challenge (Andrej): whole countries held out with all their survey years, the
  source's own test, in place of the temporal × unseen-country split: leave one country out on the 10 countries
  surveyed in 2014-2016 (1 x 10); time basis `UnseenGroup`, leaf L-PLACE.groups; `ID` dropped. Accepted with the
  split: few test countries per split, 8 countries never tested, 1 x 10 instead of 3 x 3.

## 2026-11-23, every definition names its split-tree leaf; `RetrospectiveFillIn` and `Target: Fixed Delay` in use (no container built)

- `split_leaf` in all 174 definitions: the leaf of `split_tree.md` the split comes from. Where the tree names the
  definition as an example, that leaf (51); else the one leaf that the walk from the record's collection type reaches
  and whose split and tag the definition ships (55); else, of two or more, the one its own text gives (68): windows
  with a person's exception (`L-ORDER.exception`) only where three windows need it, eleven definitions (a window
  under half the data, a gap shorter than the label delay, or one-day windows under 33 units); whole periods
  measured not flat (`L-FORCED.periods`) only where the time basis gives that reading, else `L-FORCED.groups`; never a
  leaf the tree calls unreached. The tests check that every definition names one, that it lies on the walk from the
  record's type, and that an example names its own leaf.
- The 13 definitions that wrote `TimeBasis("Retrospective", ...)` write `RetrospectiveFillIn`; their READMEs'
  `data_tags` row and `Time basis:` line say so (edited, not regenerated), and fiat_500's rename note is gone. A
  definition now refuses the old name; a container built before still reads with it.
- `Target: Later` is `Target: Fixed Delay`, beside `Target: Varying Delay`: the vocabulary, the 55 records that carry
  it, SPLIT-35, records.md, churn_telco_south_asia and porto_seguro. Dated notes in the records keep the old name, as
  SPLIT-35 says.
- blood_transfusion's `dataset.py` formatted (`ruff format`), which the lint step asks.

## 2026-11-23, the curator's dataset review decisions of 2026-11-04 to 11-13, carried onto the split work (no container built)

Andrej's decisions from his review of the v0.2 datasets that had not reached a definition, applied onto the newest
version of each (the splits and time bases of the split work kept). Each record's `## Review` gains the issues with
their Resolved lines and the CC lines; decisions a later one replaced are marked so and not applied.
- Columns dropped: student_portuguese_performance `absences`; amazon_employee_access `ROLE_CODE` (copy of
  `ROLE_TITLE`); credit_approval `A4` (relabelled copy of `A5`); hr_analytics `training_hours`;
  in_vehicle_coupon_recommendation `direction_opp` (1 - `direction_same`); hotel_booking_demand `DepositType`;
  heloc `MSinceMostRecentInqexcl7days`; blood_transfusion `TotalBloodDonated` (250 x `NumberOfDonations`);
  bank_marketing `contact`; lending_club the 14 credit-report fields first reported in December 2015;
  ecoli_proteins `aac`; gallstone_disease `Hyperlipidemia`. Restored: mercedes_benz_greener_manufacturing `X3`,
  `X6`, `X8`.
- Rows and values: heloc 588 empty credit reports dropped (9,871 rows); hepatitis_c_prediction 7 duplicated donor
  panels dropped (601 rows); mercari_price_suggestion 874 listings priced $0 dropped; gallstone_disease the 77 rows
  of the second recording route dropped (242 rows) and five lab columns at their measured precision;
  heart_failure_followup_survival death within 60 days (291 rows) and 91 source-filled lab values missing again;
  give_me_some_credit codes 96/98 and an age of 0 missing; dementia_prediction eTIV and ASF at one precision.
- Targets and features: gallstone_disease decoded with 1 = gallstones; hepatitis_survival_prediction `histology`
  renamed `physician_prognosis`, source and coding corrected; rossmann_store_sales 32 calendar day counters (47
  features) and competitor fields blanked before the competitor opened; lending_club training sides leave out loans
  of borrowers who borrow again in the test quarter (rebuilt borrower key).
- Markers and fit: `Class-dependent Recording` on gallstone_disease, heart_failure_followup_survival, heloc and
  dementia_prediction; kickstarter `Selection Bias` and fit approximate; gallstone_disease fit approximate;
  ecoli_proteins `Outdated`; student_portuguese_performance loses `No Good Target / Scientific Discovery`;
  fiat_500 and amazon_employee_access domain business & marketing; dementia_prediction suggestion `Yes`.
- Notes and documentation: credit_g (UCI 573, period, sample), anes_voting_2026 (label arrival, panel links),
  ieee_fraud_detection (gap from the chargeback delay), sberbank_housing_market_forecasting (neighbourhood values
  kept), hotel_booking_demand (90-day rule and `ADR` measured), mercedes_benz_greener_manufacturing (bench time),
  kickstarter (funded share by launch year), protein_model_quality_rf_pcp (60-split scores),
  asp_potassco_classification (value study kept; baseline numbers open), dementia_prediction (OASIS licence).
- Rule: LEAK-27 (fitted scores) amended: drop such a column and keep the task when the rest is still a real one;
  yeast's record gets a re-check question.

## 2026-11-23, split departures decided and small tables with three windows tested (Andrej's decisions, no container built)

Six definitions shipped a split other than the one the split tree gives. Each record's `## Review` gains the
decision with its Resolved and CC lines; the departures table of `split_tree.md` is now empty.
- infrared_thermography_temperature: temporal split, three two-month windows on the visit date from 15 March 2018,
  15 January 2018 and 15 November 2017 (89%, 60% and 53% train; 108, 291 and 75 test subjects), no gap; the visit
  date comes from the subject id and orders the split only (`time_of="label"`). The stationary-relation test reads
  Nov-Dec 2017 not flat (Kumo-Tabular +0.010 +/- 0.003 RMSE, floor 0.001), at the change of camera set-up between
  the study years. Was 10 x 3 random folds, `StationaryRelation`.
- ecoli_proteins: 20 x 3 folds grouped by protein family, `UnseenGroup`. `protein_families.csv` maps the 327
  proteins to 219 families (UniProt protein family 270, Pfam domains 39, the protein alone for 18 unresolved
  entries). Entry-year windows would need a 37% exception, so the catalogue's family key decides; holding out
  families costs +0.012 to +0.015 log loss for TabPFN and logistic regression, ranking unchanged. Was 20 x 3
  random folds, `StationaryRelation`.
- horse_colic_survival: unchanged (grouped by case, `StationaryRelation`); no longer a departure under the rule below.
- cirrhosis_patient_survival_prediction: the random folds tagged `StationaryRelation` instead of
  `ForcedIIDFromTemporal`, under the rule below (no period not flat, Kumo-Tabular flat pooled).
- eryhemato_squamous_disease: the random split stays `ForcedIIDFromTemporal`; its time basis no longer reads the
  file's two parts as periods, since the source does not say whether they are periods, examiners or a series
  extended by diagnosis.
- framingham_heart_study_fhs: the random folds tagged `AssumedStationaryRelation` on the curator's reason (one
  baseline exam ships; the measured shift is one model family's once age is matched) instead of
  `ForcedIIDFromTemporal`.
- Rule: a small table, in SPLIT-33's 20- or 10-repeat tier, whose order gives only three windows also gets the
  stationary-relation test over them; a flat reading that a person signs off as `StationaryRelation` goes on to the
  forced step (a catalogue to its family-key step), otherwise the windows stay (SPLIT-32; the tree's
  `[ORDER.small]` and `[CAT.small]`, both questions a person answers). The tree test allows an empty departures table.

## 2026-11-23, ai4d_lab_tanzania_tourism_classification_challenge retired as `Too Small` (Andrej's decision of 2026-11-20, no container built)

- The release is three dated survey waves (2012, 2013, 2014), recovered by matching its rows to the statistics
  bureau's per-year files. The relation is not flat forward in time (trained on 2012-2013 and tested on 2014, log loss
  +0.058 for LightGBM and +0.045 for Kumo-Tabular over training on 2014 itself; 2012 to 2013, +0.079 and +0.072).
  Three waves give neither three windows on half the data nor the four whole periods a grouped split needs.
- The record is `No (Retired)` with `Too Small`, a CC line and the decision in its `## Review`; `v2_path` cleared.
  The folder is removed. It can come back if per-row years are published for four or more waves.

## 2026-11-23, open_university_learning_analytics_dataset retired as `Too Small` (Andrej's decision of 2026-11-20, no container built)

- The relation is measured not flat across the four start dates (2013B, 2013J, 2014B, 2014J): each date held out is
  taught worse by the other three than by its own rows (log loss, LightGBM +0.011 to +0.040, Kumo-Tabular +0.014 to
  +0.095, 5 seeds). A presentation runs longer than the gap between start dates, so with training limited to cohorts
  finished before the test cohort starts, only one forward split exists (2014J on 66.5%); every other layout trains
  on later, unfinished or concurrent cohorts.
- The record is `No (Retired)` with `Too Small`, a CC line and the decision in its `## Review`; `v2_path` cleared.
  The folder is removed. `DF: Yes` and the other tags stay.

## 2026-11-23, huesken_sirna_efficacy: 20 x 3 splits over the target genes (Andrej's decision, no container built)

- The score averages one per-gene correlation and every fold holds out whole target genes, so the split rule counts
  the 30 genes, not the 2,431 guides: 20 genes on a train side give 20 repeats of 3 folds, 60 splits, where the
  container was built with 10 x 3. The definition is unchanged, as the protocol derives the count; the README's split
  block reads 20 repeats. Not rebuilt: the raw supplement is not in the local warehouse.
- The record: issue 10 resolved (B) and a CC line.

## 2026-11-23, split rules: window size, the running-id check and rebuilt orders (no container built)

Changes to the split rules and checks after the split-rules review; no definition changes:
- Window size: a scored unit that a test window cuts across its training and test sides is scored on part of its
  rows, so the window counts rows, not the unit (SPLIT-14 as SPLIT-33 counts). noaa_afsc_bottom_trawl_survey_cpue,
  whose metric averages an RMSE per taxon, counted 11 units in every window before; eras inside one window (numerai)
  still count as units.
- The running-id check (`dataset_sequential_id_column`) skips the time column of a split declared with
  `time_of="label"`: a rebuilt order is a running id by construction, orders and splits the rows and is no model
  input. A prediction-time column is still flagged.
- A rebuilt order is checked against something independent of it, dated where anything is (SPLIT-22 and the split
  tree), no longer "something dated": a second dated column, a linked release, outside facts, or a quantity that
  counts calendar time; where nothing dated exists, evidence only a time order explains, named in `splits_comment`.

## 2026-11-23, PR #59 review marks: meituan_food_delivery_time, cross-dataset fixes (no container built)

- meituan_food_delivery_time (Andrej): the target is now the minutes from courier acceptance to delivery
  (`remaining_minutes`), with the elapsed minutes as an input (issue 3 B). The newest test window runs from 24 October
  to the end of the data, so the 62 acceptances up to 00:23 on 25 October are scored (issue 2 C, 67,411 test rows);
  `_make_splits` builds the windows by hand. The check's warning that this window is longer than a day is left open
  for the curator (issue 5). Prebooked orders keep no booked slot (issue 4 A). Documentation: `da_id` and the courier
  position. The horizon question (gap for training and tuning time) is answered with measured gaps and left open.
- fugaku_hpc_job_failure (Andrej): the requests fixed at submission are inputs (issue 4 B): requested nodes and cores,
  CPU frequency (categorical) and the memory limit (its "unlimited" code as missing plus an `mszl_unlimited` flag; the
  encoding is open as issue 6), 388 to 393 inputs; time limit and priority stay out. The four-month windows are
  confirmed (horizon, as implemented) and the splits comment names length, step, gap, unit and window count. Check 0
  errors, 0 warnings.
- Documentation fixes the column audits found (cross-dataset item, go ahead), text only, in
  chromophore_optical_properties_db, duolingo_spaced_repetition_recall, economic_well_being_prediction_challenge and
  geoai_ground_level_no2_estimation_challenge. geoai's issue 3 answered (what the sources did).
- The review page shows a record's items in the order of its `**Order:**` line, and gives cross-dataset items with an
  options table the same buttons as a dataset issue.

## 2026-11-22, the split-rules review: the time basis as one declaration (no container built)

Lennart's review of the split rules, applied across the definitions of the split work:
- Every definition with a time basis declares it as `time_basis = TimeBasis(tag, reason, set_by=..., on=..., note=...)`
  (109 definitions) and, where the use case holds out a group the data cannot key, `group_basis = GroupBasis(reason)`
  (2). The tag left `data_tags` and the hand-written `- Time basis:` / `- Group basis:` bullet left `curation_comments`;
  the build renders the same bullet, so a container carries what it did. The reasons, people, dates and notes are kept
  word for word; a rule id in the brackets (`SPLIT-8`, `SPLIT-32`) was dropped.
- bad_customer_detection: its `StationaryRelation` names the person and date of the change that set it (Andrej,
  2026-11-20), since only a person sets that tag.
- ai4d_lab_tanzania_tourism_classification_challenge: its `ForcedIIDFromTemporal` takes its reason from its own splits
  comment (no date or order documented, a forward use case, a dated survey wave would test drift).
- The old way is refused from here on (`ALLOW_UNSTRUCTURED` false), and every definition record names one collection
  type (`STRICT_COLLECTION_TYPES` true).

## 2026-11-21, review of PR #59's datasets under the split rules: a full panel re-check (no container built)

Andrej's review of the seven datasets PR #59 adds (papyrus_bioactivity not re-checked: the model provider's safeguards
stopped its agents). For chromophore_optical_properties_db, duolingo_spaced_repetition_recall,
economic_well_being_prediction_challenge, fugaku_hpc_job_failure, geoai_ground_level_no2_estimation_challenge and
meituan_food_delivery_time: split and column audits on the data, then the full review panel (claim audit, domain
practitioner, precedent check, blind review and task gamer where the data was available, advocate, critic, mediator,
editor).
- Records: collection type, collection facts and `collection_period` set (chromophore 1967-2020 measured); each record's
  `## Review` gets this round's issues, Horizon blocks and the panel's reports; an Assessment line per record.
- Definitions: text only, as the panels settled without a decision (no row, feature, target, split or metric change):
  the timestamp's meaning on duolingo (the lesson's end, measured); geoai's `known`, `fit_reason`, satellite and agency
  notes; economic's same-place check, target rescale and scope notes; meituan's protocol line against reading other
  test rows, splits comment, `da_id`, `dt` and long-order notes; fugaku's row-identity and cohort notes, the fiscal-year
  cut, the live-history gap, the recipe path and a typo; chromophore's ET(30), solvent-effect, OLED-host and charge-form
  notes. All six builds are stale.
- Open for the curator (records' reviews): among them meituan's 62 tail rows, which the newest-window rule now
  rejects (the definition does not run as merged), and its target counted from placement; duolingo's exercise count,
  75% cutoff, gap and windows; economic's split by year and country; chromophore's split by first publication year
  and one vote per dye; fugaku's requested resources and training cap. Cross-dataset items (rules and framework) are
  on the review page.

## 2026-11-19, split check marks of the evening (no container built)

Andrej's decisions on the split check page, applied in the definitions (each with its record's Resolved turn and CC line):
- Windows under half the data kept as the curator's exception: airqo, anes_voting_2026, ashrae (1m), cooking_time (1m),
  wisconsin, g_research (1m, the crash window); hotel_booking_demand cut to nine dates (1 September 2016 dropped,
  1 October 2016 at 48.3% the exception). garments_worker_productivity keeps its one-day windows under 33 rows as the
  curator's exception (SPLIT-14 now allows one where the use case's own period holds fewer units).
- New windows: ieee_fraud_detection three-week windows with the one-month gap; sberbank nine one-month windows;
  mercedes nine windows of 233 cars; qsar_tid_11 nine one-year windows; california nine windows of 2,165 sales;
  consumer_complaints (1m) a one-month gap; 2_month_survival_rate_prediction three half-year windows on the rebuilt
  entry date with a 60-day gap.
- Grouped forced splits: sendy_logistics_challenge 3 x 3 folds over month classes; online_shoppers leave one month out
  (`ForcedGroupedFromTemporal`, `Month` no input).
- Tags: regensburg and spanish_motor_insurance_coverage_level_2022_2024 `StationaryRelation` (measured flat);
  cirrhosis `ForcedIIDFromTemporal` (the curator's call over three windows, listed as a departure).
- Fewer windows than the target, kept with the reason in the splits comment and `splits_below_target` accepted:
  wisconsin, airqo, predict_students, sdss_17, spanish_homeowners, spanish_motor_2015_2018, african_credit (its reason
  corrected to the 37-day settlement), miami_housing, acquire_valued_shoppers_challenge.
- seismic_bumps (added today): the review panel's changes without a decision (the test-row protocol line,
  `shift_order` no input, the notes' numbers, the proxy target in `fit_reason`).
Opened or answered for a decision: the window layouts of 17 definitions below the target, bank_marketing's campaign
windows, open_university (one presentation held out with its start date), infrared, ecoli and framingham (tests run),
tanzania (the waves are 2012, 2013 and 2014; forward test not flat), cardiotocography (not flat), seismic_bumps
(metric, signal, window length).

## 2026-11-19, split check v2: documentation that no decision needs (no container built)

A second full-information check of the 175 definitions against the tree and rules of 2026-11-19 (163 consistent,
the rest already open or listed on the split check page). Applied here, as facts:
- split_tree.md: acquire_valued_shoppers_challenge listed under the label-delay-gap leaf (it ships a 5-day gap),
  in_vehicle_coupon_recommendation under the forced grouped leaf (`ForcedGroupedFromTemporal` since 2026-11-18),
  distribution_transformers_at_cauca_department under Random · `AssumedStationaryRelation` (since 2026-11-18); the
  measured-not-flat question asks for a positive per period only under a ranking metric (SPLIT-16).
- `Time basis:` lines: frempl_french_motor_personal_line and pricing_game_2016_french_fleet give their inconclusive
  stationary-relation test; bemtpl97 gets the line its issue 4 decision (2026-11-18) names.
- splits comments: thyroid_discordant_archive no longer gives few positives as the reason for three windows;
  noaa_afsc_bottom_trawl_survey_cpue's nine windows are more than the target of three, not "as many".
- distribution_transformers_at_cauca_department's prediction-point note and SPLIT-8 case row name
  `AssumedStationaryRelation`.
- split_tree.md: ai4d_lab_tanzania_tourism_classification_challenge moves from the `Temporal · round` examples to
  the survey branch's ForcedFromTemporal step (two rebuilt batches give no three windows).
Opened for a decision (review issues, no definition changed): open_university_learning_analytics_dataset issue 1
(whole start dates instead of module-presentations: the relation is measured not flat), regensburg_pediatric_appendicitis
issue 6 (`StationaryRelation`: measured flat), ai4d_lab_tanzania_tourism_classification_challenge issue 11 (`Too Small`
or a kept exception: measured not flat over two batches), and one cross-dataset item on 17 temporal splits below
SPLIT-15's window count without a stated reason.

## 2026-11-19, temporal splits: train floor, least test window and the target number of windows (no container built)

- SPLIT-14: every window trains on at least half the data; a window under half is the curator's exception down to 30%,
  never below (`splits_train_under_floor` is now an error; the core rule of two windows at half and the error
  `splits_floor_core` are gone). The windows under half signed off before stand as recorded exceptions. Every test
  window holds at least 33 scored units, counted as SPLIT-33 counts them (new error `splits_test_too_small`).
- SPLIT-15: the number of windows aims at the splits an IID split of the data would get (SPLIT-33's count for two thirds
  of all scored units), after the use case's window length, step and gap and SPLIT-14's limits; fewer are accepted,
  never under three (new warning `splits_below_target`, answered in the splits comment). Windows do not overlap by
  default; where the target cannot be reached otherwise, overlapping windows are offered to the curator.
- SPLIT-12 lists what the definition derives from the use case and the source (horizon, refit cadence, planning gap
  and label delay, time unit) and asks the splits comment to name each; SPLIT-17 widens noisy windows, never under 33.
- `split_count` in `data_foundry.v2.splits`; the tree's windows questions, definitions.md, the add-dataset and review
  skills and the split auditor follow.
- split_tree.md: the temporal-leaf bullet names what the use case sets (time unit, window length, step, gap); a shared
  answer "The windows" gives the target, the floor and the overlap option; each windows question ends with when it
  answers no. The Split Decisions Atlas follows (v123).
- split_tree.md: a shared windows step (③): each temporal branch asks "Can the <time key> hold at least three test
  windows of the use case's size?"; a no first asks whether a person allows an exception (windows down to 30% training,
  wider windows, or no gap), and only that no reaches the forced step. Too few positives in a window is part of the
  task. The Atlas follows (v124: nine empty leaves "Temporal · with a person's exception").
- SPLIT-16 and TP-9: few positives in a test window are part of the task; only a window without a positive under a
  ranking metric (ROC AUC, average precision, a Gini) is widened or its cut moved. `splits_test_single_class` is an
  error only under a ranking metric (`RANKING_METRICS`), a warning otherwise. seismic_bumps' `Too Small` (2026-09-30)
  rested on the earlier TP-9 wording.

## 2026-11-18, the blind split review: the cross-dataset decisions (no container built)

- sat11_hand_algo_runtime and asp_potassco_classification are both split by problem family (Andrej: "Do both by
  family"). A family is the generator an instance comes from, read off the instance path before it is hashed into
  `instance_id`, which stays the scoring column for PAR10 and is never a feature. Folders that split one generator are
  merged.
  - sat11_hand_algo_runtime: grouped on the new `problem_family` (48 folders, 32 families; Anton's 2003 SAT/UNSAT,
    rbsat's forced/unforced folders, QG6/7/7a/8, two Van der Waerden folders and six more merged) instead of on
    `instance_id`; `UnseenGroup` instead of `Timeless`; 20 x 3 folds, 22-100 of the 184 instances per test fold. The 88
    instances new in 2011 all came from generators no earlier competition used; the instance folds put 91% of the test
    instances' families in training. A split by competition gives one window with half of the rows in training.
  - asp_potassco_classification: grouped on `problem_family` (75 families), which replaces `task_id` (96 class
    folders: the 15 problems of the 2007 competition were stored twice, partly as the same files; HamiltonClumpy's
    five folders, RLP-150/200 and plain/verbose searchTest merged); 25 families per test fold, 10 x 3. On the class
    folders 19% of the test instances (4-45% per fold) had their generator in training. This replaces the split line
    "grouped 3-fold CV over `task_id`" of the next section.
  - `definitions.md` (algorithm selection) and `splits.md` (a `Timeless` example, a SPLIT-33 case) no longer cite
    sat11_hand_algo_runtime as grouped by instance.
- The split tree's gap questions name the step (B): "the time column's smallest recorded step (a date: one day; a
  timestamp: its resolution)" in the event-log and panel questions and in the shared gap answer, "the time column's
  smallest recorded step" in their notes and leaves (`split_tree.md`; the atlas tree, v115, the same). No definition
  changes; cooking_time (issue 3) and medical_facility_operational_data (issue 15) keep their gaps, as implemented.
- The ten catalogue definitions the tree agrees with are confirmed: drug_induced_autoimmunity_prediction,
  nci_aids_antiviral_screen, protein_model_quality_rf_pcp, qsar_aquatic_toxicity, qsar_bioconcentration, qsar_biodeg,
  qsar_fish_toxicity, qsar_oral_toxicity, qsar_tid_11 and splice each carry a "declared split ... is checked" CC line.

## 2026-11-18, stationarity reasoning: framingham and pricing_game_2017 (no container built)

- framingham_heart_study_fhs: `ForcedIIDFromTemporal` stays, now measured: the stationary-relation test on the parent
  teaching file's three exams (the cohort rebuilt at each exam) reads not flat; the `Time basis:` line gives it.
- pricing_game_2017_french_mtpl: `ForcedGroupedFromTemporal` stays as implemented; the multi-year AIcrowd copy needs an
  account, so it is not measured.

## 2026-11-18, the blind split review: further marks (no container built)

- dementia_prediction: time basis `UnseenGroup` instead of `ForcedGroupedFromTemporal` (`WrongDomain` stays): the use
  case is a person's first visit at a memory clinic, so whole people are held out. Split unchanged (stratified 3-fold
  CV over `Subject ID`, 20 repeats).
- asp_potassco_classification: time basis `UnseenGroup` instead of `Timeless`: the use case is a kind of problem not
  seen before, so whole problem classes are held out. Split unchanged (grouped 3-fold CV over `task_id`);
  ASlib's instance folds not followed (as implemented).
- As implemented, with the declared split checked and verdict ship: acquire_valued_shoppers_challenge (the 5-day gap
  and the four windows on `offerdate`; Kaggle's files not followed), lung_adenocarcinoma_metastasis (collection type
  `Experimental Results` kept), bioresponse (`ForcedIIDFromGrouped` kept).
- force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition: the two split issues (windows on
  the completion year; the competition's wells) merged into one, left open.
- coffee_rating_prediction: a one-month gap before each two-month window (`gap=1`): the roaster predicts at
  submission, before Coffee Review publishes the score in its review month; the delay is not stated, one month is the
  smallest gap the monthly dates allow. Window count and train shares to be re-checked by `dataset check`.
- As implemented, with the declared split checked and verdict ship: bad_customer_detection (random folds,
  `StationaryRelation`), california_house_prices_2020 (three windows in sale order, no gap).

## 2026-11-18, the stationary-relation test as a probe (no container built)

- SPLIT-32 says what a relation measured flat is: on each of the newest three periods, a forward model (trained
  before the period) against a contemporaneous one of the same size that holds the period's other half, both scored on
  the same random half of the period over five seeds, with LightGBM and a tabular foundation model. A period is not
  flat when the forward model's loss exceeds two SDs and a floor (1% of the distance from the contemporaneous model
  to a constant), flat when two SDs stay within ten floors and the model has skill, inconclusive otherwise; a class
  share that moves by a factor of two (p < 0.01) is not flat. The relation is flat when, for a model with skill in
  every period, the gap averaged over the periods has two SDs within ten mean floors and no period is not flat
  (pooled, so a small set gets the evidence of all its periods; Andrej). Inconclusive counts as unmeasured: the forced tag stays
  unless a person gives `AssumedStationaryRelation` a reason.
- `leak_probes.py --stationary-relation` runs it (`curation_probes/stationarity.py`; Kumo-Tabular with
  `--foundation kumo`, from the optional package `structured-data-models`); `checks_and_probes.md` describes the
  procedure ("The stationary-relation test"); `tests/test_stationary_relation.py` covers flat, drifting, recording
  change, no signal, unordered periods and units.

## 2026-11-17, the blind split review: Andrej's first marks (no container built)

Every v0.2 definition was walked through the split decision tree without its current split; the review page asks
where the leaf differs from what ships or from a credible source split.

- airfoil_self_noise, electric_motor_temperature_prediction, huesken_sirna_efficacy: time basis `UnseenGroup`
  instead of `Timeless`. Each use case meets a group the data does not hold (an untested airfoil size and angle; a
  driving session not yet run; a gene without efficacy measurements), and each split already holds that group out.
  Splits unchanged; the `Time basis:` lines say so; the READMEs and containers need a rebuild for the metadata.
  `split_tree.md`: electric_motor_temperature_prediction moves to the panel's "new units" leaf.
- 5g_energy_consumption and video_transcoding_time_prediction: the declared split stays; the source's split is not
  followed.
- homesite_quote_conversion: label completeness at the release end measured (the last 7, 28 and 56 days convert at
  18.5%, 19.0% and 18.8%, against 15.3-20.3% per month since 2014); it gives the shipped split, no gap.
- The declared split is checked on 97 records: the 93 where the tree, walked blind, reaches the split that ships,
  and 5g_energy_consumption, electric_motor_temperature_prediction, huesken_sirna_efficacy and
  video_transcoding_time_prediction (split marks).
- infrared_thermography_temperature: collection type `Dated Event Log` instead of `Experimental Results` (subjects
  screened one by one at a health centre, each visit dated); SPLIT-34's case list (rule 3 and the counts) and
  `split_tree.md` (its example and departure row) follow. Its split stays open (windows on the visit date).
- As implemented, with the declared split checked: aeolus_rebuilt,
  airqo_low_cost_air_quality_monitor_calibration_challenge, anes_voting_2026, apistox, caracas_cervical_cancer, maps_router_eta, onlinenewspopularity (the source's split or
  the record's type not followed). Verdict ship: 5g_energy_consumption, airfoil_self_noise, airqo, anes_voting_2026,
  apistox, caracas_cervical_cancer, maps_router_eta.
- Review issues written and left open, nothing changed in the definitions: body_density_prediction and sarcoma (their
  collection type against the rule on undated people data), superconductivity (windows by first report year against
  the source's stated scope), ai4d_lab_tanzania_tourism_classification_challenge (what the two folds group on) and
  horse_colic_survival (how many windows its 344 admissions allow).

## 2026-11-17, the split workflow in the agent processes, and missing time basis lines (no container built)

- Screening: the screening block gets a `Split:` line (the leaf of the decision tree, the answers, the open
  questions) next to the collection type; `/review-screened-candidates` shows the curator the type and the leaf.
- `/add-dataset`: a collection fact or type the data contradicts is corrected on the record, with the evidence; Step 8
  keeps the tree's examples and its table of departures current. `/review-added-datasets`: a `change` mark on a split
  walks the tree and keeps the tree current. The precedent checker reads the definitions under the same leaf. The
  review page shows the record's collection type and takes its tag lists from `data_foundry.schema`, which now holds
  the seven collection types.
- `Time basis:` lines for eleven forced definitions that had none (`dataset check` warned): account_debt_south_africa,
  allstate_claim_prediction_challenge_1m, australian_vehicle_insurance_2004_2005, frempl_french_motor_personal_line,
  huntprohibited_1m, liberty_mutual_fire_peril_loss_cost, numerai28_6, open_university_learning_analytics_dataset,
  pricing_game_2016_french_fleet, regensburg_pediatric_appendicitis and
  spanish_motor_insurance_coverage_level_2022_2024. Four existing split bullets became the line; the others restate
  the reason their notes give. Splits unchanged; metadata only.

## 2026-11-17, gossis_icu_hospital_mortality and regensburg_pediatric_appendicitis (Andrej's decisions, no container built)

- gossis_icu_hospital_mortality: `UnseenGroup` instead of `ForcedGroupedFromTemporal`. It holds out hospitals because a
  severity score is used at hospitals its developers never saw; the stays carry no date, so a later period at a known
  hospital stays untested. Split unchanged; needs a rebuild for the metadata.
- regensburg_pediatric_appendicitis: record facts `Time: Inferred` instead of `Time: Dated`, and `Clinical Study`
  instead of `Dated Event Log`: the release has no dates, only two periods told apart by the ultrasound case numbers.

## 2026-11-17, the split decision tree from the collection type, final (no container built)

- `split_tree.md` (SPLIT-36) is regenerated from the final tree: use-case questions first under every collection type;
  shared steps written once (the catalogue's family-key step; the ForcedFromTemporal step, which first asks whether the
  arrival order can be reconstructed, then whether too few positives make the task `Too Small`, then for a measured or
  a person's reason, then periods, new units and rows); windows questions that follow SPLIT-14, SPLIT-15 and SPLIT-17;
  the pricing period folded into the scoring date; ten definitions listed that ship another split than their leaf.
- SPLIT-8: whole periods held out before the entity, the entity only where the use case meets new entities, a
  measured flat relation or a person's reason in place of the forced tag. SPLIT-32: `StationaryRelation` only where
  the windows cannot be built; `Timeless` also for a catalogue whose time changes only which items are held;
  `AssumedStationaryRelation` also at one moment. SPLIT-37: a catalogue without a family key is `Timeless`, random or
  grouped by the item, without `ForcedIIDFromGrouped` (SPLIT-35 names catalogues as outside it). definitions.md follows.
- No definition changes; the departures are for a reviewer.

## 2026-11-16, wine_world_cost: the use case kept as a merchant's listing decision (Lennart's decision, no container built)

- Review issue 7 (whether any real use case exists), A: kept, fit approximate. The actor is a UK wine merchant's buyer
  who, offered a wine from a producer the merchant does not stock yet, estimates the shelf price it would sell at, to
  decide whether to list it and what supplier price that price point allows. The trade fixes the price point first and
  works the supplier price back from it, so the merchant's costs set its margin, not the price.
- `use_case`, the last sentence of `fit_reason`, the curation bullet on the use case and the grouping definition
  rewritten; README regenerated. Text only: the data and the split are unchanged.
- The record: the AI's answer, Lennart's turn and the resolution in issue 7, a CC line, `Main points` updated.

## 2026-11-16, regensburg_pediatric_appendicitis kept with fixes, no longer retired (no container built)

- Lennart, 2026-11-16, and Andrej: the label of the children not operated is an outcome, not the surgeon's decision.
  They were observed in hospital, with ultrasound and without antibiotics, and discharged once they improved; a model
  of the decision to operate ranks the label at ROC AUC 0.904 because surgeons operate on the children who look
  severe. A model of the Düsseldorf cohort, where nearly every child with appendicitis is operated, expects at most
  about 9 complicated cases among the 82 children with appendicitis not operated (the label has none), so the
  follow-up label misses a few, all in one direction. The record is `Yes` again with `Class-dependent Recording`;
  `No Good Target / Scientific Discovery` is removed and the folder restored.
- `dataset.py`: the use case flags children likely to have a complicated appendicitis at admission, for urgent
  surgery and planning (it was the choice between surgery and conservative treatment, the choice that sets the label
  of the children not operated). Rebound tenderness on the right and the three urine tests are dropped: their gaps
  mark the operation (missing for none and 18% of the children not operated, 50-59% and 30-41% of the operated) and
  their values add nothing. Age, BMI and the neutrophil share are written at the precision of the measured values
  (`MEASURED_PRECISION`): BMI's format marked surgery, the neutrophil share's the class, and 8-decimal ages the
  2016-2018 period. The fit stays approximate and names the follow-up label, the 37% operated and the Düsseldorf
  estimate. `US_Number` stays dropped, now for its real reason: a case number assigned in blocks by the children's
  group. Two free-text findings are written in one spelling (`LOCATION_SPELLINGS`, `NOTHING_FOUND`): the lymph-node
  location was abbreviated only for children not operated and spelled out only for operated ones, and "nothing found"
  in the gynaecological findings was written out only for operated children (the text alone told the two apart at ROC
  AUC 0.572, 0.527 after; the full model scores the same).
- Split: random, now tagged `ForcedIIDFromTemporal` with a `splits_comment`. Admissions run over 2016-2021 and the
  period matters (complicated 12.0% against 18.8%), but only two periods can be told apart, too few for three test
  windows. Training on 2016-2018 and testing on 2019-2021 costs TabPFN 3.5 0.004 ROC AUC and 0.07 log loss against
  random splits of the same sizes.

## 2026-11-16, BENCHMARK_CHANGES_TODO.md: the scorer of `net_revenue_at_cost` (no container built)

- New item for the TabArena side (Lennart, review of PR #100): `net_revenue_at_cost` has no fixed best value (the
  oracle's changes per fold) and goes below 0, while TabArena's error is `optimum - score` and bencheval refuses
  negative errors and takes ratios of them. Check whether the wrapper and the leaderboard need a refactor, or
  normalize the metric by the oracle's revenue in Data Foundry. Its baselines are in the item: mailing nobody
  (every prediction at or below $0.68, negatives included) 0, mailing everyone 0.111, the cup's winner 0.153 per
  donor.
- The metric table lists `net_revenue_at_cost`; the adapter item says the spec carries no `optimum`.

## 2026-11-16: Repair custom temporal definitions and verify both builds

- Rename the working-copy definitions to `duolingo_spaced_repetition_recall` and `fugaku_hpc_job_failure`, matching
  their records and raw-input owners. Plain names support custom capped splits; the collection's `_1m` suffix
  selects automatic sampling of full training history. Update record pointers, current outcome headers and the
  benchmark method-check reference. Historical reports and build/source identities remain retained.
- Keep the approved fixed training draws and test caps. Apply the current temporal sampler to the test sides after
  explicitly drawing the training rows with the original seed and class quotas. `SplitPlan.before_sampling` retains
  eligible history after label-availability filtering; the unchanged temporal floor is evaluated before the draw.
  Validate matching folds, integer/unique/in-range positions and disjoint sides. Existing default behavior is unchanged.
- Build both from clean source `a6a4ac56259a656b235696d1e74d0a8c36f68f68`:
  - `duolingo_spaced_repetition_recall`: UUID `01a1e3a8-8cac-768b-9020-b03d7cb94769`, checksum `v2:8c78ceb1edbf5b54d0dbbe689e14fcc84fc1f0a6bea2db3f488d6135b0d192ab`, 1,429,456 rows.
  - `fugaku_hpc_job_failure`: UUID `01a1e3af-55a4-7df0-bd28-5009e8991055`, checksum `v2:4cfcfaad3da1a6271ad90e17ac9589a303bd8573baf5fe23acdd52e508f09f8d`, 2,500,499 rows.
- Saved reload and separate traced-input-only checks reproduce both checksums, with zero errors/warnings.
  Fugaku retains two informational heavy-check skips. Three regenerated Fugaku prepared tables are byte-identical
  to the archived inputs. Every final value/dtype/category/order, predictor, label, metric and ordered fold matches
  the prior accepted containers, so their dated scientific/model evidence is reusable without new fits.
- Full suite: 2,543 passed, 301 skipped, 44 library warnings. All three previously reported failures are fixed;
  fixed-membership and eligibility-validation regressions are included. No check was skipped to hide those failures.
- Only these two current builds were refreshed. The remaining five PR59 cards stay marked stale; documented
  downstream method checks remain pending. No data or container is committed, and the draft is not merged.

## 2026-11-16: Make curation reports portable

- Remove execution-system status, private run paths and collection references from the review reports and comments. Keep the scientific findings, numerical results, source/build identities, curator decisions and issue resolutions.
- Leave dataset definitions, generated cards, data, models and splits unchanged. Existing current-main API migration and test failures remain open; this documentation cleanup does not resolve them.

## 2026-11-16: PR59 rebased onto current main (Myunghwan)

- Rebase the existing draft onto `aaf96ffbb`, retaining the seven accepted datasets, six deferrals, QoS rejection
  and November 12 SuperLender redistribution exclusion. Preserve both sides of shared documentation conflicts.
- Move the seven full reviews into their curation records with the maintained migration script. Preserve every
  issue, curator turn and panel response; remove the folder copies. Move legacy provenance fields into `Source`
  declarations, retaining their literal values. Clear the rejected SuperLender record's priority and keep its
  historical metric exception in the current Cases-table vocabulary.
- Keep the historical build UUIDs/checksums and original source/build commits. Mark the generated cards stale;
  no data build, model fit or claim change is performed. Raw inputs removed by the November 12 retention cleanup
  are not claimed to have been rechecked.
- The accepted Duolingo and Fugaku training caps remain unchanged. Current main's full-history budget protocol
  needs separate migration/requalification: Fugaku's custom `_1m` declaration is rejected, Duolingo's legacy
  sampler call and variant pointer require repair. These are open compatibility gates, not new curator decisions
  or accepted exceptions. Keep the PR draft until they are resolved.

## 2026-11-13, wine_world_cost: split by producer, use case reframed (Andrej's decisions, no container built)

Andrej's decisions of 2026-11-10 and 2026-11-11 on the dataset's review.

- Split grouped by producer, random before: the data have no producer column, so a `Producer` key is read from the
  title by a rule and two hand-made tables fix what it gets wrong; all 1,279 titles were checked by hand (615
  producers, 1 to 35 wines). Under the random split 64% of the test wines had a wine of their producer in training.
- Use case reframed: a producer, importer or buyer estimating the UK shelf price of a wine not on the list, not the
  shop, which prices from its costs.
- The shop's sales copy stays as part of the task, with an approximate fit; the whisky and the tequila stay
  (1,279 wines, as implemented); the one sentence quoting a wine's own earlier price is removed.
- The record: `original_source` Kaggle (was Other), `Grouped (NON-IID)`, the review in `## Review`.

## 2026-11-13, three datasets retired after review (no container built)

- Each record is `No (Retired)` with its reason marker and a CC line giving the evidence; its review moves into the
  record's `## Review`, its folder is removed and `v2_path` cleared. `DF: Yes`, the other tags and the pinned
  BeyondArena containers stay.
  - `naticusdroid_android_permissions_dataset` (TabArena v0.1; `Data Quality Issue` beside `Selection Bias`, Andrej,
    2026-11-13; reason restated by Lennart, 2026-11-16): the malware families are the real groups and the release
    cannot recover them (SPLIT-25). A few AMD families make up most of the malware and their variants request nearly
    the same permissions, so test malware has family siblings in training; the UCI file has no hash, package name or
    family to hold them out, and grouping on the permission set is barred (SPLIT-24). The two collections of different
    periods (benign from AndroZoo, malware from AMD, families of 2010-2016) keep `Selection Bias` as a concern flag,
    and the exact lookup is fixable; neither is the reason. `kronodroid_android_malware` (dated apps of 2008-2020, 240
    families) is the replacement candidate.
  - `obesity_estimation` (`No Good Target / Scientific Discovery`, Andrej, 2026-11-11): the source's own label is the
    body mass index class computed from weight and height, so the published task is circular; without them, nobody
    predicts a body mass index from habit answers where a scale is at hand.
  - `tour_travels_churn` (`AHDS`, `Missing source information`, Andrej, 2026-11-06): in the Kaggle file's row order
    every column but age, the label included, is one of 22 rules of the row number; the generator used as a
    classifier beats all 40 benchmark methods on every split (1 - ROC AUC 0.0210 against 0.0317 for the best).
- Guidelines: provenance.md names tour_travels_churn as a PROV-3 case and notes it under PROV-2, where it had been kept
  on the untraced-upload rule; selection.md says the same. splits.md names naticusdroid_android_permissions_dataset
  as a SPLIT-25 case, and selection.md as a second dataset retired for another reason that keeps its `Selection Bias`.

## 2026-11-13, pva_revenue_prediction_kddcup98: the cup's gift amount and net revenue (no container built)

Andrej's decisions of 2026-11-11 and 2026-11-12 on the dataset's review.

- Target `TARGET_D`, the gift in dollars (0 for the 94.9% who did not give), regression, scored by the new custom
  metric `net_revenue_at_cost` with cost $0.68: the KDD Cup 1998's rule, the sum of (gift - $0.68) over the donors
  predicted to give more than $0.68, divided by the number of test donors. Before, the definition shipped the
  response flag `TARGET_B` with ROC AUC as a stand-in; `TARGET_B` is now dropped as a copy of gift > 0.
- `RDATE_k` and `RAMNT_k` (k = 3 to 24) blanked where the receipt is dated June 1997 or later, after the mailing the
  target is about: 61 cells of 60 donors.
- The random split stays: a `Time basis:` line says every row is about the one June 1997 mailing and why a split on
  the donor dates would test new kinds of donors, not a later mailing.
- The record: `problem_type` Regression, the review in `## Review`, the decisions as CC lines.
- The definition changes the container (target, problem type, metric, columns); it needs a rebuild.

## 2026-11-13, thyroid_discordant_archive replaces thyroid_discordant (Andrej's decision, no container built)

- `thyroid_discordant_archive` added: the Garvan Institute's thyroid test requests of August 1984 to January 1987
  (UCI `thyroid0387`, 9,162 requests after 10 repeated entries), whether the laboratory commented the results as
  discordant (report code R, 2.2%), split by the request date taken from the record id: three four-month test windows
  from February 1986 to January 1987, each trained on every earlier request. Its review is in its record.
- `thyroid_discordant` retired: `No (Retired)` with `Duplicate`. Its 3,711 rows are a subset of the same archive,
  without the request date; the archive version holds the same task with 197 discordant results instead of 58 and a
  dated split. Its folder is removed and `v2_path` cleared.
- 2026-11-16, Lennart's review: the temporal split is kept. The splits comment adds that the source split by time
  too (the zip's ann-thyroid files, Quinlan's 1987 case-study data, train on requests of 1985 and test on those of
  1986) and that training on earlier requests scores like random training rows of the same size. The record gets
  `DF: Yes`; the README is regenerated (27 bundle checks on main).

## 2026-11-13, kdd_cup_09_appetency: the cup's large set, cleaned (Andrej's decisions, no container built)

- The definition reads the cup's large training set: the same 50,000 customers and appetency labels (890 buyers)
  with all 15,000 features Orange released instead of the small set's 230. On the same customers LightGBM scores
  ROC AUC 0.877 on the large set's columns against 0.820 on the small set's (5-fold CV x 3).
- Dropped (CLEAN-5): 109 empty and 1,422 constant columns, and 580 exact or scaled copies of an earlier column (the
  first of each group kept; the seven copies found in the small set fall into these groups). Presence flags stay.
- Dropped as generated: `Var5963` (the variable of the cup's artificial toy target) and `Var11750`, both uniform and
  without signal. 12,887 features remain (12,729 numeric, 158 categorical).
- The random split stays, with a `Time basis:` line: one extract of Orange's customer datamart, the purchase read
  after it in a window the source does not state.
- The record: the review in `## Review`, the decisions as CC lines. The container changes (columns, size); it needs a
  rebuild.

## 2026-11-12 (SuperLender excluded from redistributable contribution)

- Myunghwan rejected `loan_default_prediction_challenge` for this release: the original DSN/Zindi challenge Rules / Datasets and packages prohibit redistribution to nonparticipants, including public GitHub/Kaggle uploads. Source: https://zindi.world/competitions/data-science-nigeria-challenge-1-loan-default-prediction (checked 2026-11-12). No applicable source-owner permission is established; a participant copy does not grant it.
- Set the record to `No`, remove its working-copy package and clear `v2_path`. Preserve earlier scientific acceptance, qualification and build history; this release decision supersedes ship acceptance without asserting a scientific defect. Raw inputs and existing containers remain local and untouched. Reopen only with suitable redistribution permission or a licensed source.

## 2026-11-10: Chromophore integrated into the accepted draft batch

- Add the curator-accepted and built `chromophore_optical_properties_db` package, preserving the clean source/build commits and resolved review history. Its generated definition, README and REVIEW are byte-identical to the verified build version; no dataset build or model fit is repeated for integration.
- Preserve the existing seven accepted packages, including the concurrent Papyrus addition, all decision-only records, shared history and main-branch framework changes. Add only the Chromophore record/package and scoped shared documentation.
- Mark the accepted record `DF: Yes` for the PR while retaining the official claim mirror until merge. The one-name no-steal claim update refreshes its completed build/PR note and expiry, preserving stage and original claim time.

## 2026-11-10: Chromophore built and reproduced

- Built the accepted `chromophore_optical_properties_db` definition at clean Git revision `8a50be6ccb71d6b8fb77047ba7603028dd37e596`: format 2, 17,510 rows, three predictors, 3,335 groups and nine folds. UUID `01a1c4ae-5ada-74a4-b90e-d5924662a442`; checksum `v2:97decdfc67653a344bdbc617300599730e279e24d81cdd2d821e68525f89ccb2`.
- Saved-container reload and checksum verification pass. The complete ordered frame and all nine ordered train/test memberships equal the accepted qualification; no new task-probe sweep was needed. Existing signal and family-variation findings remain applicable.
- The build read one pinned CSV (3,213,377 bytes). Reproduction using only that traced input gives the same checksum; a local raw-input ZIP with SHA256 manifest was verified. No containers or raw data enter Git, and no previous container was removed.
- Native build has zero errors or unaccepted warnings; the specific accepted gas/no-solvent warning and conflicting-response information are unchanged. Tests: 2,017 passed, 286 skipped; exact CI lint scope passes. Repository-wide lint retains pre-existing legacy-notebook findings outside CI scope; no unrelated formatting changes were made.
- This selected local build preserves the curator's 1A/2A, declared RMSE and gas acceptance. The active claim stays until normal integration; no push or publication is included.

## 2026-11-10: Chromophore accepted by curator

- Myunghwan chose "1A, 2A, RMSE as declared, accept gas warning, ship" for `chromophore_optical_properties_db`. Independent decision-register/precedent review found zero conflicts; no rule exception or amendment is required.
- Keep the implemented input/target weighting (193 removals; only 50 full-source-record repeats; 143 additional weighting removals) and retain 61 conflicting input sets / 124 current rows with approximate fit and unresolved individual causes. Preserve all qualification and panel history; resolve both numbered issues without removing them.
- Record fallback RMSE as checked and accept only `dataset_smiles_column` for the 20 gas observations with no solvent molecule. Regenerate the README through the native check. Data, target, predictor contract, metric and grouping/fold logic remain unchanged; existing fitted evidence remains applicable.
- Scientific acceptance only. The dataset stays unbuilt and locally uncommitted with the active claim preserved; no build, push or publication follows this verdict.

## 2026-11-10: Papyrus addition to the existing curation draft (Myunghwan)

- Integrate the accepted, verified Papyrus package into draft PR59, retaining original clean source/build commits and exact definition/generated report/full review. Set the record's DF:Yes integration proposal while retaining ownership/WIP until main.
- Refresh only Papyrus's claim note and expiry, preserving Myunghwan, triage and original claim time. All six previous accepted packages and prior rejection/holds remain unchanged. No new build/model, data upload, collection registration, ready transition or merge.

## 2026-11-10: Papyrus requested build and local commits

- Build only `papyrus_bioactivity`: format 2, UUID `01a1c4a3-5dd9-7593-8c3b-19181baab684`, checksum `v2:08eb2e46164bb6dbb4f13509ecae23b7f124da5557b178805cc24bb11ddaf47c`, from clean accepted-definition commit `f3f5797fde2b9cd7eeca788bb5bbf35e5f905499`, using pinned Data Foundry runtime `9048f36a1bcf7da3687fde04b18ef79cd7a1201e`. Preserve all 692,017 rows, seven inputs, three scaffold folds, fallback RMSE and pointwise protocol. Zero build errors/warnings.
- Saved reload and a check from only traced inputs reproduce the checksum. Independently regenerate both prepared tables from the original publisher inputs in private scratch; every value/dtype/order matches. Manifested local backup: 5 files, 856,881,288bytes, archive/source hashes verified. No input/container enters Git.
- Built rows, labels, features, order, splits and saved prediction labels exactly match qualification, so existing models/probes remain applicable. No new sweep or retraining needed. Checks: 2014 tests passed/285 skipped; pinned Ruff, records/pointers, review parser and diff checks pass. Full catalog retains 17 pre-existing RowBudget import failures; owned-definition import passes.
- Local build/commit only; current claim and Yes/WIP(DF)/priority3 retained. No DF:Yes, registry membership, claim release, push, PR or merge. Other staged records and datasets untouched. No superseded Papyrus container existed to remove.

## 2026-11-10: Papyrus scientific inclusion accepted (Myunghwan)

- Record Myunghwan's explicit "ship it" on the completed `papyrus_bioactivity` review, keeping fallback RMSE as declared. Independent consistency review finds no departure or additional issue. Preserve original source means, all692,017rows/seven inputs, scaffold folds, repaired label-independent ordering and pointwise prediction restrictions.
- Scientific review is complete; retain approximate assay/endpoint/stereo/cohort/sequence limits and the distinct protein-conditioned-task rationale with864same-thrombin matches. Preserve the full review history, Yes/WIP(DF), priority3 and current reservation.
- No definition/generated README/data/model/split change, build, curation commit, DF:Yes, claim release, push or PR update. Ready for a separately requested build.

## 2026-11-09: Chromophore qualification for added review

- Added `chromophore_optical_properties_db` from pinned Figshare v3 experimental measurements: first absorption-peak wavelength in nm, two typed SMILES inputs and medium state, fallback RMSE and approximate fit.
- The implemented repeat policy retains 17,510 rows / 6,498 dyes / 3,335 groups. Join dye scaffolds by nonempty InChI and canonical tautomer identity; all nine current folds pass tested identity separation. Historical pre-correction scores remain separate.
- Native checks: 27, zero errors, one proposed gas/no-solvent warning. Completed task, leakage, raw, dtype and bounded group probes, strict train-only diagnostics and full independent panel with debate, mediation and cold editing. Strict exploratory LightGBM mean RMSE 56.655 nm versus native mean baseline 106.481; held-out-family variation remains material.
- Two independent curator choices remain: equal-response multiplicity (193 input/target repeats versus 50 full-record repeats) and retention of differing responses (61 sets / 124 current rows). Priority 3; earlier source-count, metric-origin and scope claims are corrected in the dated assessment. No human final-inclusion mark, container build, commit or publication.

## 2026-11-09: Papyrus pooled bioactivity qualification (Myunghwan)

- Add `papyrus_bioactivity`: 692,017 original mean-pChEMBL labels across 5,057 proteins, seven intrinsic compound/protein inputs and three scaffold-disjoint folds. Retain recognized complete source means; no new aggregate or Ki-only cut. Explicit approximate pre-assay structural generalization, without chronological validity.
- Repair inherited label-dependent row ordering using a known-input sort and fixed shuffle, confirmed by independent attacks and full target-perturbation controls. Merge exact source-connectivity aliases before splitting; mask unknown classification. Keep train-fitted transformations and frozen per-query inference, excluding held-out-record statistics.
- Full independent panel recommends inclusion after applied documentation fixes, with zero separate issues. Strict bounded LightGBM RMSE0.977244 versus converged Ridge1.080116 and protein mean1.130486; final27checks pass without warnings. Document mixed-endpoint/stereo/cohort/sequence limits and864 same-thrombin overlaps under the distinct protein-conditioned-task rationale.
- Record remains WIP(DF), priority3, with human inclusion verdict pending. No build, container, curation commit or publication.

## 2026-11-09: Football deferred by curator

- Myunghwan deferred `football_match_probability_prediction` because the demonstrated incremental model-performance gain is weak. Set `TBD -> 2nd Tier` / `DF: Suspended`, preserving priority 4, the settled ordinary-temporal choice and all exploratory evidence.
- The bounded study gives engineered LightGBM log loss 1.018451 versus logistic regression 1.023423 (0.486% reduction, wins two of three windows), and best tested heuristic 1.056243. Preserve the measured small gain and model/preprocessing limits; no scientific rejection, No Signal/Trivial marker or general gain threshold is inferred.
- Release the named active reservation through the official workflow. Publish only this decision record and changelog to the existing draft; no Football build, exploratory package or raw data is published.

## 2026-11-09, Meituan addition to the existing curation draft (Myunghwan)

- Integrate the approved forecast-free Meituan package into existing draft PR59, preserving original build/source commits and all five prior dataset packages plus rejection/hold decisions. Set the accepted record's DF: Yes integration proposal, retaining its actual ownership/WIP mirror. No new data, split, feature, model or build change. Separate draft PR66 is superseded.

## 2026-11-09 (SuperLender addition to the existing curation draft)

- Add the explicitly accepted, locally built SuperLender package to draft PR #59 alongside its existing four accepted datasets. Preserve both SuperLender commits and the original clean build revision in ancestry; all three package files match the verified source exactly. Keep AUROC, 4,368 distinct scored borrowers, 32 predictors and the nine borrower-disjoint random folds, with ForcedIIDFromTemporal/approximate limits.
- Set the accepted record's DF: Yes proposal and clear its settled TBD placeholder, retaining the actual Myunghwan/triage WIP mirror until merge. Refresh only this named claim's note and expiry; preserve its stage and original claim date.
- Resolve shared README/CHANGELOG insertions by retaining both candidate histories. The existing four packages, prior No/hold decisions and newer XuetangX hold remain unchanged. No data/container upload, new build/model fit, collection registration, merge or claim release is performed.

## 2026-11-09, Meituan build and verification (Myunghwan)

- Built the approved forecast-free acceptance-time task: 568,545 rows, 15 features and three future-day windows. Container `01a1c240-670c-7619-accd-dcfb6e721d9c`, format 2; checksum `v2:1c8113474925271ced300ea5c8142a758859f26f0fc76c69aa8306cf3a03c594`; clean definition commit `3762163a`.
- Saved container reload and checksum verification pass. A check from the one traced raw CSV reproduces the full checksum; typed data and every ordered train/test array match the qualified definition. No new task sweep: the recent forecast-free qualification has identical rows and splits.
- Zero errors and zero unaccepted warnings; retain the curator-approved 62-row unused-tail warning and conflicting-profile information. No new scientific issue. Traced input backup remains local, outside Git.
- Full tests: 2,017 pass and 286 skip. Repository-wide lint reports inherited issues in unchanged files; changed Python passes lint and formatting. No unrelated formatting fixes.
- First container for this task; no superseded container removed. No raw data or container committed, and no push or publication requested.

## 2026-11-09, Meituan forecast-free primary (Myunghwan)

- Curator chose independent delivery-time prediction without either platform forecast. Remove both derived forecast features; recorded promise remains only an external baseline. Preserve accepted-at point, total target, prebooks and strict all-event training cutoffs. Requalify the changed feature set; assisted results remain sensitivity evidence. No build.

## 2026-11-09, Meituan human review page (Myunghwan)

- Corrected issue-body indentation so the supported collector separates the short problem from its evidence and options. No task, data or split change; the local page is scoped to Meituan, excluding unrelated cross-dataset issues.

## 2026-11-08 (SuperLender requested build and local commits; built November 9 UTC)

- Built only `loan_default_prediction_challenge`: format 2, UUID `01a1be30-45b2-71ef-901f-e94be6c0c4dd`, checksum `v2:322cbc2623bd4067697bf91c009aec047dedc6b204ba35d8c6bd16cd861dc120`, from clean definition commit `73360580f6752ec1713d2d7d0e8d11e4d4efafcf`. Preserve all 4,368 labeled rows, 32 predictors, approved context ROC AUC and the exact nine ForcedIIDFromTemporal/approximate random folds. Fresh raw-ID lineage confirms zero borrower overlap in every fold.
- Save/reload verification and a check from the four traced raw inputs reproduce the checksum exactly; zero errors and warnings. The local input backup contains 4 files (5,003,658 bytes). Native scorer checks and fold hashes match qualification. No full model/probe rerun was needed because rows, labels, features and splits are unchanged.
- Tests: 2,017 passed, 286 skipped. Pinned Ruff lint/format, strict record validation and diff checks pass. No unrelated definition was rebuilt, no prior container was deleted and no raw data or container enters Git.
- Local build/commit only. Claim remains held for integration; no DF: Yes, registry membership, push, PR, merge or data redistribution is applied. Original-source redistribution permission remains unresolved and separate from scientific acceptance.

## 2026-11-08 (SuperLender explicit ship verdict)

- Myunghwan explicitly said 'ship this', confirming the completed review's default-ship disposition after independent consistency review. Preserve context ROC AUC, Random (IID)/ForcedIIDFromTemporal approximate evaluation and all previously approved limitations. No recipe, data, predictor, label or split change.
- Clarify the metric Cases row: the exception is to MET-4 only; MET-11's context-origin requirement is followed, not excepted. This corrects the decision register's exception-to-Must classification without changing the approved metric or general rules.
- The verdict accepts the definition for a later requested build under review-added-datasets. Keep the existing ownership claim and preserve resolved issues and historical panel; no build, source commit, publication, DF: Yes or claim release was performed.

## 2026-11-08 (SuperLender split-field choice and review completion)

- Myunghwan accepted random or temporal evaluation with care about borrower overlap. Keep the existing ForcedIIDFromTemporal/approximate random splits and align the record's required_split to Random (IID), after independent actual-mark consistency and a fresh raw/native-ID check: 4,368 scored borrowers and zero train/test borrower overlap in all nine unchanged folds.
- All numbered issues, metric and record fields are settled. Apply the current procedure's default ship disposition: ready for a separately requested build. Preserve resolved issues and historical panel, retain the ownership claim, and leave DF: Yes for integration. No recipe, data, labels, predictors, split indices, build or source commit changed.

## 2026-11-08 (SuperLender curator metric choice)

- Myunghwan chose AUROC after discussion of the majority accuracy baseline and source error-rate scoring. Declare context `roc_auc`, preserving the computable original and documenting the case-specific MET-4 departure after independent consistency review. No general metric rule changes.
- Data, Good/Bad labels, 32 predictors, cleaning and all nine forced-IID folds remain unchanged. Required_split still awaits its own mark; no overall ship decision or build is inferred. Issue 4 closes with the metric choice; issues 1–3 and the original panel remain as history. Regenerate README and rerun affected checks.

## 2026-11-08 (XuetangX curator hold)

- Myunghwan deferred XuetangX MOOC dropout despite its value: the raw records are activities with one dropout
  label per learner-course enrollment, so constructing tabular samples requires chosen aggregation and further
  task design. Aggregation is not adopted by default; the candidate is not straightforward enough to pursue now.
- Record `TBD -> 2nd Tier` / `DF: Suspended` and preserve prior screening, qualification and curator history.
  Source timing remains unaccepted; no proven leakage or poor-data rejection is inferred. The official
  reservation is released. Revisit only on explicit curator reconsideration of a suitable tabular task.
- This update publishes the decision record only. Exploratory definition, data and detailed reviews remain
  local; no XuetangX dataset package, build or container is added.

## 2026-11-08, Meituan accepted-at and interval boundary (Myunghwan)

- Curator confirmed acceptance-time prediction and requires every observed training event before test acceptance. Explicitly verify all six event clocks are covered by the delivery-time guard, and assert training ends before every test acceptance. Data, features and split memberships are unchanged; recheck evidence before reusing scores. No build.

## 2026-11-08, Meituan delivery duration (Myunghwan)

- Added `meituan_food_delivery_time`: 568,545 accepted orders, 17 features, acceptance-time ETA updates with total placement-to-delivery minutes, and three future-day windows using only labels known at each midnight refit. All prebooked orders remain.
- Native checks: zero errors, one explained unused-tail warning (62 orders); task probes have no flags. Full independent panel leaves one curator question about forecast snapshot availability. Definition, generated evidence and review are local; no container built.

## 2026-11-06 (SuperLender current-workflow review preparation)

- Carried the qualified SuperLender definition and Myunghwan's applied keep/keep/accept decisions from the preserved 1964e1b2 checkout into an isolated checkout at 9048f36a. The current upstream candidate record had no intervening changes. The definition and existing data recipe are unchanged; no overall inclusion, split-field or metric mark is inferred.
- Restored resolved review issues 1–3 with their original November 5 decisions, following the current history-retention convention. The original full panel remains. The record still has '?' for required_split and the definition remains approximate forced IID. No container was saved or dataset commit made.

## 2026-11-06 (combined accepted datasets and curator decisions)

- Integrate the four accepted GeoAI ground-level NO2, Economic Well-being, Duolingo session-performance and
  Fugaku job-failure packages. Preserve each verified source/build commit in history and its generated build card.
  Exact definitions, data protocols and source evidence are unchanged; independent split-case notes and the
  Duolingo prediction-protocol follow-up are retained.
- Add `DF: Yes` bookkeeping for accepted records while retaining their actual claim/WIP mirrors until integration.
  Remove Fugaku's stale AI-filled verification tag after the recorded curator approval and completed reviews.
- Record QoS as `No` / `Not Representative`, and AirQo African, Fannie Mae, DESI and Busara as temporary
  `TBD -> Yes` / `DF: Suspended` holds. Preserve previous comments, attribution and reopening conditions.
  Held reservations are released through the official claims procedure; accepted reservations remain until merge.
- Raw data, containers, private evidence packets and local archives remain outside Git. No scientific task,
  cohort, split or metric is changed by this integration.

## 2026-11-06, verified Fugaku build

- Built `fugaku_hpc_job_failure_1m` as `01a1ae4e-b3ba-76cc-8c72-d588a0a10bab` from clean source
  `c84f9b391016b94a8168083ff6b3e39ff999c7fc` using upstream source `9048f36a`.
  Format 2 and checksum `v2:b655fe6b87263768dd5a2e1232484929a22c3364e7daeeaa6b5cb6a30dc4a06d` match the November 5
  build. The accepted definition, data, class meanings, predictor scope, all split memberships and metric remain
  unchanged. Original decisions, the formal SPLIT-10 exception and first-tuned-benchmark recheck remain in force; no
  new human input or mark was needed.
- Native saved-container reload and minimal-input reproduction pass with exactly the checked checksum, 0 errors, 0
  warnings and 2 known informational heavy-check skips. Full build took 524 seconds, peak 20.5 GiB. Suite: 2,017
  passed, 286 skipped; strict 2,091-record/pointer and scoped lint/format checks pass. The refreshed native review
  page has three historical resolved issues, zero open marks and zero field decisions. Focused independent claim,
  precedent, mediator and cold-editor reports remain separately dated from the historical
  actual-data/model/column/split evidence reused after exact identity checks.
- The fresh trace closes to 43 files (29,687,404,633 payload bytes), exactly the existing local
  `fugaku-raw-inputs-2026-11-05.zip`. Every archive payload and current source SHA-256/size was freshly reverified; no
  duplicate archive was needed. Minimal verification independently copied all four prepared outputs and their marker. It did not rerun preparation or write through source links; framework source is unchanged.
- Retain the explicitly documented generic raw-CLI, float32 neighbour-diagnostic and legacy generated-review-wording
  limitations. No clean full native leak-CLI or HPO result is claimed. Earlier dated reports that state a then-pending
  build or archive check are preserved as history; this entry records subsequent completion. Keep prior containers
  because frozen reviewed checkouts and identity evidence reference them. No raw files or containers were deleted.
  Dataset branch, containers, input archive and run artifacts remain local; no push, PR or main integration occurred.

## 2026-11-06, Fugaku qualification refresh

- Repeat the requested add/review/build cycle with source `9048f36a`.
  That source and numerical dependencies are identical to the actual runtime used by the completed November5 cycle;
  preserve the accepted task, source-bound decisions,
  resolved IDs1–3, all dated reports, formal SPLIT-10 exception and first-tuned-benchmark recheck.
- New focused panel: claim, precedent, mediator and cold editor. No column/split/target/feature rule changed; prior
  verified audits and model/probe outputs are reused after a fresh native27-check and exact
  full-data/category/membership/spec/version/scorer comparison. Checksum stays
  `v2:b655fe6b87263768dd5a2e1232484929a22c3364e7daeeaa6b5cb6a30dc4a06d`; no new human input is required. Existing
  generic raw-CLI, float32 neighbour-diagnostic and generated-review-template limitations remain explicit; no full
  clean leak-CLI or HPO result is claimed.

## 2026-11-05 (GeoAI qualification refresh build verified)

- Rebuilt only `geoai_ground_level_no2_estimation_challenge` from clean commit `a40b46997a5bb7b08a2bac87187c74c109512466`: format 2, UUID `01a1ae48-7d06-76ac-9741-a58d8233b176`, checksum `v2:79bbb806dd322f6c3586bb61f7d86fa3d4315d8e2de3c5f1bdb0015e24596f20`. The checksum is exactly equal to the preceding November build; no definition, data or metadata changes were needed.
- All 27 bundle checks pass, zero errors/warnings; saved-container reload verifies. A traced-input-only check reproduces the checksum from one 10,000,397-byte Train.csv. The new raw-input ZIP passes CRC and source SHA-256 checks. Rows, all nine splits and raw-input selection are unchanged.
- The focused review and editor follow-through are complete. Prior acceptance, resolved issue 1, source RMSE and documented limits remain intact; no new human input or collection-wide probe sweep is needed. Previous containers remain referenced audit baselines and were retained. Local commits do not publish the dataset upstream.

## 2026-11-05 (GeoAI qualification refresh)

- Repeated the accepted GeoAI review under the updated review procedures. The reviewed source is `9048f36a`, exactly the source used by the previous cycle: 32 procedure hashes and 168 tracked source files match. No definition, data, target, metric, feature, context or split changes.
- Fresh independent claim and precedent audits and mediator support reusing the October acceptance and prior completed evidence. All values/dtypes/metadata, nine folds and checksum exactly match the previous November container. One fresh LightGBM fold also reproduces every saved prediction. The full historical model/probe sweeps are reused with their recorded limitations, not described as new fits.
- Current checks: 27 passed, zero errors/warnings; dtype zero flags; 2,017 tests passed, 286 skipped after the 18 localhost-dependent cases passed on exact retry. Priority remains 3, issue 1 stays resolved and no new human input is needed. The editor's presentation repairs and new build verification are complete.

## 2026-11-05 (GeoAI current-main build verified)

- Built only `geoai_ground_level_no2_estimation_challenge` from clean definition commit `2687a3ae2ebd33135af563cf9605e3adbc2897b6`: format 2, UUID `01a1adf0-eb77-7e00-8228-2b3c1bc263db`, checksum `v2:79bbb806dd322f6c3586bb61f7d86fa3d4315d8e2de3c5f1bdb0015e24596f20`. No crashes, errors or warnings; all 27 bundle checks pass.
- Saved-container reload verified. A check against only the traced Train.csv (10,000,397 bytes) reproduces the full checksum; the raw-input ZIP backup passes CRC and source SHA-256 verification. Rows, all nine splits and traced inputs are unchanged from the October build. Current metadata serialization and the explanatory context comment account for the checksum difference.
- The complete current group probe matches the historical printed results: IID/grouped LightGBM R2 0.788/0.636; grouped ridge 0.396, random forest 0.631, LightGBM 0.634 and kNN 0.554. These full-frame-imputation diagnostics remain indicative. Per-group label permutation is inapplicable to this per-sample target. No new curator question or collection-wide probe sweep is needed.
- The resolved review and original acceptance remain preserved. The October container is still referenced by its historical checkout and retained; no unreferenced superseded container was deleted. The generated dataset table removed on current main is not reintroduced. Local build and commits do not establish upstream publication.

## 2026-11-05 (GeoAI requalified against updated main)

- Restored the previously accepted `geoai_ground_level_no2_estimation_challenge` definition and decision history on main `9048f36a`. Myunghwan explicitly requested this add/review/build cycle using the prior decisions; the accepted QC, regional and observed-day coverage limits remain documented.
- Current independent claim/split and column audits confirm identical rows, values, missingness, dtypes, eleven predictors, target, all nine station folds and RMSE scoring. Expanded leak/raw-state and dtype probes and current task probes found no new material defect. The raw-order flag reflects date-major observations across stations. Historical fold-safe results remain applicable after exact input/split/runtime comparison and one bit-for-bit reproduced fold.
- Focused review includes an isolated participant task gamer across all nine folds, precedent consistency, mediator and editor. Calendar and same-day training-station label improvements are legitimate signal. Clarified the existing context contract: each held-out-station query uses only its own row; the labeled training archive at other stations remains available. No scientific transformation changed and no new curator choice is needed.
- Restored issue 1 as resolved, retaining the original October 30 acceptance and November 5 reuse instruction. The review file remains in the repository under the current history-retention rule. The final checksum differs from October because current schema serializes an empty special-features field and the definition has one additional explanatory curation-comment bullet; independent canonical checksum comparisons account for both changes exactly.
- Current bundle checks: 27 passed, zero errors/warnings. Full tests: 2,016 passed, 286 skipped. GeoAI lint/format and record/pointer validation pass; whole-repository lint/format findings match the baseline, including its existing example syntax error. The completed grouped-model rerun and requested build are recorded in the entry above.

## 2026-11-05

- Repeat the economic well-being cycle with source `9048f36a`, identical to the previous qualified runtime. Preserve all scientific decisions, definition, frame, scorer and sixteen positional splits; reuse unchanged seven-role panel/probe evidence after identity checks and a focused reuse audit, mediation and editor. Current review-store carry-forward authorization is saved without reimporting historical closed-item marks.
- Requested installed-runtime rebuild from clean `b4ac95ff0f853de54117555ae24bd013c3630fd4`: UUID `01a1ae48-ee3d-73ae-bf99-a2b037658716`, same checksum `v2:67814a2cb764b9b4774b509d02aeb05b24c17f34e225e371229d3163fcf821f3`; reload and traced-input reproduction pass. One raw CSV, 5,829,604 bytes, SHA-256 backup manifest verified locally. Native27checks: zero errors/warnings, three infos. Updated-runtime suite: 2,017 passed, 286 skipped, 12 library warnings. Prior containers remain referenced by historical commits and are retained. No code push, PR update or claim release.
- Build the requalified economic well-being definition from clean commit `197d469d2931d8949f5454bc4d839f6b05558ef8`: UUID `01a1adf2-7ba6-7a75-a157-1c1451ba511e`, format 2, checksum `v2:67814a2cb764b9b4774b509d02aeb05b24c17f34e225e371229d3163fcf821f3`. Reload and traced-input-only reproduction pass; zero build errors/warnings, three infos. Local SHA-256-manifested raw backup verified. The original accepted branch still references its earlier container, which is retained; no historical container or raw file deleted.
- Final current-main suite: 2,016 passed, 286 skipped, twelve library warnings. Review history retains the closed timing/target issues and the seven-role focused panel; no new curator input. Separate local commits only; existing PR unchanged.
- Requalify `economic_well_being_prediction_challenge` against main `9048f36a`, preserving Myunghwan’s prior annual timing, supplied-index and temporal × unseen-country decisions. Decode R/U as Rural/Urban under current CLEAN-12; all rows, labels, numeric values and country-year membership sets remain unchanged, with canonical order and indices regenerated. Restore resolved review issues with original IDs/dates and retain the completed focused panel. Document the accepted candidate-specific higher-ranked use-case override in SPLIT-3 Cases without amending the global rule.
- Native checks: 27, zero errors/warnings, three infos. New dtype, all-sixteen-split task and refreshed leak/raw probes pass execution; no_spread remains the previously investigated finding, with prior prediction scores independently reverified by ID. Participant-kit review finds no demonstrated exploit beyond honest/random controls. An independent replacement participant review used contractual input isolation, without enforced filesystem isolation. No new curator input is needed.

## 2026-11-05, `duolingo_spaced_repetition_recall_1m_clf`: qualification repeat

- Repeat add, added review and the requested local build using reviewed source `9048f36a`; preserve the prior accepted task, eight predictors, AUROC, equal records and temporal 1M/111111 protocol. No scientific definition, data, label or split change.
- Fresh definition/API checks pass with zero errors/warnings and exact approved values/category/label/six-array equality. Prior numerical/probe/participant evidence is fingerprinted and verified reusable; a focused independent claim/precedent, mediator and editor recheck finds no new decision. Preserve original mark identity and record the latest explicit retention instruction in the supported review store.
- Clarify TP-7's rule strength without rewriting historical curator text. The previously measured future-counter exploit and required benchmark-side own-row checks remain explicit; this repeat does not certify downstream enforcement.
- Built `01a1ae4b-07ce-7d55-b885-f6b11cb52d72` from clean source `90e77a7ccbaadc25d903a32e255298f7ca31694a`, format 2, unchanged checksum `v2:c20f832bb366fbe3e87b547b5ddf83cca1c5877f6d3f4e7bd16c1d9a25b6e6e3`: 1,429,456 rows, eight predictors, zero errors/warnings. Saved reload and traced-input-only reproduction pass; exact prior data/splits and saved scores match. The one-file raw backup passed CRC/SHA verification. Historical containers still referenced by preserved earlier checkouts remain available; no raw files or containers are deleted.

## 2026-11-05, `duolingo_spaced_repetition_recall_1m_clf`: requalified on current main

- Reapply Myunghwan's approved >=75% session-performance classifier on updated main, retaining AUROC, numerical session_seen, equal weights and the temporal 1M/111111 windows with a one-day gap. Preserve original dated decisions and resolved issue IDs; retain REVIEW.md under the current history convention.
- Current native checks report zero errors/warnings. Exact values, category state, labels and all six split arrays match the prior accepted package; saved predictions score identically. Fresh leak, task, dtype and raw-state checks and an independent focused panel are complete.
- The participant attack and independent refutation find later test-history counters reconstruct earlier labels on 3.32-5.18% of rows, adding 0.0210-0.0349 AUROC to frozen honest predictions. Apply the current LEAK-9 own-row evaluation protocol while preserving legitimate histories; add the required benchmark method check to BENCHMARK_CHANGES_TODO. A clean build does not establish downstream enforcement.
- Myunghwan requested the repeated build and local commits. Commit the reviewed source before the build; raw data, containers, process evidence and review-page exports stay local.
- Built format-2 container `01a1adef-2da5-75af-9a38-674925897d45`, checksum `v2:c20f832bb366fbe3e87b547b5ddf83cca1c5877f6d3f4e7bd16c1d9a25b6e6e3`, from clean source `8429113143096b5f196312d7cca1089cb18197ab`: 1,429,456 rows, eight predictors, zero errors/warnings. Saved reload and traced-input reproduction pass; rows, split memberships and the single raw input are unchanged. A local raw-input ZIP passed CRC/SHA verification. Preserve the historical container still referenced by the earlier checkout; no raw files or containers are deleted.

## 2026-11-05, verified Fugaku build on updated main

- Built `fugaku_hpc_job_failure_1m` as `01a1ae07-bfad-7795-a282-7279d0d067dc` from clean source
  `1061a759c76f07a50ed2df4433a4a7d577368471` (main `9048f36a`), format 2, checksum
  `v2:b655fe6b87263768dd5a2e1232484929a22c3364e7daeeaa6b5cb6a30dc4a06d`. The definition is unchanged from the accepted
  task; the checksum difference from November 3 is solely the new empty special-feature metadata field. Original
  decisions and the first-tuned-benchmark recheck remain in force.
- Native saved-container reload and minimal-warehouse reproduction pass with exactly the checked
  checksum, 0 errors, 0 warnings and 2 known informational heavy-check skips. Full build took 554 seconds, peak 19.7 GiB.
  Updated-main suite: 2,017 passed, 286 skipped; strict 2,091-record/pointer and scoped lint/format checks pass. The
  preserved probe limitations remain, including generic raw-CLI inapplicability and the separately supplemented
  float32 neighbour diagnostic failure; no full clean leak-CLI or HPO result is claimed.
- The 43-file input closure (29,687,404,633 bytes) is backed up locally as `fugaku-raw-inputs-2026-11-05.zip`. Every
  archive payload and current source SHA-256/size matches its manifest; the fresh build trace matches that exact
  dependency closure. Minimal verification independently copies all four declared preparation outputs and their marker. The minimal check does not rerun preparation or
  write through source links; framework source is unchanged.
- Keep the November 3 container because its frozen reviewed checkout and identity evidence still reference it. No raw
  or prior container was deleted. Containers, archive and run artifacts remain local and outside git; only generated
  card/overview/log metadata are committed. No dataset branch push or integration to main occurred.

- The native generated card still carries legacy boilerplate saying settled REVIEW.md is removed. The newer
  persistent-review procedure governs: all resolved history remains in REVIEW.md. The generated card was not
  hand-edited; this template wording mismatch is documented without changing framework source.

## 2026-11-05, Fugaku current-main refresh

- Reapply the accepted `fugaku_hpc_job_failure_1m` package to main `9048f36a`. Preserve Myunghwan’s original target,
  inputs, exact temporal memberships, ROC-AUC metric, qualified SPLIT-10 exception, overall ship and
  first-tuned-benchmark recheck. Restore the original issue IDs1–3 and full historical panel in persistent
  `REVIEW.md`, with actual human turns and resolved outcomes. No old mark receives a new source identity; no generated
  overview table is restored.
- Current focused panel (claim, column, split, precedent, mediator, cold editor): ship with the accepted
  qualifications; no new curator decision. Reuse past models only after exact data/category/split/metric/library
  identity and all six old/current scorer comparisons. Fresh updated dtype/format/raw-period diagnostics and
  source/maturity checks do not establish a new retained-feature defect. The source cohort, reporting-clock,
  parent-unit and separately supplemented native float32 diagnostic limits remain explicit.
- The framework checksum changes from `v2:c7436e8df22a906088cadbb4d641da32cd709976aeaa43e087ac12ff278475cd` to
  `v2:b655fe6b87263768dd5a2e1232484929a22c3364e7daeeaa6b5cb6a30dc4a06d` only because the new schema serializes empty
  `special_features`. Restoring the old metadata encoding on the actual current container exactly recovers the
  accepted checksum. No row, target, category, predictor or membership changes.
- Current native check:27 checks,0errors,0warnings,2known heavy-check informational skips. Updated-main
  tests:2,017passed,286skipped. All176definitions import; strict2,091-record vocabulary and pointer checks pass;
  scoped Ruff/format pass. New native raw checks are invoked directly on bounded actual-source windows because the
  generic raw CLI cannot unwrap this loader; a clean full native leak CLI is not claimed.


## 2026-11-12, the split count in scored units (SPLIT-33), in a PR of its own (no container built)

Lennart, 2026-11-12: the count moves out of #79 (asp_potassco_classification and sat11_hand_algo_runtime under PAR10),
to be decided on its own with the grouped datasets it changes.

- `recommended_dimensions` and the protocol check count the scored units (set by the metric's `group` input) when
  all rows of each are in one group: the split's group, or a unit inside one; a scored unit the split cuts across
  folds (wadden_sea_sibes_macoma_abundance's survey years over stations, any scored unit under an IID split) leaves
  the count to the rows. Rule SPLIT-33 (proposed) in splits.md, the same wording in definitions.md and split_protocol.md.
- 2026-11-13: `per_group` labels are asked first. One label covers a whole group, so the scored units inside it add
  no labels and the groups count, whatever the metric scores. No dataset has `per_group` labels with scored units of
  its own, so no count changes. The docs call the metric's unit a scored unit and keep "group" for `grouping.on`.
- At their next `dataset check`: `sat11_hand_algo_runtime` 10 x 3 to 20 x 3 (184 instances), `huesken_sirna_efficacy`
  10 x 3 to 20 x 3 (30 genes), `protein_model_quality_rf_pcp` 3 x 3 to 20 x 3 (445 proteins),
  `sepsis_prediction_1m` 1 x 3 to 3 x 3 (40,336 patients), `asp_potassco_classification` 3 x 3 to 10 x 3 (1,212
  instances; its long format is on main since #79). micro_mass (its strains are counted already) and wadden (rows)
  keep theirs.
- `asp_potassco_classification` and `sat11_hand_algo_runtime`: issue 2 of each (the split count), deferred when #79
  merged, is open again in its record, to be settled with the rule.
- `protein_model_quality_rf_pcp` and `huesken_sirna_efficacy` (issue 10 each, written on #79's branch on 2026-11-11, no
  definition change): ship 20 x 3 under the rule, or keep the splits as built? On protein, LightGBM, a random forest
  and ridge on the 20 x 3 splits (per-protein correlation): two of three disjoint blocks of three repeats rank LightGBM
  and the forest the other way round; ten repeats separate them in one block of ten, not the other; twenty separate
  all three pairs. Huesken not measured. 20 x 3 recommended for both.

## 2026-11-13, 23 datasets kept after review: the time basis named (no container built)

Andrej's decisions on the reviews of 2026-11-04 to 2026-11-12, for datasets whose data, split and metric stay as they
were. Each definition that is not temporal names its time basis in `data_tags` with its `Time basis:` line (SPLIT-32):
`Timeless` (airfoil_self_noise, electric_motor_temperature_prediction, musk,
otto_group_product_classification_challenge, pancreatic_cancer_mouse_detection, video_transcoding_time_prediction),
`Retrospective` (5g_energy_consumption, covertype, houses, jm1, santander_customer_satisfaction), a forced tag for one
shared scoring moment (credit_card_clients_default, porto_seguro; see 2026-11-16), `StationaryRelation`
(bad_customer_detection, cirrhosis_patient_survival_prediction), or a forced tag (allstate_claims_severity,
eryhemato_squamous_disease, ljubljana_primary_tumor, online_shoppers_purchasing_intention_dataset,
taiwanese_bankruptcy_prediction: `ForcedIIDFromTemporal`; emscad: `ForcedGroupedFromTemporal`).
garments_worker_productivity and sf_permit_time stay temporal, with the arrival facts in their notes.

- Notes from the reviews in `curation_comments` (the facts behind each time basis, what each split cannot test, the
  measured cost of forced splits); santander_customer_satisfaction gains a column dictionary of the masked names;
  pancreatic_cancer_mouse_detection states the source page's terms in place of an unknown licence; eryhemato and
  taiwanese citations gain their DOI.
- The reviews move into the records' `## Review`; the records take the decisions as CC lines and `priority`.
- The checksums change (tags and notes); every one of these containers needs a rebuild.

## 2026-11-17, lung_cancer_epithelial_genexp: grouped by scan period on the recovered sample number (Andrej's decisions, no container built)

- Split: the GEO titles' sample number is the scan order (scan dates of 31 arrays, April 2003 to January 2006,
  Spearman 0.997). Three forward windows of 27 arrays cannot be scored, so six scan periods (sixths of the number's
  rank, `scan_period`, never an input; the number itself not shipped) are held out whole, `ForcedGroupedFromTemporal`
  with its `Time basis:` line. Random folds let a model read a period's scan signature and cancer share: held-out
  periods score 0.05 to 0.14 ROC AUC lower (2026-11-12).
- Rows: the 24 arrays without GEO clinical characteristics, most likely the 23 the authors filtered for quality, are
  dropped (163 arrays; 19 of the 24 were cancer, all from one submission) (2026-11-13).
- Features: the 8 clinical findings known at the bronchoscopy (Beane et al. 2008's clinical model) join the
  expression; the bronchoscopy's own result and the study's later risk rating stay out. Logistic regression on the
  grouped splits: clinical 0.819, expression 0.744, both 0.834 ROC AUC (2026-11-13).
- Record: the split markers, year 2006 and the GEO source, and a CC line per decision. Needs a rebuild.

## 2026-11-13, temporal windows on a recovered order: five datasets (Andrej's decisions, no container built)

The release has no usable date, so the split runs on an order rebuilt from the data; where that order arrives with
the target, it orders and splits the rows but is no model input (`Temporal(..., time_of="label")`).

- `california_house_prices_2020`: three windows in sale order (`time_index`, no model input), no planning gap; 14
  sales of one price booked on several homes, the descriptions that state the price and the sales scraped twice
  dropped (38,986 sales).
- `coffee_rating_prediction`: the two-month review windows keep the review month out of the inputs; the reviewer's
  blind assessment and bottom line dropped (written with the score, LEAK-35 exception); the New Taiwan dollar prices
  converted.
- `diabetes_130_us`: every stay of a patient, not only the first, in nine windows of encounter order (`time_index`,
  a calendar over 1999-2008); readmission within 30 days against the rest, `problem_type` Binary Classification.
- `labour_inspection_compliance`: three windows of the export's row order (`file_row`, no model input) in place of
  the forced random split; the 497 exact copies and the organisation's account figures kept with notes.
- `wine_quality`: nine windows by position in each colour's file (`file_position`, no model input), taken as the
  order of entry; 49 near-copies dropped (5,271 wines); density's two precisions and the pairs analysed twice kept.
- `leak_checks.md`: the LEAK-35 case and its exception row for coffee's review text.

## 2026-11-13, five temporal splits on a dated column (Andrej's decisions of 2026-11-10 to 2026-11-12, no container built)

- `acquire_valued_shoppers_challenge`: four five-day test windows (11 to 30 April 2013) with a five-day gap, since the
  five days before a window carry its offer wave's outcome; the split comment states when the repeat label arrives.
- `cardiotocography`: split by exam date (`exam_date`, from the source's `Date`) in three nine-month windows, newest
  first; it was grouped by exam file.
- `kick`: nine 35-day windows of purchase dates with a 14-day gap, the time until a kick is known (the auction's
  10-day arbitration plus recording); the four MMR prices "as of current day" are dropped, looked up after the
  purchases (28 to 24 features).
- `miami_housing`: five monthly windows (August to December 2016) by sale month instead of random folds; record
  `domain` business & marketing.
- `predict_students_dropout_and_academic_success`: four enrolment-cohort windows (2014 to 2017), training only on
  cohorts whose normal course length had ended (a gap of one cohort, two for Nursing); `Tuition_fees_up_to_date` and
  `Debtor` dropped, their recording date unknown and their pattern that of one late extract (37 to 35 features).
- Each review moves into its record's `## Review`; READMEs regenerated by `dataset check`. All five need a rebuild.

## 2026-11-13, entity leakage: ten datasets decided on the new rules (Andrej's decisions, no container rebuilt)

Repeats of a unit the data does not record (LEAK-42 to LEAK-44, SPLIT-24's calibrated link), decided per dataset:

- `aps_failure`: one row per copied read-out (63,937 of 76,000 rows), then grouped by truck (61,466 trucks linked
  at 60 equal counters); `ForcedGroupedFromTemporal` in place of the IID tag. Test rows with a linked row in training
  fall from 25% to 0.05%.
- `concrete_compressive_strength`: the 92 re-entries of rows 721 to 935 dropped (938 rows, 338 mixes); the mix split
  stays, named `Timeless`; the source is "compiled from 17 published studies".
- `forensic_glass_identification`: Id 68, Id 67 entered again, dropped (212 rows); the random split stays as our
  decision, named `Timeless`.
- `immoscout_german_house_prices`: one listing per house (10,203 rows); the random split named `Retrospective`, the
  14 July 2020 scrape.
- `diamonds`: split by stone (43,000 stones; 40% of the rows are one stone in two price lists); `Retrospective`, the
  February 2007 scrape.
- `santander_transaction_value`: grouped by customer, built from exact shifted-lag links and confirmed sparse
  matches; `ForcedGroupedFromTemporal`.
- `home_credit_default_risk`: each client's latest application is tested, the client's earlier applications train
  only (2.6% of rows never tested); forced from temporal with its `Time basis:` line.
- `indian_liver_patient_dataset`: the 13 repeated records dropped, 11 impossible values set to missing; the random
  split stays, forced from temporal.
- `coil_2000`: the identical rows stay, the reason written down; the random split stays, `ForcedIIDFromTemporal`:
  one undated extract, and the use case looks forward to purchases after a mailing.
- `early_learning_predictors`: split by facility (`id_facility` numbered per study, noted); every child and column
  stay with the use case reworded; three free-text answers typed as strings, four multi-select lists that copy their
  yes/no columns dropped.

Each dataset's review is in its record's `## Review`.

## 2026-11-16, 13 definitions scored at one shared moment: a forced tag or a measurement (Andrej; no container built)

- A random split is valid within one scoring moment when every row shares it and a target window closed for all of
  them, but no further: one moment is one period, too few for three windows, and the next moment, which the use case
  asks for, stays untested, as for any forced split (SPLIT-8).
- `ForcedIIDFromTemporal`: blood_transfusion, churn_telco_south_asia, credit_card_clients_default,
  expresso_churn_prediction_1m, framingham_heart_study_fhs, kdd_cup_09_appetency, mobile_churn, porto_seguro,
  pva_revenue_prediction_kddcup98, student_portuguese_performance. `ForcedGroupedFromTemporal` (they ship grouped):
  amex_non_iid_1m, pricing_game_2017_french_mtpl. `StationaryRelation`: distribution_transformers_at_cauca_department,
  whose two label years give one forward window (trained on 2019, tested on 2020: LightGBM ROC AUC 0.648 against
  0.639 on the random folds).
- Each `Time basis:` line keeps its facts (the scoring date, the target window) and now names the reason, one period,
  and what later scoring dates would allow. Splits unchanged; the metadata changes, so the 13 need a rebuild. Each
  record gets a CC line.

## 2026-11-16, bioresponse and covertype: `ForcedIIDFromGrouped` beside the time basis (Andrej; no container built)

- New tag (SPLIT-35): the use case holds out a group of distinct items the data cannot key, so the split stays random.
  bioresponse: no structure or compound id, so no chemical series (keeps `Timeless`). covertype: no stand id or
  coordinates, four wilderness areas too few groups (keeps `Retrospective`). Each definition gains a `Group basis:`
  line naming the group, why it cannot be keyed and the overlap left. Splits unchanged; the metadata changes, so both
  need a rebuild.

## 2026-11-12, early_stage_diabetes_risk_prediction: the reason for its retirement restated (no container built)

- Retired because no testing decision is made from a symptom questionnaire (USE-2; the fit None, USE-8). Its hospital
  sample, the untrained symptom rule and the high scores are no reasons on their own under our rules. The record
  adds `No Good Target / Scientific Discovery` next to `Not Representative` and `Selection Bias` (Lennart, 2026-11-11;
  PR #58 comment). The entries of 2026-11-05 and 2026-11-10 below give the earlier reasons. USE-2, USE-8 and the
  selection-bias pattern in `selection.md` gain the case, and say that a selection alone retires no dataset.

## 2026-11-12, horse_colic_survival: one unit for total_protein, random horses grouped by case (Andrej; no container built)

Reopened after Lennart's question (back to a random split; harmonise the recording, or retire).

- Recording harmonised (CLEAN-21), replacing the exception of 2026-11-10: `total_protein` above 15 (g/L, 95 horses)
  divided by 10 to the codebook's g/dL; the later recording's 1/2 codes in `abdominocentesis_total_protein` and
  `nasogastric_reflux_ph` (55 cells) set to missing. Kept as recorded, untuned logistic regression scored the window
  that first meets the new unit at log loss 2.126 against 0.761 harmonised; LightGBM and TabPFN 3.5 did not change
  beyond noise.
- Split: stratified grouped 20 x 3 folds on `case_number` in place of the three windows of 57 horses; `Temporal`
  removed, `case_number` is the split's group and no longer a feature (20 features, from 21). Along the case-number
  order survival is flat (62.2% against 62.8%, Fisher p = 1.0), and the 60 horses at positions 200 to 259, each
  trained once on its history and once on as many random horses, score +0.020 log loss from their history for TabPFN
  3.5 (95% interval -0.034 to +0.080), -0.008 for logistic regression and +0.016 for LightGBM. Grouping keeps the 10
  return visits of 9 horses on the side of their first visit.
- Guidelines: the CLEAN-21 exception row becomes an applied row; LEAK-13's horse colic case reads "re-targeted, then
  the unit harmonised". Record: `Grouped (NON-IID)`, `Non-IID (Grouped)`, the exception line removed, two CCs and an
  Assessment, the 2026-10-21 evidence pointer names the curation notes.

## 2026-11-12, asp_potassco_classification and sat11_hand_algo_runtime: the split count moves to its own PR (no container built)

Lennart, 2026-11-12: the split count in scored units (rule SPLIT-33, `recommended_dimensions` counting the metric's
groups) leaves this PR for one of its own, to be decided with the other grouped datasets; this PR keeps the two
datasets' changes.

- `asp_potassco_classification` and `sat11_hand_algo_runtime`: issue 2 of each, the split count, is deferred and
  reopens in that PR; the records' CC lines on it are replaced by one that says so. Under the protocol on main the
  two datasets count their rows: 13,332 rows give asp 3 x 3 splits, 1,840 rows give sat11 10 x 3. `dataset check`
  re-run on both, README regenerated.
- The rule SPLIT-33 in splits.md, its sentence in definitions.md, the code and its tests, and the new issue 10 of
  `huesken_sirna_efficacy` and `protein_model_quality_rf_pcp` go with the split count.
- The pointers to local job folders in asp's record are removed (the rule of 2026-11-11); the facts around them stay.

## 2026-11-12, the collection sets the row budget (no container built)

Lennart, 2026-11-12: TabArena v0.2's budget (1M train, 500k test rows per split) is the collection's, set once and
checked by the build and by the collection, instead of a declaration in each definition that only a test of the
READMEs held to.

- `collection.py` (new, next to the dataset folders) sets `row_budget = TABARENA_V0PT2_ROW_BUDGET`
  (`data_foundry.collections`). A definition declares no budget: a `<name>_1m` version gets the collection's by its
  name. The build refuses a dataset whose splits have a side over the budget without the suffix (it names the folder
  to make), and, as before, a `_1m` version whose splits keep within it.
- `DatasetCollection(row_budget=...)`: once the v0.2 collection is registered, `verify=True` and
  `check_collection_bundles.py` hold every container to the budget (`budget_findings`: a test side over 500k rows, a
  train side over 1M without the budget recorded, another budget, a budget without its train sampling).
- The 18 `_1m` versions drop their `row_budget` line and get the same budget by their name (Lennart, 2026-11-12:
  across claims); a definition in the collection that declares a budget is refused. No split changes.
- knowledge-data-foundry `references/split_protocol.md` (new) documents the path from a definition to the fit as a
  decision tree, with worked examples, the guards and where each number is set; `README.md`, `GETTING_STARTED.md`
  and `definitions.md` link it.

## 2026-11-12, repeats follow the units at every frame size (no container built)

Lennart, 2026-11-12: every IID and grouped task gets 3-fold cross-validation, so at least 3 splits, and its number of
repeats follows its units (rows, or groups for `per_group` labels) whatever the size of the frame. A row budget only
caps the sides after the split.

- The v2 protocol drops its 1.25M-row cap (`SINGLE_REPEAT_ROWS`), which gave a frame of that size one repeat however
  few its groups. Counted by rows, 375k rows already give one repeat, so only a large frame counted by groups changes:
  `fraud_detection_in_electricity_and_gas_consumption_1m` (1,862,650 invoices of 81,531 clients) gets 3 repeats, 9
  splits, at its next build, each still testing on at most 500k rows; `amex_non_iid_1m` (458,913 customers) keeps one.
- Library: `subsample_frame` is gone (no caller since the 2026-11-10 entry: a budget applies after the split), the
  `splits.py` docstring describes that order, and the split tests pin the builders' splits by a checksum instead of
  comparing them with the v1 helpers.
- The shipped `_1m` containers still predate the 2026-11-10 entry (frames cut to 1.5M rows before the split); their
  READMEs change at the next build.

## 2026-11-11, gossis_icu_hospital_mortality replaces wids_diabetes_mellitus (Andrej's decision, no container built)

- `gossis_icu_hospital_mortality` added: the WiDS Datathon 2020 training file (MIT's GOSSIS initiative), 91,713 ICU
  stays at 147 US hospitals, in-hospital death (8.6%) predicted at the end of the first ICU day, split by hospital
  (`ForcedGroupedFromTemporal`: one undated year), ROC AUC as in the competition. APACHE IVa's two death probabilities
  are dropped as another model's prediction of the target; BMI at the clipping bounds and the negative
  `pre_icu_los_days` ship as published, with notes. Its review is in its record.
- `wids_diabetes_mellitus` retired: `No (Retired)` with `Duplicate`, since 130,127 of its 130,157 rows are rows of the
  WiDS 2020 files and the same cohort now ships with a target nobody knows at 24 hours. Its folder is removed and
  `v2_path` cleared; `DF: Yes`, the collection tag and the pinned BeyondArena container stay.

## 2026-11-11, no local paths in committed text (no container built)

Lennart, 2026-11-11: a pointer to a folder that only one machine has (a run folder of the local warehouse, a job folder
in someone's home) is no evidence for anyone else. Committed text now names no local path; the evidence goes into the
text and a script worth keeping into the repository (knowledge-data-foundry, house rules; `tests/test_no_local_paths.py`).

- The pointers are removed, the facts around them stay: 12 records (the comments of 10, the reviews of 3), this
  CHANGELOG (7 entries), the cross-dataset `REVIEW.md` (one item), `BENCHMARK_CHANGES_TODO.md`, `metrics.md` and two test
  docstrings; a script's hard-coded warehouse path now resolves from the repository.
- `drug_induced_autoimmunity_prediction`: two notes of `curation_comments` lose their pointer (text only, the data are
  unchanged; the text is part of the checksum, so its README has a new one). Its build was stale before.

## 2026-11-12 (evening), seven catalogue datasets: the last split questions decided (not rebuilt)

- qsar_tid_11 and apistox: the year orders and splits the rows but is no model input (`Temporal(..., feature=False)`);
  it arrives with the target, and the user screens a compound before it is published.
- sdss_17: eight test windows, 2019 and 2020 merged into one (1,076 spectra; the 2020 window alone held 141 spectra of
  one programme); shipped.
- open_soil_spectral_library: whole survey projects held out (1,548) instead of pedon keys: the source aims at scans
  from other instruments and sites, and a whole survey is the part of that one instrument's data can test.
- protein_model_quality_rf_pcp: the split stays by protein; the twenty repeats decided for it (the score counts
  proteins) come with the split count in scored units. qsar_fish_toxicity: the fit stays direct, the scaffold split gets `Timeless`.
- splice: the duplicate windows go and the split holds out GenBank entry components (`gene_group`), `Timeless` kept;
  the entries were dated (94%, 1974-1990) and the entry year carries no wave.
- Every split change above needs a rebuild.

## 2026-11-12, superconductivity and qsar_biodeg: the family key again, on the source's scope (not rebuilt)

- The split rule for growing catalogues gains a step: the source's stated aim and scope set which items the test set
  stands for, before an entry date is weighed. Both sources keep their models to items like those they were built from.
- superconductivity: whole compositions are held out again (the split of 2026-10-06), with each composition counted
  once in the RMSE. Hamidieh (2018) warns "We should not expect good predictions for completely new superconductors",
  and the windows by first report year tested exactly those later families. `first_year` goes, and the 100 undated rows
  return (21,263 rows); the NIMS dating and the drift between eras stay in a `Time basis:` line.
- qsar_biodeg: whole chemical series are held out again (the scaffold split of 2026-11-01), with all 1,055 chemicals.
  Mansouri et al. (2013) build a REACH screen validated on chemicals from other sources, so the order in which Japan's
  programme tested its existing chemicals is not the source's question. `test_year`, the NITE download and the J-CHECK
  constant go; the dating and the move from 14-day to 28-day tests stay in a `Time basis:` line as facts about the labels.

## 2026-11-12, sdss_17: the date of the spectrum orders the split but is no model input (not rebuilt)

- v2 framework: `Temporal(..., feature=False)` declares a time column that orders and splits the rows but is no
  model input, because it arrives with the target. The container stores it as the task metadata's
  `time_is_feature`, left out of the checksum and the saved JSON while True, so every container built before keeps
  verifying; `feature_columns(container)` leaves the column out, and the README states it under Splits. Only a
  temporal task can set it. `BENCHMARK_CHANGES_TODO.md` gains the matching entry for the harness.
- sdss_17: the date of the spectrum is no model input any more (`feature=False`): an object is classified once it is
  imaged and before it is observed spectroscopically, and the date of its spectrum arrives with its class. 8
  features, the same nine yearly windows. The notes also say that u to z are the SDSS model magnitudes and that the
  spectra, which set the label, stay out, so the task remains photometric.

## 2026-11-12, split keys of growing catalogues: eighteen decided reviews in one copy (qsar_biodeg needs a rebuild)

- qsar_biodeg: split by the year of the MITI test, four expanding windows (2003-08, 2000-02, 1994-98, 1990-93), in
  place of the scaffold groups (the curator's decision of 2026-11-11): the test moved from 14-day to 28-day tests over
  the span, a change in how the label was measured. 1,050 chemicals are dated through NITE's CSCL biodegradation
  workbook by CAS-RN, 44 more by J-CHECK's bulletin year; the 5 undated chemicals leave. A new split, so a rebuild.
- `Timeless` enters `data_tags` for qsar_aquatic_toxicity, qsar_bioconcentration, micro_mass and
  biogeographical_ancestry_prediction, whose `Time basis:` lines were decided to wait for the time-basis rule, and for
  nci_aids_antiviral_screen with a new `Time basis:` line: the NSC order is registration, not entry into the screen,
  and a forward split on it leaves 8.4% of the test compounds a close training analog against 9.8% at random.
- Notes decided on the review page and carried into the definitions: the time-basis lines with their dating
  (qsar_oral_toxicity, qsar_aquatic_toxicity, qsar_bioconcentration, micro_mass, biogeographical_ancestry_prediction),
  the measured release order of the wells (force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition),
  the checked entry into TCGA (sarcoma), the analogue overlap of the random split (bioresponse). qsar_oral_toxicity's
  `fit_reason` keeps the 11.0% close-analog share of the untested chemicals, which the re-measurement on the 38,598
  not in the dataset confirmed (11.2%). nci_aids_antiviral_screen keeps its registration-order table once, in
  `splits_comment`. superconductivity's note on the per-composition score points to its renumbered review issue.
- Apart from qsar_biodeg no row, column, split, target or metric changes.
- `dataset check` passes on the ten changed definitions it can run; qsar_oral_toxicity's README keeps its earlier
  notes until its next check, as the curator's copy of its source file is not on this machine.

## 2026-11-11 (evening), bioresponse: the fit is approximate, the random split answered (nothing rebuilt)

- `fit="approximate"` with the `fit_reason` the curator approved: the source names neither the response nor its
  assay, so what a positive means cannot be checked, and without structures the split cannot hold out a chemical
  series. No row, column, split, target or metric changes, and the summary is not stored in the container.
- The `Timeless` tag and its `Time basis:` bullet, decided on 2026-11-06 to enter once the time-basis rule was in
  the working copy, are now in the definition; `dataset check` asked for them and passes with them.
- Was Kaggle's own split random? The competition never says - not on its description, data description or rules
  page, and in none of its 20 forum topics; the organisers' write-up (Bentzien et al., Drug Discovery Today 18
  (2013) 472-478) is subscription-only and its abstract does not name it. The released files are indistinguishable
  from a random draw (a model telling test from train: ROC AUC 0.485, against 0.484-0.497 for a random third of
  training), and a participant called the test data "an exactly comparable random sample".
- What the random split leaves on the training side, measured on the 3,751 shipped rows (LightGBM, 10-fold, three
  seeds): 3.6% of test rows have a training molecule within 0.5 of them and 42.3% within 3; the closest tenth of
  distances scores log loss 0.331 and ROC AUC 0.932 against 0.586 and 0.822 for the farthest; holding out every
  neighbour within 3 (single-linkage components, measurement only) costs 0.03 log loss and 0.02 ROC AUC. The
  review's third issue stays open with the answer and three options.

## 2026-11-11 (evening), nci_aids_antiviral_screen: the registration-order split measured and not taken

- The scaffold-grouped split stays (the curator's decision on the first review issue). `splits_comment` now carries
  the measurement as a table beside the existing note on neighbouring NSC numbers: four windows from the highest
  numbers down, each trained on every lower number, give ROC AUC 0.749 (LightGBM) and 0.774 (random forest) with
  8.4% of test compounds keeping a close training analog and a third of their scaffolds in training, against 0.717
  and 0.739 with 4.3% scaffold-disjoint, 0.762 and 0.770 with 9.8% at random, and 0.786 and 0.796 with 15.4% for
  the shipped folds.
- Why the order is not an arrival: the NSC numbers run from 48 to 706,805 and about a quarter of the compounds sit
  below 609,000, registered into the NCI repository long before the screen began; no public table maps them to
  dates, and the newest window has nothing registered after it to compare against.
- The record's `Time: Dated` was corrected to `Time: Inferred` (the second issue), since only an order survives and
  no calendar; `Samples: Over Time` stays. Both issues now carry their resolution, so the review reads as settled.

## 2026-11-11 (evening), qsar_oral_toxicity: the scaffold split named `Timeless` after dating (nothing rebuilt)

- The chemicals were dated first, as the curator asked: 7,927 of 11,116 (71.3%) carry the publication year of the
  report their LD50 came from, from the RTECS citations EPA's ToxValDB keeps per ChemIDplus record (1932-2023,
  median about 1979). The label is the ChemIDplus value (93.8% agree within 2%).
- A split by that year holds out less chemistry than the scaffold split: forward, 12.4% of test chemicals keep a
  close training analog, against 13.1% for a random draw of the same size and 8.6% scaffold-disjoint, and 31.5% of
  them share a scaffold with training; ROC AUC is 0.770 either way. The report year records when a test was run,
  not which chemistry a screener has not met.
- So `data_tags = ("Timeless",)` with a `Time basis:` bullet giving the coverage, the comparison and what the split
  cannot test: a chemical class that enters the inventory later.
- Correction carried into `fit_reason`, the fit bullet and the USE-8 cases row of the curation rules: the project's
  48,137 untested chemicals were cited at 11.0% close analogs as the screening population, but 9,588 of them
  (19.9%) share a QSAR-ready InChIKey with a chemical here, 22.4% match one exactly on the fingerprint and 31.4%
  have a close analog, so a fifth of that set is not untested and the 11.0% holds only once those are set aside.
- `dataset check` could not be run: the Milano package `vt_data.mat` is a copy the curator provided and is not in
  this clone's warehouse. The definition's class-level validation passes (the prototype tag with its `Time basis:`
  line, regime `Non-IID` / `Grouped` / `Timeless`), and the change touches no column, row or split.

## 2026-11-11 (evening), the twelve reviews of this round move into their records (nothing rebuilt)

- The reviews written today as folder `REVIEW.md` files follow the convention of 2026-11-11: each one is now the
  `## Review` section of its record, between `## Comments` and `## Reference`, and the file is gone. The twelve:
  apistox, nci_aids_antiviral_screen, qsar_oral_toxicity, qsar_bioconcentration, qsar_biodeg, qsar_fish_toxicity,
  qsar_aquatic_toxicity, drug_induced_autoimmunity_prediction, sdss_17, superconductivity,
  protein_model_quality_rf_pcp and qsar_tid_11.
- superconductivity and protein_model_quality_rf_pcp already had a review in their record from the earlier round, so
  the two sides were merged by hand: superconductivity keeps Lennart's per-composition scoring issue of 2026-11-08
  under the number this round gave it (3, with the round named in its title) next to today's issues 1 and 2; protein
  keeps issue 10 from the earlier round and adds 11 and 12.
- The pointers that named a review file are rewritten in the records and in `qsar_tid_11/dataset.py`
  ("Review issue 2" for "REVIEW.md issue 2"). No definition, row, split or score changes.

## 2026-11-11 (evening), superconductivity: a temporal split by first report year (nothing rebuilt)

- Issue 2, a (Andrej): the grouped split on the composition becomes three expanding windows by the year a
  composition was first reported. The UCI release carries no year, so the definition joins one from the parent
  database's own export, the MDR SuperCon Datasheet Ver.240322 (NIMS, doi:10.48505/nims.4487, CC BY 4.0, which asks
  to be cited; `download_description` names it and the download command).
- The join (`first_report_year` in `dataset.py`, about 4 seconds in `_load_raw`): a datasheet entry belongs to a
  composition when it holds the same elements and its element shares lie within 0.003 (L1) of the composition's,
  with a variable oxygen read as its number (`O7-z` as 7) and a second time as a single oxygen, since UCI writes some
  cuprates as `...Cu3O`. `first_year` is the earliest year of a composition's matched entries. It dates 21,163 of the
  21,263 rows (99.5%) and 15,065 of the 15,164 compositions, against 92% for an earlier match on the formula string.
  Checks: 99.9% of the dated rows have a matched entry within 0.01 K of their own critical temperature (0.9% with the
  compositions shuffled); restricting the match to entries above 0 K, or dropping the oxygen variant, moves the year
  of 2.7% and 0.9% of the rows.
- The 100 undated rows leave (0.5%; 63 cuprates, median critical temperature 22.1 K, 99 compositions): a row without
  a year belongs to no window. Nothing else is dropped and nothing is deduplicated; the entries of a composition all
  carry its first year, so a composition is never split, and no test row shares its 81 features with a training row.
- Windows (`_make_splits`, the eras the review proposed, newest first): 2009-2019 trained on 18,654 rows (88%) and
  tested on 2,509; 2002-2008 on 16,488 (78%) and 2,166; 1996-2001 on 13,180 (62%) and 3,308. They are 6, 7 and 11
  calendar years long, so `Temporal(on="first_year", horizon=7, horizon_unit="years")` declares the middle one and
  `splits_comment` says so. Reason: untuned LightGBM scores RMSE 18.2 / 14.9 / 12.6 K trained on the earlier years
  against 14.2 / 10.0 / 8.6 K trained on as many rows from all eras with no test composition (a random half of each
  window's compositions, 3 seeds, Slurm job 1377613); the old split's ease came from other dopings of the test
  composition's element set (79-86% of test compositions had one, against 23-51% by year).
- The `composition` key no longer groups the split, but it stays in the frame: it is the unit the score counts
  once (`unit_weight`, issue 1 of 2026-11-08), so `composition_weight` is built from it after the undated rows
  leave, and neither column is a model input. `first_year` is the 82nd input; inside a window every value lies
  after the newest training year, so it carries no information about the test era, and the 81 features stay
  formula-only. The weighting carries over to the new regime untouched: every entry of a composition carries that
  composition's first year, so no window splits a composition's one vote.
- `task_summary` (`known`, `split`, `changes`, `fit_reason`), `splits_comment`, the curation comments and the two
  `Decision` blocks restated, the metric and its scoring column unchanged. 21,163 rows, 82 features, checksum
  `v2:768e2913...`; `dataset check` 0 errors, 1 warning (`dataset_conflicting_duplicate_rows`, 6,026 rows, as before
  the change), 2 info, README regenerated; the build stays stale (unchanged since 2026-10-06).
- Record: `Samples: Over Time` and `Time: Dated` in place of `Samples: No Time Dimension`, `required_split` Temporal
  (NON-IID), tag `Non-IID (Temporal)`, and a CC line of 2026-11-11 for the decision.

## 2026-11-11 (evening), qsar_tid_11: split by first publication year (Andrej's marks, nothing rebuilt)

- Issue 2, C: the scaffold-grouped split is replaced by a temporal one on `first_year`, the earliest year among the
  documents of a compound's human thrombin (CHEMBL204) activity records in ChEMBL 17. The years are a one-off extract
  from the release's sqlite dump (EBI FTP), shipped as `chembl_17_first_year.csv` next to `dataset.py`; the build no
  longer needs the 2 GB dump. All 5,704 compounds have a CHEMBL204 record there, 5,186 in a dated document; the other
  518 appear only in the undated PubChem BioAssay deposit CHEMBL1201862 and take 2011, the year ChEMBL 9 loaded it.
  `Temporal(on="first_year", splits=TemporalSplits(window=None, unit="unique", n_windows=5, min_train_fraction=0.5),
  horizon=2, horizon_unit="years")` builds five windows of two years: 2012-13 (159 compounds), 2010-11 (744), 2008-09
  (290), 2006-07 (598) and 2004-05 (633), trained on 5,545, 4,801, 4,511, 3,913 and 3,280 earlier compounds (97% to
  57% of the rows). `grouping` and the `scaffold` column are gone, the scaffold numbers stay as background. The reason
  measured on these windows and all 5,704 compounds (Slurm jobs 1378119 and 1378141): under the scaffold split 58% of
  test compounds keep a close training analog and 71-93% of those were first published in the same year, and untuned
  LightGBM's RMSE is 0.80-1.04 by scaffold against 0.89-1.50 by year. At an equal training size drawn from all years
  the forward split costs about 0.2 RMSE on the oldest window and within 0.08 on the rest, where few compounds are
  published after the window: the scaffold split's advantage is the same-year siblings, not the later papers.
  `first_year` is a feature as well as the time column, as in apistox. `dataset check` 0 errors, 0 warnings, 1 info
  (`meta_time_horizon_unit`: the integer years cannot be cross-checked against a calendar horizon), README
  regenerated. Probes re-run on the new windows: task probes no flag (LightGBM R^2 0.350, skill +0.419, ahead of the
  dummy on all five), leak probes no exact feature copy across the split and no single feature near the all-feature
  R^2 (probe 13 reads the known mild potency drift at the end, z -3.7), `hidden_groups` 0 hits of 61 candidates,
  `group_probes` no longer applies.
- Issue 1, B: the 654 targets at round assay limits (11.5%; pXC50 4.30: 348, 5.00: 204, 4.00: 81, 4.70: 21) stay as
  exact values with a note naming the limits, their counts and the bound reading (LEAK-26: documented). 306 of them
  (47%) belong to the PubChem deposit, where 59% of the 518 compounds sit at a limit against 6.7% of the rest.
- Issue 3, B: the record's collection facts are `Samples: Over Time` and `Time: Dated` in place of `Samples: No Time
  Dimension`, no `Target: Revised Later` (5.1% of the compounds have a later-year record); `required_split` Temporal
  (NON-IID), tag Non-IID (Temporal) in place of Non-IID (Grouped).

## 2026-11-11 (evening), qsar_fish_toxicity and qsar_aquatic_toxicity: the overlap counted, the chemicals dated (nothing rebuilt)

- qsar_aquatic_toxicity issue 1, B (Andrej): the two sets are kept side by side and the overlap is written into both
  definitions. Counted on the canonical SMILES of the authors' two workbooks with the stereo set aside, 237 chemicals
  are in both (43.4% of the Daphnia set, 26.1% of the fish set; 225 under the same CAS-RN) and their LC50s correlate
  at r = 0.81, the Daphnia values 0.37 log units more toxic. This replaces the earlier estimate of 145 to 165 shared
  chemicals from matching MLOGP values, which was all the UCI files allowed.
- Both workbooks were obtained from the authors' own pages (the Google Apps Script behind the notification form
  exposes the Drive file id), and their sha256 match the definitions' `download_description`.
- The chemicals were dated through the EPA's ECOTOX bulk release on the curator's instruction: 850 of 908 fish
  chemicals (93.6%) and 394 of 546 Daphnia chemicals (72.2% strict, 88.1% on the species-only join). The join is
  validated against ECOTOX's own LC50 values (r = 0.92 and 0.90, median difference 0.02 and 0.06 log units).
- Measured against the shipped scaffold folds, a forward split by first test year is not the stricter one: it leaves
  12 to 25% of test chemicals a scaffold the model has seen, which the scaffold split removes. The answers and the
  tables are in each record's Review; the time basis is still open.
- `dataset check` passes for both (27 checks, 0 errors); the generated READMEs were rewritten.

## 2026-11-11 (evening), drug_induced_autoimmunity_prediction: Andrej's marks (nothing rebuilt)

- Issue 2, B: the fit is `approximate`, `fit_reason` naming the undocumented negatives (a negative most likely means
  no autoimmune reaction was reported, as in Wu et al. 2021) and the label's reporting window; a curation bullet gives
  the gap in full. No row, split or score changes.
- Issue 3, B: the scaffold split stays, with a `Time basis:` line and no prototype tag: the label accrues with a drug's
  time on the market (ChEMBL dates 496 of the 587 drugs, 1940-2020), so a forward split would test the reporting delay
  rather than the chemistry (forward cuts lose 0.03-0.13 ROC AUC up to 2000 against random folds of the same training
  size, Slurm job 1366251). `splits_comment` says why the forward split was not taken.
- Issue 4, B: all 587 drugs kept, the era gradient written down instead (positive share 0.058 for the 52 drugs
  approved from 2010 on against 0.259 earlier, binomial p 0.0002; molecular weight alone separates that block at ROC
  AUC 0.693).
- The metric's `reason` now dates InterDIA 2025, as its BibTeX and the record do.
- `dataset check` 0 errors, 0 warnings, README regenerated; the build stays stale (unchanged since 2026-10-14).
- Record (issue 5, C): `Samples: No Time Dimension` replaced by `Samples: Over Time`, plus `Time: Dated` and
  `Target: Revised Later`; CC line of 2026-11-11 for the four decisions.

## 2026-11-11 (evening), sdss_17: Andrej's marks (nothing rebuilt)

- Issue 2, D: split by the year of the spectrum instead of at random. The raw `MJD` becomes the time column `date`
  in `_clean` (it stays out of the features as an id, and `plate` and `fiber_ID` stay dropped);
  `Temporal(on="date", splits=TemporalSplits(window=1, unit="years", n_windows=9, min_train_fraction=0.5))` gives
  nine calendar-year windows, 2012 to 2020, each trained on every earlier spectrum: 51,256 to 99,858 training and
  141 to 11,044 test spectra (51.3% to 99.9% of the 99,999 objects). No gap. Reason: every row is a spectrum taken
  on a dated night through a plate drilled for one targeting programme, and the programmes changed what they
  observed (quasars 3-11% of each year's spectra in 2000-2009, 31-46% from 2014 on), while a classifier in use has
  neither the test object's plate-mates nor the later programmes. Untuned LightGBM log loss 0.331 random, 0.338 by
  plate, 0.354 by sky cell, 0.506 by year (0.391 against 0.506 on the same 48,743 spectra of 2012-2020); under the
  year split TabPFN 3.5 0.439, logistic regression 0.755. The 2019 and 2020 windows hold 935 and 141 spectra, above
  the 50 test rows below which windows are widened; 0 to 5 plates per window were also observed before it, at most
  90 test rows. `task_summary` (`known`, `split`, `changes`, `fit_reason`), `splits_comment` and the curation
  comments restated; `meta_time_horizon_mismatch` accepted (DR17 ends on 2020-03-24, so the newest calendar-year
  window spans 38 days). 9 features, checksum `v2:1707eaa4...`; `dataset check` 0 errors, 0 warnings (1 accepted),
  README regenerated.
- Issue 4, B: a temporal split carries no time-basis tag, so `data_tags` stays empty. Issue 5, C: record tags
  `Samples: Over Time`, `Time: Dated` and `Target: Varying Delay` in place of `Samples: No Time Dimension`,
  `required_split` Temporal (NON-IID), tag `Non-IID (Temporal)`. Issues 1 and 3 stay open.

## 2026-11-11 (night), lung_adenocarcinoma_metastasis: the curator's marks on a second review panel (no container built)

- A second full review panel (at Lennart's ask on PR #75; its reports are in the record's `## Review`): ship after
  changes. Lennart's marks: issue 1, B (USE-1 amended on this case: a label written in the specimen's note that rests on
  an earlier cancer outside it is a prediction target; the use case names the expression tissue-of-origin test as the
  pathologist's second opinion), issue 2, A (kept at 15 metastases, 5 per test fold), issue 3, B (nine fixes), and the
  declared metric (ROC AUC, fallback) checked.
- Data changes: age, sex and pack-years from GEO are features (USE-6; random forest 0.879 to 0.884 with them, two
  pack-years missing, one per class); the target is `No` / `Yes`, with `Yes` the metastasis (CLEAN-25). 123 rows,
  12,561 features.
- Notes corrected: the negatives are the sheet's adenocarcinomas "w/ no history or path indicating non adeno", so a new
  primary after an earlier cancer, the hard case, is absent (`fit_reason`, Selection); 4 of the 15 metastases were
  staged as lung primaries; the recording difference comes from dimmer arrays scaled up by MAS5, holds within batches
  and does not carry the score (a rank within each array removes it at no cost; LEAK-15 text and Cases row); nine
  marker genes, not ten (no NAPSA probe set); the first title in GEO's order is not the first hybridisation for 10
  tumours; scan dates, the controls' ROC AUC by model, and split counts for the grouped-fold numbers.
- Rules: USE-1 amended (date, curator, case; its Cases row says glioma, eucalyptus and tcga_lung_histology stay
  cross-checks); LEAK-15 and TP-5 rows updated; the new record cited under PROV-7 (one source, two tasks) instead of
  PROV-14. lung_cancer's record gets a CC line correcting its "not a rule change".
- `dataset check` 0 errors, 0 warnings; task probe no flag (random forest 0.878, selected linear 0.865, logistic
  regression 0.849, LightGBM 0.819); leak probe: no copies across the split, the missing pack-years indicator 0.50.

## 2026-11-11, body_density_prediction: time basis and review, parked (no container built)

- The definition's notes gain a `Time basis: Timeless` line (Andrej, 2026-11-06): each man was measured once, in one
  study session, so the density and the features describe the same body at one time; the random split is unchanged.
- The dataset's review is in its record. Its two open questions, whether `nhanes_dxa_body_fat` replaces this dataset
  and whether the impossible 29.5-inch height is set to missing, are parked (Andrej, 2026-11-11) until better suited
  datasets for the task are checked; the data are unchanged.

## 2026-11-11, homesite_quote_conversion: split by quote date, status-like fields dropped (no container built)

Andrej's review of the dataset (record, Review issues 1 to 7):

- Split by quote date instead of at random: `Temporal(on="Original_Quote_Date")`, nine windows of one month back from
  May 2015 (the last to the 18th), each trained on every earlier quote (184,261 to 254,663 training quotes, 6,090 to
  12,241 test quotes), no gap (purchases are recorded within days; a 7-day gap moves the mean ROC AUC by 0.0003).
  Record `required_split` Temporal (NON-IID), tag `Non-IID (Temporal)` in place of `Larger IID Data`; `year`
  2015.
- Seven anonymised fields dropped as a status recorded after the quote (LEAK-10 through LEAK-38's new near-certainty
  clause): `PropertyField37` and `PersonalField12` (with `Y`, codes 1-3 99.3-99.8% bought, code 5 0.14%),
  `PersonalField9` and `PersonalField10A/B` (the same code-5 quotes), then `PersonalField2` and `PersonalField13`
  (98.0% and 97.8% buyer groups), the fewest fields that leave no group of 300 quotes at 95% bought. Mean ROC AUC over
  the nine windows (untuned LightGBM) 0.956 with every field, 0.898 without the seven. The near-zero side stays.
- `SalesField5`, the strongest remaining field (graded), kept with a `Potential leak, kept on purpose:` note.
- `PropertyField6` (constant) dropped, the blank level of `GeographicField63` set to missing, twelve presence flags
  accepted under `dataset_constant_column`.
- `split`, `changes` and `fit_reason` restated. 287 features, checksum `v2:e2ad1ad...`; `dataset check` 0 errors, 0
  warnings, README regenerated.
- Guidelines: LEAK-38 gains the near-certainty clause with its stopping point, and a LEAK-10 mechanisms row; the
  USE-8 cases in `use_case.md` note that homesite's kept leak was dropped.

## 2026-11-11, each dataset's review moves into its curation record (no container built)

Lennart, 2026-11-11: "We want the curation record to be the single source of information, not spread across multiple
files." A dataset's review (the outcome, the main points, the Horizon block, the numbered issues with every turn, the
review panel) is now the `## Review` section of its record, `curation/records/<unique_name>.md`, between `## Comments`
and `## Reference`; from now on `/add-dataset` writes it there and `/review-added-datasets` applies the curator's turns
there. A review is still never deleted (Andrej, 2026-11-02).

- The 63 `REVIEW.md` files of the dataset folders moved unchanged into their records (without the title line) and are
  deleted; their relative links point from the records now. Collected before and after, the reviews give the same 63
  records, 234 issues and 31 review panels.
- The 294 lines of record comments and definitions that pointed to a folder's `REVIEW.md` ("REVIEW.md issue 3") point
  to the record's review ("Review issue 3"); lines that tell of a review file being removed, and pointers to the
  working copy's cross-dataset `REVIEW.md`, stay as written.
- The working copy's cross-dataset `REVIEW.md` stays: it belongs to no record.
- The collector refuses a `REVIEW.md` in a dataset folder and an open-issues block in a record's comments; a test fails
  a PR that adds a folder `REVIEW.md`; `move_reviews_to_records.py` (review-added-datasets) moves one, for a branch
  rebased onto this change. The README of a folder no longer lists a `REVIEW.md`; the READMEs follow at the next
  `dataset check`.

## 2026-11-11, the curator's marks on the two new temporal checks (no container built)

Both cross-dataset items are applied as recommended (Lennart, 2026-11-11, A on each); the README files follow at the
next `dataset check`.

- Columns recorded on one side of a window only: anes_voting_2026 (95 questions asked in some election years),
  college_scorecard (`DISTANCEONLY` from the 2011 cohort), home_credit_default_stability_1m (12 columns that stop in
  September-October 2019, 15 that start in April-June 2020), onlinenewspopularity (`kw_min_min`, -1 in every 2014
  article), rain_in_australia (12 station readings while an instrument is offline),
  sberbank_housing_market_forecasting (three one-year lags of macro columns) and
  wisconsin_local_government_property_insurance_fund (`NoClaimCredit`, missing by construction in 2006-2007) each
  name the columns in a `curation_comments` bullet and accept `splits_feature_missing_in_test`.
- coffee_rating_prediction drops the 2 reviews of October 2023, the scrape's partial last month; its 2-month windows
  walk back from August-September 2023 (12 windows to October-November 2021, in place of 13).
- consumer_complaints_1m (December 2025, complaints in progress left out), rosbank1 (the thin tail of the client
  intake in November-December 2017) and sberbank_housing_market_forecasting (the market after the December 2014 rush)
  accept `time_newest_period_short` with the numbers.

## 2026-11-11, two new temporal checks from the review rounds (no container built)

Two findings of the window reviews that no check caught are now checks of `dataset check`, run on all 54 temporal
definitions; what they found is raised on the review board as two cross-dataset items (`REVIEW.md`, "From the two new
temporal checks of 2026-11-11").

- `splits_feature_missing_in_test` (warning): a feature 95% or more missing on one side of a temporal window and at
  most half missing on the other, a column that starts or stops being recorded within the history (delivery_eta_1m's
  45 features from 23 November 2023). It fires on eight definitions. delivery_eta_1m accepts it with the curator's
  decision of 2026-11-10 (issue 2, A); the other seven (anes_voting_2026, college_scorecard,
  home_credit_default_stability_1m, onlinenewspopularity, rain_in_australia, sberbank_housing_market_forecasting,
  wisconsin_local_government_property_insurance_fund) wait for the cross-dataset item.
- `time_newest_period_short` (warning): the newest 30 days of a date column hold under 60% of the median rows a day of
  the 30-day spans before, often a download or scrape cut (kickstarter). It fires on coffee_rating_prediction,
  consumer_complaints_1m, rosbank1 and sberbank_housing_market_forecasting, all four in the second item.
- `dataset windows` measures the feature drift of a window on 16 threads (six windows of a synthetic frame of 1M rows
  and 410 features: 13.1 s to 4.0 s).
- Skills: `review-added-datasets` has a brief for agents that apply a round's decisions in parallel
  (`references/apply_brief.md`); `agent_runs.md` lists the lessons on files agents share; `claims.md` says what a PR
  does when the curator sets the claims board aside; the column and split auditors and `/add-dataset` name the new
  checks.

## 2026-11-11, the curator's window decisions, round 3 (no container built)

The curator's replies to the round-2 answers and consistency checks are applied; each takes the option the AI turn
recommended. Every window under half the rows is signed off in the record and accepted in the definition with that
date (SPLIT-14 as amended on 2026-11-11). The README files follow at the next `dataset check`.

- airqo_low_cost_air_quality_monitor_calibration_challenge: August 2020 joins the test windows as a sixth month, the end
  of the June-August dry season, training on 47.7% of the hours, signed off (issue 6, reply (c)); September 2020 stays
  out because Nakawa has no earlier hour.
- alfa_battle_2_0_task_2: months 14-15 replace 18-19 as the oldest test window, so the other half of the second year is
  tested; it trains on 41.1% of the rows after the repeat-client filter, signed off (issue 5, reply (b)).
- lending_club: test windows 2015 Q4, 2015 Q2 and 2014 Q4, spread over two years; 2014 Q4 trains on 45.9% of the loans,
  signed off (issue 1, reply (b)); the gap-0 exception stays.
- onlinenewspopularity: nine two-week windows, one every five weeks from 9 March to 27 December 2014, replace the newest
  nine (issue 11, B); every train side keeps 53.6% or more; the newest window's gap week (489 articles) is in no split,
  an accepted warning; figures measured on the old windows dated as such.
- cooking_time_1m: the newest week and every other week before it (28 December-3 January, 14-20 December, 4-10
  December), superseding the three newest weeks of 2026-11-10; 4-10 December trains on 37.5% of the orders, signed off
  (issue 2, B).
- chicago_traffic_crashes: one-month test windows with the one-month gap (the city's monthly fatal-crash review;
  horizon, b), nine months spread from January 2023 to September 2026, each in another calendar month (issue 12, B), in
  place of the nine newest quarters; the notification filter applies at each month start; every window trains on
  57.5-98.1% of the crashes; the newest window's gap month is in no split, an accepted warning.
- home_credit_default_stability_1m: four-month test windows (horizon, c), July to 5 October 2020, March to June 2020 and
  November 2019 to February 2020, after, across and before the drop of late March 2020, in place of three two-month
  windows from May 2020; the metric stand-in's reason gives the 14-19 weeks per window.
- sberbank_housing_market_forecasting: seven-month test windows, the shortest test period of the sources (horizon, a),
  December 2014 to June 2015, May to November 2014 and October 2013 to April 2014, in place of five half-years; the
  oldest trains on 35.4%, signed off.
- kickstarter: windows dated by launch (`launched_at`) with a 60-day gap, the 1,673 projects launched in the scrape's
  last 60 days (from 2025-11-13 11:00) dropped (185,444 rows); the nine launch years 2025 back to 2017 are the test
  windows, the three oldest on 47.0%, 40.2% and 32.4%, signed off (issues 1 and 2).
- hotel_booking_demand: the test predicts at ten dates, 1 September 2016 to 1 June 2017 (1 June added); the two oldest
  train on 48.3% and 44.0% of the bookings, signed off (issue 1, reply a).
- g_research_crypto_forecasting_1m: test windows from 2021-10-25, 2020-12-22 and 2020-02-28 (the newest, the 2021 bull
  run, the 2020 crash); the crash window trains on 48.25%, signed off (issue 9, reply a); issue 8's check against each
  coin's naive forecast (TP-10 leg 1) is to be measured again on these windows.

## 2026-11-11, the floor in two tiers and the curator's window decisions, round 2 (no container built)

SPLIT-14 is amended (Lennart, 2026-11-11): the newest window and at least one other train on at least 50% of the rows;
further windows may train down to 30% (lower only with a reason the curator accepts), and at most as many windows
train under 50% as at or above; the splits comment names every window under 50%, and no model score is required. In
every floor case of the two rounds at least two windows already kept half the rows; a flat 40% would still have cut
windows the curator kept. `dataset windows` lists candidates down to 30%. The curator's round-2 marks are applied where
the precedent check found them consistent; the README files follow at the next `dataset check`.

- Windows changed: climate_model_weather_forecasting_1m (24-30 July, 1-7 May and 13-19 February 2023 with a 3-day gap,
  as a forecast is issued up to three days ahead; horizon B, issue 1 B), pkdd_15_taxi_trip_time_prediction_ii_1m (the
  calendar months February, April and June 2014; horizon B, issue 1 B), mortgage (2015 Q1, 2012 Q2 and 2009 Q3, the
  calm, recovery and crisis regimes; issue 16 B), noaa_storm_events_damage (2025, 2021 and 2017; issue 16 B; the
  newest window's gap rows are in no split, an accepted warning), rain_in_australia (26 fortnights one every 16 weeks,
  May 2018 to January 2026; issue 7 B), rossmann_store_sales (20 June-31 July 2015, the Christmas weeks of 2014 and
  late spring 2014; issue 1 B; the gap day in no split, an accepted warning).
- Windows kept, now within the amended floor or argued anew: anes_voting_2026 (nine elections, the four oldest on 49.2%
  to 40.0%), ieee_fraud_detection (March-May 2018, March on 38.9%), maps_router_eta_1m (the three newest weeks, the
  oldest on 44.8%; the consistency check of 2026-11-10 closed; its full check was stopped after 52 minutes, the counts
  are the definition's own), mercedes_benz_greener_manufacturing (nine windows of 320 cars, three on 46.7% to 31.5%),
  melbourne_housing_market and perth_house_prices (stale texts fixed). Each has its horizon signed off.
- g_research_crypto_forecasting_1m: the release's `supplemental_train.csv` (21 September 2021 to 24 January 2022,
  2,518,278 rows) is downloaded and read with train.csv, the history features running across the seam (issue 10, B);
  the frame grows to 26,001,823 rows, the model figures are dated to the windows that ended on 20 September 2021, the
  91-day horizon is signed off, and issue 9 is proposed again on the longer history. The newest window holds 99
  EOS.IO bars of 26-27 October 2021 with a Low near 1.09 at a price near 4.8, kept and noted.
- Raised: consistency checks on airqo issue 6 (September scores a site without history), kickstarter issue 1 (six or
  nine years), lending_club issue 1 (a 2014 quarter) and alfa_battle issue 5 (the other half of the year); answers on
  the horizons of chicago_traffic_crashes (one month), home_credit_default_stability_1m (the scorecard argument; four
  months), sberbank_housing_market_forecasting (seven months, the sources' shortest) and on hotel_booking_demand
  (all ten dates) and onlinenewspopularity (nine or seventeen windows); cooking_time_1m issue 2 (every other week, now
  that the floor opens 4-10 December). nyc_taxi_trip_duration_1m's horizon reason "calendar months would leave only
  May and June above the floor" is reworded: months would now give three windows, but no source speaks for a month.
- `/add-dataset` and the column auditor now list every file of a release and ask for a reason for each file left out
  (g_research's supplemental file was never downloaded).
- Every window under half the rows needs the curator's sign-off (Lennart, 2026-11-11): `dataset check` warns
  `splits_train_under_half` (and `splits_train_under_floor` under 30%; a broken core is the error `splits_floor_core`),
  counted on the curated frame's rows; the review raises it as an issue, and the definition accepts the warning only
  with the curator's CC date. The six definitions already signed off accept it: wisconsin_local_government_property_
  insurance_fund (2026-11-08), ashrae_great_energy_predictor_iii_1m (2026-11-10), anes_voting_2026,
  ieee_fraud_detection, maps_router_eta_1m and mercedes_benz_greener_manufacturing (2026-11-11).

## 2026-11-10, horizon audit and the curator's window decisions, round 1 (no container built)

The curator's marks on the test-windows board (Lennart, 2026-11-10) are applied where the window length holds; a
model-free audit argued each length from its source ("if the current time horizon makes sense and is justifiable keep
it and resolve them, otherwise raise them"). Every temporal dataset on the board now has a `**Horizon:**` block in its
REVIEW.md, which the curator signs off like the metric; each record of a settled horizon has the CC line "the declared
horizon (...) is checked". The README files follow at the next `dataset check`; the containers at the next build.

- aeolus_rebuilt_1m: test windows chosen by season (issue 1, B): 18-31 December, 3-16 July and 13-26 March 2024
  instead of the newest six weeks; 14 days and the one-day gap stay, with a new reason (no source states a refit
  cadence; two weeks keep a window under the 500k test cap and spread a single storm or outage). The 17,947 flights of
  2024-12-17, the newest window's gap day, are in no split and leave the frame (13,690,703 rows); `TEST_WINDOWS`, the
  fit reason's cancellation share and the notes on the earlier windows follow.
- nyc_taxi_trip_duration_1m: test weeks 24-30 June, 27 May-2 June (Memorial Day) and 8-14 April 2016 instead of the
  last three weeks of June (issue 1, B); 7 days and the one-day gap stay, with a new reason. The 8,028 trips of 23 June
  leave the frame (1,434,623 rows); the April train side (766,644) is under the 1M budget; stale counts fixed and the
  June LightGBM scores labelled.
- delivery_eta_1m: test weeks 1-7 January, 18-24 December and 4-10 December 2023 (every other week; issue 1, B)
  instead of the last three weeks; the 45 features `num_76` to `num_121` that stop on 23 November 2023 stay, with a
  `Kept on purpose` note (issue 2, A: the prediction point, and the block is still present in every test window).
- cooking_time_1m: the three weeks from 14 December 2023 to 3 January 2024 stay, now declared as cutoffs; the splits
  comment says they are the only weeks above the 50% floor and lie before and over New Year (issue 1, B).
- consumer_complaints_1m: test quarters October-December 2025, January-March 2025 and July-September 2024 (issue 1, B);
  the quarter is stated as an assumed refit cadence, the "180 days" corrected to the CFPB's 15 and 60 days, and the
  notes state the one to two months of open closures each train side holds.
- ashrae_great_energy_predictor_iii_1m: windows unchanged (issue 1 resolved as A); the use case (a savings baseline fit
  once and used for a year or more) is the reason for 4 months, SPLIT-14's amendment of 2026-11-08 the reason for the
  oldest window (49.47%, was 49.12%), with LightGBM's RMSLE on the two valid windows next to all three; an ashrae row
  under SPLIT-14 in splits.md's Cases.
- numerai_v5_2_1m: windows unchanged (issue 12 resolved as A); Numerai's one-year ranking is the reason for 52-era
  windows, and v5.0's feature date the reason for walking back from the newest.
- "Refit every week (TabReD)" is removed from delivery_eta_1m and cooking_time_1m: TabReD states no refit cadence; a
  week is its validation and test length.
- Raised, not applied: the horizon sign-offs of pkdd_15 (calendar months, 30 days or a week), climate_model (a 3-day
  gap, since a forecast is issued up to three days ahead) and home_credit (three-month windows), and g_research issue 10
  (the release's supplemental file, 21 September 2021 to 24 January 2022); their window issues wait on these.
- The review page shows each `**Horizon:**` block as the record's first issue, "H", in the issue shape (verdict, a
  closed Details box with the declared windows, an options table with today's length as the implemented row,
  recommendation); the blocks are rewritten in that shape, and the separate horizon issues of pkdd_15, climate_model
  and home_credit are folded into their blocks.
  maps_router_eta_1m issue 1 has a consistency check: the marked A keeps a train side of 44.8%, under the floor, and
  the floor's 40% allowance needs recurring entities.
- Window proposals with a Horizon block for the 17 other temporal datasets whose windows do not reach back to the 50%
  floor or fall below it: mortgage, lending_club, kickstarter (and its issue 2: date by launch, since the scrape cuts
  the newest year), alfa_battle_2_0_task_2, rain_in_australia, noaa_storm_events_damage,
  airqo_low_cost_air_quality_monitor_calibration_challenge, chicago_traffic_crashes, rossmann_store_sales,
  onlinenewspopularity, perth_house_prices, melbourne_housing_market, anes_voting_2026, ieee_fraud_detection,
  mercedes_benz_greener_manufacturing, sberbank_housing_market_forecasting, hotel_booking_demand. The other 25
  temporal definitions already use every window above the floor.

## 2026-11-10, test windows chosen per dataset (SPLIT-15); proposals for the temporal `_1m` versions (no definition changed)

- SPLIT-15 is rewritten: the newest window is always a test window, and the others are the curator's choice per
  dataset, argued from the use case with statistics of the data, never a model's score. `dataset windows <name>`
  lists the candidate windows with their months, rows, train share, target and feature drift; the README's splits
  section describes the chosen windows ("The test windows", at the next check). Explicit `cutoffs` must include the
  newest window; the 11 definitions that declare cutoffs do.
- A proposal on the test windows is an open issue in the REVIEW.md of 11 temporal `_1m` versions, for the curator to
  decide: other windows for aeolus_rebuilt_1m, climate_model_weather_forecasting_1m, delivery_eta_1m,
  nyc_taxi_trip_duration_1m, pkdd_15_taxi_trip_time_prediction_ii_1m, maps_router_eta_1m, consumer_complaints_1m and
  home_credit_default_stability_1m; today's windows for numerai_v5_2_1m and ashrae_great_energy_predictor_iii_1m;
  cooking_time_1m has no alternative above the floor (its splits comment should say what it cannot test).
  g_research_crypto_forecasting_1m's proposal is in the PR description, as its folder is held by another session.
- Found on the way: maps_router_eta_1m's oldest window trains on 44.8% of all routes, below SPLIT-14's floor, now
  that the container keeps every route (its proposal fixes it); ashrae_great_energy_predictor_iii_1m's January-April
  window trains on 49.47% (the splits comment says 49.12%), under the floor's 40% allowance for recurring meters;
  delivery_eta_1m's features change on 23-24 November 2023 (`num_96` goes from 1.8% to 99.7% missing, 31 of 217
  numeric features move by more than half a standard deviation), which no curation note mentions yet.

## 2026-11-10, the `_1m` versions keep every training row (issue #70; no container built)

- A `row_budget` now caps only the test sides in the container: each split tests on at most 500k rows, drawn as
  before (stratified, whole groups, whole time values). The train sides keep every row they may use: all earlier rows
  of a temporal window minus the gap, every row of an IID or grouped fold outside its test side. A benchmark fits on
  at most 1M of them, drawn by `subsample_train` (`data_foundry.v2`); the container records the default sampler in
  `experiment_metadata.train_sampling`: for a temporal train side the newest year, extended back in time until it
  holds 1M rows, and a random 1M of those (whole minutes for g_research_crypto_forecasting_1m); whole groups of a
  grouped side; stratified rows otherwise.
- IID and grouped versions no longer sub-sample the frame to 1.5M rows before the split: the 3-fold cross-validation
  runs on the full frame, and the test rows over the cap train in their fold.
- The 18 `_1m` definitions describe the new sampling in `task_summary.split`, the row-budget bullet of
  `curation_comments`, their `splits_comment` and `History` bullets. Their windows, cleaning and code are unchanged.
  Their frames, splits and READMEs change at the next check: the frames grow to the full data.
- Counts of the earlier 1.5M-row sample, recounted on the full frame: amex_non_iid_1m has 458,913 customers (was
  124,466); huntprohibited_1m keeps all 29 ads priced 999,999,999 (was 14) and 10,331 priced 1, 18.7% blocked (was
  3,962, 19.0%); fraud_detection_in_electricity_and_gas_consumption_1m has 61 rows that repeat another row of the same
  client (was 57); allstate_claim_prediction_challenge_1m no longer gives the claims per test fold.
- Scores in the notes that were measured on the earlier train sides (a random 1M rows) stay, dated as measured then.
  home_credit_default_stability_1m: the newest year before its July and September windows holds 940k and 825k rows,
  so the rule extends it back to 12 to 14 months. g_research_crypto_forecasting_1m keeps the default rule although its
  History bullet measured only all history against the newest 1M rows: the sampler follows a rule that is good on
  average, not a call per dataset (Lennart, 2026-11-10).
- `Temporal(time_unit=...)`, stored as `task_metadata.time_unit`, says what one step of a numeric time column counts.
  numerai_v5_2_1m declares `"weeks"`, so its newest year is 52 eras, extended back to the newest 151 to 159 eras (1M
  rows) per window, in place of a random 1M of all eras. Seven definitions without a budget declare it too, as their
  horizon already said: `"years"` for apistox, anes_voting_2026, college_scorecard,
  spanish_homeowners_motor_insurance_2010_2014 and wisconsin_local_government_property_insurance_fund, `"months"` for
  alfa_battle_2_0_task_2, `"quarters"` for mortgage. Their frames and splits are unchanged; their containers carry
  the field at the next check.

## 2026-11-11, sat11_hand_algo_runtime: PAR10 alone picks the solver (nothing rebuilt)

- `sat11_hand_algo_runtime` (issue 4, B): PAR10 alone picks the solver: the grouping declares `prediction_unit="row"`
  and no aggregation instead of `select_min`, so a tie counts as the mean of the tied solvers' costs, as in
  asp_potassco_classification. Trained models score the same (no tie on the 60 splits); a constant prediction 18,539 s
  instead of 19,140 s. `dataset check` 0 errors, README regenerated, record CC line; definitions.md no longer names
  sat11 as declaring `select_min`. Nothing rebuilt.

## 2026-11-11 (evening), lung_adenocarcinoma_metastasis reviewed (Andrej; no container built)

- A full review panel (claim, column and split audits, a pathologist's view, a blind reviewer, a task gamer, a
  precedent check, advocate and critic, mediator): ship after changes, all applied. The 67 `AFFX` control probes
  dropped: they measure the preparation and separate the classes (ROC AUC 0.695 together; the earlier note of 0.42
  came from a run that paired labels with the wrong arrays). Dropped as rows: AD355 and AD360 (no clinical data, like
  the `A` patients) and AD218 and AD224, which the sheet codes inconsistently (the same second-review note, "ad w met?"
  and "ad m met?", once a metastasis and once a primary; AD218 lies in the paper's colon expression cluster). 123 rows,
  15 metastases (8 colon, 4 breast, 3 other), 5 per test fold.
- Record markers `Class-dependent Recording` (the metastasis arrays call fewer genes present, ROC AUC 0.722; it runs
  through every gene and stays, carrying a small part of the score) and `Selection Bias` (all resected
  adenocarcinomas, while the question arises only after an earlier cancer elsewhere, which is not recorded); priority
  1. The use-case reason restated: the flag is written in the tumour's pathology note but rests on an earlier cancer
  outside the specimen (USE-1 text and Cases row). LEAK-15 gains the case, the TP-5 row the new numbers.
- `dataset check` 0 errors, 0 warnings, README regenerated; task probe no flag (random forest 0.876, logistic
  regression 0.836, LightGBM 0.811; out of fold on the 125 rows, colon metastases separated at 0.984, breast at 0.76).

## 2026-11-11, lung_adenocarcinoma_metastasis added from lung_cancer's arrays (Andrej; no container built)

- lung_adenocarcinoma_metastasis (new; BeyondArena v0.2 review page, lung_cancer issues 7, B, 4, B and 8, A): the
  arrays of lung_cancer's GEO rebuild (one MAS5 array per tumour) with the target `Metastasis`, the study's flag of a
  possible metastasis from another organ (sheet DATASET B of `SampleData.xls` in GEO's caArray archive, now
  downloaded: 16 of the 127 adenocarcinomas with a clinical history, 8 colon, 4 breast, 4 other), the task the
  source names as "a key issue in lung tumor diagnosis". Binary, ROC AUC (fallback), random stratified split, one
  tumour per patient. The task probe raises no flag (random forest 0.887, logistic regression 0.850, 5 or 6
  metastases per test fold). A new record, since rows, target and values changed (PROV-14, as coad and aeolus);
  lung_cancer stays retired for the histology, with a CC line pointing here. Cases rows under USE-1 (rewritten),
  TP-5 and PROV-14 (new); tcga_lung_histology's assessment notes the new dataset.

## 2026-11-10, `sepsis_survival_minimal_clinical_records` retired as `Trivial` (Andrej; no container built)

- A clinician's rule, age plus five years for men, not fitted, reaches ROC AUC 0.7059 on the 9 shipped splits against
  0.7068 for TabPFN 3.5 and 0.7065 for the best train-only smoother; the best achievable ranking is estimated at about
  0.709. Under the amended TP-4 that is a match, which makes the dataset a candidate to drop; the retirement is a
  curator call on top of that: the task is almost solved (TabPFN within about 0.002 of the best achievable) and very
  simple (+0.0024 ROC AUC over age alone, too small to matter in practice).
- The record is `No (Retired)` with `Trivial` and a CC line, `v2_path` is cleared and the folder is removed; the TP-4
  case row and case list and the evidence.md example are updated.
- Restated on 2026-11-12 (Lennart): paired per split the methods lead the rule on 8 or 9 of 9 splits, so under TP-4 as
  amended that day this is not a match but a real gain too small for any decision (step 2, the curator's call); the
  record's CC line, the case row and the evidence.md example say so. The record adds `Not Representative`.

## 2026-11-10, lung_cancer retired (Andrej; no container built)

- lung_cancer (BeyondArena v0.2 review page, issue 6, B): `No (Retired)` with `No Good Target / Scientific
  Discovery`, on its use case: the histology of resected tumours, which the slide settles, needs no prediction;
  molecular typing matters on ambiguous small biopsies and tumours of unknown origin, which the data lacks. The
  source never predicts the histology: Bhattacharjee et al. (2001) cluster the specimens into a taxonomy of
  adenocarcinoma subclasses, and their one diagnostic claim is primary against extrapulmonary metastasis. The
  study's other targets were tested and fail: 16 possible metastases (ROC AUC 0.861, about 5 per test fold);
  survival after resection, where the arrays score near shuffled labels and stage and age carry the signal;
  lymph-node involvement (0.60). Record CC line, `v2_path` cleared, folder removed; a Cases row under USE-1 beside
  glioma_grading_clinical_and_mutation_features (no rule amended). `tcga_lung_histology` got an assessment line
  raising the same question.

## 2026-11-10, lung_cancer rebuilt from the study's arrays in GEO (Andrej; no container built)

- lung_cancer (BeyondArena v0.2 review page, issue 1, D): the source is GEO GSE83227, the study's deposit of its
  254 arrays, instead of the PNAS Dataset A, which averaged all arrays of each adenocarcinoma patient (47 rows, that
  class only) and kept each array's overall intensity in its MAS4 values, so its spike-in control probes separated
  the classes (ROC AUC 0.85). The definition downloads the series matrix and each array's MAS5 file and keeps one
  array per specimen (a patient's tumour or its normal lung; the first piece and first hybridisation): 197
  specimens, 196 patients, all 12,625 probe sets, split grouped by `patient` (patient 268 has an adenocarcinoma and
  a normal lung). Spike-ins then reach 0.57, the scan date 0.58; logistic regression log loss 0.123 (0.141 on
  Dataset A). `dataset check` passes (one info, `groups_not_clustered`). Record: CC and Assessment lines,
  `required_split` Grouped, `source_links`, `checked_by`. LEAK-15 and LEAK-39 list it as repaired (was kept with a
  note), PROV-13 as a case.

## 2026-11-10, retirement records after the review page's marks

- early_stage_diabetes_risk_prediction: reassessed on the review page and kept retired on several reasons together
  (a selection that makes the fit none; an untrained symptom rule at ROC AUC 0.905 and near-perfect models are
  unrealistic); the record adds `Not Representative` next to `Selection Bias`.
- blood_tests_drink_prediction: the refuted `Trivial` removed from the record (issue 2, B).

## 2026-11-10, PR #58: biomechanical_orthopaedic_prediction and blood_tests_drink_prediction retired

Both were retired on 2026-11-05 (Andrej's marks on the BeyondArena v0.2 review page). Each record is `No (Retired)` with
`No Good Target / Scientific Discovery` and a CC line, its folder is removed and `v2_path` cleared; `DF: Yes`, the
collection tags and the pinned BeyondArena containers stay.
- `biomechanical_orthopaedic_prediction`: `degree_spondylolisthesis` is the criterion of half the labels (one threshold,
  accuracy 0.974). Reassessed on 2026-11-10 under SEL-5: the five other measures still predict (hernia against normal
  ROC AUC 0.889), but neither task they leave has a decision behind it, since disc hernia is diagnosed from MRI and
  symptoms the table lacks. `year` 2006, `problem_type` Multiclass Classification.
- `blood_tests_drink_prediction`: no decision rests on estimating drinks from blood values the doctor already has.
- Guidelines: USE-2, a label that stands in for what the features already measure fits no decision (blood_tests); its
  Cases rows hold both datasets, and SEL-5 names biomechanical as the case whose rest was reassessed and is out under
  USE-2.

## 2026-11-10, PR #58: south_africa_coronary_heart_disease retired (Andrej, review page; no container built)

- Andrej's marks of 2026-11-10 on the BeyondArena v0.2 review page: retired (`No (Retired)`,
  `No Good Target / Scientific Discovery`), the folder removed and `v2_path` cleared; `DF: Yes`, the collection tags
  and the pinned BeyondArena container stay. Reason, in the record's CC line: the positives are men who had already had
  a heart attack and were measured afterwards, some after treatment and a healthier diet, so the label is one the man
  already knows, and the file has no follow-up to re-target (as stroke_prediction and cdc_diabetes_health_indicators).
- Decided for the case it returns, not applied to a definition: the ESL data page as the source with no licence stated
  (the Kaggle copy's `CC BY-SA 4.0` is that uploader's), a random split with a line and no time-basis tag, and no
  `Trivial` (the published Framingham points reach ROC AUC 0.748 against 0.773 for TabPFN 3.5).

## 2026-11-10, `ljubljana_breast_cancer` retired as `Trivial` (Andrej's mark on the BeyondArena v0.2 review page)

- TP-4 now separates a feature or unfitted rule that beats the methods (proof of `Trivial`) from one that matches them
  (a candidate to drop, the curator's call).
- `ljubljana_breast_cancer`: an untrained 3-item score (grade 3, more than 2 involved nodes, capsular breach) reaches
  ROC AUC 0.710 against 0.717 for TabPFN 3.5 and 0.710 for a random forest on 60 folds. The record is `No (Retired)`
  with `Trivial` and `Outdated` and a CC line, `v2_path` is cleared and the folder is removed; a TP-4 case row.

## 2026-11-10, labels a rule assigns from shipped columns: one rule; audiology_diagnosis is `Trivial` (nothing built)

- SEL-19 of 2026-11-05 is folded into SEL-5: a label a published formula or the field's definition assigns from columns
  we ship is handled one way. Drop the rule's inputs and test the rest: a real task ships without them, no signal is
  `No Signal`, too few features left is `No Good Target / Scientific Discovery`, and inputs at hand at the decision
  with a rule that matches the methods are `Trivial`, the rest reassessed from scratch when it still carries signal.
- TP-4: the proof of `Trivial` can be a rule not fitted on the data (a published formula, the field's definition, a
  textbook or clinical score): if the methods learn nothing better than it, the data cannot be used for prediction.
- `audiology_diagnosis`: marker `Trivial` in place of `No Good Target / Scientific Discovery`. The textbook rule on
  the audiogram assigns 194 of 195 cases (accuracy 0.995) against 0.968 for the best model; the case history alone
  keeps a small signal (log loss 0.713 against 0.762) but no decision.

## 2026-11-10, PR #55: horse_colic_survival decided (Andrej; no container built)

- Target `did_not_survive` ("Yes" for died or euthanized, 129 of 344), `binary_classification` with the fallback ROC
  AUC: died against euthanized followed the admission period, survival does not.
- Split: three windows of 57 horses in case-number order (`Temporal(on="case_number", TemporalSplits(window=57,
  unit="rows", n_windows=3, min_train_fraction=0.5))`), `case_number` the hospital number's first six digits, the
  frame sorted by it and then the full number.
- The two recordings of `total_protein` and the 1/2 codes of the later recording kept as a shift between earlier
  and later admissions, an exception to CLEAN-21 (curation note, record line, a Cases row in cleaning_features.md);
  the 10 return visits kept, `use_case` and `row` name admissions; `Class-dependent Recording` stays.
- Curation notes on the collection (one teaching hospital, no dates, the first 229 case numbers matching Pascoe et al.
  1990's 231 horses) and the corrected repeated-hospital-number note. Record: `Binary Classification`,
  `Temporal (NON-IID)`, `Non-IID (Temporal)`, `## Reference`, CC, Assessment and exception lines, `checked_by`.
  `dataset check` passes; README regenerated.

## 2026-11-10, sources as a list, slim v2 dataset metadata, no `version_of` (no container built)

- Every definition declares `sources = (Source(role="publication", platform=..., url=..., license=..., year=...,
  bibtex=...),)` in place of `year`, `source`, `source_url`, `license`, `bibtex` and `bibtex_key`, rewritten by a
  codemod: the values, comments and BibTeX are unchanged (checked field by field against the previous files).
  `2024_lusaka_mobility_prediction_hackathon` and `lt_vehicle_loan_default_prediction` wrote the URL into
  `Metric.source(reference=...)`, which had read the removed `source_url`.
- 14 definitions list the copy they download as a second source (`role="copy"`, with its link and license), as their
  comments already said: airfoil_self_noise, aps_failure, australian_vehicle_insurance_2004_2005,
  biogeographical_ancestry_prediction, biomechanical_orthopaedic_prediction, cirrhosis_patient_survival_prediction,
  heart_failure_followup_survival, in_vehicle_coupon_recommendation, mic, mobile_churn, qsar_oral_toxicity,
  rain_in_australia, sepsis_survival_minimal_clinical_records, pricing_game_2017_french_mtpl. The publication's
  license of qsar_oral_toxicity and rain_in_australia no longer repeats the copy's.
- 13 more list their copies, researched from their download, their record's links and the copies' own pages (Kaggle
  and Hugging Face data cards, OpenML, GitHub, Zenodo, Crossref; 2026-11-10): 5g_energy_consumption,
  body_density_prediction, heloc, house_sales, hr_analytics, jm1, lending_club (its Zenodo cut and the Kaggle file are
  two `part`s, joined by loan id), lung_cancer, nyc_taxi_trip_duration_1m, sdss_17, sepsis_prediction_1m,
  south_africa_coronary_heart_disease, immoscout_german_house_prices. A publication's license that was the copy's
  moved to the copy: lending_club (CC0 of the Kaggle uploader), nyc_taxi_trip_duration_1m (the competition rules),
  south_africa_coronary_heart_disease (CC BY-SA 4.0 of the Kaggle copy; the ESL page states none). The publication of
  immoscout_german_house_prices is the deleted Kaggle dataset (license unknown), seen in the notebook of November 2020
  that read it; OpenML 43342, the copy we download, keeps its CC BY-NC-SA 4.0 and its BibTeX entry.
- Six licenses written as the text `"None"` are `None`: biogeographical_ancestry_prediction (now CC BY-NC-ND 4.0, the
  open-access license of the article that holds Table S1A; its GitHub copy states none), body_density_prediction
  (now the StatLib file's terms: free to distribute and use for non-commercial purposes), coffee_rating_prediction,
  kickstarter, lung_cancer, pancreatic_cancer_mouse_detection.
- 12 definitions accept `meta_license_unknown` with the reason, as the other datasets without a known license do.
- The 18 `_1m` versions drop `version_of` and `version_comment`: a version sub-sampled to a `row_budget` reads the raw
  files of its name without the suffix. The version comment is a `curation_comments` bullet ("The row budget: ...").
  `protein_model_quality_rf_pcp` drops `raw_data_from`, which named itself.
- The containers write the new `dataset-mold-v2` metadata (sources, no flat duplicates), so every checksum changes:
  every README is stale until the next `dataset check`. A v2 version is saved under its own name, not under
  `<name>/versions/`.

## 2026-11-10, australian and loan_default: the same frame under pandas 2 and 3 (no container built)

- The opt-in data check (`DATA_FOUNDRY_V2_DATA_CHECKS=1`) failed for both on pandas 3: the READMEs had been written
  under pandas 2, whose parsers read some values a unit off in the last place. Those bits change the content hash that
  orders the rows, so the shuffle (australian) and the ties of the time sort (loan_default) came out differently.
- `australian_vehicle_insurance_2004_2005`: `dataCar.csv` is read with `float_precision="round_trip"`, as bemtpl97 and
  spanish_motor_insurance_coverage_level_2022_2024 already do (`exposure` and the target were off).
- `loan_default_prediction_imperial_college`: the 19 integers too long for int64 are converted with Python's `float`
  instead of `pd.to_numeric` (pandas 2 was off on up to 19,795 rows of a column); `train_v2.csv` is read with
  `float_precision="round_trip"`.
- Both now give the same checksum under pandas 2.3 and 3.1; READMEs regenerated (new checksums, new sample rows).
  The rows change order, so the shipped splits change; no value changes under pandas 3.

## 2026-11-10, PR #47 re-review, fourth round: the last two issues settled and the verdicts (no container built)

- `pricing_game_2016_french_fleet`, issue 14 (A, Andrej: "We go with A over E because it provides the larger test
  size"): the split by contract stays, 3 x 3 folds by `fleet_group` over 2011-2013. `splits_comment` names the hold-out
  of 2013 trained on 2011-2012 as the reference design, which allows no repeats; A is its approximation (the same
  ranking of 7 models, tau 1.00; distance 0.20 against E's 0.14, within the hold-out's noise). Issue 13's provisional
  exception (no fleet record) stands. Verdict: ship after changes.
- `noaa_storm_events_damage`, issue 15 (a): the damage stays uncapped; the notes state the ranking noise (Kendall's W
  0.62 across the test years) as a fact of the task. Verdict: ship.
- Verdict ship: boreal_postfire_lichen_biomass, loan_default_prediction_imperial_college, noaa_storm_events_damage,
  pricing_game_2017_french_mtpl, spanish_motor_insurance_coverage_level_2022_2024, wadden_sea_sibes_macoma_abundance.

## 2026-11-10, PR #47 re-review, third round: Andrej's marks applied (no container built)

Verdicts: ship after changes for boreal, loan_default, pricing_game_2017, spanish coverage and wadden; ship for
wisconsin. Open: noaa_storm issue 15 (the AI now recommends keeping the damage uncapped) and pricing_game_2016 issue 14.

- `boreal_postfire_lichen_biomass`, issue 8 (a): SK plots are one group each again (216 groups: 26 NT, 190 SK); the
  fire-map grouping of 2026-11-09 is removed (no NFDB/NBAC download, no `_prepare_raw_files`, no Decision). The notes
  give its measured effect: burn-mates in training flatter the SK RMSE by about 5 kg/ha against a fold SE of about 40;
  no model changes rank. The NT site-sheet coordinates (issue 9) stay. Probes as before 2026-11-09. A SPLIT-24 Cases row.
- `wadden_sea_sibes_macoma_abundance`, issue 8 (C): `mean_group_normalized_rmse` over the survey years (new scoring
  column `survey_year`), from context, in place of the pooled RMSE on the density, where 2014 held 75.5% of the squared
  deviation. Task probe: random forest 0.962 against the dummy's 1.046, 5 of 5 splits. A MET-1/MET-11 Cases row.
- `loan_default_prediction_imperial_college`, issue 6 (a): f615 and f617 stay; their bullet says they flag the
  previous loan's default, not its settled loss, and add nothing on the row's own loss read with the row alone. A
  LEAK-9 protocol line in the notes and `splits_comment` (the entity's next row is found from shipped columns; reading
  its f615/f617 lifts the Gini from 0.20 to 0.63; no feature or model step may use other test rows). A LEAK-9 Cases row.
- `pricing_game_2017_french_mtpl`, issue 6 (a): `splits_comment` states the yearly drift of the claim level, 0-6% a year
  on the AIcrowd copy. Issue 7 (b): the floor stays 0.1 EUR, its reason restated under MET-13 as amended 2026-11-09.
- `spanish_motor_insurance_coverage_level_2022_2024`, issue 12 (A): the log1p scale stays.
- `wisconsin_local_government_property_insurance_fund`, issue 6 (A): losses stay uncapped; the notes give each window's
  one-row swing and read the first tuned run under TP-3 and TP-2.
- `dataset check`: 0 errors, 0 warnings on every changed definition; READMEs regenerated.

## 2026-11-09, PR #47 re-review, second round: Andrej's marks of the evening applied (no container built)

Verdict ship: noaa_afsc_bottom_trawl_survey_cpue, spanish_motor_insurance_2015_2018,
spanish_motor_insurance_coverage_level_2022_2024, wisconsin_local_government_property_insurance_fund (CC ship lines;
the claims stay until the work reaches main). Answered and open: boreal issue 8 (the AI now recommends going back to
one group per SK plot; B is still implemented), loan_default issue 6 (keep f615/f617 with a protocol line),
pricing_game_2016 issue 14, pricing_game_2017 issues 6 and 7, wadden issue 8, noaa_storm issue 15.

- `noaa_storm_events_damage`, issue 12 (c): the mean Tweedie deviance is weighted by `cell_weight`, 1 over the entries
  of the entry's county or zone x event type x year (`cell`), declared as the task's `unit_weight`, neither column a
  feature; `use_case` reworded to a planner who totals the damage of events already reported. Issue 14 (B):
  `min_prediction` $10, the smallest damage the source records. Issue 15 measured on the new score (open: uncapped,
  Kendall's W 0.62 across the test years; capped at $10M, 0.91). MET-1/MET-17 and MET-13 Cases rows.
- `pricing_game_2016_french_fleet`, issue 13: no fleet record, a provisional exception to CLEAN-19 (under the split by
  contract the record would carry test periods' claims into test periods' features), revisited with issue 14; a
  Decision entry and a Cases row. Issue 15 (a): `rescaled_mean_tweedie_deviance` stays; the notes give Kendall's W
  0.85 against 0.87 for the weighted Gini.
- `spanish_motor_insurance_coverage_level_2022_2024`, issues 9 and 10 (a): no claim history for renewals, the split
  by policy stays; a LEAK-9 protocol line in the notes and `splits_comment` (a test policy's next year sits in its
  fold and its premium gives this year's claims away, +0.12 Gini when read; no feature or model step may use other
  test rows); a LEAK-9 Cases row.
- `spanish_motor_insurance_2015_2018`, issue 9 (a): `normalized_gini` stays as a recorded curation decision; its
  reason names the insurers' Kaggle competitions and the 2022-2024 sibling (the data article names no metric); the use
  case reads "to rank the risk and set the premium".
- `wisconsin_local_government_property_insurance_fund`, issue 4 (a): the premium stays a scoring column only (the
  outside agency's price the source's engine replaces; no leak, no gain). Issue 5 (b): `prev_year_claims`, the
  member's claim count of the year before, missing on every 2006 row; no consistent effect on the score, shipped for
  fidelity. The notes no longer say `NoClaimCredit` was read from the fund's rating.
- `noaa_afsc_bottom_trawl_survey_cpue`, issue 10 (a): the two-year windows stay; the split text, the no-gap sentence
  and the exception to SPLIT-10 now name a refit after each two-year survey cycle.
- `wadden_sea_sibes_macoma_abundance`, issue 9 (a): the latest survey before the sample stays, the reason recorded
  (the nearest survey moves the elevation by a median 0.08 m, about the 0.07 m between successive surveys).
- Rules: MET-13's floor is the lowest value the use case's actor acts on, stated with its fact, never above the
  smallest plausible mean (Andrej; replaces the two-orders convention of 2026-11-06; also in definitions.md and the
  metric library's descriptions). `BENCHMARK_CHANGES_TODO.md`: "Losses for deviance-scored tasks", a TabArena call,
  with an open-research list.
- `dataset check`: 0 errors, 0 warnings on every changed definition; READMEs regenerated.

## 2026-11-09, wisconsin_local_government_property_insurance_fund: issue 6 opened (no container built)

From Andrej's review of how the working copy handles exposure; the definition is unchanged.

- REVIEW.md issue 6 (open): each window's Gini moves by 0.1 to 0.3 when its largest claim's row leaves the test set;
  in 2010 the member id's gain is where the model ranks one $12.9M claim, and without that row the model without the
  id scores higher (0.342 against 0.257). Options: uncapped with notes and a TP-3 gate on the first tuned run
  (recommended), losses capped in scoring, or retire. Run: `runs/2026-11-09_wisconsin_2010/`, outside the repository
  (untuned LightGBM Tweedie, 5 bagged seeds).

## 2026-11-09, frempl_french_motor_personal_line: the normalized weighted Gini (Andrej; no container built)

Andrej's call on review issue 11, from his review of how the working copy handles exposure. Rows, target, weight,
features and folds unchanged.

- Metric: `normalized_weighted_gini` weighted by `Exposure`, in place of `ordered_lorenz_gini` with `per_unit=True`
  (D9, 2026-11-06). On one set of test rows the old score is the new one times the perfect order's Gini (0.959 to 0.966
  on the 9 shipped splits), so models rank the same on every fold: ten predictors in the same order under both forms on
  each split and on the mean (run of 2026-11-09, `runs/2026-11-09_frempl_norm/`, outside the repository). The scores now read
  on the 0-to-1 scale of australian_vehicle_insurance_2004_2005 and spanish_motor_insurance_coverage_level_2022_2024.
- Notes: a metric bullet says why; the metric reason and the bullets on the metric's stand-ins, the learners and the
  paired comparisons are re-measured in the declared form (untuned LightGBM, 3 seeds: weighted Tweedie 0.178, squared
  error 0.146, 1/`Exposure` 0.191); older numbers are labelled unnormalised. A CC bullet, REVIEW.md issue 11
  (resolved), a CC line and an Assessment in the record, the frempl Cases row of `metrics.md` updated. `dataset check`:
  0 errors, 0 warnings; README regenerated.

## 2026-11-09, spanish_motor_insurance_coverage_level_2022_2024: a stale note fixed, the log1p scale opened for discussion (no container built)

From Andrej's review of how the working copy handles exposure. Rows, target, weight, features, split and metric
unchanged.

- Notes: the "Why log1p" bullet said frempl_french_motor_personal_line ships log1p; it now says frempl shipped log1p
  until 2026-11-08 and the identity scale since (its issue 7 (b)), as australian_vehicle_insurance_2004_2005 and
  pricing_game_2016_french_fleet do. `dataset check`: 0 errors, 0 warnings; README regenerated.
- REVIEW.md issue 12 (open, for discussion): keep the cost per year on the log1p scale (Lennart, 2026-11-06) or ship it
  on the identity scale like the other cost-rate tasks; the AI recommends keeping log1p (rules met, no measured cost,
  frempl's reason rests on a feature this table lacks).

## 2026-11-09, sex in insurance pricing: today's law of the data's country (Andrej; no container built)

Andrej's call on the cross-dataset item "Keep sex out of every insurance pricing task, or decide by each use case's
actor?", option a: "If the EU bans it today, we treat it as if it also has been banned before. For non-banned countries,
we use it.", then "I go with a.". It replaces the family stance of 2026-11-08 (Lennart). No container was built.

- Rule: the Tensions row on rating factors in principles.md now reads that sex leaves the rating factors of an insurance
  pricing task when the law of the country the data come from bars it today, as if the ban had always applied, and stays
  where that law allows it (amended 2026-11-09, Andrej); its Cases name the five tables with a sex column. A USE-6 Cases
  row in use_case.md for australian.
- `australian_vehicle_insurance_2004_2005`: `gender` is back among the rating factors (six), as s41 of the Sex
  Discrimination Act 1984 (Cth) (compilation of 1 November 2025, read 2026-11-09) allows sex in the terms of an
  insurance policy when based on actuarial or statistical data it is reasonable to rely on. New issue 10, resolved,
  reopening issue 7 (dropped 2026-11-08). Adding the column changes the rows' content order and so the shipped splits;
  the notes' model numbers, the metric reason and the accepted warning are re-measured on the new splits, except the
  metric reason's claim-frequency comparison, which keeps its date. Effect of `gender` on the declared weighted Gini (9
  shipped splits, every fit weighted, with minus without): Tweedie GLM 0.133 against 0.130 (+0.004, SE 0.001, higher
  with it on 7 of 9), LightGBM -0.007 to +0.002 within noise (300-round Tweedie and L2; regularised Tweedie and L2 over
  3 seeds). `dataset check`: 0 errors, 0 warnings; the leak, weight-proxy, shared-unit, hidden-group and dtype probes
  find nothing; the task probe's linear family scores 0.122 against the dummy's 0 (5 of 5 splits). A CC bullet and a CC
  line in the record.
- EU tables: bemtpl97, `frempl_french_motor_personal_line`, `pricing_game_2017_french_mtpl` and
  `spanish_homeowners_motor_insurance_2010_2014` keep sex dropped, as EU law bars it today (Test-Achats, CJEU C-236/09,
  in force for new contracts from 21 December 2012); rows, features and splits unchanged. In frempl, pricing_game_2017
  and spanish_homeowners the notes' "Dropped" sentence and the `_clean` comment give the reason as today's French or
  Spanish law under EU law instead of the family stance; their CC bullets of 2026-11-08 stay as written. `dataset
  check`: 0 errors, 0 warnings on all three; READMEs regenerated. bemtpl97 (claimed by Lennart) is unchanged: its notes
  already give EU law as the reason.

## 2026-11-09, PR #47 re-review: Andrej's marks from the information audit, and the training-only columns noted (no container built)

Andrej's marks of 2026-11-09 on the re-review page: allstate 8 and 9, frempl 10, loan_default 5 and noaa_afsc 11 (A,
as implemented), spanish_motor_insurance_2015_2018 10 (C); and his call on the cross-dataset item "Give format 2 a
training-only column role?": no such role for now, a notes bullet in each dataset that drops such columns. No container
was built; rows, features, splits and metrics are unchanged, the checksums change with the notes. Answered on the page
and still open: pricing_game_2016 issues 13 to 15, pricing_game_2017 issue 6, loan_default issue 6, noaa_afsc issue 10,
spanish 2015-2018 issue 9, wadden issues 8 and 9, wisconsin issues 4 and 5, and the cross-dataset item on sex in
insurance pricing.

- `allstate_claim_prediction_challenge_1m`, issue 8 (A): the folds keep testing on all rows, the gaps kept as missing.
  Issue 9 (A): the split stays by household; the splits comment gives the 2005-to-2006 score of 0.064 as above the
  household folds of that build (it said "inside") and says that the training rows are the test year's, their amounts
  read at the release (about 2011), more developed than at a 2006 renewal. Two CC bullets.
- `frempl_french_motor_personal_line`, issue 10 (A): no claim amount of the record a contract change continues and no
  flag; a CC bullet.
- `loan_default_prediction_imperial_college`, issue 5 (A): f529-f531, f533-f535 and f537 stay out under the exception
  to LEAK-10 of 2026-11-03; the exception's bullet names the confirmation.
- `noaa_afsc_bottom_trawl_survey_cpue`, issue 11 (A): the 2026 hauls stay, with the build check of the notes, which
  names the confirmation.
- `spanish_motor_insurance_2015_2018`, issue 10 (C): no column for the customer's earlier policy-years; a `Note:`
  bullet after `other_policies_at_start` gives the gap, recounted on the raw file (442 of 4,362 test rows; 26.9% after
  an earlier claim, 11.5% after claim-free years, 38.0% without; 15 to 44 training rows per window); a CC bullet.
- Training-only columns (cross-dataset item, Andrej): 13 definitions get a bullet "Note: held for training rows only,
  not shipped (cross-dataset item of 2026-11-09, Andrej): ..." listing the columns the actor holds for past rows when
  it fits but not for a new unit when it predicts, dropped today (MET-14, LEAK-41, MET-16): australian (`numclaims`),
  frempl (`RecordEnd`, the next record's counter rises, the sign of the 967 recourse amounts), spanish coverage (the
  claim counts and cost per cover, `policy_status`), pricing_game_2016 (`nombre_de_sinistre`, the claim lines,
  `Date_Fin_Situ`), pricing_game_2017 (the claim lines), spanish_homeowners (`NClaims2`, `NClaims1`, `Claims1`,
  `Types`, `Retention`), spanish 2015-2018 (`N_claims_year`, `Lapse`, `Date_lapse`, the claim-type sample), wisconsin
  (`Freq`, the claim lines), loan_default (f527, f528, f468, f471, f536, the f221 columns with f278), noaa_storm (the
  tornado rating and path, end point, casualties, crop damage, `CATEGORY`, `SOURCE`, estimated speeds, blanked
  durations, narratives), noaa_afsc (the catch's count and weight, `taxon_confidence`, the tow's realized effort,
  vessel, time of day, performance code), wadden (the measured sediment, sampling type, platform, core area, the other
  taxa and the biomass), allstate (`Vehicle`, the in-year car count). A CC line in each record.
  liberty_mutual_fire_peril_loss_cost releases none; boreal_postfire_lichen_biomass is handled with its own issues.
- `dataset check`: 0 errors, 0 warnings on all 13; READMEs regenerated.
- `boreal_postfire_lichen_biomass`, issue 9 (B, Andrej): every NT plot ships its transect start from the authors' site
  sheet `All_site_info_NT.xlsx` instead of the lichen sheet's 0.01 degree grid. The grid, with the three repaired plots
  on it, only links CG2 and F2 and is not shipped; groups and test plots are unchanged. The duplicate warnings are
  recounted: 518 copies (506 at 0), all within one plot; 976 conflicting rows; 28.8% of the variance within a plot.
  Random forest RMSE +4.2 kg/ha (SE 3.3). A CC bullet.
  Issue 8 (B, implemented after the ablation Andrej asked for; open for his confirmation): SK plots are grouped by the
  burn of their fire year (+-1) in Canada's fire maps, NFDB agency perimeters and NBAC 1972-2025 (Open Government
  Licence - Canada, about 2 GB), read once by a new `_prepare_raw_files` into `sk_fire_polygons.csv`. 94 of 190 plots
  join; 20 burns of 2 to 9 plots hold 69 plots. Groups go from 216 to 167 (26 NT + 141 SK), and the SK test distance
  to training from 3.4 to 4.3 km. The score moves within the fold draw (random forest 1,166.8 to 1,186.3 kg/ha, SE 24
  to 29); removing the test plots' burn-mates from training raised the forest's RMSE on them by 31 kg/ha (SE 9). New
  Decision; `download_description`, the grouping definition, `task_summary`, `splits_comment` and notes rewritten.
  The training-only note bullet as above (the cover-based biomass and presence flag, dropped; the NT ground-cover sheet
  and the destructive calibration samples, not read), with a CC line. `dataset check`: 0 errors, 0 warnings.
- `spanish_motor_insurance_coverage_level_2022_2024`, issue 11 (A, Andrej): the normalized Gini of the cost per year
  weighted by the time on risk stays, not the Gini against the premium; a CC bullet and a CC line. Issues 9 and 10
  answered and open: the shipped folds hold a test-to-test channel (next year's premium of the same policy follows this
  year's claims; +0.12 Gini for weighted LightGBM when read), and the release dates rows by year only.
- `noaa_storm_events_damage`, issue 13 (A, Andrej): `SOURCE` stays dropped, as the column as published carries the
  post-event "NWS Storm Survey" marker (23,621 entries) and keeping the reporter needs an outside archive and an
  approximate match; a CC bullet and a CC line. Issue 12 answered and open: the planner's unit is a county or zone,
  hazard and year; per-entry and per-cell scores measured on the shipped splits (Kendall's tau 0.86 / 0.79 / 1.00 in
  2023 / 2024 / 2025).
- Probe loader (`.claude/skills/knowledge-data-foundry/scripts/dataset_io.py`): the unit of a unit weight is no
  longer read as a feature by the leak, task and group probes (`feature_columns` already left it out). Probe runs of
  the four definitions with a unit weight (boreal_postfire_lichen_biomass, dementia_prediction,
  pancreatic_cancer_mouse_detection, superconductivity) before this read it; boreal's are re-measured (task probe:
  random forest 1,182.6 against the training mean's 1,245.6, better on 90% of splits; group probe: LightGBM R^2 0.380
  random against -0.015 grouped), the other three are not.

## 2026-11-09, PR #47 re-review: the training labels' maturity stated in every claims definition (no container built)

Andrej's call on the cross-dataset item "State how mature the training labels are, in every claims definition?": B,
a notes bullet in each definition, no gap and no mask. No container was built; rows, features, splits and metrics are
unchanged, the checksums change with the notes.

- Ten definitions get a bullet "Note: how mature the labels are (cross-dataset item of 2026-11-09, Andrej): ...":
  what the claim amounts are (paid, incurred or closed only), as of when they were valued, the share still open at a
  refit where the source gives closure years or a status, and whether both sides of the split carry the same
  maturity: allstate_claim_prediction_challenge_1m, australian_vehicle_insurance_2004_2005,
  frempl_french_motor_personal_line, liberty_mutual_fire_peril_loss_cost, pricing_game_2016_french_fleet,
  pricing_game_2017_french_mtpl, spanish_homeowners_motor_insurance_2010_2014, spanish_motor_insurance_2015_2018,
  spanish_motor_insurance_coverage_level_2022_2024, wisconsin_local_government_property_insurance_fund. No source
  dates its extract. Only pricing_game_2016 gives closure years: 38.5%, 39.2% and 39.2% of the claims of 2011 to 2013
  were still open at the next 1 January, with 37.1%, 38.7% and 38.5% of their positive charge (counted on
  train_sinistres.csv, the 41 claims open at the extract counted as open); wisconsin keeps closed claims only.
  spanish_motor_insurance_2015_2018 is the one whose sides differ: its test years end at the release's edge, so its
  test labels are the less developed. Facts already in the notes moved into the bullet: pricing_game_2016's closure
  parenthesis, pricing_game_2017's "paid or incurred ... not stated", spanish_homeowners' note on the previous-year
  claims (replaced), wisconsin's "only claims that are closed". A CC line in each record.
- Not yet covered: bemtpl97 and fremtpl2 (Lennart), allstate_claims_severity and porto_seguro (unclaimed);
  nfip_redacted_flood_claims and ny_wcb_assembled_claims (Lennart) have no folder here.
- `dataset check`: 0 errors, 0 warnings on all 10; READMEs regenerated.

## 2026-11-09, what only the scorer knows: `known_at_scoring` in the task summary (no container built)

Lennart's suggestion of 2026-11-09: the task summary says what is known at prediction time, and now also what is known
only when scoring. The task summary is not stored in the container, so no checksum changes.

- Format: an optional `TaskSummary` field `known_at_scoring`, shown in the README's "In brief" as "Known only when
  scoring" after "Known at prediction time", and on the review page. It names a metric input recorded with the outcome,
  such as a realized time on risk that weights a rate; empty when the scorer knows only the target. A test covers it;
  definitions.md ("In brief") and the template describe it.
- Rules: MET-15 gets a "Why" on why the same column is a weight and never a feature. A realized denominator is part of
  the label: known for the training rows and when scoring, since those periods are over, but not at the prediction
  point (Andrej, 2026-11-09). It points to the new field.
- `australian_vehicle_insurance_2004_2005`, `frempl_french_motor_personal_line`,
  `spanish_motor_insurance_coverage_level_2022_2024`, `pricing_game_2016_french_fleet`: the sentence in `known` that
  said the time on risk is no input moved to `known_at_scoring`, which now says what it is and that it weights
  training and scoring. Text only; dataset check 0 errors, 0 warnings; READMEs regenerated.
- `fremtpl2`, `bemtpl97` (Lennart's claims, edited at Andrej's ask): the same move of the sentence on the time insured
  from `known` to `known_at_scoring`. Text only. Not checked: their raw files are not in this worktree's warehouse,
  so only the READMEs' "In brief" section is regenerated (by the generator's own function); the definitions load.

## 2026-11-08, PR #47: main merged in (#63 row table, #64 row budget; no container built)

- `allstate_claim_prediction_challenge_1m`, new in this PR, declares `row_budget = RowBudget(train=1_000_000,
  test=500_000)` in place of `subsample_to_budget = True`, which #64 refuses. The test sides keep their rows; the rows
  the 500k test cap left out now train in that fold, so its accepted `splits_rows_never_tested` is dropped. dataset
  check 0 errors, 0 warnings; README regenerated. The READMEs of `g_research_crypto_forecasting_1m` and
  `pancreatic_cancer_mouse_detection`, changed on both sides, are regenerated on the merged code.

## 2026-11-08, one vote per unit: Lennart's marks on the five issues, and the unit weight in the format (no container built)

Lennart's marks of 2026-11-08 on the five issues of the one-vote-per-unit scan (all B), his call on the rule (in chat:
scoring only, written as MET-17 with MET-15 and MET-16 amended), and his ask that the format record this kind of weight
so downstream tools can weight their validation loss alike. No container was built; four checksums change with the
metric and the new field, two with the notes.

- Format: a task field `unit_weight` (`UnitWeight(column=..., unit=...)`, `data_foundry.v2`), stored in the task
  metadata and left out of the checksum while unset: the metric's weight column, 1 over the unit's rows, and the column
  of the unit, metadata and never a feature. Readers `unit_weight(container)` and `validation_weight(container)` (the
  metric's row weight, the column a validation loss is weighted by); `feature_columns` leaves the unit out; `describe()`
  and the README say how to use it. Bundle checks `task_unit_weight_not_one_per_unit` (error) and
  `task_unit_weight_unit_split` (warning); with a unit weight declared, `task_metric_weight_without_sample_weight` is
  not raised. `roc_auc` and `log_loss` take an optional `weight` input (scikit-learn's `sample_weight`); unweighted
  specs keep their checksum. Tests for both.
- Rules: MET-17 (new, Should): one vote per unit when the actor decides once per unit and the unit's further rows are
  repeats of the source's protocol, per row with a note when each row is a decision of its own, declared as the task's
  `unit_weight`. MET-15 amended (a unit weight is for scoring only, also when it does not follow from the inputs);
  MET-16 one sentence (a unit weight is no survey weight). Five Cases rows. definitions.md and checks_and_probes.md
  document the field and its checks; BENCHMARK_CHANGES_TODO.md gets "Validation weights and unit weights".
- `superconductivity`, issue 1 (B, Lennart): each composition counts once: `composition_weight` (1 over the
  composition's SuperCon entries), read by `rmse`, now declared from context with Hamidieh's per-entry RMSE named as the
  original (MET-11); `unit_weight` on `composition`; supersedes "Every entry is kept and scored per row" (CC of
  2026-10-06). Every entry is kept.
- `pancreatic_cancer_mouse_detection`, issue 1 (B, Lennart): each mouse counts once: `mouse_weight` read by the
  `roc_auc` fallback, `unit_weight` on `mouse_id`; the use case says each mouse counts once, as one patient.
- `dementia_prediction`, issue 1 (B, Lennart): each person counts once: `person_weight` read by the `log_loss` fallback,
  `unit_weight` on `Subject ID`; follow-up visits still scored.
- `boreal_postfire_lichen_biomass`: its `plot_weight` (2026-11-08) declared as the task's `unit_weight` on `plot`, which
  now stays in the frame as metadata (typed categorical, never a feature); its accepted warning is gone, since the check
  no longer raises it.
- `asp_potassco_classification`, issue 5 (B, Lennart): scored per instance with a notes bullet on the imbalance of the
  problem classes. `video_transcoding_time_prediction`, issue 1 (B, Lennart): scored per job with a notes bullet on the
  80 full-grid videos.
- All five: the metric marked as declared (a CC line each), the issues resolved in their REVIEW.md. dataset check 0
  errors on all six (superconductivity keeps its unaccepted `dataset_conflicting_duplicate_rows` warning); READMEs
  regenerated.

## 2026-11-08, PR #47: Lennart's marks on the final board applied (no container built)

Lennart's marks of 2026-11-08 on the final board of PR #47: fremtpl2 12 (A), liberty 4 (A), loan_default 4 (B),
allstate 6 (B) and 7 (A), pricing_game_2016 9 (B); the three items of "From the review of 2026-11-08" closed, the one
vote per unit as per-dataset issues at his ask ("open this as per dataset issues not here"). No container was built.
Every issue of the 20 PR #47 datasets is settled; five per-dataset issues are new.

- `fremtpl2`, issue 12 (A, Lennart): one task, the claims per year insured; the claim cost per year insured is not
  created. Text only.
- `liberty_mutual_fire_peril_loss_cost`, issue 4 (A, Lennart): `var1`, `var3`, `var7` and `var8` stay unordered
  categories; the code comment that called them ordinal is reworded. dataset check clean.
- `loan_default_prediction_imperial_college`, issue 4 (B, Lennart): the record's `Data Quality Issue` marker is
  removed, with a CC line naming the settled chain pattern and the dropped leak columns. Record only.
- `allstate_claim_prediction_challenge_1m`, issue 6 (B, Lennart: "Option B: The renewal book."): only the cars insured
  in 2005 too stay: 2,754,936 of the 4,447,729 vehicle-years of 2006, those on the policy at the start of the year
  (1.5M of whole households sampled, claim rate 0.82%). The filter reads a fact of 2005, never presence in 2007.
  `vehicle_insured_2005` is dropped as constant (31 features) and the history is never missing. The task summary,
  notes, decision 1 (now with the same cars' 2007 rate) and splits comment are restated. Untuned LightGBM scores 0.106
  / 0.091 / 0.061 Gini on the shipped folds against 0 for the dummy; the leak probes and probe 23 are clean. Issue 7
  (A, Lennart): the target stays per contract where a claim ends the cover, and the notes bound the share cut short.
  Two MET-14 Cases rows. dataset check 0 errors, 0 warnings; README regenerated.
- `pricing_game_2016_french_fleet`, issue 9 (B, Lennart): the group column is `fleet_group`, the contract with the
  contracts that share a vehicle's registration joined under the smallest number (registration 32348 under contracts
  6168, 6169 and 6170, the only shared registration): 18,035 groups in place of `contract_id`'s 18,037; `contract_id`
  and `vehicle_id` leave the frame after building it. Every fold reshuffled: the fold numbers of the notes, the metric
  reason and `splits_comment` are measured again (the GLM beats the weighted constant by 1.06, SE 0.65, on all 9 folds,
  1.39 before; the market's winner in 217 of 252 pairs against 136 for the Gini), and the task, leak, group, probe 22
  and probe 23 runs repeated (probe 23 with lookup folds by group: no flag). "One of 68,485 has two" contracts corrected
  to three. SPLIT-24 gets a Cases row; the SPLIT-14, MET-11 and probe 23 rows get the new numbers. dataset check 0
  errors, 0 warnings; README regenerated; the build stays stale.
  [Record](../../../curation/records/pricing_game_2016_french_fleet.md).
- `superconductivity`: REVIEW.md opened, issue 1: count each composition once in the RMSE, or each SuperCon entry (the
  one-vote-per-unit scan of 2026-11-08; Kendall tau 0.98 per split). Definition unchanged.
- `pancreatic_cancer_mouse_detection`: REVIEW.md opened, issue 1: count each mouse once in the ROC AUC, or each serum
  sample (tau 0.66 per split, lowest -0.07). Definition unchanged.
- `dementia_prediction`: REVIEW.md opened, issue 1: per visit, one vote per person, or first visits only (a new
  measurement of the scan's 8 models on all 60 splits for the last). Definition unchanged.
- `asp_potassco_classification`: REVIEW.md opened, issue 5 (numbered after issues 1-4 of the unmerged PAR10 branch,
  whose file holds marks): per instance with a note, or one vote per problem class. Definition unchanged.
- `video_transcoding_time_prediction`: REVIEW.md opened, issue 1: per job with a note, or one vote per video. Definition
  unchanged.
- `african_credit_scoring_challenge`: text fix (Lennart, go ahead on the item): one row per loan. The `row` text, a
  note, the splits comment and decision table 4 no longer say a co-funded loan gives two rows (52,826 rows, 52,826 loan
  ids). The checksum changes with the `row` text; not built. dataset check 0 errors, 0 warnings.
- Rules: `review_file_format.md` and `working_copy.md` say that a choice taken per dataset goes into each dataset's
  REVIEW.md, never into the items across datasets (Lennart, 2026-11-08). SPLIT-24 gets pricing_game_2016's Cases row;
  its SPLIT-14, MET-11 and probe 23 rows get the numbers of the new folds; MET-14 gets allstate's two rows.

## 2026-11-08, PR #47: follow-ups and the Kaggle three's re-review (no container built)

Lennart's follow-ups to the settled board (2026-11-08): the profile flag on pricing_game_2016, the reach of one vote per
unit, fremtpl2's one task, loan_default's marker, and the three Kaggle datasets, whose files arrived once their rules
were accepted and whose re-review panels (focused) ran. No container was built. New open issues: fremtpl2 12,
pricing_game_2016 9, loan_default 4, liberty 4, allstate 6 and 7; new items across datasets on one vote per unit and a
text fix.

- `fremtpl2`: one task, the claims per year insured, kept; D12 closed on Lennart's question of 2026-11-08 ("which task
  is more representative of the real use case? use that one and the other is not created"); the claim cost per year
  insured was measured and is not created (on 9 random splits the weighted Poisson deviance orders five models on every
  split, Kendall's W 0.89; on the cost per year one claim of 4.08M EUR is 18-19% of its test fold's amount and the
  weighted Gini orders the models by chance, W 0.43). Notes only; the notes no longer call the weight-alone score a
  ceiling. Open for confirmation as issue 12.
- `bemtpl97`: the notes no longer call the weight-alone score a ceiling (LEAK-41 as reworded on 2026-11-08). Text only.
- `bank_marketing`: the protocol line for the newest window's recurring clients is enough, and the five windows stay
  (Lennart, in chat).
- `loan_default_prediction_imperial_college`: issue 4 opened (remove the record's `Data Quality Issue` marker; both
  concerns behind it are settled).
- `liberty_mutual_fire_peril_loss_cost`, `allstate_claim_prediction_challenge_1m`,
  `loan_default_prediction_imperial_college`: the Kaggle files downloaded (rules accepted); `dataset check` 0 errors
  (loan_default: a new warning on -1 sentinels in 9 columns); liberty's README regenerated; their re-review panels under
  the new rules run.
- `pricing_game_2016_french_fleet`: issue 9 opened: probe 23's flag on shared rating profiles across the contract folds
  is an artefact of the probe's row-fold lookup (by contract -0.047, SE 0.042); the matches are common cells (94% on 1
  January) with no client link, shared claim or event; open: join the three contracts that share registration 32348 (B)
  or only a note (A). Definition unchanged; the probe's lookup is drawn by group on a grouped split.
- Probe 23 fixed: on a grouped split the training side's out-of-fold lookup is drawn by group (a training row never
  reads its own group, as a test row never does); the gain is reported on the test rows with a lookup and on the rest,
  each scored on its own rows. pricing_game_2016_french_fleet's flag (+0.117) was an artefact of the row folds: now
  -0.40 on the matched rows (SE 0.44), -0.018 in all, no flag. Tests for both foldings.
- Cross-dataset items opened (a new section "From the review of 2026-11-08"): one vote per unit for superconductivity
  and pancreatic_cancer_mouse_detection; which unit the score counts once in dementia_prediction,
  asp_potassco_classification and video_transcoding_time_prediction; a text fix in african_credit_scoring_challenge.
- `liberty_mutual_fire_peril_loss_cost`: focused re-review under LEAK-41, MET-14 to MET-16 once the raw data arrived
  (claim auditor, column auditor, mediator: ship after changes): `var11` is a planned amount, so no leak; its notes give
  the shipped-fold gains (+0.0004 L2, +0.0032 weighted), 1/`var11` alone (0.071) and that it changes no more often at
  loss terms; the target stays per contract (no term length recorded). Issue 4 opened (`var1`, `var3`, `var7`, `var8`:
  unordered, ordered or numbers).
- `allstate_claim_prediction_challenge_1m`: focused re-review once the raw data arrived (ship after changes, once the
  population is decided): about 38% of the 2006 rows are cars that joined during the year, on risk for about half of it
  (0.45 to 0.59 of their own 2007 rate), where the notes said 1.4%; the notes, the exposure paragraph and decision 1
  corrected. Issues 6 (only the cars on the policy at the start of 2006, or all rows) and 7 (the per-contract target
  when a claim ends the cover) opened.
- `loan_default_prediction_imperial_college`: focused re-review once the raw data arrived (ship after changes):
  `dataset_missing_value_sentinel` accepted (-1 is a value, not a missing code); the target's "share of the loan's
  amount" marked as our reading of the host's "scaled number between 0 and 100"; the planned term named (MET-14); issue
  4 corrected in place, still open.
- Code: a rank-only metric (`normalized_gini`, `normalized_weighted_gini`) scores a log-scale target's predictions
  without the inverse transform, which keeps their order and cannot overflow (`MetricDef.rank_only`); a test.

## 2026-11-08, PR #47: the items across datasets applied (no container built)

Lennart marked the board's items across datasets (all go ahead) and discussed X4 in chat, which a measurement on
noaa_storm_events_damage settled. With these, every dataset and item of the PR #47 board is settled. No container was
built.

- Cross-dataset items of the board (Lennart, go ahead): the seven forced insurance tables ship as listed, and
  pricing_game_2016_french_fleet joined them (x4-0); how_much_did_it_rain re-opened for the next screening (`TBD -> 2nd
  Tier`), out of this batch (x4-1); ausprivauto0405 `No`, `Duplicate` of australian_vehicle_insurance_2004_2005, its
  claim released (x4-3); MET-14's rebuild check applies when the source releases the count (X3); X4 (a third clause of
  LEAK-10 for spans the outcome draws) reopened for discussion.
- X1: a weight scoring column's test-row values are for the scorer only. The generated README says so under the
  scoring-column table, and `describe()` adds it to each weight column's line; READMEs regenerated (only that sentence
  changed): australian_vehicle_insurance_2004_2005, bemtpl97, boreal_postfire_lichen_biomass,
  frempl_french_motor_personal_line, fremtpl2, g_research_crypto_forecasting_1m, pricing_game_2016_french_fleet,
  spanish_motor_insurance_coverage_level_2022_2024, wisconsin_local_government_property_insurance_fund;
  liberty_mutual_fire_peril_loss_cost waits for its raw data. `BENCHMARK_CHANGES_TODO.md`, under "Training weights": the
  adapter passes scoring columns to the scorer and the `sample_weight` to the fit, never to `predict`.
- X2: LEAK-41 reports the weight-alone score (1/weight for a Gini, a model of the target on the weight for a deviance)
  next to the gain of the weight added to the features, and no longer calls it a ceiling.
- X4: LEAK-10 gets a third clause for spans the outcome or an outcome-free criterion can draw: blank what features
  locate; keep the rest with a note only when the outcome can draw a minority of the spans and the span keeps its worth
  where it did not, measured with the narratives as a diagnostic; the size of the worth alone never decides.
  `noaa_storm_events_damage`: the Flash Flood note gives the worth by narrative class (threat-only narratives, 82% of
  the test rows: -40% to -48% of the deviance when kept, 24 of 24 fits); text only.
- Probe 23 (cross-dataset item on forced splits): the leak tests of a split forced from temporal run at the end of
  `leak_probes.py`'s default run on such a split, alone with `--forced-split`: the period-outcome test and the
  shared-unit test, with regularised fits on the declared metric (spanish coverage +0.0053 Gini pooled;
  pricing_game_2016 +0.07, no flag, and its exact-profile lookup +0.117 on 4.3% of the test rows, flagged). Probe 22
  fits the target on the weight alone for a deviance.

## 2026-11-08, PR #47: Lennart's replies on the board applied (second round, no container built)

Lennart replied on the review board to the consistency checks and answers of the first round. Every open question of
that round is settled, and so is bank_marketing's new issue 4 (the month of the last call stays out, A); every dataset
of the board is settled, and the items across datasets are left. The changes below follow the replies; no container was
built, and the folds change at the next build for bank_marketing, pricing_game_2016, australian and frempl (row order).

- `noaa_storm_events_damage`: issue 10 (A): the mean Tweedie deviance on the dollars stays; the notes' signal bullet
  gives tuned Tweedie LightGBM against the mean per event type per window (3,463 / 2,044 / 962 against 2,660 / 2,301 /
  1,740; 2023 within noise, bootstrap SE 1,580) and the $10M-capped variant as a note. Issue 11 (B): the Flash Flood
  duration is kept with a `Potential leak, kept on purpose:` note (one Sec. 14 onset is damage to a building, named in
  6.8% of its narratives; worth +31% to +102% of the deviance on its rows); Flood, Hurricane (Typhoon) and Tropical
  Storm stay read as outcome-free. Text only.
- `wisconsin_local_government_property_insurance_fund`: issue 3, reply (a): the three yearly windows stay under SPLIT-14
  as amended on this fund's facts (two windows above the floor, recurring members, a leak across member folds); the
  split note states what the 2008 window changes, and the no-gap departure from SPLIT-10 has a fact of its own (final
  claim amounts in every year). Text only.
- `fremtpl2`, `bemtpl97`, `thailand_road_accident_register_2019_2022`: fremtpl2 issue 10, reply (c): the `Two-Regime
  Zeros` tag stays on fremtpl2, bemtpl97 gets it and thailand (retired, `No`) has it restored; the tag describes the
  target's distribution, not the task's model (records.md). Records only.
- `frempl_french_motor_personal_line`: issue 7 (b): the claim cost per realized year ships on the identity scale
  (`claim_amount_per_year`, no `target_transform`; was `log1p_claim_amount_per_year`), `length_to_year_end` kept;
  reverses D9's log1p clause. Issue 9 (B): Lennart's CC line confirms the length unrounded and names Andrej's superseded
  calls of 2026-11-02 (issue 2 (a)) and 2026-11-03 (issue 4). Same rows, features, weight, metric and folds; the frame's
  row order changes with the target; scores re-measured on the identity scale (Tweedie 0.183, squared error 0.154).
- `bank_marketing`: issue 1 (reply (a), the issue's A): split by time on the file's date order, five expanding windows
  of 4,521 records (training on 50% to 90%), keyed by the file position `time_index` (an input) once `_clean` has
  rebuilt the year and checked the dates; the record's `required_split` is `Temporal (NON-IID)` with the tag `Non-IID
  (Temporal)`; a protocol line for 703 recurring clients inside the newest window. Issue 2 (reply (a)): the prediction
  point is before the campaign, `campaign` dropped (12 inputs and the time key). Issue 4 raised (the month of the last
  call). LightGBM ROC AUC 0.586 on the windows (0.76 at random before); splits and columns change, so the build 01a111fc
  is superseded.
- `pricing_game_2016_french_fleet`: issue 6 (b): split by contract, forced from temporal (`contract_id` the group column
  of the default 3 x 3 grouped splits, `ForcedGroupedFromTemporal`) in place of the three four-month windows of 2013 on
  one training side; the exception to SPLIT-10 lapses; `fit` approximate; record `required_split` `Grouped (NON-IID)`,
  tag `Non-IID (Grouped)`. Issue 8 (B): the metric is the new library metric `rescaled_mean_tweedie_deviance` (power
  1.5, `min_prediction` 0.1 per vehicle-year, weighted by `exposure`), the stand-in for the game's market in place of
  the normalized weighted Gini; it separates a Tweedie GLM from the constant on every fold, and untuned LightGBMs score
  below the constant. The folds and the metric change at the next build.
- Code: the new library metric `rescaled_mean_tweedie_deviance` (each scored set's predictions rescaled to its weighted
  claim total, then the weighted Tweedie deviance; 1M rows in 0.03 s) with its tests; the bundle check on a transformed
  target and the leak probes' actuarial fit know it.
- `australian_vehicle_insurance_2004_2005`: issue 7 (reply (a), the issue's C): `gender` dropped on Lennart's stance
  that sex is no rating factor of any insurance pricing task, whatever the actor's jurisdiction (principles.md,
  Tensions, amended); five rating factors. Issue 8 (reply (a)): target, weight, Gini and split design stay, the target
  bullet cites MET-14's per-contract clause as amended (one change with spanish_motor_insurance_2015_2018 issue 7) and
  the metric reason says why the frequency deviance was not chosen. The content order and so the shipped folds change;
  the model numbers are re-measured (Tweedie GLM 0.119, LightGBM 0.075, task probe linear 0.117).
- `pricing_game_2017_french_mtpl`: `drv_sex1` and `drv_sex2` dropped on the same stance (27 features); split sets
  unchanged; task probe re-run (random forest 62.30 against the constant's 63.10; 62.22 with them).
- `frempl_french_motor_personal_line`: `Gender` leaves the features on the same stance; it still builds
  `policy_component` (`_clean` step 5, dropped in step 8), so the 61,091 components and every split's test records are
  unchanged (the rows reordered). It carried nothing measurable (weighted Tweedie fit 0.1815 with it, 0.1819 without);
  the notes, the metric reason and the splits comment are re-measured without it.
- `spanish_homeowners_motor_insurance_2010_2014`: `gender` dropped (19 features) on the same stance, as EU law requires
  (Test-Achats); supersedes Andrej's keep of 2026-11-02 (issue 1 (a)); it carried little (-0.004 to +0.017 on the
  3-window mean Gini across five models, none above twice its SE). The Exposure bullet's lapse test re-run on four
  models: the lapse gains +0.011 to +0.038, towards more loss, where the one LightGBM run quoted before showed none.
- Knowledge files: SPLIT-14 amended (a release with two windows above the floor may add one older window on at least 40%
  of the rows, wisconsin), MET-14's per-contract clause amended (spanish_motor_insurance_2015_2018 and australian), the
  Tensions row on rating factors amended (sex leaves every insurance pricing task), the `Two-Regime Zeros` definition
  (the target's distribution, not the model); Cases rows: MET-11 (the rescaled deviance as the stand-in for a uniformly
  rescaling market), SPLIT-14 and SPLIT-10 (wisconsin; pricing_game_2016 forced by contract), SPLIT-31 and a new
  bank_marketing row, CLEAN-16 (frempl's identity scale), TP-1/TP-2 (noaa_storm), the noaa_storm spans, LEAK-41 and
  evidence for frempl. The review page leaves out records with nothing left to decide (`collect_reviews.py
  --keep-settled` keeps them).

## 2026-11-08, PR #47: Lennart's marks on the review board applied (no container built)

Lennart marked the PR #47 review board on 2026-11-06 and 2026-11-08. A consistency check ran first; four marks wait for
his answer to its question (bank_marketing issue 1, wisconsin issue 3 on how the rules record it, fremtpl2 issue 10,
australian issue 7), and five issues marked for discussion have an answer turn (australian 8, bank_marketing 2, frempl 7
and 9, pricing_game_2016 6 and 8). The changes below follow the marks; no container was built, and frempl's and
noaa_storm's definitions now differ from any build.

- `noaa_afsc_bottom_trawl_survey_cpue`: issue 5 (B): Lennart's CC of 2026-11-08 claims the tow cut for walleye pollock
  and, to a lesser degree, Pacific cod, superseding the pollock-only claim of 2026-11-06; the fourth decision retitled.
  Issue 6 (B): the Effort bullet cites the new clause of the leak rules' time-on-risk row (an equal-area map is scored
  unweighted, with no sample weight). Text only.
- `wadden_sea_sibes_macoma_abundance`: issue 7 (A): the 608 counts below one tellin per core ship as published with the
  note, and NIOZ is not asked for now; the exposure bullet cites the equal-area clause. Text only.
- `g_research_crypto_forecasting_1m`: issue 8 (A): the model still clearly beats each coin's mean on the shipped splits
  (ahead in every window by the point estimate, the interval read pooled); the Scope bullet says so. Text only.
- `fremtpl2`: issue 11 (A): the random split stays with the note on the 19-row rating profile. Issue 10 open
  (consistency check). Text only.
- `australian_vehicle_insurance_2004_2005`: issue 9 (B): `vehicle_age_band` (levels 1-4) and `driver_age_band` (1-6) are
  ordered categories, youngest first. Issues 7 (consistency check) and 8 (answered) open.
- `bank_marketing`: issue 3 (A): the 274 exact copies stay, with a duplicates bullet in the notes; the record's `year`
  set to 2012 (UCI's release). Issues 1 (consistency check) and 2 (answered) open.
- `boreal_postfire_lichen_biomass`: issue 7 (B): the fallback RMSE on kg/ha counts each plot once, weighted by the new
  scoring column `plot_weight` (1 over the plot's quadrats: 0.2 in NT, 0.5 in SK); no sample weight,
  `task_metric_weight_without_sample_weight` accepted; same rows and splits, the frame's row order changes with the new
  column.
- `frempl_french_motor_personal_line`: issue 8 (B): the policy component also joins a record to a successor that changed
  one profile column (no counter lower): 61,091 groups of 1 to 90 records (68,857 before), so the shipped folds change;
  a lookup of those successors in training gains +0.001 (+0.020 before); the scores of the notes and the metric reason
  re-measured on the new folds (Tweedie 0.181, squared error on log1p 0.152); the component-size table binned. Issues 7
  and 9 open.
- `spanish_homeowners_motor_insurance_2010_2014`: the SPLIT-10 note no longer cites pricing_game_2016_french_fleet,
  whose windows are reopened. Text only.
- `wisconsin_local_government_property_insurance_fund`: issue 3: Lennart keeps the three yearly windows as a deliberate
  exception to the floor (CC of 2026-11-06 in his words); how the rules record it is open (consistency check). No
  definition change.
- `allstate_claim_prediction_challenge_1m`, `anes_voting_2026`, `bemtpl97`, `liberty_mutual_fire_peril_loss_cost`,
  `loan_default_prediction_imperial_college`, `spanish_homeowners_motor_insurance_2010_2014`: no open issue, so they
  ship by default, metric checked as declared (CC lines); the Kaggle three wait for their files, `dataset check` and the
  re-review panel before any build.
- `noaa_storm_events_damage`: issue 7 (B): `duration_hours` blank also on the 241,523 Thunderstorm Wind and High Wind
  entries with a speed estimated from the damage (EG, ES) and on Thunderstorm Wind measured under 50 kt (304,268 blank
  in all, 36.1%); the kept-with-note bullet covers the 78,843 rows left (measured winds, Coastal Flood, Lakeshore Flood,
  Storm Surge/Tide, Dust Storm, Volcanic Ashfall), worth -0.02 to +0.12 RMSLE on their test rows; `changes`, the
  duplicate count (5,402) and the longest-span example corrected.
- `spanish_motor_insurance_coverage_level_2022_2024`: issues 7 (B) and 8 (C): the annualised premiums are rounded to the
  cent, which removes the decimals' mark of a part-year (ROC AUC 0.965 to 0.565; the decimal counts' gain +0.0001 under
  weighted Tweedie); `payment_frequency` ordered annual < semiannual < quarterly; D10's CC corrected and the wording of
  Andrej's issue 4 of 2026-11-02 changed (prices kept to the cent).
- `pricing_game_2017_french_mtpl`: issue 5 (B): the deviance floor goes from 1 EUR (Andrej, 2026-11-03) to 0.1 EUR,
  following the collection's rule for a deviance floor (a convention that can change with the rule); `pol_pay_freq`
  ordered Yearly < Biannual < Quarterly < Monthly (spanish coverage issue 8).
- `pricing_game_2016_french_fleet`: issue 7 (B): the source's 30-day floor stays under LEAK-41's last clause as amended,
  and the notes cite it; no other insurance table of PR #47 has such a floor; `payment_frequency` ordered annual <
  semi-annual < quarterly (spanish coverage issue 8). Issues 6 and 8 answered, open.
- `spanish_motor_insurance_2015_2018`: issues 7 (B) and 8 (B): the target stays per contract, MET-14's per-contract
  clause to be amended (wording settled with australian issue 8), the 6% bound in the notes; Lennart's CC of 2026-11-06
  reworded in place in the definition, the record and issue 6's resolved turn. Text only.
- `noaa_storm_events_damage`: issue 8 (B): the target ships in dollars (`property_damage_usd`) and is scored by the mean
  Tweedie deviance at power 1.5 with a $1 floor (two orders below the $909 training mean of Dense Smoke, rounded down),
  superseding Andrej's RMSLE; the metric reason, `predicted`, the target, floor and signal notes and the kept spans'
  worth on the new metric (no consistent sign; the Flood and Flash Flood durations carry much of the skill). The task
  probe flags `no_signal`, `drift_baseline` and `unstable` under it (issue 10 open).
- `pricing_game_2017_french_mtpl`: `pol_coverage` ordered Mini < Median1 < Median2 < Maxi, the order of the game's rules
  (Lennart, 2026-11-08, in chat).
- Code: `rmse` takes an optional row weight (`weight` input, `sqrt(sum(w*e^2)/sum(w))`), and `Metric.fallback` takes
  inputs, so the regression fallback can be weighted; a weighted spec states its formula
  (`MetricDef.weighted_definition`), unweighted specs and the built containers' checksums unchanged (190 definitions
  checked); tests for the weighted RMSE and fallback, weight stability across prediction kinds, and the bundle warning.
- Knowledge files: LEAK-41's last clause amended (a selection the source made before release, the same in train and
  test, that cannot be undone, defines the task's population; pricing_game_2016_french_fleet's 30-day floor its case);
  the time-on-risk row's remedy gains the equal-area clause (noaa_afsc, wadden) and its spans part noaa_storm's blanks
  and the worth on the new metric; MET-13 applied at 0.1 EUR (pricing_game_2017) and on noaa_storm's $1; MET-15 names
  boreal's `plot_weight`; Cases rows: boreal (one vote per plot), pricing_game_2017 (the floor), noaa_storm (the
  metric), spanish coverage (rounded premiums, in LEAK-41, MET-15, the time-on-risk row and the probe-22 reading row),
  the billing frequency and `pol_coverage` under CLEAN-14, fremtpl2 under SPLIT-8, frempl's widened component under
  SPLIT-24, g_research under TP-10; definitions.md on the weighted RMSE. MET-14's per-contract clause waits for
  australian issue 8, so one wording covers spanish_motor_insurance_2015_2018 too.
- `noaa_storm_events_damage`: two open issues raised when issue 8 was applied, no definition change. Issue 10: tuned
  Tweedie LightGBM (24 configurations, early stopping, 3 seeds) scores the declared deviance 3,463 / 2,044 / 962 against
  2,660 / 2,301 / 1,740 for a mean per event type (2023 / 2024 / 2025), so it beats the per-type mean in 2024 and 2025
  and not in 2023 (within noise); with the damage capped at $10M it beats it in every window (A, keep the deviance,
  recommended). Issue 11: one of the Flash Flood onsets in NWSI Sec. 14 is damage to a building, and under the deviance
  the Flash Flood duration carries much of the skill (+31% to +102% of the deviance on its rows when blanked; B, keep
  with a note, recommended).

## 2026-11-06, asp_potassco_classification and sat11_hand_algo_runtime: Andrej's marks, third round (nothing rebuilt)

- `asp_potassco_classification` (issue 2, B confirmed): the split count follows the units the metric scores, for every
  dataset: new rule SPLIT-33 in splits.md (with its Cases row) and the same wording in definitions.md; this dataset
  10 x 3. `sat11_hand_algo_runtime`: `dataset check` now gives 20 x 3 (184 instances), README regenerated, record CC
  line; its container keeps 10 x 3 until the next build. Andrej's question on the 600 s timeouts and the log scale is
  being answered as new issues.
- `sat11_hand_algo_runtime` (issues 1-3: ship, 20 x 3, A) and `asp_potassco_classification` (issue 3, A): timed-out
  runs stay at the recorded limit in the log target (5,000 s and 600 s), since it is the value ASlib records and how to
  treat a censored run is left to the models; the reason, with the measured effect of the PAR10 charge, is in both
  definitions' curation notes and records. `dataset check` 0 errors on both (the known constant-column warning each).
- `sat11_hand_algo_runtime` (new issue 4, no definition change): the grouping's `select_min` chooses the solver
  before PAR10 does and breaks a tie by the order of the rows, where PAR10 counts tied picks as their mean. The
  trained models never tie (0 of 3,680 test instances over the 60 splits); a constant prediction scores 19,140 s
  against 18,539 s. Dropping the aggregation recommended. definitions.md now describes both layouts of algorithm
  selection (instances held out; a larger group held out, the instance the metric's `group` scoring column). Open.
- `sat11_hand_algo_runtime` (Andrej: a decision item for every suggested change): new issue 2 (20 x 3 splits under
  SPLIT-33, recommended) and issue 3 (a timed-out run counted as the recorded 5,000 s or the 50,000 s PAR10 charge;
  the charge recommended, every model 17-19% better); `asp_potassco_classification` issue 3 narrowed to that dataset
  (recorded 600 s recommended). No definition change.
- `asp_potassco_classification` issue 4 resolved: the log scale kept (also in sat11_hand_algo_runtime). Issue 3 answered
  on Andrej's principle (the target as the source records it, unless a change clearly benefits all models equally; the
  scoring from the domain): ASlib records every timeout at the limit (600 s, 5,000 s), so the shipped target is not
  adapted; the PAR10 charge clears the bar only in sat11 (all four models 17-19% better). Open.
  `sat11_hand_algo_runtime` issue 1: Andrej's question answered (affected: 20 x 3 splits, the log scale; the timeout
  target follows asp issue 3). Open.
- `asp_potassco_classification` (new issues 3 and 4, Andrej's question, no definition change): the target of a
  timed-out run (the 600 s limit, the 6,000 s PAR10 charge, a censored model, a timeout classifier, or no timeouts in
  training) and its scale (log seconds against raw seconds, log1p, the PAR10 cost, the rank or the runtime relative to
  the instance's fastest), measured by the PAR10 of the pick on the shipped splits and on sat11_hand_algo_runtime's 60.
  Recommended: a timeout at 10 x the limit in both datasets (no measurable change here, 17-19% better picks on sat11),
  the log kept. Open.

## 2026-11-05, asp_potassco_classification: Andrej's marks on the v0.2 review page, second round (nothing rebuilt)

- `asp_potassco_classification` (issue 2, B): the split protocol counts the units a metric scores. When the metric has
  a group input, `recommended_dimensions` counts its groups instead of the rows, so 1,212 instances give 10 x 3 splits
  instead of 3 x 3; `dataset check` 0 errors. The task summary now says 32 of the 96 problem classes per test fold (was
  27 to 36). The same count moves `sat11_hand_algo_runtime` from 10 x 3 to 20 x 3 at its next build (184 instances);
  open for confirmation in issue 2, with the rule amendment proposed there.

## 2026-11-04, asp_potassco_classification: Andrej's marks on the v0.2 review page, first round (nothing rebuilt)

- `asp_potassco_classification` (issue 1, B): reframed as runtime regression, as sat11_hand_algo_runtime: one row per
  instance and clasp configuration (13,332 rows), the log runtime as target with timeouts at 600 s, `algorithm`
  categorical, the anonymised `instance_id` a scoring column; scored by PAR10 (`par_k`, cutoff 600, k 10, the source's
  metric) instead of log loss on the fastest label; ASlib's feature costs left out. `dataset check` 0 errors, task
  probes no flag. The split protocol now gives 3 x 3 splits instead of 10 x 3: new issue 2. The rename waits until the
  review page is done.

## 2026-11-04, asp_potassco_classification issue 1 answered (no definition changed)

- Andrej asked whether option B (runtime regression, as sat11) or C (the fastest label, scored by the chosen
  configuration's runtime) serves the use case better. The answer in its `REVIEW.md` recommends B: only B lets a model
  learn the timeouts that make up 96% of the user's loss, and it works with the framework as it is (a prototype split
  by problem class with PAR10 per instance), while C needs a change of the metric spec. Each model trained both ways
  on the 30 shipped splits (Slurm) favours neither: LightGBM and the forests pick better as in B, k-nearest
  neighbours, the linear model and TabPFN as in C, and no method reliably beats always running the configuration most
  often fastest in training. The issue stays open.

## 2026-11-04, asp_potassco_classification and sat11_hand_algo_runtime: open questions in REVIEW.md for Andrej's review

- A `REVIEW.md` in both folders, two of the 108 written for the BeyondArena v0.2 review page, without a panel, from
  the evidence gathered so far: the records, earlier experiments and model runs on the shipped data. Both records carry
  a `priority` and an `**Assessment (AI, 2026-11-04):**` line with its factors.

## 2026-11-06, PR #47: re-review under the exposure rules (no container built)

Seventeen of the twenty datasets the exposure rework touched went through the review panel again under LEAK-41 and
MET-14 to MET-16 (full panel where the definition changed, focused elsewhere); the three Kaggle datasets wait for their
data. Each of the seventeen REVIEW.md files has a new `**Review panel:**` block (the old one kept in the run folder and
in git) and its
new questions as open issues; each record has the panel's Assessment line. The changes below need no decision.

- `fremtpl2`: text only (the LEAK-41 report on the declared metric, the duplicate counts, the 19-row rating profile in
  the notes and `splits_comment`); issues 10 (the "Two-Regime Zeros" tag) and 11 (a split grouped on identical rating
  factors) open. README regenerated (0 errors, 0 warnings).
- `bemtpl97`: the LEAK-41 report on the declared metric (+0.0047 weighted Poisson, +0.0051 L2; the weight alone
  0.6122), the old figures labelled as count deviance, the copies counts; priority 3 to 4. README regenerated.
- `australian_vehicle_insurance_2004_2005`: the metric reason, the split, copies and exposure bullets on the rate
  (probe 22, both arms); issues 7 (`gender` against bemtpl97's `sex`), 8 (MET-14's per-contract clause, with
  spanish_motor_insurance_2015_2018's issue 7) and 9 (the age bands) open. README regenerated.
- `frempl_french_motor_personal_line`: the LEAK-9 figure and its route through `Exposure`, "ceiling" dropped, the
  start date shipping as `length_to_year_end`; issue 7 rewritten (the identity scale recommended), issues 8 (one-column
  successors across the split) and 9 (the unrounded length against the month rounding) open. README regenerated.
- `spanish_motor_insurance_coverage_level_2022_2024`: the premiums' decimals still carry the time on risk (a
  part-year's quotient falls back on the tariff's 5-decimal grid; ROC AUC 0.965 for the located cancellations), said
  in the notes and the README, rounding left to issue 7; the `business_type` note, `splits_comment` on today's numbers,
  `bonus_score` ordinal, the planned-time clause moved to the exposure note; issues 7 (round the premiums to the cent)
  and 8 (`payment_frequency` ordered) open. README regenerated (0 errors, 0 warnings).
- `pricing_game_2016_french_fleet`: probe 22 both arms, the metric reason (the Gini's measured shortfall), the 30-day
  floor as a LEAK-41 note, the four band columns ordinal; issue 6 rewritten (the split grouped by contract recommended,
  now that the leak test across it passes); issues 7 (the 30-day floor) and 8 (the stand-in metric) open. README
  regenerated.
- `noaa_storm_events_damage`: the 51 Seiche durations blank by type (App. A Sec. 41 starts a Seiche with the damage);
  the kept-span note gives the measured worth (-0.01 to +0.08 RMSLE over 15 fits, median about +0.03), names Dust
  Storm and Volcanic Ashfall, and reads Flood, Flash Flood, Hurricane and Tropical Storm as outcome-free; the record's
  `No Good Target / Scientific Discovery` marker removed (issue 5 settled it); issues 7 (blank the wind spans that
  `magnitude_type` marks as timed by the damage) and 8 (RMSLE or the Tweedie deviance) open. README regenerated
  (0 errors, 0 warnings).
- `noaa_afsc_bottom_trawl_survey_cpue`: the LEAK-41 report, the tow-cut claim restated, the reason for unweighted
  scoring, the MET-14 rebuild assert in `_clean`; frame unchanged; issues 5 and 6 open. README regenerated.
- `pricing_game_2017_french_mtpl`: the exposure note's reason and the smallest plausible mean (14 to 20 EUR) next to
  the floor; issue 5 open (the 1 EUR floor: amend the rule or lower it to 0.1 EUR). README regenerated.
- `spanish_motor_insurance_2015_2018`: CLEAN-11 counts, `splits_comment` (12 test rows not new; smallest window 763),
  the task summary's row, the exposure note; issues 7 (MET-14's clause and the half-yearly payers) and 8 (a sentence
  of the CC) open. README regenerated.
- `spanish_homeowners_motor_insurance_2010_2014`, `boreal_postfire_lichen_biomass`, `wadden_sea_sibes_macoma_abundance`,
  `wisconsin_local_government_property_insurance_fund`: notes reworded on today's numbers; boreal issue 7 (per-quadrat
  or per-plot scoring), wadden issue 7 (the 608 counts below one) and wisconsin issue 3 (option F added) open.
  READMEs regenerated.
- `bank_marketing`, `g_research_crypto_forecasting_1m`, `anes_voting_2026`: first REVIEW.md (bank_marketing issues 1
  to 3; g_research issue 8; anes none); bank_marketing's `job` "unknown" made missing. READMEs regenerated.
- `liberty_mutual_fire_peril_loss_cost`, `allstate_claim_prediction_challenge_1m`,
  `loan_default_prediction_imperial_college`: a dated note that no panel ran (the Kaggle files download only after
  the competition rules are accepted).
- Working copy REVIEW.md, "From PR #47": items X1 (the weight kept from the model at test time), X2 (LEAK-41's
  "ceiling" wording), X3 (MET-14's rebuild check) and X4 (a third clause of LEAK-10 for spans the outcome sets).
- Knowledge files: the Cases rows of LEAK-41, the spans and time-on-risk rows of `leak_checks.md`, MET-14 and MET-15
  rows of `metrics.md`, SPLIT-8 and SPLIT-10 rows of `splits.md`, the TP-10 row of `task_probes.md` and the probe-22
  reading row of `evidence.md` follow the panels' numbers.
- Probes: probe 22 fits a Gini-scored weighted rate actuarially (Poisson for counts, Tweedie 1.5 otherwise); the task
  probe gives the declared metric's gain over the dummy next to its flags, which read an R²-type skill.

## 2026-11-06, issue #51 and PR #47: exposure as a weight, never a feature (no container built)

The curator's decisions of 2026-11-06 on the exposure study (D1-D14): the framework gets training weights
(`sample_weight`, a `weight` input on the deviances, a strict `score()`, a required Poisson floor) and probe 22; the
rules get LEAK-41, MET-14 to MET-16 and the CLEAN-16 and MET-13 amendments. Every touched dataset has an exposure
paragraph in its notes, and a resolved REVIEW.md issue with a CC line in its record for each decision.

- `fremtpl2`: target `claim_frequency` (claims per year insured); `Exposure` the weight scoring column and
  `sample_weight`; `mean_poisson_deviance` weighted, floor 1e-4 a year (issue 6). Not built; README regenerated
  (0 errors, 0 warnings).
- `bemtpl97`: target `nclaims_per_year`; `expo` the weight and `sample_weight`; floor 1e-4 a year (issue 1); the
  container 01a18ad7 is superseded. Not built; README regenerated (0 errors, 0 warnings).
- `australian_vehicle_insurance_2004_2005`: claim cost per year insured, `exposure` the weight and `sample_weight`,
  `normalized_weighted_gini` on the rate (issue 6); duplicate warnings accepted (rating cells). Not built; README
  regenerated (0 errors, 0 warnings).
- `frempl_french_motor_personal_line`: log1p loss per realized year, the realized `Exposure` the weight,
  `length_to_year_end` a feature, `ordered_lorenz_gini(per_unit=True)` (issue 6; issue 7 open). Not built; README
  regenerated (0 errors, 0 warnings).
- `spanish_motor_insurance_coverage_level_2022_2024`: `sample_weight = "actual_exposure"`, premiums annualised,
  `total_exposure` dropped, `float_precision="round_trip"` (issue 6). Not built; README regenerated (0 errors,
  0 warnings).
- `pricing_game_2016_french_fleet`: charge per vehicle-year over the realized period as weight, the length to
  31 December renamed `exposure_to_year_end`, `normalized_weighted_gini`; every window trains on periods started
  before 2013 (issue 5; issue 6 open). Not built; README regenerated (0 errors, 0 warnings).
- `noaa_storm_events_damage`: `duration_hours` blank for Strong Wind and Heavy Rain as for tornadoes (issue 6). Not
  built; README regenerated (0 errors, 0 warnings).
- `wadden_sea_sibes_macoma_abundance`: the 39 single cores kept with a note (issue 6); fix: the station elevations
  drop the NaN rows of `stack()`, which pandas 3 keeps (40.66% missing elevations, now the documented 5). Not built;
  README regenerated (0 errors, 0 warnings).
- `noaa_afsc_bottom_trawl_survey_cpue`: the scoring copy `taxon_group` (issue 4). Not built; README regenerated
  (0 errors, 0 warnings).
- `liberty_mutual_fire_peril_loss_cost`: the scoring copy `var11_weight` (issue 3). Not checked: the Kaggle data is not
  downloadable yet; README not regenerated.
- `spanish_motor_insurance_2015_2018`: the count of cut first years corrected to 2,055 (issue 6). Not built; README
  regenerated (0 errors, 0 warnings).
- `boreal_postfire_lichen_biomass`: the sentence on per-quadrat RMSE against the stand scores corrected. Not built;
  README regenerated (0 errors, 0 warnings).
- `wisconsin_local_government_property_insurance_fund`: three warnings accepted with reasons; issue 3 open (the 2008
  window below SPLIT-14's floor). Not built; README regenerated (0 errors, 0 warnings).
- `pricing_game_2017_french_mtpl`, `spanish_homeowners_motor_insurance_2010_2014`: exposure paragraph only. Not built;
  READMEs regenerated (0 errors, 0 warnings).
- `allstate_claim_prediction_challenge_1m`, `loan_default_prediction_imperial_college`: exposure paragraph only; not
  checked (Kaggle data pending).
- `g_research_crypto_forecasting_1m`: no training weight (MET-15; measured inside the noise); fit_reason and notes
  re-measured on the shipped splits. Not built; README regenerated (0 errors, 0 warnings).
- `bank_marketing`: `campaign` kept with a measured note under the new span row; notes on `contact` and `pdays`. Not
  built; README regenerated (0 errors, 1 warning as before).
- `anes_voting_2026`: a MET-16 note (survey weights stay out; scored unweighted). Not built; README regenerated
  (0 errors, 0 warnings).
- `REVIEW.md` (working copy): the adopted rules and the framework change as resolved items; a section "From PR #47"
  with the forced splits, `how_much_did_it_rain`, the leak tests as probes and the `ausprivauto0405` duplicate.
- `BENCHMARK_CHANGES_TODO.md`: "Training weights", a TODO for the TabArena side.

## 2026-11-06, PR #63 (stacked on #64): the splits in a row table

- A format-2 container keeps its outer splits in a row table, `rows.parquet`: one row per row of `dataset.parquet`,
  one column per split (`split_r<repeat>_f<fold>`) holding `train`, `test` or nothing. The split metadata file
  (`experiment_metadata.predictive-ml-splits-table-v1.json`) keeps the rest (comment, seed, horizon, gap, row budget)
  and names the table. A `_1m` version's splits shrink from about 33 MB of JSON to under 0.5 MB, a 10M-row version's
  from about 243 MB to about 1.5 MB. `experiment_metadata.splits` reads the same either way, and the checksum covers
  the splits, not the files, so it does not depend on the layout; containers saved before the row table still load.
- A split side is a set of rows, kept in row order: `make_splits` sorts every side. Five datasets with per-group
  grouped splits listed each side group by group: `amex_non_iid_1m`,
  `fraud_detection_in_electricity_and_gas_consumption_1m`, `micro_mass`, `musk` and
  `pancreatic_cancer_mouse_detection`. Their sides hold the same rows, now in row order (new checksums; put back in
  the old order, the splits give the previous ones). Every other dataset's sides were already in row order (checked
  for every per-group and custom split; the other builders return sorted sides).
- READMEs of the five regenerated by `dataset check` (0 errors); nothing rebuilt. A data-foundry release before the
  row table refuses the rebuilt containers (`BENCHMARK_CHANGES_TODO.md`, library version).

## 2026-11-06, PR #64 (was #61): the row budget is declared by the version and recorded in its container

- Data Foundry sets no row budget any more: by default every split uses the full frame and no side is capped. A
  sub-sampled version declares its budget, `row_budget = RowBudget(train=..., test=...)`, in place of
  `subsample_to_budget = True` (now refused with a pointer), and its container records it
  (`experiment_metadata.row_budget`; `splits.row_budget` in the README). The split checks hold a container to the
  budget it records; the shared 1M check is format 1 only. `tests/test_v2_datasets.py` holds every v0.2 README to
  v0.2's 1M train / 500k test rows: none of the 158 datasets without a version has a split side over it, so none
  changes.
- The 17 `_1m` versions declare `row_budget = RowBudget(train=1_000_000, test=500_000)`. The 2 IID and 12 temporal
  versions keep their frame and splits: a fresh check gives the checksum of the PR head's code once the new field is
  left out. Their README checksums had already drifted from main's code before this change, so the comparison is with
  the PR head, not with the old READMEs.
- An IID or grouped version now tests each fold on up to `test` rows of its third and trains on every other row, at
  most `train` (a frame of `train + test` rows; at 1M / 500k that is plain 3-fold cross-validation, so the IID
  versions do not change). The three grouped versions change in the folds whose third was over 500k rows: the rows
  the test cap leaves out now train in that fold, and the test sides are unchanged. Train sides:
  `amex_non_iid_1m` 999,121-1M before, 999,997-1M now; `sepsis_prediction_1m` 998,767-999,999 before,
  999,982-999,999 now; `fraud_detection_in_electricity_and_gas_consumption_1m` 999,577-1M before, 999,988-1M now.
  Their accepted `splits_rows_never_tested` is dropped: a container with a budget is not flagged for the rows its
  sampled test sides leave out.
- READMEs of the 17 regenerated by `dataset check` (0 errors, 0 warnings; new checksums, since the budget is part of
  the metadata); nothing rebuilt. `GETTING_STARTED.md` and `BENCHMARK_CHANGES_TODO.md` say how v0.2 uses the budget.

## 2026-11-05, a retirement of 2026-10-27 carried out

- A record Andrej set to `No (Retired)` on 2026-10-27: its folder is removed and `v2_path` cleared. `DF: Yes`, the
  collection tags and the pinned BeyondArena container stay. The record carries his October disagreement notes.
  - `early_stage_diabetes_risk_prediction`: patients of a diabetes hospital, not the adults the screening use case is
    for; 52% of the rows repeat another row.
- `hepatitis_survival_prediction` and `hepatitis_c_prediction`, retired the same day, are not retired here: Andrej
  reversed both retirements on 2026-11-10 (BeyondArena v0.2 review page), as no reason for them held; their records
  and folders are left unchanged.

## 2026-11-05, three tasks without a real target retired; new marker `No Signal`

- Retired: each record is `No (Retired)` with a CC line giving the reasons, its folder is removed and `v2_path`
  cleared. `DF: Yes`, the collection tags and the pinned BeyondArena containers stay. The records also carry the
  October disagreement notes the retirements build on.
  - `audiology_diagnosis` (`No Good Target / Scientific Discovery`): the type of hearing loss is read off the five
    tests that define it (accuracy 0.903 of 0.938), and the case history alone predicts little (the majority class in
    accuracy). `year` 1987.
  - `clock_protein_toxicity` (`No Signal`): the 40 benchmark methods score within what shuffled labels give (best ROC
    AUC 0.539); the one weak signal found was picked after about 137 screens of the same molecules.
  - `forest_fires` (`No Signal`): with fires of one day kept together, no model beats the training median.
- New marker `No Signal`: the best methods do not beat a constant, or stay within what shuffled labels give, on the
  split the use case needs. `telemonitoring_parkinsons_biomedical_voice_measurements` (retired 2026-10-02) gets it too.
- Guidelines:
  - selection.md: SEL-19, a label the field defines by columns we ship is no prediction target (audiology); LEAK-4
    and USE-2 point to it. The marker table lists `No Signal`.
  - TP-2: a real signal beats shuffled labels on the split the use case needs (forest_fires, 2026-10-19); a task within
    shuffled labels is retired with `No Signal`, and a signal found by screening many scores on the same rows counts
    only on rows it was not chosen on (clock). SPLIT-28 names the marker.
  - task_probes.md: values a source computes once per day, site or batch are a hidden group key (forest_fires' daily
    fire weather values). The Cases rows in task_probes.md, evidence.md, leak_checks.md and use_case.md say retired.

## 2026-11-05, three generated datasets retired (Andrej's marks on the BeyondArena v0.2 review page)

- Retired as generated data: each record is `No (Retired)` with `AHDS` and a CC line giving the evidence, its folder is
  removed and `v2_path` cleared. `DF: Yes`, the collection tags and the pinned BeyondArena containers stay.
  - `bank_customer_churn` (TabArena v0.1; also `Missing source information`): a class-rooted Bayes net written down by
    hand (churn first, each column given churn and at most two other columns) beats all 40 benchmark methods when used
    as a classifier (1 - ROC AUC 0.1213 against 0.1233 for the best method); seven of ten columns cannot be told from
    copies shuffled within each class. `superdatascience_churn_modelling`, the same course table, gains `AHDS`.
  - `food_delivery_time` (TabArena v0.1): the delivery time is a 5-minute block plus a uniform minute that no feature
    predicts, the other columns change only at the block edges, and no courier ID keeps one age, rating or vehicle.
    `problem_type` and `domain` set from the definition.
  - `santander_customer_transaction_prediction`: within each class the 200 columns are independent at the chance rate,
    and real rows cannot be told from rows shuffled within each class (ROC AUC 0.49, against 1.0 on
    santander_customer_satisfaction), so naive Bayes is right by construction and matches TabPFN-3.5. `Anonymized`
    stays.
- Guidelines: provenance.md, "Is the data generated?", gains test 8 (columns shuffled within each class) and test 9 (a
  target drawn as a coarse level plus a uniform remainder), and an example under test 6 (IDs that keep no attributes);
  PROV-3 names the three datasets as cases. task_probes.md and evidence.md no longer cite santander as real data.

## 2026-11-05, class-dependent recording documented on four datasets; duplicates note on one (no data change)

- `biogeographical_ancestry_prediction`, `hepatitis_c_prediction`, `horse_colic_survival`, `lung_cancer`: one
  `curation_comments` bullet each on how the classes were recorded differently, and the record marker
  `Class-dependent Recording`. Found by a sweep of the number-format probe over the shipped classification datasets
  (2026-10-27) and the October reviews. Comments only, the data are unchanged; the text is part of the checksum.
  - Fixed earlier, now documented: Turkey's separate source (biogeographical, the class is dropped); the donors' and
    patients' precision conventions and ALP (hepatitis_c, seven labs rounded, ALP dropped).
  - Changed (2026-11-10): hepatitis_c also drops ALT, recorded another way for most patients (median 4.9 to 12.8 U/L
    in the 57 patients with ALP, below the donors' 23.1); six labs stay rounded. Its data change: 10 features, from 11.
  - Not harmonised yet, open: horse colic's `total_protein` units (the unit alone tells died from euthanized, ROC AUC
    0.79; one unit for all rows raises TabPFN 3.5's log loss from 0.682 to 0.724).
  - Kept with a note: lung cancer's 47 replicate-averaged adenocarcinoma rows and its spike-in control probes; neither
    carries the score (log loss 0.141 as shipped; 0.146 without the averaged rows, 0.139 without the control probes).
- `early_stage_diabetes_risk_prediction`: a curation note says the dropped duplicates are uneven by class (61% of the
  negative rows repeat another row, 46% of the positive rows), so dropping them moves the positive share from 62% to
  69% and leaves 78 negatives; 74% of rows 260 to 519 repeat a row from 0 to 259. Data unchanged.
- Not built. READMEs regenerated with `dataset check` (0 errors, 0 warnings) except `lung_cancer`'s: its raw file (the
  PNAS supplement) has to be downloaded by hand, so its README still shows the earlier notes and checksum.

## 2026-11-05, GitHub issue #48: column types (Lennart's marks)

- `eryhemato_squamous_disease`: the 10 clinical scores 0-3 ship as numbers; a blanket `_feature_types` had cast them
  back to unordered categories after the decoding of 2026-11-01 made them numbers (2 categorical features: `family
  history` and the target). Not built; README regenerated (0 errors, 0 warnings).
- `early_learning_predictors`: the national ward code `id_ward_best` (569 wards) ships as a category in place of
  `ward_best` (the ward's number within its municipality); the notes say why the 2021 sampling cluster stays dropped.
  Not built; README regenerated (0 errors, 0 warnings).
- `pva_revenue_prediction_kddcup98`: no data change; a note on why `DOMAIN_urbanicity` stays unordered.
- Each of the three folders has a `REVIEW.md` with the settled issue. `README.md` and `DATA_FOUNDRY_V1.md` say that
  the pinned BeyondArena containers predate the leak audit (two leaks named, the 23 pins retired since). A test checks
  that every `SCORES` column ships numeric; the dtype probe flags numeric columns named after an administrative area.
  Issue #48's other points need no change (#37 decided them, or they already hold).

## 2026-11-05, PR #33: Lennart's marks on four datasets

- `huesken_sirna_efficacy`: `guide_position_01..19` dropped, the complement of window positions 38 to 20 (247
  features); the notes name a companion measure (top guides per gene, per-gene Spearman); the metric is unchanged.
- `tunisian_fraud_detection_challenge`: `CTR_CESSAT` (looked up at extraction) and `TVA_RESTIT` (its fill differs by
  outcome) dropped (98 features); the record has the `Selection Bias` marker.
- `ai4d_lab_tanzania_tourism_classification_challenge`: the survey statistician joins the trip planner as actor in
  `task_summary`; no data change. New record `tanzania_tourism_prediction` (`No` / `Duplicate`, the 2020 cut);
  `mmu_2022` confirmed as a duplicate.
- Shared metric `mean_group_pearsonr`: a group whose predictions are all equal scores 0 instead of being left out
  (huesken, protein_model_quality_rf_pcp, numerai_v5_2_1m); scores of other predictions are unchanged.
- `2024_lusaka_mobility_prediction_hackathon`: the weather joins 3 h earlier (its clock, measured on the data); the 20
  trips over 3 h and the 19 over 120 km/h in a straight line leave (110,375 to 110,336 rows).
- `protein_model_quality_rf_pcp`: the 1,011 relaxed natives leave by identity (95,094 to 94,083 rows, 445 proteins);
  `grouping.context="all_rows"`; `huesken_sirna_efficacy` is reopened to follow (its issue 9).
- `medical_facility_operational_data`: `minutes_early` (booked slot minus arrival) is an input (88 predictors).
- Rules: SEL-18 (`Outdated` alone leaves no dataset out) in selection.md; a Tensions row on ranking within groups in
  principles.md; Cases rows under EV-2, CLEAN-11, CLEAN-19, USE-6, USE-7 and SPLIT-23.
- `fremtpl2`: `BonusMalus` missing in `IDpol` blocks 0-4 (597,998 rows), `DrivAge` 99 missing in block 0 (66 rows);
  the record's `year` is 2014.
- `medical_facility_operational_data`: the source's zeros for summaries of an empty set are missing (186,047 cells,
  16 columns).
- `airqo_low_cost_air_quality_monitor_calibration_challenge`: five monthly windows from October 2020; the 92-hour
  Nakawa reference outage leaves; one dead-channel rule at 0.27 (10,835 rows).
- `chicago_traffic_crashes`: the actor is a road-safety analyst; `crash_date` floored to the hour in `_clean`;
  `dooring_i` dropped (15 features); the record's `year` is 2026.
- `lt_vehicle_loan_default_prediction`: no data change; SPLIT-9 amended and SPLIT-10's amendment reworded (gap 0 an
  application). `open_soil_spectral_library`: no data change; CLEAN-26 amended (an edge position holding a fill is
  dropped for every row).
- Later the same day, the curator's answers:
  - `bemtpl97`: the first public copy of 2019 replaces the release (163,231 rows, the 19 heavy claimants back);
    `sex` leaves the features (EU insurer pricing today, Test-Achats).
  - `sendy_logistics_challenge`: the 740 pickup legs of 60 s or less leave (20,461 orders); `Distance (KM)` relabelled.
  - `tunisian_fraud_detection_challenge`: `previous_target` and `years_since_previous_target` from the taxpayer's
    earlier years (`CTR_MATFIS` builds them, does not ship).
  - `medical_facility_operational_data`: nine 14-day test windows.
  - `airqo_low_cost_air_quality_monitor_calibration_challenge`: the spike rule drops single-hour reference errors in
    every window (12 hours; 10,828 rows).
  - `open_soil_spectral_library`: the target is `log1p_organic_carbon_weight_percent`.
  - `huesken_sirna_efficacy`: `grouping.context="all_rows"`. `fremtpl2`: notes only (issues 7, 8; exposure parked).
  - `lt_vehicle_loan_default_prediction`: `Current_pincode_ID` ships as a number (its masking kept the geographic
    order). `airqo_low_cost_air_quality_monitor_calibration_challenge`: issue 5 settled, no change (the hour stays
    dropped).
  - Shared code: the scorer reads class probabilities in sorted label order and matches named columns.
  - Rules: LEAK-9 and LEAK-38 amended; Cases rows and a Tensions row (a rating factor the actor may no longer use).
- READMEs regenerated by `dataset check` (0 errors, 0 warnings); nothing rebuilt. Every issue of the page is settled:
  11 records ship; `fremtpl2` and `bemtpl97` are parked on exposure until the zero-inflated stack (PRs #44-#47) is
  merged.

## 2026-11-04 (second pass, marks), PR #33: Lennart's marks on the cross-dataset items

- Main merged (#43): every open issue of the 13 REVIEW.md files is rewritten in the fixed issue shape (problem,
  details, options table, recommendation; rule IDs in footnotes); numbers, content and panels unchanged.
- Text corrections of the panel, no data, split, feature or metric change (Lennart's go-ahead): `fremtpl2` (two
  unverified citations cut), `airqo_low_cost_air_quality_monitor_calibration_challenge` (`splits_comment` figure),
  `sendy_logistics_challenge` ("no month order or year"), `open_soil_spectral_library` (only the three layers above
  70% checked against total carbon), `tunisian_fraud_detection_challenge` (23 registry columns single out 59.6% of
  taxpayers; the year-gap test described as run). READMEs regenerated by `dataset check`; nothing rebuilt. Records of
  airqo, bemtpl97, lt (with the `Selection Bias` marker) and open_soil carry correction notes.
- Rule files: a few-groups row for huesken and two SPLIT-8 rows (bemtpl97, fremtpl2) in `splits.md`, lt's SPLIT-10
  row corrected, `spectra.md` on the declared scale, a LEAK-9 row for medical_facility_operational_data.
- `dataset check` warns when `_make_splits` changes the time column (`chicago_traffic_crashes`: 813,133 rows, its
  issue 9). `examples/benchmark_container.py` benchmarks a v2 container; `benchmark_on_beyond_arena.py` is BeyondArena
  only. The cross-dataset items are resolved in `REVIEW.md`.

## 2026-11-04 (second pass), PR #33: the review panel on its 13 datasets

- The full review panel ran on every dataset of PR #33 as a second pass after Lennart's review (claim, column and split
  auditors, domain practitioner, precedent checker, blind reviewer, task gamer, advocate and critic with one rebuttal
  each, mediator, editor). `huesken_sirna_efficacy` ran on Sonnet: the Opus safeguards stopped every agent of it.
- Each folder has a REVIEW.md with the open issues and the panel's reports, and each record an `Assessment` line with
  the panel's recommendation and a new priority. All 13 are "ship after changes"; none is recommended not to ship.
- `dataset.py` text only (notes, `task_summary`, metric reasons, `download_description`, stale counts and figures);
  no recipe, split, feature, target or metric changed. Exceptions in metadata: `bemtpl97` `year` 2019 (the 2019
  GitHub release), `chicago_traffic_crashes` `year` 2026 (the pinned export), `ai4d_lab_tanzania_tourism_classification_challenge`
  tagged `ForcedIIDFromTemporal`. Every README is regenerated by `dataset check` (0 errors, 0 warnings); nothing is
  rebuilt.
- A cross-dataset `REVIEW.md` is back in the working copy (two optional rule rows from the siRNA panel). It also
  holds what the panels asked for outside the REVIEW.md files: three rule-file corrections, three framework
  questions and the text corrections of six definitions and records, for the curator's mark.
- `tunisian_fraud_detection_challenge`: `_clean` asserts the source's shape again (21,295 x 121); the leak probes'
  lineage now falls back to the index trace when a definition's own check fails on the tagged frame. README
  regenerated; no data change.

## 2026-11-04 (last), PR #33 review: the siRNA dataset

- `dataset_from_uncertainty_guided_model_selection_for_tabular_foundation_models_in_biomolecule_efficacy_prediction` is
  now `huesken_sirna_efficacy` (folder, record and `unique_name`): the old name was the 2025 reuse paper's title, and the
  data are Huesken et al. 2005. The other names of the batch were checked and stay. The raw tables were rebuilt from the
  original supplement (PDF checksums match) and the definition checks clean.
- `huesken_sirna_efficacy`: the metric is `mean_group_pearsonr` on `target_gene` (an exception to MET-5, the second after
  RF-PCP); the preprocessing stays with the descriptors, and the record is tagged `Revisit later` (SEL-12). Its REVIEW.md
  is gone. `fremtpl2` is settled too (exposure above a year and counts of 5 to 16 kept, notes name both; three warnings
  accepted with reasons), and its REVIEW.md is gone. Myunghwan's claims on cps88wages, eucalyptus, the youth dataset and
  the old siRNA name were released.
- Its `groups_test_groups_few` acceptance is reworded in Lennart's terms (a group is a large set of observations to
  generalize over, so a few groups suffice, as for hospitals). Data, splits and metric are unchanged.

## 2026-11-04 (late night), PR #33 review: Lennart's sixth round of marks

- `airqo_low_cost_air_quality_monitor_calibration_challenge`: temporal, three monthly windows over the newest season
  (December 2020 to February 2021), each trained on every earlier hour; the site-stratified random folds are gone. Its
  REVIEW.md is gone.
- `fremtpl2`: the IID split and the 2022 counts settled; exposure above one year and the 5-16 claim counts are answered
  on its REVIEW.md.
- The package: two more encodings for vibrational spectra, `vib-snv-r1` and `vib-sg11-d1-r1` (a Savitzky-Golay first
  derivative, 11 points, order 2); the recommended encoding is still the spectrum as it is. spectra.md and CLEAN-26
  say each technique registers its field's standard candidates. No container metadata changes.

## 2026-11-04 (night), PR #33 review: Lennart's fifth round of marks

- `chicago_traffic_crashes_1m` is now `chicago_traffic_crashes` (folder renamed): the five condition fields are
  dropped (LEAK-10) and training starts on 2017-09-01 (SPLIT-20), so no training side exceeds one million rows and the
  task ships unsampled, 998,117 crashes.
- `predictive_insights_youth_income_prediction_challenge` leaves the working copy: `No` for now with `Data Quality
  Issue` (round 3 coded from the outcome, no codebook).
- `airqo_low_cost_air_quality_monitor_calibration_challenge`: `landform_90m` decoded into the ALOS catalogue's words;
  five single-hour reference spikes, caught by a rule (above 3 times both channels and both neighbouring hours), dropped.
- `sendy_logistics_challenge`: the fit stays approximate under the forced-IID split; its REVIEW.md is gone.

## 2026-11-04 (evening), PR #33 review: Lennart's fourth round of marks

- `tunisian_fraud_detection_challenge`: fiscal year 2018 is cut (LEAK-24), leaving three yearly windows (2015-2017)
  and 20,930 rows; its three 2018-only VAT columns leave with it. Lennart's own Zindi download is byte-identical to the
  file used, and its SHA-256 is now in the download description.
- `open_soil_spectral_library`: the metric is the source's cross-validation metric, `rmsle` on the log1p target; the
  600 cm-1 bin (a fill in 53 spectra) is dropped for every row, so the spectrum runs from 602 to 4,000 cm-1.
- `medical_facility_operational_data`: the expected-delay table stays, with a LEAK-38 note.
- `sendy_logistics_challenge`: the two weekdays are numbers.
- `bemtpl97` and `fremtpl2`: `mean_poisson_deviance` takes `min_prediction`, and both state 1e-6.
- `lt_vehicle_loan_default_prediction`: the zero gap stands under SPLIT-10 as amended (no gap where the collection
  covers the delay and measurement shows no shortcut or selection); ames_housing and perth_house_prices become
  applications of it.
- The settled REVIEW.md files are gone: Lusaka, beMTPL97, L&T, Medical, OSSL, RF-PCP, Tunisian. Xente's block closes.
- The skills: SPLIT-10 amended; MET-13 says how a floor is set; spectra.md says how to find fill values at an edge bin.

## 2026-11-04 (later), PR #33 review: Lennart's second and third rounds of marks

- **Out of the working copy:** `cps88wages` (`TBD -> 2nd Tier`, like the salary records) and `eucalyptus` (`No`,
  `No Good Target / Scientific Discovery`). The metric `mean_absolute_log1p_error` left the library with CPS88.
- **Added:** `fremtpl2`, built like `bemtpl97` (IID with `ForcedIIDFromTemporal`, fit approximate, the source's
  Poisson deviance, the 2022 CASdatasets counts); no review panel ran.
- **Changed definitions** (rows and splits as stated; every build stays stale):
  - `ai4d_lab_tanzania_tourism_classification_challenge` ships.
  - `sendy_logistics_challenge`: the source's task, pickup to arrival at pickup, the competition's RMSE, the rider id
    and the earlier clocks as inputs; 21,201 rows, the outcome filter and its CLEAN-11 exception withdrawn.
  - `protein_model_quality_rf_pcp`: `mean_group_pearsonr` on `protein_id` (an exception to MET-5); `Outdated` set.
  - `chicago_traffic_crashes_1m`: a one-month gap (Myunghwan's SPLIT-10 exception withdrawn), the KABCO-ordered
    target; the record gets `Class-dependent Recording`.
  - `bemtpl97`: `coverage` ordered, the `ForcedIIDFromTemporal` tag, the notes cut.
  - `tunisian_fraud_detection_challenge`: the `Anonymized` tag dropped.
  - `2024_lusaka_mobility_prediction_hackathon`: 2,364 trips under 100 m straight-line dropped (110,375 remain); domain
    `industry & manufacturing`.
  - `airqo_low_cost_air_quality_monitor_calibration_challenge`: the 500 hours of zeros on both sensor-2 channels
    missing.
  - `lt_vehicle_loan_default_prediction`: the approval decision as the use case; the zero gap measured (no shortcut
    through recent labels), its recording open.
  - `medical_facility_operational_data`: F1-F3 only (82,001 visits), `DayOfWeek` and `Month` numeric.
  - `predictive_insights_youth_income_prediction_challenge`: `Survey_date` and `Round` no longer inputs; ordered mark
    bands, `Birthmonth` numeric, Target No / Yes, `Schoolquintile`'s 0 missing.
  - `open_soil_spectral_library`: the 1,701 MIR bins declared as a `Spectrum` (renamed `mir_<n>`); the target ships
    log1p with the transform.
- **The package:** `mean_poisson_deviance` floors predicted means at machine epsilon, as `log_loss` clips (MET-13 says
  so). `process(lineage=True)` and leak probes 19-21 read the raw state (`leak_probes.py --raw`), and probe 13 reads
  1 January dates as years and bins rank-like time columns.
- **The skills:** the review panel's summary is a fixed record line that outlives the REVIEW.md; HUMAN_REVIEW.md is
  gone; the register knows the `MET` rules; `tests/test_skill_files.py` sweeps the skill files (line width, rule heads,
  Cases tables, cited IDs, indexes), and 35 long lines are re-wrapped.
- **Records without a folder:** `book_price_prediction` `TBD -> 2nd Tier`; `xente_fraud_detection_challenge` `No` for
  now with `Data Quality Issue` (USE-5: a review-threshold label); `ctu_13` closed.

## 2026-11-04, PR #33 review: Lennart's first marks applied

- `ai4d_lab_tanzania_tourism_classification_challenge`: the target `cost_category` is ordered, Lower Cost < Low Cost
  < Normal Cost < High Cost < Higher Cost < Highest Cost (CLEAN-25), and `age_group` ordered bands (CLEAN-14).
  `dataset check` passes; the rows and splits are unchanged.
- `cps88wages`: no definition change in substance. `score()` lost its branch for `mean_absolute_log1p_error`, so a
  log1p-shipped wage goes through the same inverse as every other target, and the metric takes log1p again; the note
  says so. Its `dataset check` passes.
- The package: `MetricDef.prediction_domain` (`positive` for `mean_poisson_deviance`) replaces the metric-name check
  in the bundle check and in `examples/read_metric_without_data_foundry.py`.
- The probes: the PR's duplicate-contamination tool is part of leak probe 5 (every split, by label and number of
  copies), and leak probe 13 has its first general tool (`target_by_period`: binary, multiclass, regression and count
  targets against the band of the earlier periods). The PR's two modules, their CLIs and `checking_diagnostics.md`
  are gone; probe 4's reading is main's again.
- The records, by Lennart's marks: `online_retail` and `online_retail_ii` `No` (`No Good Target / Scientific
  Discovery`); `ctu_13` and `ctu_sme_11` `No` (`AHDS`, SEL-16). The decision register reads wrapped rule heads, so
  CLEAN-11, CLEAN-12, CLEAN-14 and CLEAN-25 count as defined again.
- `sendy_logistics_challenge`: `Distance (KM)` stays, now with a `Potential leak, kept on purpose:` note (LEAK-38)
  quoting the dictionary's "Distance covered".
- `protein_model_quality_rf_pcp`: `ED` = 0 with `PN` > 0 (71 rows) and `PN` = 0 with `ED` > 0 (63 rows) become
  missing (CLEAN-11); the rows stay. `Energy` is unchanged while its bound is open.
- `cps88wages` and `eucalyptus`: year 2001 each, the best guess of the first publication. PROV-9 now says the year is
  always a year (Lennart), and a definition whose `year` is not four digits no longer loads.
- No container was built: every build of the 15 stays stale until the folders you ship are rebuilt.

## 2026-11-03, PR #33 merged with main for Lennart's review; open issues in 15 REVIEW.md files

- Main merged into Myunghwan's PR #33 (local branch `pr33-review`). The README is main's again: the PR had re-added
  the dataset table, whose rule #41 dropped, and five build notes that are in the entries below.
- A light review of the 15 added folders and of the five records decided without a folder left the open questions
  in each folder's `REVIEW.md` and in an open-issues block of `online_retail`, `book_price_prediction`, `ctu_13`,
  `fremtpl2` and `xente_fraud_detection_challenge`. No definition, row or split changed.

## 2026-11-03, zero-inflated targets accepted (no container built)

- `task_target_value_dominant` accepted with the meaning of the zeros in loan_default_prediction_imperial_college,
  noaa_afsc_bottom_trawl_survey_cpue, spanish_motor_insurance_2015_2018,
  spanish_motor_insurance_coverage_level_2022_2024 and wadden_sea_sibes_macoma_abundance (Andrej: "for these tasks
  this is natural and a core challenge"); READMEs regenerated.

## 2026-11-03, nantucket_sound_sea_duck_aerial_survey_counts removed (no container built)

- The curator moved it to 2nd Tier: a multi-target task (three species counts per segment-day; the format ships one
  target). The record is `TBD -> 2nd Tier` with the `Multi-target` tag, its `v2_path` cleared and its claim
  released; the folder leaves the working copy with its `REVIEW.md` (commit 902011b3; copies of today's files, with
  the transect split, in the run folder). It had no row in the README table. The per-species split design is not
  built.

## 2026-11-03, nantucket per-species splits proposed (no container built)

- nantucket_sound_sea_duck_aerial_survey_counts issue 3: the curator's design (one dataset, each split on one species)
  answered with a concrete layout (23,253 rows with `species`, 27 splits); the AI recommends it; not built yet.
- rand_health_insurance_experiment_doctor_visits (retired): issues 2 and 3 closed as moot in the record.
- nantucket: the record takes the definition's `required_split` and tag (Grouped).

## 2026-11-03, cape_floristic_region_family_cover and pennsylvania_oak_hickory_regeneration_experiment removed (no container built)

- cape_floristic_region_family_cover: the curator's verdict is `No` (`No Good Target / Scientific Discovery`, with
  the screening's `Data Quality Issue`), as the review recommended: no actor, no decision, a label of undocumented
  scale. `required_split` takes the definition's value.
- pennsylvania_oak_hickory_regeneration_experiment: `No` (`Too Small`, `Not Representative`): 24 sites and one
  cohort, so the score cannot test a forecast of a later cohort. Today's stratified split goes with it.
- Both: no priority, claims released, folders leave the working copy with their `REVIEW.md` (commit 902011b3;
  copies of today's files in the run folder); neither had a row in the README table.
- loan_default_prediction_imperial_college and noaa_storm_events_damage: ship verdicts recorded in their records.
- nantucket_sound_sea_duck_aerial_survey_counts issue 3: one dataset per species answered (the AI recommends one).

## 2026-11-03, pennsylvania folds stratified by forest; noaa_storm as a planning task (no container built)

- pennsylvania_oak_hickory_regeneration_experiment: issue 2 (B): site folds stratified by state forest
  (`stratify_on`, the check's warning on it accepted), tagged `ForcedGroupedFromTemporal`; `fit_reason` names the
  shared years; the probe numbers in the notes measured again (Slurm); README regenerated. Issue 3 answered (the
  shared forests and years are optimism, not a test label in training).
- noaa_storm_events_damage: issue 5 (B): the use case is the planner's (Diaz and Joseph 2019), `fit_reason`
  shortened; data, split and metric unchanged; README regenerated.

## 2026-11-03, loan_default metric under amended MET-11; cape asked (no container built)

- loan_default_prediction_imperial_college: issue 2 settled (A, the 5,800-loan gap stays); issue 3 settled (B): the
  normalized Gini is declared from context under MET-11 as amended today for an overruled source metric
  (`metrics.md`, `principles.md`), no longer as an exception; notes reworded, README regenerated.
- cape_floristic_region_family_cover: a new issue 3 answers whether the task is valid (no actor, no decision, a label
  of undocumented scale; the AI recommends `No`).
- nantucket_sound_sea_duck_aerial_survey_counts issue 3 answered with TabPFN (Slurm): no species gains from one
  stacked model; TabPFN finds more signal for the eider and the scoters than for the long-tailed duck.

## 2026-11-03, basque_offshore_bivalve_biotoxins removed (no container built)

- The curator's verdict is `No` with `Too Small`, as the review recommended ("I follow your suggestion to retire the
  dataset"): the three test windows hold 6, 7 and 0 samples above the EU limit. No priority; the record fields take
  the definition's values (`original_source` Other, `required_split` Temporal); claim released; the folder leaves the
  working copy with its `REVIEW.md` (commit 902011b3; copies of today's files in the run folder). It had no row in the
  README table.
- noaa_storm_events_damage: a new issue 5 answers whether the task is real (the label is predicted in the literature
  for planning; the triage moment is ours). pennsylvania_oak_hickory_regeneration_experiment issue 2 answered: being
  the first stratified grouped regression is no con of option B.
- loan_default_prediction_imperial_college issue 1 settled (A): f529-f531, f533-f535 and f537 stay dropped with
  f527/f528, recorded as an exception to LEAK-10's precedent in the notes, the record and `leak_checks.md`; README
  regenerated.

## 2026-11-03, review problems as bullets

- The problem of every open issue in the `REVIEW.md` files is now at most three bullets of one sentence each, as the
  curator asked (writing.md); the sentences are the same, no fact or decision changed.

## 2026-11-03, thailand_road_accident_register_2019_2022 removed

- The curator's verdict: don't ship. On issue 3 the curator chose (C): with the deaths in the same record as the
  crash, the model predicts a count already on file, as for glioma_grading_clinical_and_mutation_features. The record is
  `No` (`No Good Target / Scientific Discovery`), its `v2_path` cleared and its claim released; the folder leaves the
  working copy with its `REVIEW.md`. The definition is in commit 902011b3. It had no row in the README table.

## 2026-11-03, blogfeedback: nine test windows

- Nine windows of 6 days over the newest 54 test days replace three of 20 days (issue 2, Andrej: "With the given
  sample size we would prioritize 9 folds"); `splits_comment` and the task summary say so. `dataset check`: 0 errors,
  the one accepted warning as before; README regenerated. The record's `year` (2012) and `original_source` (`Other`)
  take the definition's values. Issue 1 is answered and a new issue 4 asks about the metric's name and scale.

## 2026-11-03, basque_offshore_ctd_chlorophyll removed; nantucket by transect; settled issues restored (no container built)

- basque_offshore_ctd_chlorophyll removed: the curator's verdict is `No` ("it seems like this is a made up task"),
  marker `No Good Target / Scientific Discovery`, no priority; the record fields take the definition's values; claim
  released; the folder leaves the working copy (commit 902011b3; copies of today's files in the run folder).
- nantucket_sound_sea_duck_aerial_survey_counts: the group is now the transect column (24 north-south transects),
  the field's validation unit (issue 1); the zero warning is accepted (issue 4); `dataset check` run (Slurm).
- noaa_storm_events_damage: issue 4 settled, no storm-level input.
- australian_vehicle_insurance_2004_2005 issues 1, 2 and 5 and pricing_game_2016_french_fleet issue 1 are back in
  their `REVIEW.md` with a Resolved turn from the record's CC: they were removed when settled, before the rule that
  settled issues stay (2026-11-02).

## 2026-11-03, rand_health_insurance_experiment_doctor_visits removed; noaa_storm_events_damage narrowed (no container built)

- rand_health_insurance_experiment_doctor_visits removed: the curator moved it to 2nd Tier ("the target is a bit made
  up and the data is quite outdated"). The record is `TBD -> 2nd Tier`, its `v2_path` cleared and its claim released;
  the folder leaves the working copy with its `REVIEW.md` (commit 902011b3; copies of today's files in the run folder).
- noaa_storm_events_damage: the hazards no one sends a damage assessor for are dropped (issue 2 (B)): 156,767 entries,
  99.1% at $0; 843,144 rows remain. RMSLE stays (issue 3). Issue 4 (a storm-size input) answered with a measurement:
  no gain either way. `dataset check` clean (Slurm).
- pennsylvania_oak_hickory_regeneration_experiment: `Yes` with the `No Good Target / Scientific Discovery` marker
  removed (issue 1 (B)); issues 2 and 3 answered (new sites, stratified by forest, tagged forced; the size); the
  definition is unchanged.

## 2026-11-03, avito_demand_prediction_1m removed (no container built)

- The curator's verdict: don't ship for now, 2nd Tier, as a recommender / click-through task. The record is
  `TBD -> 2nd Tier` with the marker `Out-of-scope Task (CTR/RecSys/Ranking)`, its `v2_path` cleared and its claim
  released; the folder leaves the working copy with its `REVIEW.md` (the definition is in commit 902011b3; copies of
  today's files in the run folder). It had no row in the README table.

## 2026-11-03, spanish_motor_insurance_2015_2018: every first year kept (no container built)

- Design S (issue 2, Andrej): the filter to customers with one policy is gone (37,090 rows instead of 25,665), and
  `Policies_in_force`, a calendar-year count that also sees policies added later, is replaced by
  `other_policies_at_start`. Same five monthly windows, about twice the claims each. Issue 5: ship and re-check
  `Trivial`. Texts and the third decision rewritten.
- frempl_french_motor_personal_line: the metric reason now says what the base is (the feature `Exposure` before
  rounding, the realised length for continued records as in the feature); stale fold figures relabelled.
- pricing_game_2016_french_fleet: two sentences no longer call pricing_game_2017's metric a Gini; README regenerated.

## 2026-11-03, spanish_motor_insurance_2015_2018: curator's marks (no container built)

- Issues 1, 3 and 4 settled as implemented (Andrej): first-year pricing; `Value_vehicle` kept, the note now assumes its
  value changes in proportion over time; no request to the authors now, the note names it for a future version.
  Issues 2 and 5 answered with five row designs scored by TabPFN on a GPU (Slurm) and LightGBM; open.

## 2026-11-03, blogfeedback removed; ship verdicts (no container built)

- blogfeedback removed: the curator's verdict is don't ship for now, 2nd Tier (issue 1 (C)): the post text behind
  the word flags cannot be recovered, and without it the curator reads the task as text classification. The record
  is `TBD -> 2nd Tier`, its `v2_path` cleared and its claim released; the folder leaves the working copy with its
  `REVIEW.md` (the definition is in commit 902011b3; today's nine-window version is in the run folder). It had no row
  in the README table.
- Ship verdicts (Andrej): allstate_claim_prediction_challenge_1m (issue 5 (A), households at random),
  boreal_postfire_lichen_biomass, frempl_french_motor_personal_line and pricing_game_2017_french_mtpl (issue 3 (A),
  euros, recorded as an exception to CLEAN-16 in cleaning_features.md). The claims stay until the work goes to `main`.

## 2026-11-03, frempl: grouped by policy component, exposure-weighted Gini (no container built)

- frempl_french_motor_personal_line: the group column is now `policy_component`, records joined across the sample
  files as well as within them (68,857 groups; issue 1 (B), Andrej). The metric is `ordered_lorenz_gini` with the new
  scoring column `exposure_at_start`, the length known when a record starts (issue 4 (C), Andrej). Notes, grouping
  text, splits comment and the third decision rewritten; `dataset check` clean, README regenerated, leak probe clean.

## 2026-11-03, boreal: curator's marks (no container built)

- boreal_postfire_lichen_biomass: ship after the changes (Andrej). Issues 1, 2, 5 and 6 settled as implemented: the
  paper's forecast with the burn-area split, the tree-ring stand age, kg/ha and RMSE; the metric reason and two notes
  say why. The record's `No Good Target / Scientific Discovery` marker is removed. `dataset check` clean.

## 2026-11-03, frempl: curator's marks (no container built)

- frempl_french_motor_personal_line: the record takes the grouped split and tag; the amounts' note stays (issue 3).
  The exposure-weighted Gini chosen in issue 4 was not applied: measured on the shipped splits, its realised-length
  base lets a constant prediction score 0.184, so the review asks for the base known at the start instead; the
  definition is unchanged. Issue 1 answered (the cross-file component as the most conservative key; why no temporal
  split inside 2004).

## 2026-11-03, allstate as the 2006 renewal book; boreal against the paper (no container built)

- allstate_claim_prediction_challenge_1m: rebuilt as the 2006 renewal book (issue 3 (B), Andrej). The rows are the
  4.4M vehicle-years of 2006 (1.5M of whole households sampled); 2005 gives five history columns
  (`household_vehicles_2005`, `household_claims_2005`, `household_vehicles_carried`, `vehicle_insured_2005`,
  `vehicle_claims_2005`), counts only; `Calendar_Year` goes. The competition's Gini stays (issue 4 (A)). Task summary,
  notes, grouping text, splits comment and decisions rewritten; `dataset check` clean, README regenerated, leak probe
  clean. Issue 5 (sampling and dealing households to folds) answered with a fold experiment, open.
- boreal_postfire_lichen_biomass: the notes cite Greuel et al. (2021) by section instead of marking it unread (issue 4,
  Andrej); the claim of two regional conversions is replaced by the paper's pooled allometry and Saskatchewan's 0.76
  live-height ratio; the metric reason gives the paper's in-sample R^2. The two duplicate-row warnings are accepted
  (issue 3). `dataset check` clean, README regenerated. Issues 1, 2 and 5 answered, a new issue 6 on R^2 against
  RMSE; all open.

## 2026-11-03, curator's marks on allstate and pricing_game_2017 (no container built)

- pricing_game_2017_french_mtpl: the metric is now `mean_tweedie_deviance` (power 1.5, predictions floored at 1
  EUR), the stand-in for the game's profit, replacing the normalized Gini (issue 2, Andrej). The metric is new in
  `src/data_foundry/v2/metrics.py`, under scikit-learn's name, with tests. The target stays in euros, and issue 3
  asks the curator to confirm that; the name stays (issue 4). `dataset check` is clean and the README is regenerated.
- allstate_claim_prediction_challenge_1m: dropping 2007 is confirmed (issue 2); the decision's note says 2007 can
  come back with settled amounts. Issues 3 and 4 are answered in its `REVIEW.md` and stay open.
  A second round of answers proposes rebuilding it as the 2006 renewal book with the 2005 claim history (issue 3,
  option B) and asks in a new issue 5 whether to sample claim households first; the definition is unchanged.
- pricing_game_2016_french_fleet: the metric reason no longer calls the Gini "the stand-in of
  pricing_game_2017_french_mtpl"; it now names what sets pg16 apart (one uniform price factor). Text only.

## 2026-11-03, review issues in the new shape

- The open issues of 16 `REVIEW.md` files of the zero-inflated batch are rewritten in the issue shape the curator
  asked for (writing.md, "Questions and issues for the curator"): bullets, an options table with pros and cons, the
  rules in footnotes, the text for Claude in `**Notes for the AI:**`. No fact, number or decision changed; issue
  numbers and the curator's notes are as they were. No definition changed.

## 2026-11-02, crms_phragmites_cover removed

- The curator confirmed the record's `No` (`Time-series (Forecasting)`, TP-10 as written) on the review page, so the
  folder leaves the working copy with its `REVIEW.md`; the record's `v2_path` is cleared, its `year` (2026) and
  `required_split` (`Temporal (NON-IID)`) take the definition's values, and the claim is released. The definition is
  in commit 902011b3.

## 2026-11-02, two datasets shipped (no container built)

- The curator's verdict: ship, for noaa_afsc_bottom_trawl_survey_cpue and
  spanish_motor_insurance_coverage_level_2022_2024 (issue 5: the task kept). Their `REVIEW.md` files keep the issues as
  resolved.

## 2026-11-02, spanish_motor_insurance_coverage_level_2022_2024: exposure-weighted Gini (no container built)

- On the curator's marks (REVIEW.md issues 3 and 4): the target is the cost per year on risk,
  `log1p_incurred_per_exposure_year` (`total_incurred` over the recorded time on risk), scored by
  `normalized_weighted_gini` with the recorded time on risk as weight. That time ships as the scoring column
  `actual_exposure`, never a feature; the corrected `total_exposure` stays the feature, and the cancellation fix is
  unchanged.
- The two kept late values are reworded ("no consistent score gain detected in the tested comparisons", no bound
  claimed, a revisit condition), premiums unrounded.
- New issue 5: on the new metric an untuned plain model scores below the premium alone.

## 2026-11-02, noaa_afsc_bottom_trawl_survey_cpue: 11 taxa, two-year windows (no container built)

- On the curator's marks: one row per haul and taxon for 11 groundfish taxa, `taxon` a categorical feature, in place
  of rex sole alone (391,048 rows, 52.5% zeros). Atheresthes and Lepidopsetta each group the species codes the survey
  told apart only later. The catches of 14 more species codes are downloaded one query per code (FOSS refuses `$in`).
- Split: nine two-year windows (2025-2026 back to 2009-2010), each trained on every earlier survey, no gap: an
  exception to SPLIT-10 (splits.md Cases), in place of three five-year windows with a two-year gap.
- Metric: `mean_group_normalized_rmse` (new in `data_foundry.v2.metrics`, with tests), RMSE on counts per taxon over
  the taxon's spread, averaged, a stand-in for the review's RMSE per species, `taxon` its group and a feature (MET-2
  amended). Flathead sole joins Bering flounder and unidentified Hippoglossoides as one taxon (391,044 rows).
  `dataset check` and the probes are clean.

## 2026-11-02, four datasets shipped; walmart held (no container built)

- The curator's verdict: ship, for australian_vehicle_insurance_2004_2005, liberty_mutual_fire_peril_loss_cost,
  wisconsin_local_government_property_insurance_fund and spanish_homeowners_motor_insurance_2010_2014 (issue 1 (a):
  the 13 rating fields kept after the leak check). Their `REVIEW.md` files keep the issues as resolved.
- walmart_sales_in_stormy_weather: don't ship for now; the record stays `TBD -> Yes`, the folder unbuilt.
- wadden_sea_sibes_macoma_abundance: the leak test across the station-grouped split finds no leak (no station or row
  on both sides; nearby stations of the same year merged into one group move R^2 by at most -0.006); the same survey's
  other stations carry 0.085 R^2, the map's own input. `elevation_m_nap` joined from Rijkswaterstaat's vaklodingen
  (the latest survey on or before each sample; R^2 +0.033, 9 of 9 folds); the interpolated sediment kept; record
  `year` 2024. A container would need a rebuild.

## 2026-11-02, the curator's afternoon marks on the zero-inflated review (no container built)

- wisconsin_local_government_property_insurance_fund: the forced grouped split, which leaked its years' claim level,
  is replaced by three expanding yearly windows without a gap (test 2008, 2009, 2010; train 40.6%, 60.6%, 80.3%); the
  2008 window is below SPLIT-14's floor on the curator's call (splits.md Cases). `PolicyNum` becomes an input (known
  members); record `year` 2017.
- liberty_mutual_fire_peril_loss_cost: `var11` stays a feature and the competition Gini's weight; MET-2 amended
  (metrics.md), `definitions.md` and the `MetricSpec.inputs` docstring aligned, one test added.
- australian_vehicle_insurance_2004_2005: the book's claims corrected from the pages the curator read (de Jong and
  Heller 2008, Table 1.6, Sec. 7.3-7.6, 8.3, 10.4-10.5); the Gini confirmed for this table; every issue resolved.
- spanish_homeowners_motor_insurance_2010_2014: issues 2-5 resolved as implemented (no gap, the Gini, the frozen ages,
  two warnings accepted); a nine-test leak check of the once-read rating fields finds no gain, and
  `Policy_PaymentMethodA` gets a potential-leak note; issue 1 stays open for the curator.
- walmart_sales_in_stormy_weather: `TBD -> 2nd Tier` to `TBD -> Yes` (TP-10 the only open reason); the folder stays.

## 2026-11-02, spanish_homeowners_motor_insurance_2010_2014 added (no container built)

- New v2 folder from the curator's `Yes` of 2026-11-02 (Guillen, Bolancé, Frees and Valdez, Mendeley
  10.17632/vfchtm5y7j.1, CC BY 4.0): a customer's coming-year home claim cost at renewal, 122,935 customer-years.
  Target `Claims2` as log1p, `normalized_gini` on the amount from context; test years 2012, 2013 and 2014 on expanding
  windows without a gap. The year's own outcomes are dropped, prior-year claims added. The full review panel ran;
  five issues are open in the folder's `REVIEW.md`.
  [Record](../../../curation/records/spanish_homeowners_motor_insurance_2010_2014.md).

## 2026-11-02, pricing_game_2016_french_fleet: shipped (no container built)

- The curator's verdict: ship. Issue 4 (the claim charge as target) and the metric confirmed as implemented; the
  metric is this dataset's own call (MET-10 amended in `metrics.md`: no family call on the metric, in doubt for
  diversity). The folder's `REVIEW.md` keeps issues 2-4 as resolved, so the review page keeps the dataset and its
  decisions. [Record](../../../curation/records/pricing_game_2016_french_fleet.md).

## 2026-11-02, pricing_game_2016_french_fleet: the claim charge as target (no container built)

- Target `claim` (a claim in the period) replaced by `claim_charge`, the period's claim charges summed with the 537 net
  negative totals (IDA recoveries) set to 0: the curator's call after a measurement (the charge beats the length alone
  on every window, all its signal is claim frequency). `problem_type` regression, metric `normalized_gini` as a stand-in
  for the game's market, as in `pricing_game_2017_french_mtpl`; `task_target_value_dominant` accepted (zero-inflated);
  notes, decisions and figures rewritten. The record gets `Two-Regime Zeros` back. Issues 2 and 3 leave the
  folder's `REVIEW.md`; issue 4 asks the curator to confirm the switch. [Record](../../../curation/records/pricing_game_2016_french_fleet.md).

## 2026-11-02, pricing_game_2016_french_fleet: expanding windows (no container built)

- The three four-month windows of 2013 now each train on every period closed before the window starts (78%, 71%, 64%
  of the rows) instead of all on 2011-2012: the curator's call on issue 2 ("whenever we have different test sets, we
  would be retraining"), with SPLIT-14 amended in `splits.md` (windows that share one train side count as one).
  `period_end` stays in the cleaned frame for the split and is dropped from the shipped one; `Temporal` horizon 4
  months; the `meta_time_horizon_mismatch` acceptance removed. No gap (issue 3, an exception to SPLIT-10). Window
  figures, the split comment and the metric reason re-measured; check, task and leak probes clean. README.md
  regenerated. [Record](../../../curation/records/pricing_game_2016_french_fleet.md).

## 2026-11-02, the curator's cross-dataset marks on the zero-inflated review (no container built)

- Forced splits (SPLIT-8 amended: a forced grouped split ships; a forced IID split ships only when the leak test
  across the random split finds none): `frempl_french_motor_personal_line`,
  `rand_health_insurance_experiment_doctor_visits`, `spanish_motor_insurance_coverage_level_2022_2024`, `pricing_game_2017_french_mtpl` and
  `allstate_claim_prediction_challenge_1m` ship grouped; `australian_vehicle_insurance_2004_2005` and
  `liberty_mutual_fire_peril_loss_cost` ship IID, no leak measured across their random splits. Each `dataset.py`
  split note names the call; the forced-split issue leaves each `REVIEW.md`.
- Time on risk cut short by the outcome: one LEAK-10 case (removed or fixed where the data locates it, kept with its
  measured size where not) for `australian_vehicle_insurance_2004_2005` (kept), `frempl_french_motor_personal_line`
  and `pricing_game_2016_french_fleet` (fixed) and `spanish_motor_insurance_coverage_level_2022_2024` (located part
  fixed, the rest kept); notes in the four `dataset.py`.
- `noaa_storm_events_damage`: LEAK-25 amended so the $0 entries stay (a mix that follows a reporting unit shipped as a
  feature, with a measured signal beyond it); notes updated, issue 1 resolved.
- TP-10 stays as written: `crms_phragmites_cover` goes to `No` (`Time-series (Forecasting)`) and
  `walmart_sales_in_stormy_weather` to `TBD -> 2nd Tier` in their records; both folders stay until the curator's
  dataset verdict. `basque_offshore_bivalve_biotoxins`'s note on leg 1 updated.
- SPLIT-10 amendment declined (`avito_demand_prediction_1m` issue 4): the no-gap departures of avito,
  `pricing_game_2016_french_fleet` and `wisconsin_local_government_property_insurance_fund` stay per-dataset
  exceptions, their pointers rewritten.
- `australian_vehicle_insurance_2004_2005`: the claim cost stays in dollars, the log1p tables keep log1p (issue 5).
- README.md of the nine changed definitions regenerated by `dataset check`.
- Count metrics (zi-count-metric): `mean_poisson_deviance` added to `data_foundry.v2.metrics` (scikit-learn's
  metric, an optional `min_prediction` floor on the original scale, tested against scikit-learn and through a log1p
  `target_transform`). `nantucket_sound_sea_duck_aerial_survey_counts` declares it as a stand-in for its source's
  likelihood, floored at 0.01 ducks (issue 2 resolved); `wadden_sea_sibes_macoma_abundance` (issue 3) and
  `pennsylvania_oak_hickory_regeneration_experiment` (issue 4) keep `rmse`, a note in each `dataset.py`.
- Hits@10 (zi-hits10): `mean_group_top_k_overlap` added to the library (per group, the share of the k highest true
  values among the k highest predictions, ties by their expected share; tested against Buza's definition as a
  loop). `blogfeedback` declares it as the source's metric, k = 10, the test day `basetime_day` as its group,
  replacing the RMSLE stand-in (issue 3 resolved); MET-2 amended in metrics.md for the time column used as the
  metric's group. README.md of the four definitions regenerated by `dataset check`.

## 2026-11-01, 25 folders added from the zero-inflated screening (no container built)

- Added by /add-dataset with the full review panel, one folder per `Yes` of the zero-inflated screening
  (the curator's calls of 2026-10-30, in each record). Each folder's `REVIEW.md`
  holds the open questions; none is built yet.
  - Insurance: `allstate_claim_prediction_challenge_1m`, `australian_vehicle_insurance_2004_2005`,
    `frempl_french_motor_personal_line`, `liberty_mutual_fire_peril_loss_cost`, `pricing_game_2016_french_fleet`,
    `pricing_game_2017_french_mtpl`, `rand_health_insurance_experiment_doctor_visits`,
    `spanish_motor_insurance_2015_2018`, `spanish_motor_insurance_coverage_level_2022_2024`,
    `wisconsin_local_government_property_insurance_fund`.
  - Ecology and environment: `basque_offshore_bivalve_biotoxins`, `basque_offshore_ctd_chlorophyll`,
    `boreal_postfire_lichen_biomass`, `cape_floristic_region_family_cover`, `crms_phragmites_cover`,
    `nantucket_sound_sea_duck_aerial_survey_counts`, `noaa_afsc_bottom_trawl_survey_cpue`,
    `pennsylvania_oak_hickory_regeneration_experiment`, `wadden_sea_sibes_macoma_abundance`.
  - Others: `avito_demand_prediction_1m`, `blogfeedback`, `loan_default_prediction_imperial_college`,
    `noaa_storm_events_damage`, `thailand_road_accident_register_2019_2022`, `walmart_sales_in_stormy_weather`.
- Recommended not to ship as they stand: `basque_offshore_bivalve_biotoxins` (`Too Small`), `crms_phragmites_cover`
  (TP-10, unless amended), `noaa_storm_events_damage` (LEAK-25, unless amended) and `walmart_sales_in_stormy_weather`
  (`TBD -> 2nd Tier`, then TP-10). The others are recommended to ship, several only if the family call on forced splits
  (SPLIT-8 against the how_much_did_it_rain `No`) keeps them.
- `sweden_depth_to_bedrock` got no folder: its features need a manual order from Lantmäteriet, so it went to
  `2nd Tier` under the curator's rule of 2026-11-01.
- Metric library (`data_foundry.v2.metrics`): `normalized_gini` and `normalized_weighted_gini` treat tied predictions
  as one group (the mean over the orderings of the ties), so a constant prediction scores 0 and the score no longer
  depends on row order; without ties the official value is unchanged. New metric `ordered_lorenz_gini` (Frees, Meyers
  and Cummings 2011), the Gini of the losses ordered by the relativity against a base premium, declared by
  `wisconsin_local_government_property_insurance_fund`. Tests in `tests/test_v2_metrics_custom.py`.

## 2026-11-02, special features: SMILES and spectra under one declaration (PR #21)

Lennart: the metadata for SMILES and spectra should be one general form, declared like the target column, so later
kinds (a shipped embedding, a sequence) fit without a new attribute or field. `smiles_columns` (PR #15) and `spectra`
(earlier today) are replaced by one attribute, and `task_metadata.semantic_columns` and `feature_groups` by one list.
No container had been built with either.

- **Definitions** declare `special_features = (...)`. Each entry is one special feature in one of two layouts: one
  column, `Smiles(column="SMILES")` (a `SpecialColumn`), or a group of columns that hold one object together,
  `Spectrum(name="serum_ms", prefix="M/Z:", ...)` (a `SpecialColumnGroup`). The 9 SMILES definitions (apistox,
  drug_induced_autoimmunity_prediction, nci_aids_antiviral_screen, qsar_aquatic_toxicity, qsar_bioconcentration,
  qsar_biodeg, qsar_fish_toxicity, qsar_oral_toxicity, qsar_tid_11) and the two spectra (pancreatic_cancer_mouse_detection,
  micro_mass) moved over; their data and splits are unchanged. A definition that still sets `smiles_columns` or
  `spectra` is refused with a pointer to `special_features`.
- **The container** lists each in `task_metadata.special_features` (`SpecialFeature`: name, kind, layout, columns,
  `encoding_required`, the recommended encoding, and `details` for what the kind adds: a spectrum's axis, unit,
  technique, state). `special_features(container, kind)` lists them, and
  `data_foundry.v2.special.encode_special_feature(df, feature)` encodes one in place of its columns, whatever the
  kind. `encodings_for(feature)` gives the candidates, the recommended one first.
- **One registry by kind** (`data_foundry.v2.special`): each kind fixes its layout, the dtype it casts to, its bundle
  checks and its encodings. The two kind-specific bundle checks became one, `dataset_special_feature`, which runs
  each kind's checks under their old slugs (27 checks per dataset instead of 28). Every `Encoding` now declares its
  cache `scope`: `value`, `row` or `split`.
- **READMEs:** the front matter's `semantic_columns` and `feature_groups` become `special_features`, and the feature
  list gets one line per special feature. `dataset check` is clean on all 11.

## 2026-11-02, raw mass spectra: two published candidate encodings; the default left to the benchmark (PR #21)

The literature names no single best preprocessing of a raw mass spectrum, and the default is a benchmark choice
(Lennart). Two candidates are registered next to the MALDIquant placeholder, each from the authors' own code:

- `ms-driams-sqrt-sg21-snip20-snip100-tic-r1`, DRIAMS's settings (Weis et al. 2022, BorgwardtLab/maldi_amr): the
  square root, Savitzky-Golay over 21 points, the SNIP baseline removed twice (20, then MALDIquant's default of 100
  iterations), the total ion current. Their trim and 3 Da bins are left to the benchmark's width step.
- `ms-cromwell-udwt-mm-tic-log2-r1`, the log tradition. Cromwell's wavelet denoising (MD Anderson's MATLAB code;
  Daubechies filter with 8 coefficients, 10 levels, hard threshold at 6 times the finest level's median absolute
  coefficient / 0.67) and its monotone-minimum baseline, then the total ion current and log2. Values of 0 are first
  set to half the spectrum's smallest positive value, Ciphergen's rule. The undecimated transform is checked to
  reconstruct a spectrum exactly without a threshold.

`BENCHMARK_CHANGES_TODO.md` ("Spectra") has the decision procedure, fixed in advance, with the citations (Cruz-Marcelo
et al. 2008, Wegdam et al. 2009, Meuleman et al. 2008). A sanity run on pancreatic's 60 splits (CPU models, ROC AUC):
DRIAMS 0.60 to 0.66 and Cromwell 0.59 to 0.64, below MALDIquant's steps (0.65 to 0.69) for every model. Both sets of
settings were made for spectra at the instrument's full resolution, and pancreatic's are binned at 400 ppm. One
dataset decides nothing. No dataset changes.

## 2026-11-02, spectra declared as feature groups with recommended encodings (PR #21)

Andrej's proposal in PR #21 (a default preprocessing for spectra in the evaluation pipeline, the data kept as
published), built on the path the SMILES columns took in PR #15. New rule CLEAN-26 and the guide
`knowledge-curation/references/spectra.md`; the weighed factor "raw spectral bins lean out" under SEL-15 is amended:
a declared spectrum is in scope unless a spectrum model is clearly better (SEL-12).

- **Package.** A definition declares a spectrum in `spectra = (Spectrum(...),)`: its columns `<prefix><position>`, the
  unit, the technique (`mass_spectrometry`, `raman`, `infrared`, `near_infrared`) and the state the source left it in
  (`raw`, `processed`, `peaks`). The container records it in `task_metadata.feature_groups` (`FeatureGroup`: the
  columns in axis order, the positions, the recommended encoding's spec id); `feature_groups(container, "spectrum")`
  lists them. The columns stay numeric features, so a pipeline that ignores the groups runs as before.
  `data_foundry.v2.spectra` has the encodings, each per spectrum with no fitting:
  - `ms-sqrt-sg21-snip100-tic-r1` for a raw mass spectrum: MALDIquant's vignette steps (square root, Savitzky-Golay
    over 21 points, SNIP baseline over 100 iterations, total ion current);
  - `spectrum-as-is-r1` for a peak list, a processed spectrum and a vibrational spectrum, since RamanBench's leading
    methods read raw spectra;
  - `vib-als-snv-r1`, RamanBench's linear-model default (ALS baseline, SNV), the alternative to check on the first
    vibrational datasets.
  A new bundle check `dataset_spectrum`; the sentinel check skips spectrum bins (pancreatic's bin at m/z 6,496 holds
  999 ion counts in 1.7% of the spectra, a reading); the probes see a spectrum in its recommended encoding, the clean
  room as shipped.
- **`pancreatic_cancer_mouse_detection`:** the serum spectrum is declared `raw` (`serum_ms`, 6,771 bins of 400 ppm, m/z
  800 to 11,993). The data is unchanged; the README's bundle checks lose the sentinel warning.
- **`micro_mass`:** the spectrum is declared `peaks` (`vitek_ms_peaks`, 1,082 of the 1,300 bins, the bin number as the
  axis since the source gives no m/z). The data is unchanged.
- **Measured** on pancreatic's 60 shipped splits, ROC AUC, raw bins / the recommended encoding / a reconstruction of
  PR #21's chain (smoothing over 11 bins, a rolling-minimum baseline, division by the total, a log; the PR gives no
  polynomial order or window, so order 2 and 101 bins). In parentheses, the splits where the default beats raw:

  | Model | Raw | Recommended | PR #21's chain |
  |---|---|---|---|
  | TabPFN v3.5 | 0.659 | 0.690 (44/60) | 0.716 |
  | HistGradientBoosting | 0.585 | 0.685 (55/60) | 0.642 |
  | LightGBM | 0.577 | 0.676 (53/60) | 0.649 |
  | Random forest | 0.536 | 0.681 (60/60) | 0.657 |
  | PLS-DA, 5 components | 0.635 | 0.691 (47/60) | 0.713 |
  | Logistic regression | 0.663 | 0.646 (26/60) | 0.708 |

  The default stays the published workflow; PR #21's log suits TabPFN and the linear models better, which is one
  decision for all raw mass spectra (open with the curator). TabPFN ran on one GPU (SkyPilot managed job 29360).
- **Benchmark:** `BENCHMARK_CHANGES_TODO.md`, "Spectra (feature groups)".
- Not rebuilt; both builds were already stale.

## 2026-11-02, `nci_aids_antiviral_screen` ships the field's binary target; `hiva_agnostic` retired (PR #15)

The curator's marks on the review page of 2026-11-02, applied.

- **`nci_aids_antiviral_screen`: the two active conclusions merge into one active class.** The target is now
  `active_in_screen` (Yes/No, Yes the event) instead of the screen's three conclusions, and the metric follows it
  from the `log_loss` fallback to `roc_auc`, declared as taken from the context. CLEAN-17 permits the merge because
  the convention is established and the merge is tested: the 2007 HIVA challenge, MoleculeNet, OGB's `ogbg-molhiv`
  and ChemPile all define this target on this file, over eighteen years, and it is the call a screening team acts on
  (USE-5). 41,140 compounds, 1,404 active (3.4%) against 39,736 inactive. The merge keeps 7 compounds the three-class
  framing dropped as conflicting (concluded CA under one registry number and CM under another), so the LEAK-20
  conflict set falls from 46 compounds / 119 rows to 39 / 104; the ordered typing of the conclusions goes (CLEAN-25:
  a binary target is not ordered). The potency scale the two active classes form stays in decision table 2, with the
  selectivity-index measurement, so nothing that argued for the three classes is lost from the definition.
  - Everything the prose quotes was measured again on the new frame: 20,774 scaffold groups (15,994 of them one
    compound, the bare benzene ring 5.1%); 15.5% of the test compounds of repeat 0 have a training analog at
    Tanimoto 0.7 or more against 32.0% under a random split (medians 0.517 and 0.606), 78.1% have one above 0.4;
    ROC AUC 0.80 (0.78 to 0.82) over the nine splits, untuned LightGBM on the recommended encoding. The NSC
    submission-batch experiment was re-run on the merged target: grouping the batches away as well moves ROC AUC
    from 0.802 to 0.800, inside the fold spread, so the dependency stays disclosed rather than split away (SPLIT-30).
  - `dataset check` clean (0 errors, 0 warnings); the task and leak probes raise no flag (random forest ROC AUC
    0.817, LightGBM 0.806, the best single feature 0.641).
  - The metric was confirmed in the second round of the same day: `ship` on the review page with the declared metric
    marked as declared, now that the declaration is `roc_auc`. The folder's `REVIEW.md` goes with the last open
    issue; the review panel's reports stay in the run folder of 2026-11-01. The record is `Yes`, `WIP (DF)` and
    `checked_by: Lennart`, which is also the curator's verification of the AI screening of 2026-10-31 (it had never
    been through the screening queue); the claim stays until the work reaches `main`.
  - Two small edits came out of the consistency check of that round: the metric's reason now cites MET-4 by analogy
    and says why the origin is `context` and not `original` (our source is the DTP release, which scores nothing),
    and the review panel's screening chemist gets a second caveat into `curation_comments` before the file goes -
    the library is the compounds the DTP held by 1999, so a prospective hit rate on a modern deck would be lower and
    the model is triage in front of the plates, not a gate. `dataset check` clean again (0 errors, 0 warnings).
- **`hiva_agnostic` removed from the working copy, retired as a duplicate.** The 2007 Agnostic Learning vs. Prior
  Knowledge challenge's cut of this same screen: 4,229 compounds as 1,617 anonymous ChemTK bits. The linking run of
  2026-11-01 recovered the registry number behind its rows (97% with confidence) and every one of its labels agrees
  with the NCI file; its three parts are 42,678 compounds against the screen's structure-bearing 42,682, so it adds
  no compound and no label the full release lacks, and the one thing it does add is a 2006 representation nobody can
  recompute (PROV-6). The record is `No (Retired)` with `Duplicate`, `Outdated` and the existing `Anonymized`;
  `v2_path` cleared, `WIP (DF)` and the claim dropped, while `DF: Yes`, the collection tags and the shipped
  BeyondArena and TabArena v0.1 containers stay. The duplicate pointer from `hiv_qsar` moves to
  `nci_aids_antiviral_screen`, with the OpenML 1039 chain spelled out.
- **`qsar_biodeg`: the external validation set is screened, and the note says why it is not more of this dataset.**
  The curator asked for the 670 chemicals of the paper's `External validation` sheet to be screened. They are their
  own candidate, `ready_biodegradability_mansouri_external` (`TBD -> 2nd Tier`, priority 2): the 1,055 here were
  curated from NITE/MITI, those 670 were "constructed from two data sources, Cheng et al. and the Canadian DSL
  database" (Chakravarti and Alla, arXiv 1808.04456, Table 1, whose 356/699 and 191/479 match both sheets exactly),
  and only 8 of their 670 canonical structures occur here, one with the opposite class. Definition note only, no
  change to the data; `dataset check` clean.
- **`qsar_bioconcentration`: `logKOW` stays, `logKOW_type` goes.** The curator's question of the second round was
  what the table's logKOW is worth against RDKit's own logP, and whether keeping it next to `logKOW_type` leaks.
  Measured over the 30 splits with untuned LightGBM on the recommended encoding: the table's `logKOW` is worth
  +0.0121 macro ROC AUC over the encoding alone (better on 22 of 30 splits, -0.0241 log loss on 21 of 30), while
  `logKOW_type` is worth -0.0013 and adds nothing at all on top of the structure (0.6806 with and without it). Alone,
  `logKOW` scores 0.629 against 0.594 for RDKit's `MolLogP` and 0.628 for its 16 logP-related descriptors together; a
  model on the encoding predicts the table's `logKOW` out of fold at R-squared 0.877, mean absolute error 0.44 log
  units. No leak in either: the flag carries macro ROC AUC 0.534 by itself against 0.5 for chance, and its class
  shares (lipid storage 61% of the measured rows, 48% of the predicted ones) say which chemicals get a logP measured,
  not which mechanism they have.
  - On that the curator kept `logKOW` and asked for `logKOW_type` to go, "unless this creates any problems". It did
    create one: CLEAN-22 is a Must and lets a column leave for what it is, never for how little it adds, and three
    shipped datasets keep exactly this kind of flag (`pva_revenue_prediction_kddcup98`'s `AGEFLAG`, `DATASRCE` and
    `LIFESRC`, `thyroid_discordant`'s five `*_measured`, `sf_permit_time`'s `point_source`). Put to the curator with
    four ways out, the answer was to drop it with the fact stated: `logKOW_type` records how the authors filled their
    2015 table, not a property of the chemical, which is the shape of `early_learning_predictors`' `teacher_duration`
    (CLEAN-22, 2026-10-30), where the flags that stay sit in the actor's own record. Written as a CLEAN-22 Cases row,
    kind `applied`; a Must takes no exception line.
  - The shipped frame is now 776 rows and 2 features, the `SMILES` and the `logKOW`. What the 122 predicted rows are
    is no longer readable from the data, so the counts and their split by class became decision table 4 of the
    README, and CLEAN-24's "measured properties stay (qsar_bioconcentration's logKOW)" gained the qualifier that a
    column mixing a measurement with a prediction of the same property stays whole under USE-6. `dataset check`
    clean (0 errors, 0 warnings); the task probes raise no flag (random forest macro ROC AUC 0.678, LightGBM 0.689,
    best single feature 0.589) and the leak probes none (all features 0.705, shallow tree 0.581, no exact feature
    copy across the split, 1-NN agreement 0.621 against a chance of 0.462). The `REVIEW.md` goes with the issue.
  - `molecules.md`'s bullet on calculated against measured properties said the paper naming the prediction models is
    paywalled; it was read on 2026-11-01 and is quoted now, and the bullet says where the provenance of a mixed
    column belongs: the notes and a decision table, not a per-row flag.
- **Knowledge files.** `molecules.md` said flatly that the NCI screen's three conclusions stay as the source draws
  them; it now states CLEAN-17's actual test and records this decision, and its metric bullet distinguishes shipping
  the field's label from keeping finer classes. Cases rows added under CLEAN-17 (the merge) and PROV-6 (the structure
  release wins over a fingerprint build of the same rows, the shape of the three pairs flagged 2026-10-31).

## 2026-11-01, `nci_aids_antiviral_screen` added: the NCI DTP AIDS antiviral screen (PR #15)

- Added as `datasets/_dev/tabarena-v0pt2/nci_aids_antiviral_screen/`: 41,133 compounds of the NCI Developmental
  Therapeutics Program's AIDS antiviral screen (May 2004 conclusions joined to the 1999 structure file by registry
  number), each one a structure and the screen's own conclusion — confirmed active 386, confirmed moderately active
  1,011, confirmed inactive 39,736. The structure is the only feature, as a `SMILES` column (CLEAN-24 as amended);
  the split is scaffold-grouped (20,772 groups, 15,993 of them one compound, the bare benzene ring 5.1%); the metric
  is the `log_loss` fallback, since both the source's metrics score a merged binary target (MET-2, MET-11). The
  target ships as an ordered scale (CLEAN-25). `dataset check` clean; the task, leak, group and dtype probes raise no
  flag on 5 or 9 splits.
- A full review panel ran (claim, column and split auditors, domain practitioner, blind reviewer, precedent checker,
  advocate and critic with one rebuttal each, mediator, editor). Its settled changes are applied:
  - **The source's charge field is now read.** The file marks cations with a code the reader dropped, so 690 shipped
    compounds carried a hydrogen atom that is nowhere in the file (a sodium counter-ion as sodium hydride, a
    phosphonium centre as a neutral five-bonded phosphorus). The file's own usage settles the meaning: it writes that
    code and the ordinary +1 code on the same motifs (four-bonded phosphorus 538 against 81, bare sodium 426 against
    25), and it is not strict V2000. The repair recovered 2 of the 609 unreadable records and merged 6 duplicate
    keys, so the count is 41,133; the measured effect on scores is nil. MoleculeNet's copy carries the same artefact,
    so our structures now differ from MoleculeNet's and OGB's on those 690 compounds (PROV-15, EV-4).
  - **The NSC submission-batch dependency is disclosed, not split away** (SPLIT-30, LEAK-38 format, precedent
    sarcoma): compounds registered consecutively share activity far above chance (0.343 against a 0.034 base rate,
    0.283 across scaffold groups), but the registry number is not shipped, so no model can see it, and grouping the
    batches away costs macro ROC AUC 0.8215 to 0.8184, inside the fold spread.
  - The metric reason, the quoted numbers and the encoding description were corrected; all were measured again on the
    repaired data and the shipped 1,407-column encoding.
- **Weislow et al. 1989 was read** (the curator supplied the PDF): it defines the soluble-formazan assay, the primary
  screen's protocol, and the rule that a compound showing at least 30% protection is re-tested — which is where the
  word "confirmed" in the labels comes from. It does not define the three conclusions; "moderately" and "category" do
  not occur in it. So the CA/CM boundary is a DTP reporting convention, and PROV-17 no longer applies. The boundary is
  instead visible in the source's released files: on the 387 actives where both an EC50 and an IC50 were reached, the
  selectivity index separates CA from CM at ROC AUC 0.948 and one threshold reproduces 89.7% of the labels. On that
  evidence the fit reads `direct`.
- Open for the curator in the folder's `REVIEW.md`: the target framing (the three conclusions against the field's
  binary active/inactive cut, which MoleculeNet, OGB, HIVA and ChemPile use), and the retirement of `hiva_agnostic`
  (PROV-6), the 2007 challenge cut of this same screen. Not built.

## 2026-11-01, three QSAR datasets ship the structure instead of the authors' descriptors (PR #15)

The structures the UCI copies left out come from the authors' own releases, so these three follow CLEAN-24 as amended
(the task goes from the structure to a prediction; the descriptors are one modelling choice of the authors). In each
case the authors' file is the shipped file plus the structures, row for row, which the definition asserts when it
loads: every shared column is identical on every row, so the link needs no key.

- `qsar_biodeg`: the paper's supporting information (`ci4000213_si_001.xlsx`, sheet `Train+Test`; taken from the
  Internet Archive, since pubs.acs.org refuses a command-line download) holds the same 1,055 rows in the same order,
  with CAS-RN, SMILES, the class and all 41 descriptors. The Dragon descriptors leave; `SMILES` is the one feature;
  scaffold-grouped, 872 groups. Three stereoisomer pairs stay (maleic/fumaric acid, sorbitol/mannitol,
  dieldrin/endrin), each agreeing on its class and sharing a scaffold. Task probes, 30 splits: random forest ROC AUC
  0.929, LightGBM 0.928, no flags. The sheet `External validation` holds 670 further chemicals (657 new): a candidate
  of its own, noted in the record.
- `qsar_fish_toxicity`: the authors' workbook (`toxicity_data_fish.xlsx`, Milano Chemometrics) holds the same 908 rows
  in the same order, with the 6 descriptors identical on every row. They leave, which also settles the mild optimism
  they carried (chosen by a genetic algorithm on 726 chemicals that overlap our test folds, LEAK-31). The target now
  comes from the workbook at full precision; the UCI file rounds LC50 to 3 decimals. Scaffold-grouped, 786 groups.
  Task probes: LightGBM R^2 0.640, random forest 0.614, no flags.
- `qsar_aquatic_toxicity`: the authors' workbook (`toxicity_data.xlsx`) holds the same 546 rows in the same order,
  with the 8 descriptors and LC50 identical on every row. They leave, which settles the kept potential leak the record
  named (LEAK-31). Scaffold-grouped, 463 groups. Task probes: LightGBM R^2 0.573, random forest 0.548, no flags.
- Not recoverable, so they keep their descriptors: `bioresponse` (anonymous, scaled descriptors, no identifiers) and
  `clock_protein_toxicity` (internal codes; the structures exist only as drawings in a Word figure).
- All three: `dataset check` clean, records carry the CC and an Assessment, CLEAN-24's Cases row added. Not built.

## 2026-11-01, SMILES ship as typed structure columns; recommended encodings for SMILES, dates and text (PR #15)

- CLEAN-24 amended (Lennart, 2026-11-01; path C of the discussion doc "SMILES Handling in Data Foundry and TabArena
  v0.2"): a molecule's structure ships as a SMILES column, listed in the definition's new `smiles_columns`, and the
  container records it in `task_metadata.semantic_columns` (`SemanticColumn`, type `smiles`, with the recommended
  encoding's spec id), so a benchmark encodes it as a structure and never as text. Definitions no longer ship RDKit
  descriptors in place of the string. Until TabArena reads the field, it must not pass such a column to its text
  embedding (`BENCHMARK_CHANGES_TODO.md`).
- The recommended encodings (`data_foundry.v2.encodings`, `recommended_encodings()`): a SMILES as RDKit's 2D
  descriptors with the 166 MACCS keys and the ECFP4 counts (`encode_smiles`, spec
  `rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1`; the ECFP4 counts added by default since they helped once, on qsar_tid_11,
  Lennart: "just one pipeline choice that we can later investigate"); a date as skrub's
  `DatetimeEncoder(add_weekday=True, periodic_encoding="circular")`, as BeyondArena (`encode_datetime`); text as TF-IDF
  fitted on the training rows and as e5-small-v2 sentence embeddings, both to be checked (`encode_text_tfidf`,
  `encode_text_e5`). New extra `encodings` (skrub, sentence-transformers). The probes encode SMILES columns this way
  (`dataset_io.py`); the bundle check `dataset_smiles_column` parses them with the pinned RDKit, and a SMILES column
  raises no `dataset_identifier_column`.
- `apistox`: `SMILES` ships (RDKit's canonical form; 17 strings change) in place of RDKit's 199 descriptors. The 141
  salts and complexes stay as published: the largest fragment would make 86 rows copies of another (triclopyr and
  picloram triethylammonium both reduce to triethylamine), so `canonical_smiles` keeps every fragment by default. Rows
  and windows unchanged.
- `qsar_bioconcentration`: `SMILES` ships in place of RDKit's 193 descriptors; logKOW stays. The isomer decision table
  now compares the authors' 9 descriptors with the recommended encoding (every chemical has its own values).
- `qsar_oral_toxicity`: `SMILES` is the one feature, in place of RDKit's 208 descriptors and the authors' 1,024 ECFP
  bits (Lennart: the bits are one modelling choice, as for qsar_tid_11); the accepted `dataset_pure_feature_value`
  warning on `rdkit_fr_Ar_COO` leaves with that column. Copies are found on the 2D structure instead of the bit vector
  (720 exact copies, 20 structures with both classes, 10 tautomer pairs by InChIKey): 11,116 chemicals (933 very
  toxic), 11 more than before, since bit collisions had joined different chemicals.
- `drug_induced_autoimmunity_prediction`: `SMILES` ships typed as a structure (Andrej kept it as a plain string on
  2026-10-26), and the source's 176 RDKit descriptors leave, since the recommended encoding reproduces them (scaffold-
  grouped ROC AUC 0.771 against 0.772 with LightGBM) and adds the MACCS keys (0.796). The stereoisomer pairs are found
  on the stereo-free SMILES: the same 9 pairs, 587 drugs, 140 positive. The accepted `dataset_identifier_column`
  warning leaves.
- `qsar_tid_11`: the ChEMBL 17 structure ships as `SMILES`, the one feature; the authors' 1,024 FCFP6 bits leave as one
  modelling choice (Lennart: "the real task here is going from smiles to a prediction"). RDKit recomputes none of them
  exactly. LightGBM R^2 on the scaffold splits: 0.645 with the bits, 0.601 with the recommended encoding, 0.658 with
  RDKit's ECFP4 counts added to it. The 474 stereoisomer rows stay (own potencies, 2026-10-21 decision); the two
  duplicate-row warnings are gone.
- All five: `dataset check` clean. Records carry the CC and an Assessment. Not built.

## 2026-11-01, scaffold groups: `qsar_tid_11` grouped from ChEMBL 17 structures, `drug_induced_autoimmunity_prediction` on `scaffold_groups`

- `qsar_tid_11`: scaffold-grouped splits in place of random ones (Lennart, 2026-11-01; SPLIT-31 as amended). The file
  carries ChEMBL compound ids, and ChEMBL 17's structure table (`chembl_17_chemreps.txt.gz`, the release the data was
  drawn from, a new raw file with its download command and checksum) gives every one its structure; the definition
  cuts out the file's compounds once (`prepared_raw_files`) and joins them on `MOLECULE_CHEMBL_ID`. 2,529 groups for
  5,704 compounds (21 ring-less alone, the bare benzene ring 2%). Close training analogs of the test compounds fall
  from 79.7% to 59.2%; on the definition's splits LightGBM's R^2 is 0.747 under IID and 0.657 grouped, and the task
  probes raise no flag (on the fingerprint alone; the structure joins the features in the entry above). Rows
  unchanged (5,704). Record:
  [`curation/records/qsar_tid_11.md`](../../../curation/records/qsar_tid_11.md). `dataset check` clean otherwise. Not
  built.
- `drug_induced_autoimmunity_prediction`: the split groups come from `scaffold_groups`, the helper of
  qsar_bioconcentration and qsar_oral_toxicity, in place of the definition's own scaffold code. The groups are the same
  443 (the bare benzene ring holds 7%, under the tenth that would split it), but their names change, so the drugs fall
  into other folds. `dataset check` clean. Not built.
- `BENCHMARK_CHANGES_TODO.md`: new section "Encodings and their caches" (one cache contract for every encoding, the
  encoding's compute time added on top of the benchmark record, and no SMILES column into the text embedding).

## 2026-11-01, targets in words; counts with a cut end stay ordered categories (PR #37)

- The target rule (CLEAN-25; Lennart: "yes decode the targets too ... provide orderd cateogricals for the targets of
  all classification datasets"): a classification target ships its classes as words. All 109 classification targets
  checked; 34 were codes. 30 binary targets are "No"/"Yes" with "Yes" the event (gallstone_disease's 0 is gallstones
  present, anes_voting_2026's 2 is voted, hepatitis_survival_prediction's 1 is death, indian_liver_patient_dataset's 1
  a liver patient); "Yes" sorts second, the positive class of every metric. Four multiclass targets carry the source's
  class names (cardiotocography, eryhemato_squamous_disease, forensic_glass_identification, hepatitis_c_prediction).
  Ordered targets where the classes form a scale: cardiotocography (normal < suspect < pathologic),
  dementia_prediction (no dementia < very mild < mild), hepatitis_c_prediction (blood donor < hepatitis < fibrosis <
  cirrhosis). Nominal targets and targets with a state outside a scale (open_university's "Withdrawn") stay
  unordered; `otto`'s anonymized classes keep their names. BENCHMARK_CHANGES_TODO: align probability columns to the
  container's categories by name.
- Counts with a cut end stay ordered categories of the source's levels, the cut end a level of its own (CLEAN-14,
  made explicit; Lennart: "keep what makes sense from the context and not lose the information if possible, so that
  might be ordered categorical as an only option"). For a few hours they were numbers (the cut end at its bound) with
  censoring flags; tested on hr_analytics and lending_club, the flag moved no model by more than half a percent, and
  the curator chose the lossless form without deciding types by model runs. The 13 columns (hr_analytics
  `experience` and `last_new_job`, lending_club `emp_length`, student_portuguese `failures`, mic `INF_ANAM`, ANES
  VCF0138 and VCF9122, six early_learning_predictors counts) are as before.
- Decoding changes the rows' content, and the row order of a shuffled task follows the content (`order_rows`):
  the IID splits of the decoded datasets will differ from today's containers at the next build.
  forensic_glass_identification's new order puts the nominal target's codes at rho -0.21 with position, a chance
  outcome (0.4% of shuffles): the warning is accepted with that reason. `dataset check` on the 40 definitions: no
  error; against main no new warning. Not built.

## 2026-11-01, codes decoded into the codebook's words; scores without words are numbers (PR #37)

- The curator's rule (Lennart: "if we can replace the numbers with a description that is obviously not continous then
  orderd categorical makes sense, otherwise in some cases the numeric version would make more sense"; on a 1-10 school
  rating: "1.5 is well defined more or less"): a code whose codebook says in words what each level is carries the
  words; a score or rating with no words per level, or words only at its two ends, is a number; bands keep their band
  text. CLEAN-12 and CLEAN-14 amended; `decode(df, CODE_LABELS)` in the v2 API (a code without a label raises), after
  `set_missing`.
- Six agents read the codebooks for every coded column of 44 definitions. In 29 definitions 377 coded columns now
  carry their words (BI-RADS density "almost entirely fatty" to "extremely dense", ames' ratings "very poor" to "very
  excellent",
  the ANES codes, coil_2000's percentage and guilder bands,
  early_learning_predictors' answers), and 54 scores and ratings are numbers again (california_house_prices_2020's
  school ratings, miami_housing's `structure_quality`, eryhemato_squamous_disease's ten findings, student_portuguese's
  1-5 ratings, the ANES 7-point scales with words only at the ends, cirrhosis' stage, ljubljana's degree of
  malignancy). 395 ordinal columns in 53 definitions. Left as codes: anonymized and undocumented codes (amex, ieee
  except `id_14`, porto_seguro, the STEG data, alfa_battle), 0/1 flags, the targets, website_phishing's signals (the
  curator kept their codes), and the cases put to the curator on the dataset sheets.
- Found by reading the words: pva_revenue_prediction_kddcup98's `DOMAIN_ses` read the urban scheme's codes 2 and 3
  as average and lowest (6,504 and 5,270 rows); each row is read by its own scheme now. ljubljana_breast_cancer's
  bands are ordered categories of the bands, not their midpoints. ANES: VCF0130's 0 is religion not ascertained or not
  asked (missing); age 0, the thermometers' 98/99 and 998/999 and other codes that mean unknown are missing (CLEAN-10).
  Undocumented codes are missing: early_learning_predictors (`pra_cotlands_visits`, `pra_free_play`,
  `pra_free_play_outdoor`, `obs_water`, `pri_bank` 0), credit_card_clients_default `MARRIAGE` 0, pva `AGEFLAG` blank
  and `GENDER` A, C and Unknown.
- The curator's answers on the ANES sheet: church attendance in 2024 reads the filter's "No" (stored as 9) as never,
  except the short form; 2020's VCF0130a recovers never from VCF0130; "all of life" is the respondent's age, so
  VCF9001 is a number and VCF9002 bands those rows by age; the 40 master-code columns carry the appendix's words.
  CLEAN-12 has a table of what ships as words and what as numbers.
- `dataset check` on the 29 definitions: no error; against main three warnings fewer and none new. Not built.

## 2026-11-01, the curator's second marks on PR #37: cycles, partial orders, two cleanings (PR #37)

- Cycles (Lennart: "if there is a concept such as 1.5 of the scale that is reasonably between 1 and 2 (like half day),
  then a number makes sense as the true measure is continuous", and "there is weekday 1.5 which is between monday and
  tuesday"): a weekday, a month or an hour is a position in a continuous cycle. Shipped as numbers it is a number:
  5g_energy_consumption `weekday_number` (a category since 2026-10-31) and rossmann_store_sales `DayOfWeek` (an
  unordered category before) are numbers again; bad_customer_detection `month`, miami_housing `month_sold`,
  rossmann_store_sales `CompetitionOpenSinceMonth` and mobile_churn `month` stay numbers (ordered for a few hours
  today, then reverted when the curator asked why weekdays differ from days). Shipped as names it stays an ordered
  category (forest_fires, garments, home_credit, hotel_booking_demand, rain_in_australia). CLEAN-14 amended.
- Partial orders stay unordered, and the definition says so and names the lines (Lennart): notes added to mic,
  horse_colic_survival, audiology_diagnosis, predict_students_dropout_and_academic_success, covertype, force_2020,
  rossmann_store_sales, kick, fiat_500 and distribution_transformers_at_cauca_department. CLEAN-14 amended.
- clock_protein_toxicity: the two molecules the descriptor software failed on are dropped (169 molecules remain): -1
  counts of acidic and basic groups, 62-68 descriptors at 0 that at least 95% of the other molecules have non-zero, and
  9-18% of their descriptors outside the others' 1-99% range (0.7% for a typical molecule). The source gives no
  structures, so they cannot be recomputed; an exception to CLEAN-11 (Lennart).
- early_learning_predictors: `language_match` ("Assessment language matches home", 0/1) held the enumerator's reason
  in place of the answer in 16 rows; each explains why the child was assessed in another language than at home, so
  they are 0 (CLEAN-11).
- 442 ordinal columns in 58 definitions. `dataset check` on the 16 definitions changed today: no error, no warning.
  The review board's dataset sheets are rebuilt from the definitions as they stand. Not built.

## 2026-11-01, `marketing_campaign` retired: the iFood hiring case's mock data (issue #38)

- `marketing_campaign` is retired: `No (Retired)` with `AHDS` (SEL-16, PROV-3), Lennart's "Don't ship" on the review
  page of issue #38. The folder is removed and the record's `v2_path` cleared; `DF: Yes`, the collection tags and the
  BeyondArena container stay, as for `churn` and `healthcare_insurance_expenses`.
- Why: the Kaggle file is, cell for cell, the sample data of the iFood Data Analyst Case, a hiring test whose PDF
  says the data "mocks metainformation on the customer" of a made-up company. Its constant columns reproduce the
  case's campaign figures, and the data carries a generator's marks that reach the label: identical customers with
  different labels, a uniform `Recency` unrelated to spend, flat joining dates, `MntFishProducts` on a 1.3 grid, and
  planted values. The evidence is in the record's Assessment of this date.
- `customer_personality_analysis`, the same file, keeps its `No`; `Duplicate` of `marketing_campaign` replaces
  `Missing source information`.
- PR #37 still edits this folder (ordinal typing); its changes to `dataset.py` and the generated `README.md` lapse
  with the retirement.

## 2026-10-31, the curator's marks on PR #37's review board applied (PR #37)

- A level outside a scale that is a state of its own (no basement, not prescribed, no checking account): the column
  is ordered, and the state is missing when the column has no other missing value, else the lowest level (Lennart:
  "In data foundry, we want to keep the right state independent of what the downstream benchmark does"). The 35
  columns left unordered for such a state are ordered now. By meaning, a state that is simply not on the scale (Other,
  a mixed electrical system, BI-RADS 0 "needs more imaging", a calm wind, a lapsed registration, heloc's "all other"
  and no bureau record) is missing even where the column has other missing values (18 columns), and ANES's "all of
  life" residence is the top level. distribution_transformers' `client_type` stays unordered (commercial, industrial
  and official clients beside the residential strata 1-6).
- The ordinal scales the sources ship as numbers are ordered categories too (point 3: 164 columns, and the 3 of low
  confidence below), as the right state of the data; that AutoGluon's preprocessing drops the order is a benchmark
  TODO (`BENCHMARK_CHANGES_TODO.md`). Months, weekdays and wind directions are ordered in their usual order (10
  columns; the wrap is not shown).
  heart_disease's `cp` is ordered by how typical the angina is (asymptomatic < non-anginal pain < atypical < typical
  angina), from the clinical logic, not the outcome; for the same reason miami_housing's `structure_quality` (a 1-5
  quality code without labels, doubted for the high prices of the homes rated 3) is ordered by its codes.
  early_learning_predictors' `child_stunted` is ordered.
- Codes shipped as numbers are categories (point 4): early_learning_predictors' 18 answer codes, 5g_energy_consumption
  `weekday_number`, sdss_17 `cam_col`, home_credit_default_stability_1m `max_persontype_1072L`, anes_voting_2026
  `VCF0104` and sberbank's `ID_metro`; brazilian_ecommerce's zip prefixes stay numbers (nearby prefixes are nearby
  places). ieee_fraud_detection's `TransactionID` is dropped: a row number in time order (Spearman 1.0 with
  `TransactionDT`), an identifier (CLEAN-3).
- Placed by meaning: infrared_thermography_temperature's age band 21-30 between 21-25 and 26-30; hotel_booking_demand's
  Undefined meal is SC (the paper: "Undefined/SC - no meal package"); heloc's two delinquency scales ordered by the
  FICO data dictionary, their unknown, all-other and no-record codes missing.
- Labels (Lennart: "we want the right labels in all cases"): credit_g's source is UCI 573 (South German Credit,
  Groemping 2019), every code labelled from its code table, 57 coded values and 10 typos in amount or age corrected, 9
  ordinal scales. immoscout_german_house_prices' `Condition`, `Furnishing_quality`, `Type` and `Heating` carry
  ImmoScout24's own codes: the scrape's English labels are permuted, the missing value swapped with a real level in
  each column; 3,548 of the houses match an April 2020 scrape that keeps the codes, and each label maps to one code
  for 93-100% of its matches. `Furnishing_quality` is then ordered; `Condition` stays unordered (a partial order).
- The orders of low confidence checked again without the label: regensburg_pediatric_appendicitis'
  `Appendix_Wall_Layers` (intact < partially raised < raised, from the German record of the 2021 release; `upset`, 1
  child, missing) and `Perfusion` (by blood flow, no < hypoperfused < present < hyperperfused) ordered, with a note
  that a blank `Perfusion` also means unremarkable in this file; website_phishing's `SFH` ordered, with a note on
  which end is phishy; churn_telco_south_asia's user types, the STEG `reading_remarque` and marketing_campaign's
  `Education` unordered with a note.
- gallstone_disease's `Comorbidity`: the undocumented 2 (1 row) and 3 (2 rows) recoded to 1, as each row lists one
  disease; the rows kept (CLEAN-11). Cloud cover 9 (sky obscured, the cloud amount cannot be estimated) missing in
  ashrae_great_energy_predictor_iii_1m and rain_in_australia (CLEAN-10). amex_non_iid_1m's `D_87` became constant
  with the -1 fix of 2026-10-30 (1 or missing, as in AMEX's data), a warning the entry below missed: accepted with
  its reason.
- 443 ordinal columns in 59 definitions. CLEAN-14 rewritten with the marks; Cases rows for CLEAN-3, 10, 11, 12 and
  14. `dataset check` on the 67 changed definitions: no error, and against main two warnings fewer and none new. Not
  built.

## 2026-10-31 (Tunisian build verified, Myunghwan)

- Built `tunisian_fraud_detection_challenge` as format 2: UUID `01a19475-b104-7ff0-82db-ed3aeb71f3a7`, checksum `v2:84d2d72d5ffe91a80168cd461f4367b63635ee74467d97d96c89e6de9ce57972`, from clean definition commit `4bc27fd6d8b49f8c9c16446bb7e85132ce90943b`.
- Verified saved reload, exact accepted data and four split memberships, and identical checksum from the single traced Train.csv (9,679,520 bytes). A verified raw-input ZIP is retained privately. No new errors or unaccepted warnings; both annual-time warning reasons remain accepted.
- Full tests: 1,326 passed, 177 skipped. The added definition passes Ruff lint and format checks; repository-wide lint/format findings remain in unchanged files. Existing model probes are reusable because data, predictors, target, scorer and splits are identical. Claim remains active until integration; no source publication performed.

## 2026-10-31 (Tunisian dataset accepted, Myunghwan)

- Accepted `tunisian_fraud_detection_challenge` for a later requested build, including its retrospective investigation use and four annual fiscal-cohort tests.
- Accepted the six-timestamp and annual-window encoding warnings with explicit reasons; updated the record to `Temporal (NON-IID)`. Rows, labels, predictors, metric and split memberships are unchanged.
- Closed all dataset review issues and retained their full history privately. The existing reservation remains active until integration. No build or publication performed.

## 2026-10-31 (Tunisian retrospective task clarified, Myunghwan)

- Accepted retrospective investigation as the use of archived annual dossiers; fiscal-cohort tests do not simulate past operational refits. Target, predictors, rows and split membership are unchanged.
- Checked the matched-source test mirror: all non-target training columns are supplied and all retained predictors contain observations. No additional schema exclusion follows. Historical timing remains unverified.
- Closed review issue 1; overall inclusion, annual-time warning reasons and the record's split-field reconciliation remain open.

## 2026-10-31 (Tunisian tax adjustment qualified, Myunghwan)

- Added `tunisian_fraud_detection_challenge` for annual principal tax-adjustment estimation on the supplied log scale with source RMSE. Keep21,295taxpayer-years and103features after identity/redundancy cleaning; test all four eligible cohorts2015–2018.
- Full actual-data probes and independent review support nontrivial cohort signal. Historical feature/label availability and sample selection remain explicit limitations; no causal deployment claim or final scientific acceptance. The review was subsequently settled on 2026-10-31; its full evidence is preserved in the private curation run.
- Two annual-time warnings remain unaccepted. No saved container build, source publication or rule amendment.

## 2026-10-30, ordinal scales typed in order; counts with an open end; proxy missing codes; credit_g relabelled (PR #37)

- Ordinal type: `FeatureTypes(ordinal={col: [levels, lowest first]})` casts a column to an ordered category (a value
  that is no level raises), and `set_missing(df, {col: codes})` sets the codes outside a scale that mean unknown to
  missing. The container already kept the order; the README lists ordinal columns with their levels. An ordinal
  column may also be named among the categorical ones.
- 220 ordinal scales in 39 definitions are ordered categories now, in the order of each source's codebook (often not
  the order of the codes): seven agents read the codebooks for 1,980 candidate columns of 95 datasets.
  anes_voting_2026's 20 likes-dislikes indices and counts are numbers. Codes outside a scale that mean unknown (don't
  know, refused, not asked, undocumented codes) are missing.
  Left unordered, for the curator's review board: 39 columns with a level outside the scale that is a state of its own
  (no basement, not prescribed, no checking account), partial orders, cycles and orders of low confidence. Left as
  they are: 167 ordinal scales shipped as numbers (point 3) and 22 codes shipped as numbers (point 4).
- Counts with an open end ("3 or more", "> 20") are one ordered level, with no indicator column; the dtype probe flags
  them (`open_end`) and unordered scales (`ordinal_like`). CLEAN-14 amended (Lennart); the handling is the AI's
  proposal under review.
- Experiment (unordered categories against the codes in order, an open end with an indicator, and the open level as
  missing with an indicator; LightGBM, a linear model and TabPFN v3.5 on the shipped splits): on 55 datasets the codes
  in order lowered LightGBM's error against unordered categories by 1.56% on average (median 0.12%; 12 datasets better
  beyond two standard errors, 3 worse), most on small clinical tables of grades (eryhemato_squamous_disease 31%,
  audiology_diagnosis 15%, cirrhosis_patient_survival_prediction 11%, mic 7%); a linear model on the bare codes lost
  where a scale is not monotone in the target (mean -1.04%; 11 better, 13 worse). On the 20 datasets with an open end
  the ordered level did best for LightGBM (+0.68%; with an indicator +0.58%; the open level as missing with an indicator
  +0.38%, worse than the ordered level on 11 of 20). TabPFN v3.5 (public weights, on SkyPilot) gains less from the
  order, as it handles unordered categories well: +0.25% on average over the 55 datasets (10 better, 6 worse, most on
  ames_housing, 4.7%), and on the 20 with an open end the ordered level did best again (+0.46%; with an indicator
  +0.37%; missing with an indicator +0.34%, worse than the ordered level on 12 of 20).
- Found along the way: credit_g relabelled by the corrected code table (Groemping 2019, UCI 573; Statlog's german.doc
  is wrong for 8 columns, the codes match one to one); amex_non_iid_1m's -1 in raddar's 55 integer columns and
  clock_protein_toxicity's -1 counts are missing; immoscout_german_house_prices' `Condition` and
  `Furnishing_quality` labels are permuted in the scrape (noted, unordered); ashrae's cloud cover 9 (sky obscured)
  noted as rain_in_australia does; early_learning_predictors cleaned (two spellings of Normal merged, a date, three
  copies dropped, 26 free-text columns as strings; 739 features, its one warning gone).
- `dataset check` on the 43 changed definitions: no new error or warning. Not built.

## 2026-10-30, `early_learning_predictors`: Stata missing codes, 44 counts and amounts numeric, a timer dropped (PR #35)

- `.a` and `.b` are Stata's extended missing values, exported to the CSV as text in 46 columns (2,388 and 29 cells
  after the target filter, only in the 2020-2022 rounds). They occur only where the question was asked (all 40 `.a` of
  the DSD subsidy amount are programmes that said they receive it), while a skipped question is blank, so they are
  unanswered questions; neither the codebook nor the DDI metadata defines them. `_clean` sets them to missing and
  makes the 46 columns numbers (45 survive the cleaning; `count_aftercare` is dropped later), and they leave
  `categorical`: the `count_register_*` and `count_staff_*` counts, the `pri_amount_*`, `pri_expense_*` and
  `pri_fees_*` amounts in rand per month, `pri_capacity`, `pri_dsd_year` and `teacher_duration` (minutes), all
  `numeric` in DataFirst's codebook. The other categorical columns stay: multi-select answers such as `health` and
  `obs_hazard`, free text, 0/1 flags.
- `teacher_duration` is dropped (Lennart): the minutes the teacher's socio-emotional rating form was open, a timer of
  the data collection like the three `duration_elom` timers dropped before, no property of the child or the facility.
  It exists only in 2020-2022 (26% of the children), 39% of its values are 0 (93% in the 2020 round) and 1.4% exceed
  a day, up to 29 days; its Spearman correlation with the score is -0.06, and what signal it has follows the survey
  round, which is dropped as `data_year`. CLEAN-22 Cases row. Without it, one more pair of rows is an exact copy (3)
  and one more feature vector carries two scores (30 rows).
- Notes made to match the code: the assessor's id (`id_enumerator`) is dropped with the other ids, as the code has
  done since the migration, so the curation note no longer says it is kept, `known` no longer lists the assessor and
  `fit_reason` no longer names it as a gap; `changes` names both drops. 742 features.
- Raised by Adrian in issue #36 (on the BeyondArena notebook, whose typing the v2 definition had copied) and found by
  the dtype sweep the same day. CC line in the record, CLEAN-10 Cases row. `dataset check`: 0 errors, the one warning
  it had before (`certificate_register` and `certificate_registration_npo` are copies). Not built.

## 2026-10-30, a dtype probe and one sweep of every definition; `qsar_biodeg`'s fragment counts numeric (PR #35)

- Why `bank_marketing` went unnoticed: CLEAN-14 already said a count stays numeric, but only the `/add-dataset` panel
  (checklist P7, the column auditor) applies it, and most folders came from the BeyondArena notebooks without one. The
  0/1 sweep of 2026-10-21 looked only at columns holding 0 and 1.
- New probe: `dtype_probes.py` (knowledge-data-foundry) on `curation_probes/dtypes.py` (knowledge-curation). Per
  column, it compares the dtype with the values, the name and the source's codebook (read from UCI's and OpenML's APIs
  through the definition's source link) and flags the columns to look at. The meaning decides. CLEAN-14, P7, the column
  auditor and step 5 of `/add-dataset` now run it.
- CLEAN-14 amended (Lennart): an ordinal scale is decided case by case, categorical by default; a column whose meaning
  is unknown is looked up before it is typed.
- `qsar_biodeg`: `N073_chemical_substructure` and `C026_chemical_substructure` are numeric. They are the atom-centred
  fragments N-073 and C-026, which count the atoms of that type (0 to 3 and 0 to 12); the definition had typed them
  categorical while their meaning was unknown. The curation note on "numeric-ordinal" features is replaced. CC line in
  the record, CLEAN-14 Cases row. `dataset check`: 0 errors, 0 warnings. Not built.
- The sweep, once, over the 163 definitions: 489
  flagged columns in 48 datasets, 358 of them only `numeric_levels` (codes, ids). Beyond the two datasets above,
  the findings went to the curator and nothing else changed here: `early_learning_predictors` (45 counts and amounts
  typed categorical, with Stata missing codes `.a` and `.b` among the numbers), counts with open ends typed
  categorical (`mic`'s `INF_ANAM`, `hr_analytics`' `experience`), ordinal scales typed numeric (`gallstone_disease`'s
  HFA, `ljubljana_breast_cancer`'s bin midpoints, `in_vehicle_coupon_recommendation`'s `time`) and codes typed numeric
  (`sberbank_housing_market_forecasting`'s `ID_metro`, `brazilian_ecommerce`'s zip prefixes,
  `ieee_fraud_detection`'s `TransactionID`).

## 2026-10-30, `bank_marketing`: `campaign` and `previous` numeric again (issue #34)

- `campaign` (contacts in this campaign, 1-63) and `previous` (contacts before it, 0-275) are counts, as the UCI
  description gives them, and leave `categorical` in `_feature_types` (CLEAN-14: a count stays numeric). The BeyondArena
  notebook had typed them categorical (48 and 41 levels), and the migration to v2 carried that over; TabArena v0.1 had
  them numeric. Raised by Adrian in issue #34; Lennart's decision is a CC line in the record and a CLEAN-14 Cases row.
- `dataset check`: no new findings; the README now lists both as int64. Not built: the container
  `01a111fc-7c2d-7441-b859-646c9bfbf380` still has them as categories until the next build.

## 2026-10-30 - Verified Lusaka and RF-PCP builds

- `2024_lusaka_mobility_prediction_hackathon`: UUID `01a18ba1-f606-7d63-916c-bd52aa2af8d3`, checksum `v2:d29faf5b7c7e325f96158a7de2b8b8c6e7188219ec8a2fdc09f0819317c1c40f`.
- `protein_model_quality_rf_pcp`: UUID `01a18ba2-013a-7001-a61c-686e78b112d7`, checksum `v2:9c815361646dd91564cc761b59da41b5dd13244b9911968281ce056688cc1d7a`.

Both format-2 exports verify on reload and reproduce from three traced raw CSV inputs with zero bundle errors or warnings. Build provenance is clean source commit `ea35638cb7c9dc88ff6b7f6f6316594207a68393`. Every accepted row, data type, target, feature and fold exactly matches the prior accepted build; Lusaka retains its checksum and RF-PCP changes only curation prose. All twelve earlier dataset builds are unchanged. The two definitions pass lint and formatting; record vocabularies and pointers validate. The full test suite passes (1,361 passed, 180 skipped; eight library warnings). Raw inputs, containers and the verified backup remain outside Git.

## 2026-10-29 - Lusaka and RF-PCP accepted tasks

Add the accepted Lusaka trip-duration regression (112,739 rides, nine predictors, three temporal test windows with a one-day gap) and historical RF-PCP GDT_TS regression (95,094 rows, six predictors, 445 canonical proteins and nine group-disjoint folds). Preserve their accepted approximations, source/calendar and descriptor uncertainties. RF-PCP uses a required source-backed identity map; only one target is selected from its related outcomes.

Every change to this folder gets an entry here, newest first: edited definitions or helper files, added or removed
datasets, and re-runs that produce a new container (give the new UUID). Say what changed and why, and link the
record, audit or PR that motivated it.

## 2026-10-29 — Publication privacy and metadata refresh

- Remove personal workspace/session identifiers and internal execution references from curation records; preserve the attributed scientific decisions and evidence.
- Regenerate three format-2 containers after descriptive metadata edits. Each saved container verifies and reproduces from one traced input. Every row, target, scoring semantics and all nine folds exactly match its predecessor; no model refits or scientific changes.
- `ai4d_lab_tanzania_tourism_classification_challenge`: new UUID `01a18ad4-f6a0-759d-a526-da34a2568066`, checksum `v2:2c65c3a0286292fd2d29ca555c06a81da04ff699c35acff9f92ee45578bf9731`.
- `bemtpl97`: new UUID `01a18ad7-0bb6-7938-bc7e-98a4b50a8804`, checksum `v2:c453db381a0392e96b56e809e924cb0be3d0c3f4cf1087235d06d69a97aab978`.
- `cps88wages`: new UUID `01a18ad7-7905-7c46-8544-db56a44113a9`, checksum `v2:b1a5d7407a208f9a3f1e3e51f0d0e6b72591916480a829fbd95b9de81d6f480e`.
- Zero build errors or open warnings. Prior versions and raw inputs are preserved outside Git. Combined validation: 1,357 tests pass, 178 skipped; the 18 localhost tests pass on recheck with socket access.

## 2026-10-29 — Sendy build after curator shipment approval

- Built only `sendy_logistics_challenge`: 21,199 rows, 13 inputs, repeated random 3 x 3 folds, RMSE in seconds.
  New format-2 UUID: `01a18a16-1f77-7fc2-b293-c8d8ca2eeefc`; clean source commit `b58e9ac9185941edb42d19f681fe534aad8ec734`.
- Zero build crashes, errors or warnings. Reload/checksum verification passed; rebuilding from the single traced
  `Train.csv` (4,094,263 bytes) produced the identical checksum. A manifest-backed raw-input ZIP remains local.
- Built rows and all nine folds exactly match the reviewed definition. The five-fold task probes reproduce the
  accepted scores (LightGBM RMSE 1531.575 seconds versus dummy 1808.663), with no flags or new decisions.
- Full tests: 1,326 passed, 177 skipped, six existing library warnings; all 174 definitions import. Joined the existing
  CLEAN-11 heading across its line wrap so the recorded Sendy exception validates; rule wording is unchanged.
- Updated the generated dataset README and collection table. No previous Sendy container was superseded or deleted.
  Raw data and containers remain outside Git; ownership/WIP is retained until integration.

## 2026-10-29 — Sendy scaffold, incomplete

Source-based scaffold after Myunghwan screening approval. Original files, cleaning, split, checks, probes and add-stage panel remain pending. Verified static rider attributes may be joined; undated changing rider summaries are excluded. No build or readiness claim.

## 2026-10-29 — Sendy actual-data qualification

Qualified original files and implemented 21,201 rows/19 inputs. Original RMSE, proposed random folds forced by missing dates, no undated rider-table summaries. Completed checks, leakage/task/hidden-group probes, targeted sensitivity and independent scientific panel. Three choices remain for the curator: recorded-label proxy, source distance, and split limitation. No build or dataset commit.

## 2026-10-29 — Sendy placement-time task recheck

Qualified placement-to-arrival seconds with 13 placement-time inputs; excluded later events and rider identity. Recomputed native checks/probes and fixed-fold metric/tail diagnostics, with focused independent audits. All source rows remain. Recorded-label uncertainty, provisional distance, random same-release evaluation and metric choice remain open; no build or commit. Prior pickup definition/evidence preserved locally.

## 2026-10-29 — Sendy approved eligibility filters

Applied Myunghwan-approved total duration >24 hours and straight-line average speed >100 km/h exclusions. Two duration rows removed, zero additional speed rows; retain 21,199 rows. Source data and previous evidence preserved. Outcome-conditioned scope disclosed. Fresh checks/probes and focused independent review completed; distance retained following consistency review. All four add-stage choices are settled; ready for final review-added judgment after final consistency verification. No curator ship/build/commit.

## 2026-10-29 — Sendy final curator acceptance

Myunghwan: "yes, ship" after review-added-datasets. Accepted the 21,199-row, 13-predictor placement-to-arrival task, approved filters, retained distance, random same-release split and RMSE. No open issues remain. Public claim retained until integration; no build or commit performed.

## 2026-10-29: Chicago approximate injury-task investigation

- Integrate the accepted and verified Chicago dataset into PR #33 alongside its existing ten datasets, preserving their source and build records.
- Built `chicago_traffic_crashes_1m` on 2026-10-29 as format 2, UUID `01a18a0b-6aa8-726f-a33a-75044860edbf`: 1,097,209 rows, 21 predictors, nine quarterly tests. Native saved-container verification and checksum reload passed; reproduction from the traced input set matches the accepted checksum. Zero errors or unaccepted warnings, one accepted physical-MISSING warning and two informational findings. Frozen raw input backup and manifest retained locally; no data/split drift or new task-probe sweep. Build made from the existing uncommitted working tree; no commit, push or publication performed.
- Accepted `chicago_traffic_crashes_1m` for shipping (2026-10-29, Myunghwan): keep posted speed as implemented; all review issues resolved, with accepted approximations and the physical-MISSING warning preserved. Archived the resolved review and removed it from the open queue. Data and splits unchanged; ready for a separately requested build and repository integration.
- Applied Myunghwan's 2026-10-29 review answers for `chicago_traffic_crashes_1m`: accepted final-snapshot injury labels and closer-to-fact scene framing; accepted the physical-device-MISSING warning. Recorded the dataset-specific SPLIT-10 exception without changing the rule. Speed discussion and final inclusion remain open; data, features and splits are unchanged. No build or commit.
- Revised `chicago_traffic_crashes_1m` on 2026-10-29: restored five physical-condition fields by Myunghwan direction with measured availability risk and explicit LEAK-10/38 disagreement. Affected checks/probes and focused independent review completed for the 21-input recipe. One source-semantic warning is proposed for acceptance; final inclusion and build remain undecided.
- Prepared `chicago_traffic_crashes_1m` for review of the curator-authorized approximate five-class injury task: 16 scene/context inputs, hourly event time, notification-eligible quarterly training, original-source copy removal and log loss. Five condition fields are withheld for conditional recording concerns; outcome/report/investigation fields remain excluded. Native checks and independent panel evidence support review; final surrogate decisions remain open. No container build, warning acceptance, source commit or publication.

Every change to this folder gets an entry here, newest first: edited definitions or helper files, added or removed
datasets, and re-runs that produce a new container (give the new UUID). Say what changed and why, and link the
record, audit or PR that motivated it.

## 2026-10-28 (ten accepted datasets built and verified)

- Built only the ten datasets listed in the source-integration entry below, from clean source `6d189a922994ddb0221c8249d07552d4df8af88b`. All ten format-2 builds succeeded: zero crashes, errors, open warnings or new warnings against the committed reports. Accepted warning explanations remain in the definitions and reports.
- Every full-build checksum matches its accepted pre-build report exactly, preserving rows, predictors, targets, metrics and splits. Every saved container reloads with a verified checksum. All ten check-only reproductions from the traced-input warehouse match their full builds.
- Traced 15 raw input files (1,303,769,410 bytes). Created the local backup `tabarena-v0pt2-ten-raw-inputs-2026-10-28.zip` (574,316,168 bytes; SHA-256 `065b244b8ab96ec462f3191f35b95bc9ad8bf7b4371ccc1bd22fa7e9b8f80a9c`), with a per-file manifest and verified archive CRCs. Raw inputs, containers and the backup are excluded from Git.
- No rows or splits changed from the accepted qualified versions. Reused their dated task/group/leak qualification decisions; no new task-probe sweep or model fits were needed. No superseded container existed in this fresh build warehouse, and none was deleted.
- The integration suite passes (1,326 tests passed, 176 skipped). Record vocabulary and dataset pointers validate. Existing upstream lint/format debt remains unchanged; no new findings were introduced. The initial suite caught stale derived review flags in eight imported records; recomputing them from the current record contents and vocabulary resolved that failure. There are no build-raised open items.

## 2026-10-28 (ten accepted datasets prepared for build)

- Integrate Myunghwan's ten final ship decisions, preserving the accepted definitions, rows, predictors, targets, metrics and split protocols:
  - [bemtpl97](bemtpl97/).
  - [eucalyptus](eucalyptus/).
  - [ai4d_lab_tanzania_tourism_classification_challenge](ai4d_lab_tanzania_tourism_classification_challenge/).
  - [cps88wages](cps88wages/).
  - [open_soil_spectral_library](open_soil_spectral_library/).
  - [airqo_low_cost_air_quality_monitor_calibration_challenge](airqo_low_cost_air_quality_monitor_calibration_challenge/).
  - [lt_vehicle_loan_default_prediction](lt_vehicle_loan_default_prediction/).
  - [predictive_insights_youth_income_prediction_challenge](predictive_insights_youth_income_prediction_challenge/).
  - [medical_facility_operational_data](medical_facility_operational_data/).
  - [dataset_from_uncertainty_guided_model_selection_for_tabular_foundation_models_in_biomolecule_efficacy_prediction](dataset_from_uncertainty_guided_model_selection_for_tabular_foundation_models_in_biomolecule_efficacy_prediction/).
- Combine source Poisson-deviance support and valid-domain computability checks with the context-selected absolute log1p error and portable scoring examples/tests. Preserve upstream changes.
- Build/reload/traced-input reproducibility results follow in a separate entry after execution. No raw data or containers enter Git.

## 2026-10-27, `heart_disease`: the curator's marks; the paper read in full (PR #20)

- Lennart's marks on `heart_disease/REVIEW.md`, all applied; no mark needed a consistency prompt, and the file is
  removed with nothing left open:
  - The fit stays `approximate`. The referral for angiography is now the setting of the use case, the check before a
    scheduled angiogram, and no longer the gap. The gap is Cleveland's testing by study protocol and two inputs that are
    no longer used: CT has replaced the thallium-201 scan and calcium seen on fluoroscopy. It is a USE-8 Cases row.
  - The split by hospital stays. It is a "Few groups (factor)" row next to covertype in splits.md.
  - The merge is confirmed. The PROV-6 Cases row names the three retired hospital datasets and `heart_statlog`. The
    skill files' cases now point to `heart_disease`: SEL-2 and SEL-14, the `Selection Bias` no-marker case, MET-6,
    CLEAN-11 and the `no_spread` example. The metrics.md row is `applied`. The sibling records that named the retired
    datasets point to `heart_disease`.
  - No amendment for `unstable` on grouped tasks: a TP-1 Cases row keeps `heart_disease`, to be re-checked with tuned
    results after the build.
  - The `roc_auc` fallback stays as declared.
- The paper (Detrano et al. 1989, Am J Cardiol 64:304-310) was shared and read in full. The definition now cites its
  pages:
  - its model used the 13 variables of the UCI files, fitted for every clinically relevant set of tests (p. 305);
  - Cleveland ran the three tests by protocol and read them after the angiogram, without knowing its result (p. 305);
  - the other hospitals did the thallium scan for a minority and list no fluoroscopy (p. 306), so `ca` and `thal` are
    missing by the hospitals' practice, not by the release;
  - every test came within 6 weeks before the angiogram (p. 306), so the 30 exercise tests dated after it are likely
    date errors;
  - reliability is calibration in the large and by quintiles (p. 306), and accuracy was scored over the thresholds 0.2
    to 0.8 (p. 307).
- The Swiss file kept 8 of about 27 patients without disease (the paper's Table I gives 81% diseased), not 8 of 23.
- `dataset check`: 0 errors, 0 warnings (4 accepted). Not built.

## 2026-10-27, `heart_disease`: review panel on the merge (PR #20)

- The full `/add-dataset` review panel ran on the merged definition (claim, column and split auditors, domain
  practitioner, blind reviewer, precedent checker, advocate and critic, mediator): ship after changes. Its questions for
  the curator went into `heart_disease/REVIEW.md`, settled and removed the same day (entry above).
- Applied in `heart_disease/dataset.py`:
  - One Long Beach patient entered twice is dropped. In the raw file the two equal rows share the exercise and
    angiogram dates and all ten vessel readings, which no other Long Beach pair does. The equal Hungarian pair is two
    patients (exams in March and May 1986) and stays. The dataset now has 796 rows.
  - The codes of `sex`, `cp`, `restecg`, `slope` and `thal` get their UCI labels, and the target is Yes/No
    (CLEAN-12).
  - The use case is now the check before a scheduled angiogram, since every patient had already been referred.
  - The 30 exercise tests dated after the angiogram (11 in Cleveland, 13 in Hungary, 6 in Long Beach) are named and
    kept (LEAK-11).
  - The claims about Detrano et al. (1989) are marked as read from the abstract only. The claim that the data
    reproduces the paper's finding is corrected: the paper's Cleveland model overpredicted disease in both Budapest and
    Long Beach, while our models overpredict in Budapest but underpredict in Long Beach.
  - The metric reason names the 0.5 threshold of `heart-disease.names`, UCI's test prices and Statlog's cost matrix,
    each with why it is not used.
  - The numbers are updated.
- With the labels, the task probe first gave a different linear ROC AUC (0.865 / 0.893 / 0.730 instead of 0.877 /
  0.902 / 0.738). The probe filled a missing category with the median of its codes, so the order of the levels changed
  the score. The probes now give a missing category its own code (next entry); labels and codes then score the same,
  0.880 / 0.898 / 0.732.
- Not built; the definition's checksum changes.

## 2026-10-27, fallback metric wording in every README; probes give a missing category its own code (PR #20)

- The READMEs said "the source defines no metric" for every fallback metric. That contradicts a fallback whose source
  defines a metric the task would not use (MET-5, MET-6, MET-9). An example is `heart_disease`, whose source scores the
  percent correctly classified at a 0.5 default threshold. The generator (`src/data_foundry/v2/report.py`) now writes
  "the source defines no metric the task would use in practice", as metrics.md defines the fallback. The line is
  updated in the 82 READMEs that have it; nothing else in them changes, and no checksum changes.
- The probes' shared model inputs (`curation_probes/text.py`, `groups.py`; the task, group and hidden-group probes)
  filled a missing category with the median of its codes. A missing value then counted as whichever level sat in the
  middle of the order, and relabelling the levels moved the scores (`heart_disease`: linear ROC AUC 0.877 / 0.902 /
  0.738 with the UCI codes, 0.865 / 0.893 / 0.730 with labels). A missing category is now one more code after the
  levels: 0.880 / 0.898 / 0.732 either way. Probe numbers cited in other definitions came from the old encoding; the
  difference shows only where a categorical column has missing values.
- Record `heart_disease_switzerland` (no folder): `Trivial` removed after the TP-4 test, which the marker never had
  (the best single feature reaches ROC AUC 0.677 against 0.705 to 0.708 for the methods). The year is set to 1988, as
  its siblings have it. The record stays `No`, `Too Small`.

## 2026-10-27, `Anonymized` data tag goes with the new marker (PR #17)

- The new `Anonymized` decision marker (knowledge-curation `selection.md`, "Anonymized data") goes with the
  definition's `Anonymized` data tag, and every folder now has both or neither: 22 folders. The PR marked 17 of them
  (the 18th record, `lgg_low_grade_glioma`, is retired); `ieee_fraud_detection`, `kdd_cup_09_appetency` and
  `numerai28_6` had the tag, and their records now carry the marker too.
- `data_tags = ("Anonymized",)` added where the source hid what the features are: `credit_approval` (Quinlan replaced
  all attribute names and values by symbols, Andrej), `bioresponse` (descriptors D1 to D1776 with hidden names) and
  `hiva_agnostic` (the agnostic track's unnamed structure descriptors). The regime tag `IID` is unchanged.
- No marker and no tag for documented columns whose category values are codes: `home_credit_default_stability_1m`
  (Kaggle masked district, employer, contract status and the like, and describes every column) and
  `amazon_employee_access` (role and department ids). The home credit `known` field said "the categories are anonymized
  codes" and now names the masked ones; the other categories are readable.
- Not rebuilt: all four builds were already stale, and their READMEs are regenerated with `dataset check`.

## 2026-10-27, Selection Bias named in the fit_reason (PR #16)

- The new `Selection Bias` marker (knowledge-curation `selection.md`, "Selection bias") asks the definition's
  `fit_reason` to name the gap. Five definitions did not yet, and now do, with the numbers checked on the curated
  rows: `eryhemato_squamous_disease` (67 of 72 lichen planus patients have mouth lesions and no other patient does,
  against 19% to 63% in clinic series), `ljubljana_primary_tumor` (patients whose primary was found; neck nodes in all
  20 head and neck patients), `superconductivity` (only superconductors), `in_vehicle_coupon_recommendation`
  (Mechanical Turk volunteers) and `infrared_thermography_temperature` (one university clinic, 87% aged 18 to 25).
  The evidence is in each record.
- USE-8 amended (Lennart): a selection bias is judged against the real-world setting of the use case, direct when the
  setting has the same bias and approximate when it does not; the marker stays either way. `eryhemato_squamous_disease`,
  `ljubljana_primary_tumor` and `superconductivity` move from `fit="direct"` to `"approximate"` (a dermatologist's
  lichen planus patients, metastases of unknown origin and a screen of mostly non-superconductors do not share the
  selection); `infrared_thermography_temperature` stays direct, as its university clinic sees mostly students.
  `gallstone_disease` stays direct with the marker, as Andrej marked it (Lennart): how its patients were chosen is not
  stated.
- No container changes: the task summary is not stored in the container. The regenerated READMEs of the first four
  also show the checksum the current code gives (their builds were already stale; the checksum is the same with the
  old text), and the infrared README no longer lists the `REVIEW.md` that was deleted on 2026-10-21.

## 2026-10-26, `drug_induced_autoimmunity_prediction`: the SMILES stays in the data (PR #15)

- `drug_induced_autoimmunity_prediction`: `SMILES` is kept as a string feature instead of being dropped (177
  features instead of 176; 587 rows and the scaffold groups unchanged). The source's descriptors lose structure a
  model can use: next to them, MACCS keys computed from the SMILES lift the scaffold-grouped ROC AUC of TabPFN 3.5
  from 0.803 to 0.826 and of a random forest from 0.770 to 0.795, so we ship the
  string rather than one chosen fingerprint. This overrides, for this dataset only, the 2026-10-14 rule of dropping
  the SMILES in every SMILES dataset.
- `drug_induced_autoimmunity_prediction`: `dataset_identifier_column` accepted (one SMILES per row): the structure
  is the input of the task, not a row id, as for `phiusil_phishing`. The stereoisomer de-duplication still compares
  the descriptors only, so the same 9 pairs are found. Follows Andrej's decision in the record
  [`curation/records/drug_induced_autoimmunity_prediction.md`](../../../curation/records/drug_induced_autoimmunity_prediction.md).
  `dataset check` clean. Not built.

## 2026-10-26, the cross-dataset REVIEW.md retired; README trimmed

- `REVIEW.md` (the working copy's cross-dataset items, 61, of which 58 resolved and kept only because the review page
  stored its marks by position) is deleted. Every decision in it, with its reason and the deciding numbers, now lives
  where it belongs: the rules and Cases tables of the knowledge files (CLEAN-2, LEAK-19, LEAK-31, LEAK-38, PROV-3,
  SEL-7, SPLIT-9/10/12/14/29, TP-4, TP-10, USE-5, USE-8, MET-4 and others; `definitions.md` for the v0.2 datetime
  encoding and the domain of molecule datasets; `checks_and_probes.md` for the task probe's row cap), dated CC and
  Assessment lines in 18 records, and `BENCHMARK_CHANGES_TODO.md` (a guard for correlation metrics on a constant
  prediction; the LightGBM default on force_2020, left for later). Stale lines in the knowledge files that the file
  had superseded were corrected (credit_card_customers, stroke_prediction and water_quality_and_potability, all
  decided; credit_g's and aps_failure's metric rows, decided on 2026-10-21).
- Still open, now in the knowledge files as rows of kind `proposed`: the amendment of SPLIT-10 for a delay shorter
  than the time column's resolution (ames_housing and perth_house_prices are its two exceptions; due at the third),
  and the fit label of qsar_fish_toxicity and qsar_aquatic_toxicity (USE-8).
- `thyroid_discordant`: `fit_reason` no longer says the curators found the task close to trivial (refuted under TP-4
  on 2026-10-21; `Trivial` removed on 2026-10-22).
- `alfa_battle_2_0_task_2`: its notes say the gap is 0 (Lennart, 2026-10-26) instead of pointing to a settled issue.
- `README.md`: the dataset table and the state of the last rebuild are removed (Lennart); each folder's `README.md`
  keeps its build record.

## 2026-10-26, last round (SPLIT-31 amended: molecules group on the scaffold)

- SPLIT-31 amended (Lennart): a molecule dataset whose rows carry exact structures groups on the Bemis-Murcko scaffold;
  a molecule without a ring, or of a scaffold that holds more than a tenth of the molecules (the bare benzene ring),
  is a group of its own. New helper `scaffold_groups` in `data_foundry.v2.chemistry` (with tests); the module also
  records why Mordred's descriptors are not used (measured on qsar_bioconcentration: -0.013 to -0.020 macro ROC AUC),
  to revisit for all SMILES datasets at once.
- `qsar_bioconcentration`: scaffold groups in place of IID (ring-less 104 and bare benzene 262 alone); fit `direct`;
  RDKit's descriptors and the logKOW only (no Mordred). The task probes now flag `unstable` (random forest macro ROC
  AUC 0.673, log-loss skill +0.068, beating the class shares on 77% of the splits). No open issue left.
- `qsar_oral_toxicity` reopened under the amendment: scaffold groups in place of IID (ring-less 2,577 and bare benzene
  1,969 alone); close training analogs of the test chemicals fall from 24.7% to 16.3%, against 11.0% for untested
  chemicals, so the fit stays approximate. Random forest ROC AUC 0.864 (probe), no flag.
- The records of the three molecule datasets (drug_induced_autoimmunity_prediction too, grouped since 2026-10-19) now
  read `Grouped (NON-IID)`.
- Shipped (`DF: Yes`, claims released): fraud_detection_in_electricity_and_gas_consumption, diabetes_3, rosbank1,
  pkdd_15_taxi_trip_time_prediction_ii, differentiated_thyroid_cancer_recurrence, qsar_bioconcentration and
  qsar_oral_toxicity. No folder of the working copy has an open issue left.
- Claims released and `DF: Yes` for the three datasets shipped on 2026-10-22 whose claims were still held:
  melbourne_housing_market, nyc_taxi_trip_duration and g_research_crypto_forecasting.
- Shipped (`DF: Yes`, claims released; Lennart, 2026-10-26), all issues settled on 2026-10-21/22 (house_sales on
  2026-10-26): distribution_transformers_at_cauca_department, expresso_churn_prediction,
  force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition, framingham_heart_study_fhs,
  house_sales, huntprohibited, mobile_churn, mortgage, open_university_learning_analytics_dataset and sarcoma.

## 2026-10-26, late night (african_credit shipped; rosbank1 time features; nyc and pkdd 100 m; thyroid keeps Hx Radiothreapy)

Lennart's next marks on the review page. Nothing was built.

- `african_credit_scoring_challenge`: shipped (`DF: Yes`, claim released) with `earlier_loans`.
- `rosbank1`: issue 5, option (c): the 1st place's time block (Khrylchenko 2018: span, spread, position and gaps of
  the active days, overall, per category and per direction of money, the last month, days per month), rewritten in
  `time_features`, joins the CoLES aggregates (CLEAN-19 Cases row). Untuned LightGBM on the three windows 0.857 to
  0.896; the task probes' `no_spread` flag is gone. Three columns that copy others in this data are dropped. No open
  issue left.
- `nyc_taxi_trip_duration_1m` reopened (from pkdd's issue 2, option (c)) and `pkdd_15_taxi_trip_time_prediction_ii_1m`:
  trips whose end lies within 100 m of their start are dropped in both (USE-7 Cases row); pkdd's time cut falls from
  60 to 30 s. nyc's frame: 1,165,967 rows (1,166,477); pkdd: 1,636,276 trips after the filters (1,655,893). No open
  issue left for pkdd.
- `differentiated_thyroid_cancer_recurrence`: `Hx Radiothreapy` is kept as an input (the paper dates it before
  diagnosis), the 34 high-risk or M1 patients stay (the paper's cohort), the notes quote the paper. No open issue
  left.
- `qsar_bioconcentration`: the authors' 9 Dragon descriptors are dropped (LEAK-31 case; RDKit's descriptors and the
  logKOW carry the signal, the 9 add 0.002); the class stays the target. Open on the page: Mordred's descriptors
  (measured: they lower the scores by 0.013-0.020) and the scaffold split against qsar_oral_toxicity's IID.

## 2026-10-26, night (african_credit earlier_loans; rosbank1 in rubles; qsar_bioconcentration logKOW)

Lennart's night marks of 2026-10-26 on the Open Datasets Review page; records carry them as `CC (2026-10-26, Lennart)`
lines. Nothing was built.

- `african_credit_scoring_challenge`: adds `earlier_loans`, the customer's loans in the release disbursed on an
  earlier day (Train.csv and the Kenyan rows of Test.csv, any product, no label read; CLEAN-19, issue 8 (a)). ROC AUC
  over the six windows: the count alone 0.724, tuned LightGBM 0.698 (before 0.633), TabPFN v3.5 0.724; the task
  probes' `unstable` flag is gone. Model checks run TabPFN v3.5 from now on (Lennart).
- `rosbank1`: `amount` is converted to rubles at the Bank of Russia's official rate in force on the transaction's day
  (issue 7 (c), CLEAN-21; 30 rate series pinned by checksum); the 1,466 transactions in 27 currencies the Bank did not
  quote then keep their counts and leave the amount statistics, and `std_amount_trx_CASH_ADV`, now constant, is
  dropped. Churn only (issue 1) and the temporal split (issue 8) settled. Issue 5: the 1st-place solution of the 2018
  competition is published; CoLES plus its time features scores 0.893-0.900 against CoLES's 0.855 (untuned LightGBM),
  a choice left to the curator.
- `qsar_bioconcentration`: adds `logKOW` and `logKOW_type` from the authors' 2015 table (Chemosphere SI; issue 8 (a),
  USE-6), 774 of 776 chemicals. The record's stale `Free Text (Short)` tag is removed.
- `fraud_detection_in_electricity_and_gas_consumption_1m`: issues 1, 2, 4 and 8 confirmed as implemented, the invoice
  rows an exception to CLEAN-19 (next to amex_non_iid, now on record too); year 2019; tagged `Revisit later` (new tag)
  for the 2013 cut, to reopen if STEG publishes dated inspections. No open issue left.
- `diabetes_3`: the record's source links are the paper's DOI and the authors' file, the `Trivial` marker removed.
  No open issue left. `differentiated_thyroid_cancer_recurrence`: `Trivial` removed; the paper (the curator's PDF)
  answers issues 2 and 6 on the page.
- `pkdd_15_taxi_trip_time_prediction_ii_1m`: the 100 m cut is written but not applied; the page asks how it differs
  from nyc_taxi_trip_duration's identical-point rule first.
- Knowledge: CLEAN-19 Cases rows for african_credit (applied), fraud_detection and amex_non_iid (exceptions); a CLEAN-21
  row for rosbank1 (applied).

## 2026-10-26, evening (LEAK-10 amended; aeolus_1m, lgd, stroke, credit_card_customers, digicow out; numerai all features)

Lennart's evening marks of 2026-10-26 on the Open Datasets Review page; records carry them as
`CC (2026-10-26, Lennart)` lines. Nothing was built.

- LEAK-10 amended (and LEAK-6 narrowed for one case), each clause a case-by-case judgment of the curator: a window sum
  stays when the data shows it does not move with the outcome given the covariates known at the prediction point
  (account_debt_south_africa's billing totals); values read at a later pull are blanked where their late cells can be
  located, and stay with a note only when they cannot be located and the traceable part shows no gain
  (onlinenewspopularity). Both datasets have no open issue left.
- Out of the working copy (folders removed): `aeolus_1m` (replaced by `aeolus_rebuilt_1m`), `lgd` (`Not
  Representative`), `stroke_prediction` (`No Good Target / Scientific Discovery`, `Data Quality Issue`),
  `credit_card_customers` (`AHDS`, `Missing source information`: calibrated marks of constructed data, a PROV-3 Cases
  row) and `digicow_farmer_training_adoption_challenge` (`Data Quality Issue`, `Too Small`).
- New records, not screened: `numerai_classic_v6` (Numerai Classic v6.0, released 2026-10-16) and
  `freddie_mac_single_family_lgd` (a real loss-given-default source to replace lgd).
- `numerai_v5_2_1m`: Numerai's `all` features without the 372 Faith features (2,376, exactly v5.0's `all`; LEAK-31,
  CLEAN-22); the download notes say Numerai retired the v5 downloads and that no community mirror matches our files.
- `numerai28_6` keeps log loss; `aeolus_rebuilt_1m` keeps its choices, remarks the model-filled weather and declares
  ROC AUC as the fallback (MET-5); `pkdd_15_taxi_trip_time_prediction_ii_1m` takes the app-booking framing (issue 1).
  numerai28_6, aeolus_rebuilt, numerai_v5_2, account_debt_south_africa and onlinenewspopularity have no open issue left.
- Answers on the review page: pkdd's distance cut (issue 2), rosbank1's split (issue 8).
- `zillow_prize`: the prediction point confirmed by Zillow's FAQ (discussion 33899); `buildingqualitytypeid` mapped onto
  the 2016 scale as an exception to CLEAN-21 (confirmed on all 1.94M parcels by a crosstab in discussion 40453) and made
  categorical; the census tract-and-block columns replaced by one categorical `census_tract` (3,030 tracts). No open
  issue left.
- Ship (Lennart, 2026-10-26; `DF: Yes`, claims released, not built yet): numerai28_6, numerai_v5_2_1m,
  account_debt_south_africa, onlinenewspopularity, zillow_prize, aeolus_rebuilt_1m.
- `african_credit_scoring_challenge` issue 8 answered: tuned CatBoost reaches ROC AUC 0.65 and TabPFN v2 0.59 on the
  Type_1 windows; the count of a customer's earlier loans alone reaches 0.72; the temporal split stays.

## 2026-10-26, later (aeolus rebuilt from BTS and Meteostat; six datasets out; credit cut to one product)

Lennart's later marks of 2026-10-26 on the Open Datasets Review page; records carry them as `CC (2026-10-26, Lennart)`
lines. Nothing was rebuilt as a container.

- New folder `aeolus_rebuilt_1m` (record `aeolus_rebuilt`), at Lennart's ask: the Aeolus task rebuilt from the BTS
  on-time table and Meteostat's hourly weather, joined in UTC at the full hour before the scheduled departure, with
  March 2024, BTS coordinates and the aircraft's previous flight. Steps 0-6 of /add-dataset; its REVIEW.md holds six
  issues; the review panel has not run.
- `aeolus_1m`: the weather read after the scheduled departure is masked (each airport's time zone from its
  coordinates); the record's domain is updated. Its issue 8 recommends retiring it once the rebuild is accepted.
- Out of the working copy (folders removed): `glioma_grading_clinical_and_mutation_features` (no use case, `No Good
  Target / Scientific Discovery`), `corporate_credit_rating_cat_data_set_ratings_raitings` (`Missing source
  information`, `Not Representative`), `phiusil_phishing` (`Data Quality Issue`).
- Records without a folder set to `No`: farm_to_feed_shopping_basket_recommendation_challenge (RecSys),
  hepatitis_c_egypt (`AHDS`, `Data Quality Issue`, tagged `Search for better data`, a new tag),
  high_storage_system_data_for_energy_optimization (`AHDS`), and as `Duplicate` of aeolus: airlines,
  airlines_depdelay_10m and pnwflights14 (the same BTS on-time table). myocardial_infarction_complications is renamed
  `mic_duplicate` (`No` + `Duplicate` of mic).
- `african_credit_scoring_challenge`: only the main product (Type_1, 52,826 rows) with six windows of 2022, and ROC AUC
  instead of Zindi's F1 (MET-4's overrule clause). Its new issue 8 asks whether to ship it: the task probes score it
  near chance (random forest 0.594).
- `alfa_battle_2_0_task_2` and `perth_house_prices` ship (`DF: Yes`, claims released). perth: a `UNIT` flag, nine
  one-month windows every third month back from December 2020, no gap (the second exception to SPLIT-10 of its kind).
  alfa: a SPLIT-9 Cases row for the repeat-client filter.
- `account_debt_south_africa` (the electricity note), `onlinenewspopularity` (the paper's > 1,400, markers kept),
  `numerai28_6` (year 2016) and `stroke_prediction` (year and source links): record and note changes; their open
  issues hold answers and consistency checks.
- Rules: TP-10 leg 2 (the target's last observation, amended earlier today) and CLEAN-19 cases; new Cases rows for
  USE-1 (glioma), MET-4 (african_credit, an overrule), SPLIT-9 (alfa), SPLIT-10 and SPLIT-20 (perth), CLEAN-12 (perth's
  `UNIT`). The working copy's REVIEW.md resolves glioma's two items.

## 2026-10-26 (the curator's marks: nba retired, house_prices_nominal copied forward as ames_housing, rain neighbours)

Lennart's marks of 2026-10-26 on the Open Datasets Review page, in two rounds; records carry them as
`CC (2026-10-26, Lennart)` lines. Nothing was rebuilt.

- `nba_players_2016_2019` is retired: `No` with `No Good Target / Scientific Discovery` and `Not Representative`
  (no actor, moment or decision fits; the score ranks the whole ballot). The folder is removed; its claim released.
- `house_prices_nominal` is copied forward as the new record and folder `ames_housing` (De Cock's full Ames file);
  `house_prices_nominal`, the Kaggle competition's 1,460-row half (OpenML 42165), keeps its name as its `Duplicate`.
  In `ames_housing`:
  - the 82 sales between family members, allocations and adjoining-land purchases are dropped (USE-5): 2,837 sales;
  - the text codes of 43 categorical columns become the labels of DataDocumentation.txt (CLEAN-12);
  - no gap between training and test windows, an exception to SPLIT-10 (a Cases row in `splits.md`; this file's
    `REVIEW.md` proposes amending SPLIT-10);
  - the record's `Trivial` marker is removed.
  - `perth_house_prices` and `melbourne_housing_market` now cite `ames_housing` (notes only).
- `house_sales` drops its 85 related-party sales (warning 51), as `ames_housing` drops its family sales: 20,499
  sales. This reopens option (c) of its issue 8 (2026-10-22).
- `2_month_survival_rate_prediction`:
  - adlp, edu and income are dropped (they come from the interview of days 2-7 and their gaps follow early deaths;
    this replaces CC 2026-10-12): 22 features;
  - pafi above 713 is set missing (9 patients);
  - the year is 2003;
  - the use case is SUPPORT's objective estimate set beside the physician's (Knaus et al. 1995), so the physicians'
    estimates and DNR orders are not inputs (a USE-6 Cases row).
- `rain_in_australia`:
  - 26 contiguous 14-day test windows over the last year instead of 9 spaced six weeks apart (16,457 test rows);
  - each row also reads the other locations' 9 am rain, pressure and humidity of the same day where their 9 am comes
    no later than its own (143 columns; CLEAN-19 amended);
  - Rainfall and RainToday stay (TP-10 leg 2 amended: the last observation of the target may stay when it is known
    at the prediction point);
  - rattle's file stays without a patch of the 2016-17 gap; the record's year is 2026.
- `african_credit_scoring_challenge`: the drop of the rows whose lender funds less than 0.5 is confirmed. Open: Type_1
  loans only (issue 1), ROC AUC over Zindi's F1 (issue 6, a consistency check against CC 2026-10-21), Zindi's
  country test (issue 7).
- `glioma_grading_clinical_and_mutation_features`: new issue 6 answers the verdict note; the AI recommends `No`.
- The vocabulary's `No Good Target  / Scientific Discovery` (two spaces) and `2nd Tier / Scientfic Discovery` are
  spelled `No Good Target / Scientific Discovery` and `2nd Tier / Scientific Discovery` in every record (199).
- 2_month_survival_rate_prediction, ames_housing and rain_in_australia have no open issue left: their `REVIEW.md`
  files are removed, and they ship (Lennart, 2026-10-26): `DF: Yes`, claims released. Not built yet.

## 2026-10-23 (claims move to a live board)

- `GETTING_STARTED.md` (section 7) describes the new claims: a branch `claims` of the repository that every curator
  pushes to directly, one file per claimed dataset, so a claim shows within seconds instead of after a claim PR to
  `main`. The tooling is `data-foundry-curation claims` (`src/data_foundry/curation/claims.py`), the dashboard's
  Claimed by column, and a Claude Code hook that warns before an agent edits a dataset another curator holds; see
  `.claude/skills/knowledge-data-foundry/references/claims.md`. The records keep `claimed_by` and the WIP value as a
  mirror of the board.

## 2026-10-22 (numerai28_6 added as forced IID)

- New folder `numerai28_6` (Lennart, 2026-10-22: add as forced IID). It is Numerai's 2016 Kaggle training sample, CC0: 96,320 rows, 21 encrypted features and a binary target.
  - Random 3 x 3 stratified splits tagged `ForcedIIDFromTemporal`, because the release has no era, date or id.
  - The metric is the 2016 tournament's log loss.
  - The folder was built by `/add-dataset` and attacked by the focused review panel (claim audit, split audit):
    - no validity claim was refuted, and four tests find no hidden weekly group;
    - the panel's text fixes are made.
  - `REVIEW.md` asks whether to keep log loss: the models sit within 0.002 of the dummy, and untuned tree models lose to it.
- The README table lists 173 datasets. Not built yet.

## 2026-10-22 (fourth round: framingham to hard ASCVD, sarcoma 4 classes, dataorg retired; last notebooks removed)

Lennart's marks of the late afternoon; records carry them as `CC (2026-10-22, Lennart)` lines. Nothing was rebuilt.

- **framingham_heart_study_fhs:** the target is now `ascvd_within_10_years`: a first hospitalised myocardial infarction
  or CHD death, or a stroke, within 10 years (the outcome of the pooled cohort equations).
  - The 25 participants with a prior stroke are excluded, so `prevalentStroke` is dropped as constant.
  - 4,199 rows, 276 Yes; logistic regression ROC AUC 0.779.
  - `REVIEW.md` is removed.
- **sarcoma:** myxofibrosarcoma and undifferentiated pleomorphic sarcoma are merged, which leaves 4 classes. The IID
  split by patient stays. Random forest log loss goes from 0.650 to 0.469. `problem_type` in the record is now
  multiclass. `REVIEW.md` is removed.
- **dataorg_financial_health_prediction_challenge:** retired, because nothing is known about the target and it is
  survey data. The record is `No` + `No Good Target / Scientific Discovery`, tagged `2nd Tier / Scientific Discovery`,
  with its claim released. The folder is removed and the README table now lists 172 datasets.
- **melbourne_housing_market:** ships. `year` is 2017, the first version of the Kaggle upload. PROV-9 now says a Kaggle
  upload that grew over its versions takes its first year. `REVIEW.md` is removed.
- **thyroid_discordant:** ships. `Trivial` is removed (TP-4). `REVIEW.md` is removed.
- **mobile_churn:** the drop of never-activated SIM cards is confirmed. `REVIEW.md` is removed.
- **Records without a folder:**
  - sasol_customer_retention_recruitment_competition is `No` + `Duplicate` (of expresso).
  - water_quality_and_potability stays `No`, with `AHDS` added.
  - numerai28_6 got an answer: not a duplicate under PROV-6/7, and no hidden-week leak was found. Adding it as
    forced IID waits for the curator's call.
- **The 11 remaining `explore.ipynb` notebooks are removed.** Their findings now sit in the definitions:
  - dated bullets in anes_voting_2026, consumer_complaints_1m, early_learning_predictors, hotel_booking_demand,
    lending_club, micro_mass, rossmann_store_sales and sf_permit_time;
  - a new `Decision` in kick showing that the competition's split is neither temporal nor grouped (the v1 notebook's
    "proof" of a grouped split came from a buggy check).
  - The two lung_cancer notebooks held no usable findings.

## 2026-10-22 (third round: framingham, house_sales; explore.ipynb dropped)

Lennart's marks of the afternoon; records carry them as `CC (2026-10-22, Lennart)` lines. Nothing was rebuilt.

- **framingham_heart_study_fhs:**
  - Applied:
    - `education` now holds its four labels as a category (CLEAN-12).
    - Competing deaths stay No, now a LEAK-22 case.
    - A note names every exam, split by participant, as a possible grouped variant.
    - The record's `year` is 2004.
  - Issue 1 (the endpoint) stays open with an answer: hard ASCVD (heart attack, CHD death or stroke) is the outcome of today's treatment thresholds.
- **house_sales:** the 23 sales with warning 45, 5 or 1 are dropped, because their recorded price is not the house's alone. 20,584 rows. `REVIEW.md` is removed.
- **stock and appliances_energy_prediction** stay retired; the item across datasets is resolved.
- **`explore.ipynb` is no longer part of a v2 dataset folder (Lennart):**
  - `dataset new` scaffolds only `dataset.py`.
  - The template moved to `.claude/skills/knowledge-data-foundry/references/explore_notebook_reference.ipynb` as an optional reference.
  - 162 notebooks that were unchanged from the template are removed.
  - 11 that hold exploration migrated from v1 stay until the curator decides: anes_voting_2026, consumer_complaints_1m, early_learning_predictors, hotel_booking_demand, kick, lending_club, lung_cancer, lung_cancer_epithelial_genexp, micro_mass, rossmann_store_sales, sf_permit_time.
  - The docs and the add-dataset skill describe a folder as `dataset.py`, the generated `README.md`, and `REVIEW.md` while issues are open.
- **Review page:** the header of each dataset shows its feature count next to the row count.

## 2026-10-22 (second round: kick, mortgage, house_sales, huntprohibited, g_research; time-sampled splits)

Lennart answered the consistency checks and the open questions of the first round. Each record carries his decisions
as `CC (2026-10-22, Lennart)` lines. Nothing was rebuilt.

- **kick:** `WheelType`, `WheelTypeID`, `PRIMEUNIT` and `AUCGUART` are dropped under LEAK-10, consistent with
  expresso's REGION. LEAK-38's scope is amended: the rule covers only fields whose timing cannot be tested, and a
  LEAK-10 mechanisms row names both datasets. `REVIEW.md` is removed.
- **mortgage:**
  - The payoff copy of the 7 doubled period-51 loans stays, recorded as an exception to LEAK-20.
  - The 38 balances that put the source's LTV above 300% become missing before lagging (CLEAN-11). The highest lagged
    LTV is now 261.4%.
  - `REVIEW.md` is removed.
- **house_sales (issue 8, option c):**
  - Only the appraiser's judgment codes (46, 7, 8; 360 sales) are dropped; the frame has 20,607 rows.
  - New categorical `sale_condition` from the warnings known before the price.
  - RMSE on log price .1662 overall, .2552 on the flagged sales.
  - New issue 10: 23 sales whose price covers more or less than the house.
- **huntprohibited_1m:** the random split stays (issue 10). `REVIEW.md` is removed.
- **g_research_crypto_forecasting_1m** is kept under an amended TP-10: leg 1 is measured by the declared metric, and leg
  2 now reads "no lag of the target column itself".
  - New framework options in `src/data_foundry/v2/splits.py`:
    - `TemporalSplits(sample_by="time")` sub-samples whole time values to the row budget;
    - `gap_unit` gives the gap its own unit, and the schema's `time_gap_unit` accepts minutes and hours.
  - The definition samples whole minutes over all history, with a 15-minute gap.
  - Its notes give the CLEAN-19 comparison with the other top solutions and no longer recommend `No`.
  - `REVIEW.md` is removed.
  - stock and appliances_energy_prediction are listed in the working copy's `REVIEW.md` for a re-check under the
    amended rule.
- **Review page:** tables in `REVIEW.md` answers now have blank lines around them; they rendered as broken tables
  before. The review file format says so.

## 2026-10-22 (the curator's marks on eight datasets)

Lennart marked eight datasets on the review page. Each record carries his decisions as `CC (2026-10-22, Lennart)`
lines. Marks that depart from a rule or precedent without a fact that sets them apart went back to him as
consistency checks in the folder's `REVIEW.md` and are not applied yet. Nothing was rebuilt.

- **Settled, `REVIEW.md` removed:**
  - `nyc_taxi_trip_duration_1m`: verdict ship; the record's `domain` takes the definition's value.
  - `open_university_learning_analytics_dataset`: the 14-day TMA marking delay and the weight-0 TMA rule stay; kept
    despite `no_spread`, to be re-checked with the first tuned run (a TP-3 cases row and a note).
  - `expresso_churn_prediction_1m`: REGION stays dropped, ARPU_SEGMENT stays, the churn timing ships as a stated risk.
- **mortgage:**
  - Issues 2, 10, 11, 12 and 14 applied:
    - the use case now covers a loan scored from the quarter it joins the book;
    - new `balance_ratio_lag_1_to_2`;
    - Freddie Mac's 30-year rate (FRED MORTGAGE30US, a new raw file) as `market_rate_30y_lag_1`, with
      `rate_minus_market_rate_lag_1`;
    - a note on a possible default-only companion.
  - Log loss 0.1180 / 0.1274 / 0.1293 in periods 60 / 59 / 58, against 0.1201 / 0.1327 / 0.1364 without the ratio.
  - CLEAN-13 is amended for a flag block with a reference level (mortgage, onlinenewspopularity). A CLEAN-19 case row
    records the first column joined from outside a source.
  - Issues 13 and 15 are open as consistency checks.
- **house_sales:** `yr_renovated` = 0 stays missing, as an exception to CLEAN-10 (a cases row). The record's `year` is
  now 2015. Issue 8 has an answer with measurements: keep the sales with codes known before the price, add an
  indicator for them, and drop only the appraiser's judgment codes.
- **huntprohibited_1m:**
  - The split stays by ad, with no `Spatial` tag (the reason is in the notes).
  - No date can be recovered (`itemid` is random). A used-car form change bounds the cost of the random split at
    about 0.002 ROC AUC; the notes give it instead of "cannot be measured". New issue 10 asks to confirm.
- **kick:** the marks to keep `WheelType` and `PRIMEUNIT`/`AUCGUART` went back to the curator as a consistency check
  against expresso's REGION. The conditional test now also covers PRIMEUNIT/AUCGUART and shows the same signature.
- **g_research_crypto_forecasting_1m:** answers only, the definition is unchanged:
  - TP-10 leg 1 holds under weighted Pearson;
  - no feature from the other top solutions helps in all three windows;
  - whole-minute sampling over all history is proposed;
  - new issue 7 on a 15-minute gap.

## 2026-10-21 (heart_disease: three Detrano hospitals in one dataset, split by hospital; the three sites retired)

- `heart_disease` (new): the processed UCI files of three hospitals of Detrano et al. (1989), Cleveland, Budapest
  and VA Long Beach, in one table of 797 patients with the binary angiography label. The hospital is the group column,
  not a feature, and a custom `_make_splits` leaves one hospital out (three splits, one repeat): the source built its
  model at one hospital and applied it at the others, and a random split would compare patients of two hospitals in
  68% of its positive-negative pairs. The Swiss file is left out: it keeps only 8 of the paper's 23 Swiss patients
  without disease, so its disease rate is the release's, and it would be a test fold of 8 negatives. `dataset check`:
  0 errors; 4 warnings that follow from the three hospitals (`task_group_count_low`,
  `splits_dimensions_off_protocol`, `groups_test_groups_few`, `groups_largest_share_high`), accepted with reasons; one
  info (2 duplicate rows, kept). Task probes flag `unstable` (the linear model beats the class shares on 3 of 3
  hospitals, ROC AUC 0.838; the spread is between hospitals), answered in `curation_comments`. Not built.
- Removed `heart_disease_cleveland`, `heart_disease_hungary` and `heart_disease_va_long_beach`: retired as duplicates
  of `heart_disease` (`No (Retired)`, marker `Duplicate`). They were one task of one study counted three times: a
  model trained on the other hospitals ranks each site's patients nearly as well as one trained there (TabPFN 3.5 ROC
  AUC 0.888, 0.906 and 0.739 against 0.913, 0.914 and 0.708). BeyondArena datasets; the shipped notebooks and
  collection pins are unchanged, and their containers and raw files stay in the warehouse.
- Records: `heart_statlog` is `No` + `Duplicate` (all 270 rows are Cleveland rows with the same label). Andrej's
  review in [`curation/records/heart_disease.md`](../../../curation/records/heart_disease.md).
- `heart_disease` declares the metric the three sites declared on `main` (roc_auc fallback, accepted by Lennart
  2026-10-21 for the heart_disease datasets).

## 2026-10-21 (force_2020 units and depth order; qsar_oral_toxicity extended; RDKit Ipc on a log scale)

Lennart's second round of marks on these two datasets. Each record carries his decisions as `CC (2026-10-21, Lennart)` lines. Nothing was rebuilt; both checksums change.

- **force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition:**
  - `Grouping(time_on="DEPTH_MD")` records the order inside a well, with no window features (issue 1). The split is unchanged, and the derived regime tag becomes `GroupedTemporal`.
  - `_clean` converts two curves to one unit where the data give the factor (issue 8, CLEAN-21):
    - ROP in 32/2-1 and 16/10-5, from ft/h to m/h (x 0.3048, 5,814 rows). ROPA / ROP was 0.31 there and is 1.00 now.
    - MUDWEIGHT below 0.5, from bar/m to g/cm3 (/ 0.0980665, 225,528 rows). The 28 wells' medians now span 1.08-1.80 g/cm3.
  - Correction: the answer on the review page named ROPA as the curve in ft/h, but the curve is ROP.
  - The other off-scale curves stay masked. A CLEAN-21 case row records the conversion, and `REVIEW.md` is removed (nothing left open).
- **qsar_oral_toxicity:**
  - Extended with the project's evaluation set from the authors' package (`vt_data.mat`, a copy the curator provided; the public route is the group's download form). The definition reads the package instead of the UCI file.
  - The same deduplication as before gives 11,105 chemicals with 931 very toxic, against 8,484 and 708 before.
  - Added 207 RDKit descriptors of the package's QSAR-ready SMILES next to the 1,024 ECFP bits, as in the other SMILES datasets. The SMILES are then dropped.
  - Default LightGBM ROC AUC over the 9 splits: 0.885 with the bits alone, 0.901 with the descriptors added (better on 9 of 9).
  - Two more changes:
    - one unreadable SMILES (silicon carbide) is replaced by PubChem's structure;
    - `rdkit_Ipc` is dropped (it overflows float32).
  - Issue 3 is settled. The questions it raised are settled too (Lennart):
    - `rdkit_descriptors` ships Ipc as `rdkit_Ipc_log10` = log10(1 + Ipc) for every SMILES dataset, instead of dropping it here. This also changes apistox (Ipc up to 2.6e38, just below the float32 limit) and qsar_bioconcentration.
    - The `dataset_pure_feature_value` warning on `rdkit_fr_Ar_COO` is accepted with its reason.
    - The record's `original_source` is now `Other`.
  - `REVIEW.md` is removed (nothing left open).

## 2026-10-21 (the curator's marks on force_2020, infrared_thermography and qsar_oral_toxicity)

Lennart marked these three datasets on the review page; each record has his decisions as `CC (2026-10-21, Lennart)`
lines, and the open questions keep his note and an answer as dated turns in the folder's `REVIEW.md`. Nothing was
rebuilt.

- `infrared_thermography_temperature`: the split stays IID over people; the calibration is a time-independent
  function of the inputs (Lennart), so the measured shift between the study years (a first-year calibration
  over-predicts the second year by 0.06-0.09 °C) is documented and a temporal split recorded as a candidate variant
  (SPLIT-31). SEL-15 is amended: a physical quantity measured through an imaging device at defined sites, used by the
  field as the instrument's reading, is a measurement, not an image descriptor (SEL-13); satimage and wilt are the
  counter-cases. The `Wrong Domain / Source Modality` marker is removed and the folder's `REVIEW.md` with it (no issue
  left).
- `qsar_oral_toxicity`: fit `approximate` (Lennart: a simulated screening; random tested chemicals stand in for the
  untested ones a screener faces, 19.7% against 9.3% with a close analog); IID stays, the scaffold-grouped variant a
  listed candidate (SPLIT-31); the Features note names the fingerprint ECFP_1024_02 (the UCI file equals that block
  of the authors' package bit for bit). Issue 3 (extending with the package's validation set or its non-toxic
  endpoint) stays open. Data and splits unchanged.
- `force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition`: the use case reads "a newly
  drilled or a released well" (issue 2 (a)); off-scale curves masked per well (ROP in 25/6-2, ROPA in 34/4-10 R, SGR
  in 34/12-1 and 35/11-15 S, MUDWEIGHT above 100 in 16/10-2 and 15/9-14); Grid, Skade and Ty Mb. merged into their
  Fm. codes; the Basement drop confirmed as a CLEAN-17 case; the record's domain set to environmental science &
  climate. Open: issue 8 (convert ROPA from ft/h in two wells and MUDWEIGHT from bar/m to g/cm3) and issue 1
  (declare `time_on="DEPTH_MD"`; TabArena builds no depth context).

## 2026-10-21 (every dataset declares its metric)

Lennart decided that a dataset is scored by the metric its original task defines (the competition's evaluation page,
the task description or the paper), with an explicit fallback (roc_auc / log_loss / rmse) when none is defined.
Nothing was rebuilt; every container needs a rebuild, because the task metadata changed.

- **Format 2 task metadata, changed in place:** `objective_metric_name` is replaced by the spec `objective_metric`
  (name, kind, prediction, origin `source` / `stand_in` / `context` / `fallback`, original, reference, definition,
  reason, params, inputs, target_transform) and `scoring_columns` (columns kept for scoring only, never features). An older format-2 file stops loading
  with a "rebuild" message; format 1 (BeyondArena) is unchanged.
- **`data_foundry.v2.metrics`:** `Metric.source / stand_in / fallback / local`, the registry of 23 standard metrics
  (scikit-learn names) and 11 custom ones with general names (`cost_matrix`, `precision_at_k`,
  `average_precision_at_k`, `rmspe`, `gini_top_capture`, `weighted_pearsonr`, `mean_group_pearsonr`,
  `hierarchical_balanced_accuracy`, `gini_stability`, `par_k`, `normalized_early_detection_utility`), each tested
  equal to its official implementation and timed on 1M rows; `scorer(container)` (inputs by row index, per-group
  aggregation) and `feature_columns(container)`. The module imports nothing else from Data Foundry.
- **Definitions:** `metric` is a required attribute. All 173 definitions declare one, from a sweep of their sources
  and the new rules MET-1..13 (`knowledge-curation/references/metrics.md`): 67 source, 6 stand-in, 13 from the task's context, 87 fallback.
  The scored metric changes for 18: allstate_claims_severity (`mae` on the raw loss), aps_failure and credit_g
  (`cost_matrix` on probabilities), coil_2000 and labour_inspection_compliance (`precision_at_k`),
  corporate_credit_rating_cat (`mae`, stand-in), electric_motor_temperature_prediction (`mse`), force_2020
  (`cost_matrix`, the competition's penalty matrix), forest_fires (`mae` on the raw area), g_research
  (`weighted_pearsonr`), hiva_agnostic (`balanced_accuracy`), huntprohibited_1m (`average_precision_at_k`),
  micro_mass (`hierarchical_balanced_accuracy`), numerai_v5_2_1m (`mean_group_pearsonr`, Numerai CORR),
  rossmann_store_sales (`rmspe`), sat11_hand_algo_runtime (`par_k`), wine_quality (`mae`), diamonds (`rmsle` on
  the price in dollars, the new origin `context`: no source metric, but the task makes one obvious). amex and
  sepsis_prediction_1m keep their metric under a general name (`gini_top_capture`,
  `normalized_early_detection_utility`). Each record has an
  `Assessment (AI, 2026-10-21)` line; Lennart's calls (home_credit stand-in, labour_inspection, covertype and the
  threshold metrics left out, the accepted proposals) are `CC` lines.
- **The shipped scale and the scored scale (`target_transform`, MET-3 rewritten; Lennart: "ship the target on the
  modelling scale, score on the original scale"):** the spec field `target_transform` (`identity`, `log`, `log1p`,
  `log10`; regression only) says how the target ships transformed for modelling; `score` / `scorer` apply the inverse
  to the true values and the predictions before the metric, so the declared metric is the one on the original scale.
  New checks `task_metric_transform_not_regression` and `task_metric_transform_overflow`; the README's metric table
  has a "target scale" row. `par_k` loses its own `target_transform` param (no double inverse). Definitions:
  - diamonds (log price again, `rmsle` on the dollar price), allstate_claims_severity (log loss again, `mae` on the
    loss), forest_fires (log1p area again, `mae` in hectares): the targets ship as before today's change.
  - From the fallback `rmse` on a log target to `Metric.from_context("rmsle", target_transform=...)`, the shipped
    target unchanged: house_sales, houses, immoscout_german_house_prices, melbourne_housing_market, miami_housing,
    perth_house_prices, wine_world_cost, brazilian_ecommerce, sf_permit_time, video_transcoding_time_prediction,
    onlinenewspopularity (`log`) and blood_tests_drink_prediction (`log1p`).
  - From `rmse` on a log1p target to the competition's `rmsle` with `target_transform="log1p"` (the same number):
    mercari_price_suggestion, pkdd_15_taxi_trip_time_prediction_ii_1m, nyc_taxi_trip_duration_1m,
    ashrae_great_energy_predictor_iii_1m, santander_transaction_value, california_house_prices_2020.
  - sat11_hand_algo_runtime: par_k's log transform moved to the spec's `target_transform="log"` (the same score).
  - sberbank_housing_market_forecasting keeps `rmse` on log(price / full_sq): the inverse is the price per square
    metre, not the price the competition scored.
- **Skills and docs:** TP-6 points to `metrics.md`; `/screen-candidates`, `/add-dataset`, the claim auditor and the
  domain practitioner check the metric; the review page shows each dataset's metric; the probes drop scoring columns;
  `examples/read_metric_without_data_foundry.py` reads a container's metric with plain json; `BENCHMARK_CHANGES_TODO.md`
  lists what the TabArena adapter has to change (read the spec, register the custom scorers, pass scoring columns,
  no silent fallback, threshold tuning for threshold metrics).

## 2026-10-21 (the curator's third round on the cross-dataset items)

Lennart replied on the page; his notes are now dated turns in the working copy's `REVIEW.md`, and the page shows each
issue and item as a conversation. Each changed record got a `CC (2026-10-21, Lennart)` line. Nothing was rebuilt.

Rules: CLEAN-14 (a 0/1 column is categorical only when its meaning says it is a flag; counts and opaque columns stay
numeric; a constant column is no flag), CLEAN-19 (the best of a baseline and the top solutions' features, or a
reasonable combination, not their union), PROV-3 and EV-3 (either calibrated or label-linked marks can be enough;
they count on the shipped columns, and on the published file when they extend to the shipped version).

Definitions:

- `qsar_tid_11`: drops 37 salt-form copies of one ChEMBL parent (LEAK-19; `SALT_FORM_COPIES`), 5,741 to 5,704
  rows; the repeated fingerprints of different compounds stay, with the decision in its notes.
- CLEAN-14 by meaning: 19 of the 35 definitions typed this morning go back in part or whole to numeric (amex_non_iid_1m,
  apistox, asp_potassco_classification, bioresponse, cardiotocography, clock_protein_toxicity, coil_2000,
  drug_induced_autoimmunity_prediction, early_learning_predictors, home_credit_default_risk,
  home_credit_default_stability_1m, homesite_quote_conversion, ieee_fraud_detection, phiusil_phishing,
  qsar_bioconcentration, santander_customer_satisfaction, sat11_hand_algo_runtime, sberbank_housing_market_forecasting,
  taiwanese_bankruptcy_prediction); the flags they keep are explicit lists.

- `drug_induced_autoimmunity_prediction`: grouped on the Bemis-Murcko scaffold (443 groups), taken from Andrej's PR #15
  with its `murcko_scaffolds` helper in `data_foundry.v2.chemistry` and its tests (Lennart: make it grouped here as
  well); ROC AUC 0.771 grouped against 0.826 random (untuned LightGBM).

Review files: `water_quality_and_potability` re-checked (it fails PROV-3) and given an open-issues block for the curator;
`rosbank1` issue 5 reworded under CLEAN-19; `credit_card_customers` and `stroke_prediction` issue 1 and
`hepatitis_c_egypt`'s block say what the PROV-3 standard means for them.

## 2026-10-21 (the curator's marks on the follow-ups)

Lennart marked the follow-up items of the working copy's `REVIEW.md`. Settled items are closed there; two new items
ask about drug_induced_autoimmunity_prediction's descriptor groups, water_quality_and_potability and which 0/1
columns are flags. Each changed record got a `CC (2026-10-21, Lennart)` line. Nothing was rebuilt.

Rules: USE-8 (a strong kept leak still does not make a fit approximate), PROV-2 (a sound upload with a source to point
to is kept for now, case by case, as an approximate fit), CLEAN-14 (every 0/1 flag, booleans included, is
categorical), CLEAN-11 (a single extreme training target may leave where experts drop it by default). Code: a v2
definition may no longer carry `ForcedIIDFromTemporal` with a grouping or temporal split, and the bundle check flags
it. The hidden-group probe takes float columns (a candidate needs at least 20 values held by two or more rows),
reports the near-copy check as not run below its token floor, and adds an exact key on each normalised text column.

Definitions:

- `nyc_taxi_trip_duration` is renamed `nyc_taxi_trip_duration_1m` (`version_of`, `subsample_to_budget`): 1,166,477
  rows, 1M rows per train side, the same test windows; the `splits_rows_unused` acceptance is gone.
- 0/1 flags made categorical in 35 definitions: account_debt_south_africa, amex_non_iid_1m, apistox,
  asp_potassco_classification, bioresponse, breast_cancer_prediction, cardiotocography, clock_protein_toxicity,
  coil_2000, college_scorecard, digicow_farmer_training_adoption_challenge,
  distribution_transformers_at_cauca_department, drug_induced_autoimmunity_prediction, early_learning_predictors,
  framingham_heart_study_fhs, home_credit_default_risk, home_credit_default_stability_1m, homesite_quote_conversion,
  hotel_booking_demand, house_sales, ieee_fraud_detection, infrared_thermography_temperature, kick,
  marketing_campaign, mobile_churn, mortgage, phiusil_phishing, qsar_bioconcentration, rossmann_store_sales,
  santander_customer_satisfaction, sat11_hand_algo_runtime, sberbank_housing_market_forecasting, stroke_prediction,
  taiwanese_bankruptcy_prediction, zillow_prize.
- Fit `direct`: homesite_quote_conversion, qsar_aquatic_toxicity, onlinenewspopularity; the kept leak no longer
  counts as a gap in perth_house_prices, credit_card_customers, african_credit_scoring_challenge and zillow_prize.
- Notes: tour_travels_churn (its source under the amended PROV-2; the generated-data probes raise nothing),
  mercedes_benz_greener_manufacturing (CLEAN-11 as amended), maps_router_eta_1m (`track_length` in metres; 31 of
  13.6M rows implausible, none late, so the one-day gap stands).
- Review files: settled issues removed from perth_house_prices (issue 1), mobile_churn (issue 1),
  credit_card_customers (issue 3) and nyc_taxi_trip_duration_1m (issue 5).

## 2026-10-21 (the curator's marks on the cross-dataset items)

Lennart marked the cross-dataset items of the working copy's `REVIEW.md` on the review page. The settled items carry a
`Resolved (2026-10-21, Lennart)` label there; the open ones an `Answer (AI, 2026-10-21)`; a new section lists the
follow-ups. Each changed record got a `CC (2026-10-21, Lennart)` line and an `Assessment (AI, 2026-10-21)`. Nothing was
rebuilt; every definition below whose data, split or metric changed needs a rebuild.

Rules amended in place (knowledge-curation): LEAK-10 (grades row: only grades not yet known at the prediction point),
LEAK-25 (unrecorded rows located by a rule that does not read the label, and dropped, count as recovered), USE-5 (an
undocumented label from a named publication ships approximate with a note), USE-8 (a kept leak alone does not make a
fit approximate; an unverified label definition does), PROV-2 (a named course or teaching platform is a known
source), PROV-3 (an owner's disclosure control with no measured damage is kept with a note), PROV-14 (a repair stays
under its record), SPLIT-8 (forced from temporal: no dates, one stock month, or too few periods), TP-6 (a definition
declares its source's metric), CLEAN-11 (a target the source names as not the task's quantity, or one extreme training
target, may leave), CLEAN-14 (a molecule's 0/1 flags are categorical). New Cases rows under LEAK-7, LEAK-10, LEAK-31,
LEAK-37, SPLIT-10 (exceptions for alfa_battle_2_0_task_2 and lending_club), EV-4; a Tensions row in `principles.md`;
`definitions.md` states the budget of at most 1M training rows and the metric order.

Code: a new data tag `ForcedGroupedFromTemporal` (schema, v2 validation, bundle check); `2ndTierData` stays readable
(a shipped BeyondArena container carries it) but a v2 definition may no longer set it. The task probe keeps a temporal
task's newest train rows and caps at 200,000 rows (was 50,000 random rows).

Data, split or metric changed:

- `california_house_prices_2020`: keeps resales (only the 51 same-price copies of one sale keep their newest row;
  39,060 rows); `min_train_fraction` 0.25 to 0.5 (SPLIT-14).
- `cooking_time_1m`, `maps_router_eta_1m`: a one-day gap (108-172 and 578-656 late training labels per window, now 0).
- `melbourne_housing_market`: the six scraped attributes blank for the 7,578 sales before the batch lookup of
  10 April 2017.
- `sberbank_housing_market_forecasting`: monthly, quarterly and yearly macro series lagged one period (LEAK-10).
- `qsar_oral_toxicity`, `qsar_tid_11`: fingerprint bits categorical; `qsar_tid_11`'s impossible pXC50 row leaves as a
  missing target (CLEAN-15).
- Metric under TP-6: `zillow_prize` `mae`, `numerai_v5_2_1m` `pearsonr`, `african_credit_scoring_challenge` `f1`,
  `force_2020...` its penalty matrix, `digicow...` `log_loss`, `porto_seguro` `roc_auc`,
  `dataorg_financial_health_prediction_challenge` `f1_weighted`, `g_research_crypto_forecasting_1m` `pearsonr`,
  `huntprohibited_1m` `average_precision`, `bioresponse` `log_loss`, `mercedes_benz_greener_manufacturing` `r2`.

Labels, tags and notes only: domain `chemistry & material science` for `apistox`, `bioresponse`,
`qsar_aquatic_toxicity`, `qsar_biodeg`, `qsar_fish_toxicity` (the other five QSAR siblings had it); fit `direct` for
`house_sales` and `kick`; fit reasons of `sarcoma` and `differentiated_thyroid_cancer_recurrence`; tags
`ForcedGroupedFromTemporal` (`nba_players_2016_2019`, `open_university_learning_analytics_dataset`) and
`ForcedIIDFromTemporal` (`churn_telco_south_asia`, `bank_customer_churn`, `tour_travels_churn`; note on
`distribution_transformers_at_cauca_department`); `2ndTierData` removed from `credit_card_customers` and
`coffee_rating_prediction`; SPLIT-10 exceptions in `alfa_battle_2_0_task_2` and `lending_club`; notes in
`framingham_heart_study_fhs` (selection), `hiva_agnostic` (its copies), `house_prices_nominal`, `delivery_eta_1m`,
`nyc_taxi_trip_duration` (TLC cited), `5g_energy_consumption`, `home_credit_default_stability_1m`.

Review files: new `REVIEW.md` for `kick` (keep or drop `WheelType`; `PRIMEUNIT`/`AUCGUART`) and `thyroid_discordant`
(its `Trivial` marker, refuted under TP-4); settled issues removed from `diabetes_3`, `melbourne_housing_market`,
`nba_players_2016_2019`, `mobile_churn`, `open_university_learning_analytics_dataset`, `zillow_prize`,
`numerai_v5_2_1m` and `force_2020...`; `distribution_transformers_at_cauca_department` has no issue left and its
`REVIEW.md` is removed.

## 2026-10-20 (re-review of every folder with open issues)

Every folder of the working copy with open review issues was re-checked with `/add-dataset` in re-check mode and the
full review panel (`.claude/skills/add-dataset/references/review_panel.md`), in priority order. Each folder's
`REVIEW.md` was rewritten in the current format with the panel reports, each record got an
`Assessment (AI, 2026-10-20)` line and a priority, and the cross-dataset items went into the working copy's
`REVIEW.md`. Nothing was rebuilt; the READMEs' build records name the earlier containers. 41 definitions changed, 27
of them in their data. All 41 folders whose `REVIEW.md` was rewritten also had their `dataset.py` edited, and no
`REVIEW.md` was deleted.

Data changed (rows, columns, values, dtypes, splits or cleaning):

- `2_month_survival_rate_prediction`: sets `alb` above 6 g/dL to missing (4 patients).
- `account_debt_south_africa`: a no-debt run is now dropped when it holds at least 100 billed never-payers
  (`NO_DEBT_RUN_BILLED_NEVER_PAID`, was 1,000 rows), which adds the 186-row run (eight runs, 28,124 rows); sets a
  `PropertyValue` of 1 and a `PropertySize` of 10 m² or less to missing.
- `aeolus_1m`: sets temperatures below -50 C and wind speeds above 120 km/h to missing; corrects the sign of Guam's
  longitude and Pago Pago's latitude. Fit `direct` to `approximate`; domain `industry & manufacturing`.
- `african_credit_scoring_challenge`: drops `other_lenders_on_loan` (Test.csv is now read only for a decision table);
  sets the funded amount and share to missing in the one row that funds more than the loan.
- `alfa_battle_2_0_task_2`: drops the four columns that copy another (`COPY_COLUMNS`), 508 aggregates left.
- `dataorg_financial_health_prediction_challenge`: drops the 11 product answers (`PRODUCTS`), inputs of the index;
  sets the business age to missing in the 6 rows where the business is older than its owner.
- `distribution_transformers_at_cauca_department`: drops `power_kva` and `installation_type` (the inventory shows a
  replacement's rating); replaces `energy_not_supplied_kwh` by `outage_hours` (EENS / (1.08 x kVA)); sets the
  lightning densities of 0.0 in both columns to missing (487 rows).
- `force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition`: sets to missing the log
  values below -900 (LAS nulls and their interpolation ramps) in all 20 curves, negative resistivity, gamma-ray and
  penetration-rate readings, DCAL above 100 inches, and DRHO in wells 36/7-3 and 31/4-10; adds a splits comment.
  Domain `environmental science & climate`.
- `fraud_detection_in_electricity_and_gas_consumption_1m`: keeps only clients still billed from 2015 on (was from
  2013 on; 81,531 clients); drops `counter_number`; sets the invoice fields of rows shifted by one column, undocumented
  `counter_statue` codes, a `counter_coefficient` of 0 and `months_number` above 120 to missing; `counter_code` and
  `reading_remarque` become nullable integers.
- `g_research_crypto_forecasting_1m`: sets negative `Volume` to missing (2 rows).
- `house_prices_nominal`: sets the two impossible remodel years to missing; writes three `Exterior 2nd` spellings as
  the documentation's codes (225 rows).
- `house_sales`: drops the 1,061 sales the county flags as not at market value (19,906 left), read from a new
  prepared file of the county's sale warnings (`Real Property Sales.zip`, needed for a rebuild); rebuilds `sqft_lot`
  also from the `LandFootage` log records; sets the placeholder living area of 5 houses under construction to missing;
  adds a one-week gap to the temporal splits. Fit `direct` to `approximate`.
- `infrared_thermography_temperature`: drops the 17 subjects without a complete round-1 image (1,001 left), who
  until now took their round 2 or 3 image.
- `lgd`: `purpose_renting` becomes categorical.
- `melbourne_housing_market`: gives each suburb its `Distance` from 27 May 2017 on; fills the suburb lookups of the 2
  rows without them; sets 86 impossible `BuildingArea` values to missing.
- `mortgage`: drops the two ids that copy another id (23 rows) and the last row of the 501 loans that leave the data
  early without an event; sets the current rate of 37.5% to missing (44 rows); adds `balance_time_lag_2`.
- `nba_players_2016_2019`: adds `prev_score`, last season's score; sets the 185 page-view values that repeat an
  earlier season's to missing.
- `nyc_taxi_trip_duration`: drops the 4,539 trips whose drop-off equals the pickup point; sets passenger counts of 0
  or above 6 to missing (23 trips); adds a one-day gap. Fit `direct` to `approximate`.
- `onlinenewspopularity`: drops `rate_negative_words` (1 minus the positive rate); sets the share count 1.59 and the
  averages that include it to missing (120 rows).
- `open_university_learning_analytics_dataset`: leaves weight-0 TMAs out of `score_mean` and `score_min` (1,655
  rows); each train side loses the test students' concurrent and later registrations (577-901 rows per split).
- `perth_house_prices`: sets 19 floor areas and 2 bathroom counts to missing; blanks the station for 147 sales and
  the school for 58 sales before they opened; splits `Vic` into Victoria Street and Victoria Park. Fit `direct` to
  `approximate`.
- `pkdd_15_taxi_trip_time_prediction_ii_1m`: drops the trips that end at their start point; test windows of 30 days
  from 1 April, 1 May and 1 June 2014 with a one-day gap (were calendar months without a gap).
- `qsar_oral_toxicity`: drops the second row of nine parent structures kept twice (8,484 chemicals).
- `rain_in_australia`: sets a blank wind direction at a wind speed of 0 to "Calm"; sets a humidity of 0% to missing
  (5 cells). Fit `direct` to `approximate`.
- `sarcoma`: drops the 61 `Methy_rs*` genotype probes (25,910 features). Fit `direct` to `approximate`.
- `stroke_prediction`: drops `ever_married`, `work_type` and `Residence_type`, and with them the accepted warning on
  `work_type`.
- `zillow_prize`: blanks `taxdelinquencyflag` and `taxdelinquencyyear` for sales before September 2016 (the flag
  becomes 1.0 / 0.0 with missing values); sets a `garagetotalsqft` of 0 with a garage car count of 1 or more to
  missing. Fit `direct` to `approximate`.

Notes only (task summary, curation comments, splits comment, fit labels, accepted-warning reasons, metadata):
`corporate_credit_rating_cat_data_set_ratings_raitings`, `credit_card_customers` (tag `ForcedIIDFromTemporal`),
`diabetes_3` (fit `approximate`), `differentiated_thyroid_cancer_recurrence` (fit `approximate`),
`digicow_farmer_training_adoption_challenge`, `expresso_churn_prediction_1m` (tag `ForcedIIDFromTemporal`; source the
2020 UmojaHack Ghana hackathon, with its URL and BibTeX), `framingham_heart_study_fhs`,
`glioma_grading_clinical_and_mutation_features` (fit `approximate`), `huntprohibited_1m`, `mobile_churn` (tag
`ForcedIIDFromTemporal`), `numerai_v5_2_1m`, `phiusil_phishing`, `qsar_bioconcentration`, `rosbank1`. The
`dataorg_financial_health_prediction_challenge` spellings dropped from `ANSWER_SPELLINGS` occur only in the dropped
product columns.

In `knowledge-curation`, `references/leak_checks.md` marks the melbourne_housing_market example of the LEAK-10 Cases
row (attributes looked up after the outcome) as provisional, pending the curator. The README table, regenerated from
the folders' READMEs, shows the new row and feature counts of 17 of these datasets.

## 2026-10-20 (eight shipped datasets are `DF: Yes`)

The review work reached `main` with PR #11, so the records of the eight datasets Lennart shipped on the review page of
the 2026-10-07 run, with no issue left open, take their final state: `DF: Yes`, the `WIP (DF)` claim released. No
definition changed; none is built yet. `apistox`, `ashrae_great_energy_predictor_iii` (folder `_1m`),
`bias_correction_r_bias_correction_r_2`, `brazilian_ecommerce`, `breast_cancer_prediction`, `caracas_cervical_cancer`,
`churn_telco_south_asia`, `college_scorecard`. Every other dataset of that run still has a `REVIEW.md` (or, without a
folder, an open-issues block in its record).

## 2026-10-20 (airfoil_self_noise grouped by setup, its year 1989)

Lennart's marks on the review-panel pilot page, applied. The definition changed; not rebuilt (the README's build
record names the container of 2026-10-06, marked stale).

- `airfoil_self_noise` holds out whole setups, one chord length at one angle with all its speeds (`setup`, 33 groups,
  11 per test fold; was the wind-tunnel run): under the run split 91.5% of the test runs had their chord and angle in
  training at another speed, and a new angle or size is the query, as a new mix is for
  `concrete_compressive_strength`. `attack-angle` is numeric (72% of the test runs now carry an angle absent from
  training). On the shipped splits, untuned: LightGBM R² 0.727, random forest 0.717, linear 0.445; no task-probe
  flags, no leak-probe hits; `groups_test_groups_few` accepted (the 33 setups are all the report has; R² 0.71 across
  setups).
- The scaled target stays as released and is named as the report's eq. 19 level, with its constants and the exact
  conversion to the measured level. The notes now state the tripped set, the corrected angle, the truncated bands,
  the source's prediction use and the reason for not grouping by chord; the 62% is 66.6%, and the BibTeX names
  NASA RP-1218.
- Year 1989 and source the NASA report (`source = "Other"`, `source_url` its NTRS page), not UCI 2014: the report's
  figures show every measured value, and UCI's file was digitised from them. The year rule PROV-9 says so now (amended in
  `knowledge-curation`), which corrects the reading in the entry below. The record's `original_source` is `Other`.
- The folder's `REVIEW.md` is gone (no open issue left); the working copy's `REVIEW.md` keeps the hidden-group probe
  item.
- The README table, regenerated, also shows the current feature counts of `college_scorecard` (92) and
  `home_credit_default_risk` (709), stale since their last definition changes.

## 2026-10-19 (curation commands renamed and mirrored, a review panel, ranked rules)

Lennart asked for descriptive commands for what curators use, documentation for people, a quick screening stage with a
priority, an add stage that attacks each dataset before the curator sees it, and an order of importance for the rules.
No definition or container changed and nothing was built.

- The commands: two stages, in each the AI works and the curator verifies. `/screen-candidates` (was
  `/triage-candidates`) makes a quick pass from the source, rejects the obvious cases after an agent argued against
  each reject, and sets a new record field `priority` (1-5); `/review-screened-candidates` opens the dashboard's new
  Screening queue. `/add-dataset` adds a review panel of agents after its checks (claim, column and split auditors, a
  domain practitioner, a blind reviewer without our notes, a precedent checker, an advocate and a critic, a mediator,
  an editor) and writes its reports into a `**Review panel:**` block of `REVIEW.md`, shown in a Panel tab of the
  review page; it also re-checks an existing folder ("is X ready?"). `/review-added-datasets` checks every mark for
  consistency with the rules and earlier decisions before applying it. `/check-candidate` is gone (its uses went to
  the two AI commands), and `/rebuild-working-copy` became `knowledge-data-foundry/references/rebuild.md` with its
  scripts in that skill's `scripts/`. The agents are in `.claude/agents/`; the overview for people is
  `.claude/skills/README.md` ("Start here" on the dashboard's Guidelines page).
- The rules: `knowledge-curation` is ordered like a law book. `principles.md` ranks seven principles (ethics, scope, a
  real use case, honest evaluation, faithful and unique data, worth benchmarking, the expert state), defines the rule
  strengths (Must, Should, Weigh), how to decide, the tensions between rules, exceptions and amendments, and the
  consistency checks on every decision, the curator's included. Every rule has an ID (`SEL`, `USE`, `LEAK`, `SPLIT`,
  `PROV`, `TP`, `CLEAN`; `task_probes.md` rule N is TP-N, so the citations in the definitions still hold);
  `evidence.md` holds what counts as evidence and what each probe flag can mean. The task and generated-data probes
  print the rule next to each flag (`flag_rules` in their JSON); their numbers are unchanged.
- In this folder: the citations of the old selection criteria and of "leak_checks.md, section 5" in nine `REVIEW.md`
  files name the rule IDs (e.g. LEAK-16 to LEAK-21 in `qsar_oral_toxicity`); `GETTING_STARTED.md` and the README
  describe the new commands.
- The first full review panel ran on `airfoil_self_noise` (a re-check; the definition is unchanged and not rebuilt).
  Its new `REVIEW.md` holds two issues (hold out runs or setups of one airfoil size at one angle; keep the scaled
  target or re-target to the measured level), the `year` field row and the panel's reports, and lists the changes
  that need no decision: `attack-angle` numeric (categorical costs 0.02-0.04 R² on the shipped splits), the target
  named as the source's eq. 19 scaled level, the 62% figure and the chord reason restated, the BibTeX completed. The
  year stays 2014: the rows were digitised in 2006 from the NASA report's figures and first published by UCI. The
  working copy's own `REVIEW.md` is back with one cross-dataset item: the hidden-group probe skips float columns that
  are not whole numbers.

## 2026-10-19 (one source for the curation knowledge; `LEAK_AUDIT.md` and `NEW_DATASETS_ISSUES.md` removed)

Lennart asked for one source of truth for the curation knowledge, shared by all skills and the website, and for the
two extra documents of this folder to go. No container changes and nothing was built.

- The skills: two reference skills hold the knowledge, `.claude/skills/knowledge-curation/` (selection, use case,
  splits, leaks, cleaning and features, task probes, provenance, the verification checklist, writing for the curator,
  and the general probe library) and `.claude/skills/knowledge-data-foundry/` (records, dashboard, the `dataset.py`
  API, the checks and probe commands, this working copy, source access, batch runs, house rules). The workflow skills
  keep only their steps and link the file each step needs. `/verify-dataset` is gone: its checklist is
  `verification.md`, which every workflow runs as its last step, and `/check-candidate` answers "is X ready?". The
  move resolved the contradictions between the old copies (PCA and scaling over all rows, feature engineering,
  impossible values, `Multi-target`, rare classes, where evidence goes) by Lennart's latest decisions, and added the
  review lessons no skill held (the company's own estimate as an input, one scale for a feature whose scale changes,
  the real-world target, cold start against recurring entities, multi-label flags, a rebuild's origin, and how to write
  an issue for the curator).
- The probes: the methods are now a library without Data Foundry imports
  (`.claude/skills/knowledge-curation/scripts/curation_probes/`); the command-line entry points keep their names and
  flags in `.claude/skills/knowledge-data-foundry/scripts/`. The READMEs that name the group-probe path keep the old
  path until their next `dataset check` or build.
- The website: the dashboard's Guidelines page (and the GitHub Pages copy) renders the two knowledge skills from their
  .md files instead of the hand-written `guidelines.html`; `build-site` copies them, and Pages also redeploys when they
  change.
- `LEAK_AUDIT.md` removed: its general findings were already in `leak_checks.md`, its per-dataset findings in the
  records' dated audit lines. Four open findings went into their records as dated assessments for the next pass:
  `thyroid_discordant` (an `age` of 455), `heloc` (588 rows of -9 in every feature), `homesite_quote_conversion` (two
  warnings without a decision), `online_shoppers_purchasing_intention_dataset` (40 exact duplicates).
- `NEW_DATASETS_ISSUES.md` (the report of the 2026-10-07 run) removed. Its open issues are in a `REVIEW.md` in 41
  dataset folders (264 issues, 22 record-field rows); the 6 records that were not added carry theirs in an
  `**Open issues (AI, 2026-10-07):**` block. Settled issues and the run logs were left out; all 40 cross-dataset
  items were closed. `/review-added-datasets` builds its page from these files (`collect_reviews.py`, format in
  `references/review_file_format.md`). A folder's README lists its `REVIEW.md`.
- `digicow_farmer_training_adoption_challenge`: the curation comments no longer cite the removed file (the evidence is
  an assessment in the record); new checksum `v2:6e9e68dd...`, README refreshed, not built.
- `bias_correction_r_bias_correction_r_2`: the record's `Multi-target` tag removed (one target).
- Records (Lennart, 2026-10-19): `required_split` set to the definition's regime in the 34 records that disagreed
  (several values, `?`, `Custom`, empty, or the regime before a re-split such as airfoil_self_noise, superconductivity
  and lgd now grouped), and `Non-IID (Grouped)` / `Non-IID (Temporal)` tags that contradict the definition removed,
  as well as `Larger IID Data` (force_2020, open_university_learning_analytics_dataset) and `New IID` (lgd) on grouped
  datasets.
  `african_credit_scoring_challenge` verified (the AI flag and tag removed, the disclaimer relabelled as an AI summary).

## 2026-10-19 (scaling over all rows: two definitions fixed, the rest kept with notes)

Lennart's marks on the scan of 2026-10-16 (review page, "Scaling over all rows"). A scaling over all rows is a weak
leak: rebuild from unprocessed values when the source has them, otherwise keep with a `Potential leak, kept on
purpose:` note; a reason for `No` only when a strong leak is suspected (rule in the curation guidelines, the leak checks
and the add-dataset patterns). Edited definitions, not built: their READMEs are stale until the next build.

- `sf_permit_time`: `DescriptionIsStandardPhrase` counts the descriptions filed before 2020, the start of the oldest
  test window, instead of the whole table (0.66% of the rows flagged instead of 0.77%; `_make_splits` asserts the
  cutoff). `dataset check`: 0 errors, 0 warnings.
- `home_credit_default_risk`: no statistic over all rows. The kernel's `NEW_INC_BY_ORG` is dropped, `NEW_SCORES_STD`
  stays missing instead of its mean, and the kernel's importance-based feature selection (LightGBM on all labelled
  rows) is removed, so 709 features ship instead of 504. Constant columns and exact copies are dropped (mostly shares
  of the one-hot "nan" category), min/max of one-hot flags become 0/1, inf becomes missing in every numeric column,
  and `FLAG_OWN_CAR` is categorical. The kernel's transductive setting may be revisited. Its 43 normalised building
  columns are kept with a note.
- Kept with a `Potential leak, kept on purpose:` note: `bioresponse` and `taiwanese_bankruptcy_prediction` (min-max
  over all rows), `credit_card_customers` (clipped at whole-file percentiles), `cooking_time_1m`, `delivery_eta_1m`
  and `maps_router_eta_1m` (TabReD's quantile transform, fit rows undocumented), `lung_cancer_epithelial_genexp` (RMA).
- `rosbank1`, `alfa_battle_2_0_task_2`, `anes_voting_2026`: the notes say that choosing codes or questions over all
  rows is a pipeline choice that approximates the task.
- `ieee_fraud_detection` and `kdd_cup_09_appetency` tagged `Anonymized` (their features are masked), as the other
  datasets with undocumented transforms are.
- `sarcoma` record: rebuild the methylation block from the GDC in the next pass.
- `college_scorecard` ships (Lennart's verdict on the review page; record `CC` line). Not built yet.

## 2026-10-16 (the gap between train and test is stored; coad, corporate_credit_rating and lgg retired; college_scorecard SAT back on one scale)

- Split metadata: new `time_gap` / `time_gap_unit` next to the horizon (Lennart's mark on college_scorecard, issue 9).
  A calendar or row window states its gap (`TemporalSplits(gap=...)`); a `unit="unique"` window or a gap built in
  `_make_splits` declares it as `Temporal(gap=..., gap_unit=...)`. Unset fields stay out of the checksum and the saved
  JSON, so containers without a gap keep their checksums; the README shows the gap with the horizon, and the bundle
  check `meta_time_gap_without_time_on` refuses a gap without a time column. Declared on college_scorecard (5 years),
  numerai_v5_2_1m (4 weeks), brazilian_ecommerce (1 month) and sf_permit_time (6 months); stated by their windows on
  rosbank1 (3 months), ieee_fraud_detection and zillow_prize (1 month), onlinenewspopularity (1 week), aeolus_1m,
  bias_correction_r_bias_correction_r_2, g_research_crypto_forecasting_1m and rossmann_store_sales (1 day). These 12
  get new checksums at the next build; their rows and splits do not change.
- Retired by Lennart (records `No`, `Data Quality Issue`; folders removed, `v2_path` cleared; the definitions stay in
  git at 2475ea2; none was built). 173 definitions remain.
  - `coad_colon_adenocarcinoma`: the MLOmics release z-scored every feature over all 260 patients, test rows
    included, a transductive leak. New record `tcga_coad_molecular_subtype` for a rebuild from the GDC's per-sample
    files with the same task decisions. The rule (source-side statistics over all rows are a leak, labels or not) is
    in the leak checks and the add-dataset patterns.
  - `corporate_credit_rating`: 17% of the labels that could be checked against the agencies' own histories are a
    bond's or loan's rating, not the company's, and the uploader's build drops Moody's grades and delisted
    companies. New record `corporate_issuer_credit_rating` for a rebuild from the agencies' Rule 17g-7(b) histories
    and SEC EDGAR.
  - `lgg_low_grade_glioma`: stays `No` as decided on 2026-10-12 (methylation of other patients, gene names that do
    not describe the values); its expression values also look standardised across patients.
- `college_scorecard`: SATMT25, SATMT75 and SAT_AVG are back (Lennart). From the 2017 cohort on they are on the
  redesigned SAT; the College Board's concordance tables (`sat_concordance.csv`, May 2016) put them back on the old
  scale. Untuned LightGBM R² on the 2018/2017 windows: 0.798/0.808 converted, 0.783/0.802 as published, 0.796/0.809
  without SAT. Record: the `Non-IID (Grouped)` tag removed (the task is temporal). Not built; `dataset check` clean.

## 2026-10-15 (coad_colon_adenocarcinoma: review marks; a feature-selection task probe)

Lennart's marks on the review page of the 2026-10-07 run, verdict still open. No change to the definition.

- Record: `problem_type` Multiclass Classification. The three blocks stay (36,355 features): every relevant feature is
  kept however wide the table, and a model's feature cap is no argument (rule in the add-dataset patterns and the
  run report format). The release's standardisation over all 260 patients cannot be undone from the release (open
  on the review page).
- `task_probes.py`: on more than 1,000 model inputs a fourth family, `selected_linear` (the linear model on the 500
  inputs of the strongest univariate F-test, chosen inside each training fold). On coad it scores skill 0.381
  against 0.111 for the linear model on all inputs (random forest 0.404); no flags.

## 2026-10-15 (churn_telco_south_asia ships: impossible values missing; churn timing unknown)

Lennart's marks on the review page of the 2026-10-07 run (issues 1 and 6) and his verdict: ship. Edited `dataset.py`,
not built (checksum `v2:4708a007…`); `dataset check` 0 errors, 0 warnings.

- `network_age` is missing for the 5 churners with a negative value (-8 to -2 days), and `aug_fav_a` "0" (59
  subscribers, an undocumented code absent in September) is missing. The undocumented on-net and off-net unit,
  complaint counts from 1 and the September shift to ufone (it follows activity in both classes) stay as published.
- Both papers of the authors (IntelliSys 2017, Neural Computing and Applications 2020) are read; neither says when
  churn was observed. The task may be problematic and is kept for now: the notes state it as a potential leak kept on
  purpose (churn inside August-September would make the usage totals end at the outcome, as in iranian_churn), the
  task summary's fit stays `approximate`, and it is to be revisited if the churn can be dated.

## 2026-10-15 (cdc_diabetes_health_indicators retired: wrong task)

- `cdc_diabetes_health_indicators` retired (record `No`, `No Good Target / Scientific Discovery`; folder removed,
  `v2_path` cleared; the definition stays in git history at bb3baa3; it was never built). The label is "ever told you
  have diabetes", a diagnosis made a median of 10 years before the interview, predicted from answers of the same
  interview: no decision is made with that prediction. The use the sources name is screening, which needs undiagnosed
  adults as positives; BRFSS cannot identify them, so they sit in the negative class. The rule is now in criterion 3
  of the curation guidelines. A screening task on NHANES, with lab-measured undiagnosed diabetes as the label, is
  checked as the new candidate `nhanes_undiagnosed_diabetes`. 176 definitions remain.

## 2026-10-15 (caracas_cervical_cancer and breast_cancer_prediction ship)

Lennart's marks on the review page of the 2026-10-07 run. Not built.

- `caracas_cervical_cancer` ships: impossible answers become missing, the rows stay (2 first intercourses
  after the current age, 2 STD diagnoses longer ago than the patient's age); the other contradictions stay as
  recorded. The STD flags stay one yes/no category each (multi-label; 9 patients have two or three types, not 43:
  `std_condylomatosis` is the parent of two subtypes). Rows and splits unchanged; `dataset check` 0 errors,
  0 warnings. The record loses the `Multi-target` tag.
- `breast_cancer_prediction` ships.

## 2026-10-15 (breast_cancer_prediction: one exam per woman, IID; probe fixes)

Lennart's marks on the review page of the 2026-10-07 run (issues 1, 2, 3, 6 and 8), verdict still open. Edited
`dataset.py`, not built (checksum changes); `dataset check` 0 errors, 0 warnings (two accepted), 1 info.

- One exam per woman, her earliest in the sample, with IID folds instead of grouping by woman: 36,714 rows and 239
  of the 259 cancers (the 20 women with cancer and several exams are positive only on their last exam). Untuned
  LightGBM scores alike either way (ROC AUC 0.928 earliest exam, 0.923 latest, 0.925 all exams grouped).
  `dataset_duplicate_rows` (repeated coarse profiles of different women) is accepted with that reason.
- The BI-RADS readings stay features: tabular risk models use them in practice. The curation guidelines (and
  `guidelines.html`) now carry that exception to the image-scoring rule.
- Record: `year` 2014; the dead datahub link replaced by the BCSC page.
- Tooling: the leak, group and task probes load only the named folder (`--all` skips folders that do not import);
  the linear models of the task and group probes one-hot encode categories. The review page labels its marks by what
  they do, and record-field disagreements go only into its field table.

## 2026-10-15 (review verdicts: bias_correction and brazilian_ecommerce ship; churn_telco_nigeria renamed)

Lennart's verdicts on the review page of the 2026-10-07 run, none built yet:

- `bias_correction_r_bias_correction_r_2` and `brazilian_ecommerce` ship. brazilian_ecommerce ships as implemented
  (delivery time at checkout, a one-month label gap, Olist's promised date as an input); its record's year is now
  2018.
- `churn_telco_nigeria` is `No` + `Duplicate` (the DSN files are the SATO 2015 rows of `churn_telco_south_asia`) and
  is renamed `churn_telco_south_asia_duplicate`; `churn_telco_south_asia`'s note names the new record (its checksum
  changes, `v2:e7577332…`; not built). The local downloads of `churn_telco_nigeria` and `churn_telco_europa` (which
  held customers' national ids and phone numbers) are deleted.
- brca_breast_cancer, central_international_medical_college_and_hospital_health_risk_prediction and
  churn_telco_europa: their `No` of 2026-10-12 is confirmed.

## 2026-10-15 (bias_correction_r_bias_correction_r_2: rows without an LDAPS forecast dropped; probe and test fixes)

Lennart's review of the 2026-10-07 run (issues 4, 6 and 7 of NEW_DATASETS_ISSUES.md). Edited `dataset.py`, not
built (checksum `v2:07d8e9f7…`, was `v2:41fdfb3c…`); `dataset check` 0 errors, 0 warnings.

- The 75 station-days of the three days without an LDAPS run (2013-08-10, 2016-07-31, 2016-08-20, all on the
  training side) are dropped: the task corrects the LDAPS forecast, and without one there is nothing to correct.
  7,648 rows remain. The mean of untuned CatBoost, LightGBM and ridge still beats per-station MOS on 7 of 9 windows
  (RMSE 0.785 against 0.823); the decision text gives the new numbers.
- `splits_comment` is a text block again (it was one string to avoid the dedent gap fixed on 2026-10-12).
- The task probes flag `no_spread` and `unstable`: LightGBM falls just below the training mean in the oldest window
  (skill -0.07) and beats it on the other 8; kept, as `curation_comments` says.
- Tooling: `tests/test_v2_datasets.py` checks each folder's import in its own test, so a half-filled scaffold no
  longer stops the collection of all; `task_probes.py` counts the standard-error part of `unstable` on a temporal
  task only when the best family loses to the dummy on a window, and its JSON lists the skill and the dummy's loss
  per split.

## 2026-10-15 (ashrae_great_energy_predictor_iii_1m: readings in kWh, recording errors dropped)

Lennart's review of the 2026-10-07 run (issues 2, 3, 4 and 8 of NEW_DATASETS_ISSUES.md): ship, as one temporal
task, cleaned to the state an expert would ship. Edited `dataset.py`, not built (checksum `v2:67c30a35…`, was
`v2:858c1cad…`); `dataset check` 0 errors, 0 warnings.

- The readings come in kWh from BDG2's raw meter files (four new raw files and BDG2's building metadata, pinned to
  the commit of kaggle.csv). The competition kept each site's own unit (ton-hours, pounds of steam, mmBTU, kBTU);
  BDG2's values are the Kaggle reading over one constant factor per meter in 99.9% of the hours. Site 0's kBTU
  conversion is part of it, so `KBTU_TO_KWH` is gone.
- `recording_errors` drops, besides site 0's 2016 gap and the electricity zeros: a cooling or heating plant at 0 for
  48 hours or more in its season (383,406 hours), the repeats of a reading stuck for a week or more (618,666 hours,
  mostly site 5's electricity in March-November 2017) and building 1099's steam unit error (3,332 hours). 1,701,150
  hours dropped (4.2%), 39,062,170 kept. 94.5% of the 2016 hours dropped are on the 1st place team's hand-made list
  of bad readings. A decision table counts the meters per unit, another the hours per rule.
- Issue 2 (scope): LightGBM with 1,000 trees beats the best naive forecast (each meter's hour-of-week profile from
  the same month a year earlier) by 0.10-0.14 RMSE per window, and one model per site only matches one large model,
  so the meter types and sites stay one task. The record holds the numbers.
- The record lists only the temporal regime (`tags`, `required_split`). The suspended v1 notebook
  (`datasets/_maintenance/_suspended/ashrae_energy_predictor/`) is removed; the definition here replaces it.

## 2026-10-14 (claims: `claimed_by` on WIP records)

- A WIP record now names its holder in `claimed_by` (curation tooling, review reasons `wip_unclaimed` and
  `claim_without_wip`); the 51 records of the 2026-10-07 run under Lennart's review carry `claimed_by: Lennart`.
  These first claims reach `main` with this branch's PR; from now on a claim goes to `main` in a small PR of its own.
  GETTING_STARTED.md (section 7), the triage, add-dataset and review skills describe the flow: claim on `main`
  ahead of the work, work on a branch, release with the PR that brings the work to `main`.

## 2026-10-14 (`_too_late_to_add` removed)

- `datasets/_maintenance/_out_of_scope/_too_late_to_add/` is deleted: its three v1 notebooks
  (african_credit_scoring_challenge, infrared_thermography_temperature, phiusil_phishing) are superseded by their v2
  definitions in this folder (added on 2026-10-07). Their records no longer carry a `notebook_path`; the notebooks
  stay in the git history (de9e6ad). `datasets/_maintenance/_deprecated/README.md` no longer lists the bucket.

## 2026-10-14 (rebuild: apistox and drug_induced_autoimmunity_prediction without the SMILES)

- Rebuilt with `build_all.py --only` from the uncommitted tree (`git_sha` de9e6ad-dirty): 2 of 2 ok, both containers
  reload with their checksums, no new or open warning; a check build from only the traced raw files gives the same
  checksums. New UUIDs: `apistox` 01a13aff-7eeb-7f10-a83c-d760795b95d5 (its first build),
  `drug_induced_autoimmunity_prediction` 01a13aff-7235-73c3-932c-785cd540127b. The superseded drug_induced container
  of 2026-10-06 (01a111fc-d491-7412-a5c5-884df72be349) is deleted; BeyondArena's pinned container is another one.
  qsar_bioconcentration waits for its shipping verdict and stays unbuilt.

## 2026-10-14 (SMILES become RDKit descriptors; the string is dropped)

Lennart's decision on apistox's issue 1 of the 2026-10-07 review page: one way to ship a molecule, the same for every
SMILES dataset. A SMILES holds the whole structure (as character n-grams alone it scores ROC AUC 0.69 to 0.77), but next
to descriptors it adds nothing. Untuned LightGBM on the first 15 splits of each definition (apistox: its 4 windows),
descriptors only / with the SMILES as character 2-4-grams (TF-IDF, 64 SVD components) / with a Morgan fingerprint (1,024
counts): drug_induced_autoimmunity_prediction 0.835 / 0.810 (worse on 15 of 15 splits) / 0.849; qsar_bioconcentration
(macro AUC) 0.735 / 0.723 / 0.743; apistox 0.838 / 0.848 (standard error 0.023 over its 4 windows) / 0.853. TabArena's
default text embedding of the SMILES scored ROC AUC 0.58 alone on apistox. Fingerprints stay out (a gain of 0.01 to
0.015 for about 1,000 sparse columns).

- New `data_foundry.v2.rdkit_descriptors` (`src/data_foundry/v2/chemistry.py`, tests in `tests/test_v2_chemistry.py`):
  RDKit's 2D descriptors of a SMILES column as `rdkit_*` columns, constant and copied descriptors left out, RDKit
  2026.03.6 pinned in the `build` extra (another version is an error). It was apistox's own function.
- `apistox`: the descriptors come from the shared helper (same 199 columns) and `SMILES` is dropped, and with
  it the accepted `dataset_identifier_column` warning. 1,035 rows, 204 features; the task probes still flag `unstable`
  (LightGBM ROC AUC 0.82, standard error 0.066). Not built yet.
- `qsar_bioconcentration`: RDKit's descriptors of the repaired SMILES (193 columns) join the source's 9 Dragon
  descriptors, and `SMILES` is dropped with its accepted warning. Macro AUC with LightGBM 0.735 -> 0.752 (better on 13
  of 15 splits). The 9 descriptors gave 61 chemicals the values of another (14 of them with another class); with
  RDKit's, every chemical has its own (decision table). 776 rows, 202 features; no task-probe flag. Not built yet.
- `drug_induced_autoimmunity_prediction`: `SMILES` dropped; the source's RDKit descriptors stay. Without the SMILES 9
  pairs of stereoisomers share every descriptor (PubChem names: quinine and quinidine, and lovastatin, fluticasone
  propionate, enalapril, fluvastatin, lisinopril, pravastatin, carbidopa and streptomycin each entered twice with other
  stereo marks; 3 pairs across the source's train and test files). One row of each pair with one label is kept, both
  streptomycin rows (one positive, one negative) are dropped, as for qsar_oral_toxicity: 597 -> 587 drugs, 140
  positive (decision table). Its open `dataset_identifier_column` warning (the SMILES) is gone. New checksum (rebuilt, next entry
  above).
- Curation guidelines (and the dashboard's guidelines page) and the add-dataset patterns: a SMILES column becomes
  `rdkit_descriptors` and is dropped, then check for stereoisomer copies. The verify-dataset task-probe cases table
  has apistox's new numbers.

## 2026-10-14 (apistox shipped; string columns in the probes; the review page as a skill)

- `apistox`: Lennart's verdict on the 2026-10-07 review page is ship. Record follow-ups: the reference is the
  published data descriptor (Scientific Data 12:5, 2025) instead of the preprint, and the licence history is noted
  (CC BY-NC 4.0 now, CC BY 4.0 in Zenodo v1); `original_source` already said Other. Its task summary joins the
  task-summary review page for Lennart's marks. Not built yet.
- Probes: `leak_probes.py` now also fits each string column of more than 50 values alone as text, and all features
  with those columns (TF-IDF + SVD fitted on the train side), so a text or a SMILES whose content gives the label away
  shows up; before, string columns were only checked for copies. `task_probes.py` encodes strings that are mostly one
  token (a SMILES, a code) by character 2- to 5-grams instead of words, which matched only whole repeated values.
  apistox: the SMILES alone ROC AUC 0.733, all features 0.874, with the SMILES 0.894;
  drug_induced_autoimmunity_prediction: 0.730, 0.817 and 0.814.
- New skill `review-added-datasets`: builds the curator's review page for a batch of added datasets from the run
  report (`build_review_page.py`, template, report format, tests in `tests/test_review_page.py`), locally or as a
  Claude artifact, and says how to read and apply the decisions. The 2026-10-07 page is now built by it.
  `markdown-it-py` joins the `curation` extra. CLAUDE.md, AGENTS.md, GETTING_STARTED.md and the add-dataset and
  triage skills describe the whole pipeline (AI triage, the curator's check, AI adds, the curator reviews, build). GETTING_STARTED.md leads with that
  workflow as the recommended one (the batch route first, one dataset by hand second).
- Curation guidelines: PubChem's literature endpoint answers automated requests with a reCAPTCHA; use PUG REST and
  PUG-View.

## 2026-10-14 (rebuild: the 15 datasets whose data, splits or score changed in the review)

- Rebuilt with `build_all.py --only` from the uncommitted tree (`git_sha` f93df19-dirty): 15 of 15 ok, every container
  reloads with its checksum, no new warning against the committed READMEs; 101 s of build time, peak 6.2 GB. A check
  build from only the traced raw files gives the same checksums for all 15. New UUIDs:
  `california_house_prices_2020` 01a13a7d-c063-762b-b7dc-6a2ca7c1ce3a, `cirrhosis_patient_survival_prediction`
  01a13a7d-c2bd-721a-88c1-f86443866b1e, `concrete_compressive_strength` 01a13a7d-c2ed-79de-abb8-3476f95e6667,
  `fiat_500` 01a13a7d-c2b9-7b23-b0e5-6674aebfe128, `food_delivery_time` 01a13a7d-c2cc-70a6-b90d-08296c319c01,
  `heart_disease_va_long_beach` 01a13a7d-c2bc-7803-9ff6-e0e192d554de, `hiva_agnostic`
  01a13a7d-c4ee-761a-9292-ce1cd880e6c6, `hr_analytics` 01a13a7d-c2d4-7c87-a495-ce69f1b8a4c4,
  `mercedes_benz_greener_manufacturing` 01a13a7d-bd39-75dc-a072-0eebbfca32cb, `obesity_estimation`
  01a13a7d-c2ba-7a4d-bb80-1eb0032878a9, `pva_revenue_prediction_kddcup98` 01a13a7d-f16c-7ca9-ac9e-41670aefdb4e,
  `qsar_biodeg` 01a13a7d-c2bf-742d-b04d-f9b569da1f3d, `santander_transaction_value`
  01a13a7e-21ec-73e1-9f26-93bf3dd5ae2b, `sberbank_housing_market_forecasting` 01a13a7d-c2eb-7775-8b3c-17b7b9a68ca7,
  `website_phishing` 01a13a7d-c2c0-77e5-80e6-a355a6e11902.
- Task probes on the 15 built containers: no flag except `hr_analytics` `no_spread` (accepted above).
- The superseded containers of these 15 (about 100 MB) were deleted once the checks above passed (Lennart). 76 of
  the 124 built definitions are still stale (notes, tags or summaries changed since their build), so the table shows
  "not built" for them.

## 2026-10-14 (concrete_compressive_strength grouped by mix; the hidden-group probe checks composite keys)

- `concrete_compressive_strength`: grouped by mix (was IID, the split shipped in TabArena v0.1 and BeyondArena;
  rebuild needed). The 1,030 tests are 428 mixes, a mix being its amounts of the seven ingredients; 182 mixes are
  tested at several ages (up to 20 tests), and on the shipped random splits 73% of the test rows had their mix in
  training at another age. The new group column `mix` is built from identical values in the seven ingredient
  columns and is no feature; 10 x 3 grouped splits, 142-143 test mixes per fold. R^2 random against grouped:
  LightGBM 0.925 / 0.874, MLP 0.916 / 0.838, ridge 0.816 / 0.804; the ranking changes. Decision: Lennart, record
  `concrete_compressive_strength.md`. `dataset check`: 0 errors. Regime updated in `README.md`.
- Probes: `hidden_groups.py` missed concrete because it only tests single columns (the fractional ingredient amounts
  are no candidates) and its near copies need 10 informative columns. It now also checks keys of all columns but one
  (two when none counts and the data is small enough): rows identical except in an age, a time or a frequency. A key
  counts when its rows that differ are at least 10% of the rows and four times the share with independent columns,
  it holds a column of at least 20 values, and keys over 100 rows are left out. Over all 177 definitions the keys hit
  concrete `(all but Age)`, airfoil `(all but frequency)` (its run) and amazon_employee_access `(all but RESOURCE)`
  (next to its `MGR_ID` hit, no action on 6 Oct); details in the verify-dataset skill's `references/task_probes.md`
  (hidden groups).

## 2026-10-14 (task summaries review: Lennart's decisions on the open questions)

- `mutual_funds_india` retired (record `No (Retired)`, `No Good Target / Scientific Discovery`; folder removed,
  `v2_path` cleared; the definition stays in git history at f93df19). The label is the trailing 3-year return at one
  snapshot (April 2023), a window all funds share, so no decision uses the prediction. 124 of the 125 datasets built
  on 2026-10-06 remain, 177 definitions in all; counts updated in `README.md`, `LEAK_AUDIT.md`, `datasets/README.md`.
- Changes to rows, labels or splits (rebuild needed):
  - `obesity_estimation`: the 10 exact copies among the 498 real answers are dropped (488 rows). Each repeats all 16
    answers, age, height and weight, and 4 of the 8 groups are neighbouring rows: one person sending the form again.
  - `hiva_agnostic`: the challenge's 384 labelled validation compounds are added (4,229 compounds, 149 active); every
    descriptor that copies an earlier one is dropped (188; a fixed list dropped 99 of them before). The
    `dataset_pure_feature_value` warning is gone.
  - `california_house_prices_2020`: the 2,480 homes whose last sale is on or after their listing date are dropped
    (the listing describes an earlier sale; 125 give the predicted price as the last sale price). 39,048 rows; LightGBM
    RMSE on the shipped windows 0.196 before, 0.140 after. Listings older than 6 months stay.
  - `sberbank_housing_market_forecasting`: the 1,126 sales whose build year is after the sale stay (1,124 look like
    flats sold before completion). 28,321 rows.
  - `food_delivery_time`: 424 restaurant latitudes (159 longitudes) get their sign fixed; the 3,630 restaurants at
    (0, 0) stay; the notes say the delivery point is the restaurant plus one of 12 fixed offsets.
  - `website_phishing`: binary, phishing (702) against legitimate (548); the 103 suspicious sites are dropped (the
    donors' judgement of the same nine signals, ROC AUC 0.987 from them). The signals keep their raw codes -1/0/1,
    whose documented direction does not match the data. Metric `roc_auc`. `dataset_pure_feature_value` (all 167
    sites with `popUpWidnow` = 1 are phishing) is accepted: the same reversed coding, a page property.
  - `cirrhosis_patient_survival_prediction`: a new task. It regressed the log time to death over the 161 patients
    who died; with follow-up ending in July 1986 for all, a late patient entered only with an early death (right
    truncation). Now binary, death or liver transplant within 5 years of registration (`roc_auc`), over the 304
    patients registered early enough to be followed 5 years (107 events), with the registration order taken from the
    IDs. Untuned ROC AUC 0.87-0.89; registration order alone 0.52. Back on the review page for Lennart's marks; the
    precedent in the add-dataset patterns (§D.14), the leak-check table and `LEAK_AUDIT.md` now describe it as right
    truncation.
  - `hr_analytics`: built from the train file of Analytics Vidhya's Student DataFest 2018: The Data Supremacy
    (18,359 enrollees, 13.2% looking for a job change; source Other, the contest page, year 2018, licence unknown).
    Kaggle's `aug_train.csv` (19,158 rows, 24.9%) adds 2,623 rows of the hackathon's unlabelled test file, all
    labelled 1, whose labels do not behave like real ones. Untuned ROC AUC 0.62-0.63 instead of 0.80; the task probes
    flag `no_spread` (LightGBM +0.012 over random forest), accepted by Lennart (a real signal with a low
    ceiling; row in the task-probes cases table).
  - `fiat_500`: one row per car, its first listing (1,434 of 1,538 rows). 104 rows repeat the model, engine power,
    age, mileage and owners of another: 18 exact copies, most one results page after the first, and cars with an odd
    mileage listed at up to 9 places a median 396 km apart.
- Metadata and notes only:
  - `emscad`: the `ForcedIIDFromTemporal` tag of the previous entry is removed again (the grouped split marks the task
    as Non-IID); a note says the lost dates could also have served modelling.
  - `bank_customer_churn`: licence `None` (Kaggle names none), `meta_license_unknown` accepted.
  - `jm1`: the source URL is the right PROMISE page (it serves the file over http, 404 over https); the download is
    OpenML 1053, byte-identical to it, with a tested command.
  - `labour_inspection_compliance`: the notes say January 2012 to June 2019 (the Dataverse description).
  - `lending_club`: the always-empty joint-applicant fields are no longer built; same data (609,544 x 82). Typos.
  - `ljubljana_breast_cancer`: the notes say the bands become their midpoints.
- Nothing of these is open on the review page any more; `hr_analytics` and `cirrhosis_patient_survival_prediction` got
  Lennart's agreement on their new versions.

## 2026-10-14 (task summaries review: the side findings fixed)

Lennart's marks and notes on the review page (scope: the 125 built datasets and the 2026-10-07 run's `ship` verdicts,
129 definitions). The findings of 54 datasets are settled, most by a fix in the definition, the record or both;
`dataset check` gives 0 errors on each edited definition. Nothing is rebuilt.

- Changes to data or scores (rebuild needed):
  - `pva_revenue_prediction_kddcup98`: the birth-date filter (`.str.endswith("00")` on the zero-padded DOB) dropped
    every donor without a birth date (DOB 0); now only the 2 rows with birth month 00 go and a missing DOB stays
    missing. 191,769 rows instead of 144,095.
  - `qsar_biodeg`: `biodeg.csv` has no header row and the first chemical was read as one; now `header=None`, 1,055
    rows with 356 readily biodegradable, as UCI lists.
  - `heart_disease_va_long_beach`: cholesterol 0 (49 rows) and resting blood pressure 0 (1 row), an undocumented
    missing code, become missing; scores unchanged.
  - `santander_transaction_value`: metric `rmse` instead of `rmsle`. The stored target is already log1p, so `rmsle`
    logged it a second time; RMSE on the stored target equals the competition's RMSLE. This dataset's scores change.
  - `mercedes_benz_greener_manufacturing`: `data_tags` listed `Non-IID` by hand, which turns off the automatic
    regime tags, so the metadata missed `Temporal`; now `("Anonymized",)`.
- Tags: `ForcedIIDFromTemporal` for `home_credit_default_risk` (the `DAYS_` columns are relative to the
  application), `santander_transaction_value` (1,415 row pairs hold the same series shifted by one step),
  `taiwanese_bankruptcy_prediction` (1999-2009, no year per row) and `emscad` (no dates, grouped by poster).
  `sepsis_prediction_1m` keeps its hand-written regime tags, with a code comment why.
- Sources and metadata:
  - `miami_housing`: source OpenML (43093, 2021-09-24, the first upload); the Mayer et al. 2021 citation OpenML
    asks for is added.
  - `sberbank_housing_market_forecasting`: it cited the Home Credit competition, now the Sberbank one.
  - `immoscout_german_house_prices`: year 2020 (the scrape date); a note names the first upload, the deleted Kaggle
    dataset `german-house-prices`.
  - `cirrhosis_patient_survival_prediction`: licence CC BY 4.0 (it said `IID`).
  - `bank_customer_churn` year 2022; `cardiotocography` source_url as a DOI link; `clock_protein_toxicity` domain
    chemistry & material science.
- Notes or summaries now match the code, or state what it does: `5g_energy_consumption`, `anes_voting_2026`,
  `bad_customer_detection`, `climate_model_weather_forecasting_1m`, `consumer_complaints_1m`, `cooking_time_1m`,
  `credit_approval`, `delivery_eta_1m`, `dementia_prediction`, `diabetes_130_us`,
  `drug_induced_autoimmunity_prediction`, `early_stage_diabetes_risk_prediction`, `ecoli_proteins`,
  `eryhemato_squamous_disease`, `fiat_500` (notes written; they were `N/A`), `forest_fires`,
  `garments_worker_productivity`, `heloc`, `hepatitis_survival_prediction`, `hiva_agnostic`,
  `home_credit_default_stability_1m`, `hotel_booking_demand`, `mercedes_benz_greener_manufacturing`, `musk`,
  `naticusdroid_android_permissions_dataset`, `porto_seguro`, `qsar_tid_11` (names the target, human thrombin),
  `sberbank_housing_market_forecasting`, `sepsis_prediction_1m`, `coffee_rating_prediction`.
- Checks the review asked for, with no change to data:
  - `heart_disease_cleveland`: `ca` and `thal` come from noninvasive tests before the angiography (Detrano et al.
    1986), so no leak.
  - `wine_world_cost`: no description states the wine's price; removing every sentence with price or value words
    moves R² from 0.724 to 0.721.
  - `qsar_fish_toxicity`: the 24% of rows that share their descriptors are isomers with different LC50; one row
    per vector gives R² 0.571 against 0.577. The record's "might have a leak" is removed.
  - `obesity_estimation`: the first 498 rows are the real answers (their class counts equal Fig. 1 of the data
    paper).
  - `heart_failure_followup_survival`: whether follow-up ended on one date for all cannot be determined; the
    summary says so.
- Records: `lung_cancer` (original source: the PNAS 2001 supplement), `qsar_aquatic_toxicity` (problem type
  Regression), `regensburg_pediatric_appendicitis` (source Other, Zenodo first), `sf_permit_time` (the CC's windows),
  `otto_group_product_classification_challenge`, `credit_approval`, `eryhemato_squamous_disease`, and the records
  of the datasets above, plus assessments for `hr_analytics`, `website_phishing` and `mutual_funds_india`.
- Open, on the review page with evidence and a proposal: `mutual_funds_india` (retire), `hr_analytics` (build from
  the hackathon's train file), `website_phishing` (binary, raw codes), `sberbank_housing_market_forecasting` (keep
  the 1,124 presales), `immoscout_german_house_prices` (confirm the source reading), and from before
  `california_house_prices_2020`, `concrete_compressive_strength`, `food_delivery_time`,
  `cirrhosis_patient_survival_prediction`, `emscad`, `fiat_500` and the `bank_customer_churn` licence.
- 90 of the 125 built definitions no longer match their build (64 before), so the table shows "not built" for them
  until the rebuild.

## 2026-10-14 (task summaries: `task_summary` in every definition)

- New in Data Foundry v2: `task_summary = TaskSummary(...)`, the first attribute of a definition and the first README
  section ("In brief"): the question, the use case (who uses the prediction, when, for which decision), one row, what
  is predicted, what is known then, what the test data stands for and our changes, then the judgement `fit`
  (`direct`, `approximate` or `none`) with its reason. Not stored in the container, so no checksum changes.
  `dataset check` reports `definition_summary_missing` and `definition_no_use_case` (errors) and
  `definition_summary_long` (warning, a field over 70 words). The format, field rules and examples are in the
  add-dataset patterns ("In brief"); verify-dataset checks it as rubric item 16; the template scaffolds it.
- All 178 definitions have one: seven pilots written by hand, the rest by nine writers from each definition, its
  notes, README and record, checked field by field against the definition. Proposed fits: 82 direct, 94 approximate,
  2 none (mutual_funds_india: the label is the trailing 3-year return of one shared window; cirrhosis_patient_survival_
  prediction: only patients who died before follow-up ended are in, which the 2026-09-30 decision kept on purpose).
  The two `none` definitions fail `dataset check` until Lennart decides. The review page:
  https://claude.ai/artifact/JFjHwm9PKaVQYjHWrHHHkG (summary first, then the proposed judgement, then the marks).
- The writers' side findings (two bugs that change data: qsar_biodeg reads its first chemical as the header row,
  pva_revenue_prediction_kddcup98 drops every donor without a birth date; about seventy mismatches between notes,
  code, record and README, and unstated facts) are listed per dataset on the review page; the next entry lists the
  fixes.
- All READMEs regenerated with `dataset check` (no build), so each now opens with its summary.

## 2026-10-14 (analcatdata_supreme retired: no use case)

- `analcatdata_supreme` retired (record `No`, `No Good Target / Scientific Discovery`; folder removed, `v2_path`
  cleared; the definition stays in git history at 86272ac). Its label counts Congress's responses to a Supreme Court
  ruling in one calendar window, 1979-1988, shared by rulings of 1953-1988, not in a fixed time after each ruling, so
  the task cannot stand for forecasting the response to a new ruling; it only looks back at which rulings drew
  responses. The rule is now in criterion 3 of the curation guidelines. 178 definitions remain, 53 of them unbuilt.

## 2026-10-13 (alfa_battle_2_0_task_2: features of the top solutions)

- The organizers' 127-feature baseline is replaced by the aggregates the competition's top solutions share (1st place
  and 4th private place slides, 9th place code): 513 features over amounts restored to rubles
  (`exp(amnt * 17.8209) - 1`; 98.8% whole rubles) - amount, gap and recency statistics; count share, amount share and
  mean amount per value of ten coded columns and the 30 most frequent `mcc` and `card_type` codes; distinct values,
  mode and last values; money in against out, salary-like inflows and twelve 30-day blocks; daily activity; a balance
  proxy; the last 30 and 90 days. Label-based encodings, embeddings and sequence-model scores stay out.
- Untuned LightGBM on the shipped windows: ROC AUC 0.787 / 0.771 / 0.772, against 0.774 / 0.757 / 0.763 with the
  127. The leak probes find nothing to answer (single features at most 0.614, no exact copies); the task probes raise
  no flag (50k rows per side: LightGBM and linear 0.744, before 0.724 and 0.705). `dataset check`: 0 errors, 0
  warnings; peak 16 GB, 11 minutes with `_prepare_raw_files`. Checksum `v2:0329b674…` (not built).
- The notes' "top teams reached 0.776 with aggregates alone" was 9th place; 1st place's boosting reached 0.780.
- Record: `domain` finance, tag `Non-IID (Grouped)` removed (clients are a split filter only), the ODS.ai page added.

## 2026-10-12 (aeolus_1m: Lennart's review; two-week windows, history from 2023)

- Test windows: two weeks instead of one (2024-12-18..31, 12-04..17, 11-20..12-03; 25.8%, 16.7% and 17.3% late;
  258,551, 256,013 and 269,272 flights). Two of the three newest weeks were the holiday peak (26.5% and 25.1% against
  20.8% for 2024); now one window is.
- History: flights from 2023-01-01 on (12,930,302 of 54,674,003; `HISTORY_START`, and `_load_raw` reads only them),
  each train side a random 1M of them. TabReD's random sample of all nine years put about 11.5% of each train side in
  2024 and mixed in COVID-19; a model refit every two weeks trains on recent data with the previous holidays, and
  the authors' own benchmarks use 2024 alone. The per-week comparison of history pools did not decide it (each pool
  best in one week); on the new windows all nine years and 2023 on score alike (untuned LightGBM ROC AUC 0.632 /
  0.609 / 0.620 against 0.625 / 0.613 / 0.622).
- Gone with the history: the precipitation code (2016-2018) and its decision, and the one flight recorded twice
  (2018). Weather timing, probes and notes recomputed: destination weather after the departure for 1.94% of the
  flights (0.9-1.0% per window), all destination weather worth 0.006-0.024 ROC AUC; task probes no longer flag
  `no_spread`. A check peaks at 9 GB instead of 35 GB. 1,785,315 rows; checksum `v2:d04fe7bd…` (not built).
- Kept as implemented: target `ARR_DEL15` (record `problem_type` Binary Classification), the weather as released,
  the flight number as a categorical. The release's data problems are noted only. `airlines` and
  `airlines_depdelay_10m` get a dated note that aeolus covers US flight delays.

## 2026-10-12 (account_debt_south_africa: Lennart's review)

- Tagged `ForcedIIDFromTemporal`: the file is one extract without dates, so the bad-debt status at the extract stands
  in for the forecast the data card aims at. The split stays IID (a municipality scores its own accounts); a new
  bullet gives the cost for a municipality not in the data, which has no column: LightGBM ROC AUC 0.877 random,
  0.843 by file blocks of 2,500 rows, 0.786 by thirds of the file.
- `TotalElectricityBill` and `HasIDNo` stay, with rewritten bullets: the electricity signal is mostly whether the
  municipality bills it at all (no trace of cut-offs within the window), and the data card describes the ID number
  as a property of the holder. The anomaly bullet now names the Unknown-category run at the end of the file (rows
  134,192-138,276), which stays. Notes shortened to 493 words; checksum `v2:14c792e2…` (not built).

## 2026-10-12 (few_minority decisions: alvin retired, seven kept; three more sources set to the first publication)

- `alvin_smart_money_management_classification_challenge` retired (record `No`, `Too Small`; folder removed,
  `v2_path` cleared; the definition stays in git history at 86272ac). Only Train.csv has labels, so its three windows
  hold 27-41 test purchases from 5-12 users, Shopping has 2 test rows over all windows, and the 8 rows of the rarest
  classes carry 51-54% of window 1's log loss. 179 definitions remain, 54 of them unbuilt.
- Kept after the multiclass `few_minority` flag (a dated note in each record): forensic_glass_identification,
  ljubljana_primary_tumor, mic, sarcoma, micro_mass, asp_potassco_classification and
  force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition. Their short classes are 0.7-18%
  of the test rows and carry 3.9-25% of a random forest's log loss; force_2020's two classes have thousands of rows
  and miss a fold only because the well split leaves them out (already accepted as `splits_test_class_missing`).
- The rule (Lennart): a short class in a multiclass task is `Too Small` only when its rows decide the score or a fold
  holds a handful of units in all. It is rule 8 in the verify-dataset `task_probes.md`, with case rows for the eight,
  and in the `Too Small` paragraph of the curation guidelines.
- `source` now names the first publication for three built definitions the source sweep had left as UCI; each
  downloads UCI's copy, and its `download_description` says so. Records follow (`original_source: Other`, the link
  added). All three need a rebuild for the new metadata; aps_failure and biomechanical_orthopaedic_prediction join
  the 64 stale built datasets of the entries below, 66 in all.
  - `biomechanical_orthopaedic_prediction`: Appendix A of da Rocha Neto's 2006 master's thesis (UFC) lists all 310
    samples (60 disc hernia, 150 spondylolisthesis, 100 normal, as in UCI 212). The empty bullet in its notes is
    gone. The bibtex still cites the 2011 paper: the thesis repository did not respond, so its title is unchecked.
  - `in_vehicle_coupon_recommendation`: Wang et al. (2017, Sec. 6 and references) published the survey as a
    ResearchGate deposit (publication 318645502); UCI 603 is a later copy.
  - `aps_failure`: the IDA 2016 Industrial Challenge (Scania) released the data; UCI 421 re-hosts its
    `ida2016challenge.zip`. The challenge site is gone, so `source_url` is its 2016 capture in the Internet Archive.

## 2026-10-12 (Lennart's decisions on the open points; four datasets retired; 64 built datasets need a rebuild)

- `sf_permit_time`: each window trains only on permits issued before it starts, with a 6-month gap, over 8 half-year
  windows (2020-H1 to 2023-H2). 3.0-6.7% of earlier permits are still open at a window start; with them LightGBM
  learned the COVID slowdown from labels issued later (2020-H2: RMSE 1.19, 1.52 without them), and a 1-month gap would
  leave 21-34% of the newest filings open and bias predictions 0.58 log-days low. The Current Status filter (issued
  or complete, which drops 4.1% of the cohort for later events) is an `Anomaly:` bullet. The task probes now flag
  `no_spread` (kept, case row added; re-check with tuned runs). Checksum `v2:8010ef7e…`.
- `coad_colon_adenocarcinoma`: the copy-number block is dropped (36,355 features). Copy-number changes define CIN
  against GS, so the realistic task is the subtype from expression and methylation; random forest macro ROC AUC 0.923
  without the block, 0.935 with it. No task-probe flag.
- `apistox`: RDKit's 2D descriptors (199 of 217; the rest constant or copies) next to the SMILES, RDKit 2026.3.6
  pinned in the `build` extra; mean ROC AUC on its windows 0.79 / 0.71 without, 0.83 / 0.82 with them.
- Retired (records `No`, folders removed, `v2_path` cleared; the definitions stay in git history at 86272ac): brca_breast_cancer, glioblastoma and ov_ovarian_cancer,
  whose labels come from unsupervised learning (PAM50, expression subtypes, NMF clusters), and
  central_international_medical_college_and_hospital_health_risk_prediction (`Trivial`: the NEWS2 chart on the vitals
  it ships). The rule is in the curation guidelines (criterion 3). churn_telco_europa (never added) is `No`: Chilean
  customers under a European name, personal data, and active lines and churners measured on different dates.
- `year` (Lennart): the year the data was first published, at the publication `source_url` names; a source that grows
  over time takes the year of the snapshot we pin. 49 definitions changed (43 built), sf_permit_time,
  consumer_complaints_1m and kickstarter are 2026, and 40 records follow. Written into the `year` docstring, the
  add-dataset patterns and the record template. Unclear and left as they are: bank_customer_churn,
  immoscout_german_house_prices, framingham_heart_study_fhs, lending_club, pancreatic_cancer_mouse_detection,
  sat11_hand_algo_runtime, dementia_prediction, airfoil_self_noise and the three QSAR siblings.
- Probes: `hidden_groups.py` adds clusters of near-identical rows as a candidate group (it finds qsar_oral_toxicity's
  compound families; no IID dataset hits) and reports how often entities recur across the cutoff of temporal tasks;
  two crashes fixed. `task_probes.py` checks `few_minority` per class for multiclass tasks; open for the curator (rule
  7), it now flags alvin_smart_money_management_classification_challenge, asp_potassco_classification,
  force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition, forensic_glass_identification,
  ljubljana_primary_tumor, mic, micro_mass and sarcoma (and the retired brca_breast_cancer).
- Stale until the next build (`dataset list` marks them), 64 built datasets:
  5g_energy_consumption, airfoil_self_noise, amazon_employee_access, biogeographical_ancestry_prediction,
  blood_tests_drink_prediction, body_density_prediction, california_house_prices_2020,
  cirrhosis_patient_survival_prediction, clock_protein_toxicity, coffee_rating_prediction,
  concrete_compressive_strength, consumer_complaints_1m, credit_card_clients_default, dementia_prediction, diamonds,
  early_learning_predictors, early_stage_diabetes_risk_prediction, emscad, eryhemato_squamous_disease,
  gallstone_disease, garments_worker_productivity, heart_disease_cleveland, heart_disease_hungary,
  heart_disease_va_long_beach, heart_failure_followup_survival, heloc, hepatitis_c_prediction,
  hepatitis_survival_prediction, home_credit_default_stability_1m, hotel_booking_demand, houses, hr_analytics,
  ieee_fraud_detection, in_vehicle_coupon_recommendation, jm1, kdd_cup_09_appetency, kickstarter,
  labour_inspection_compliance, lending_club, ljubljana_primary_tumor, marketing_campaign, mercari_price_suggestion,
  mercedes_benz_greener_manufacturing, miami_housing, mic, musk, naticusdroid_android_permissions_dataset,
  online_shoppers_purchasing_intention_dataset, polish_companies_bankruptcy, pva_revenue_prediction_kddcup98,
  regensburg_pediatric_appendicitis, rossmann_store_sales, sberbank_housing_market_forecasting, sdss_17,
  sepsis_prediction_1m, sepsis_survival_minimal_clinical_records, sf_permit_time,
  south_africa_coronary_heart_disease, splice, student_portuguese_performance, superconductivity,
  taiwanese_bankruptcy_prediction, thyroid_discordant, website_phishing
  Every README was re-checked: 0 errors, and the warnings are those of the table.

## 2026-10-12 (Lennart's review of the cross-dataset items; 32 built datasets need a rebuild)

- Framework (`src/data_foundry/v2/`, tests added): a multi-line `splits_comment` is dedented like the other text
  fields; the README lists the feature types the standard steps applied (a `_feature_types` that reads dtypes showed
  "0 categorical"); the hash of `_prepare_raw_files` also covers the module constants it reads, as written; `dataset
  new` fills `domain` and `source` from the record when the value names one schema value. ruff ignores C416 (its
  fix once broke qsar_bioconcentration), which uses its dict comprehension again.
- `mic` read its file without `header=None` and lost its first patient (1,699 rows instead of 1,700).
- `source` convention (Lennart): the first publication, not a re-upload; Kaggle only when the data first appeared
  there or no other source is found. Written into add-dataset's `dataset_patterns.md` §A, the `source` docstring and
  the record template. Changed: 10 of the 59 new definitions (cdc_diabetes_health_indicators, nyc_taxi_trip_duration,
  rain_in_australia and house_sales to their government publishers, corporate_credit_rating to GitHub,
  credit_card_customers to the LEAPS case, the three MLOmics datasets to the authors' repository,
  open_university's URL) and 16 built ones (5g_energy_consumption to Zindi; body_density_prediction, sdss_17,
  south_africa_coronary_heart_disease, heloc, lending_club, cirrhosis_patient_survival_prediction,
  heart_failure_followup_survival, sepsis_survival_minimal_clinical_records, mic, biogeographical_ancestry_prediction
  and jm1 to Other with the original publication; new URLs for emscad, sepsis_prediction_1m, dementia_prediction and
  gallstone_disease), with the records' `original_source` aligned. Left as they are, for lack of evidence:
  bank_customer_churn, aps_failure, miami_housing, immoscout, pancreatic_cancer_mouse_detection.
- 32 built datasets are stale until the next build (`dataset list` marks them): the 19 with a multi-line
  `splits_comment` (airfoil_self_noise, california_house_prices_2020, coffee_rating_prediction,
  consumer_complaints_1m, dementia_prediction, emscad, garments_worker_productivity, home_credit_default_stability_1m,
  hotel_booking_demand, ieee_fraud_detection, in_vehicle_coupon_recommendation, kickstarter, lending_club,
  mercedes_benz_greener_manufacturing, musk, rossmann_store_sales, sberbank_housing_market_forecasting,
  sf_permit_time, superconductivity), mic, and the 12 other built ones whose source changed. Their READMEs and all 59
  new ones were re-checked: 0 errors, and the warnings are the open ones of the table.
- Records: colleges (OpenML 42727, the College Scorecard file of 2013-14), indabax_drc_2022, indabax_eswatini_2022 and
  melbourne_housing_snapshot set to `No` + `Duplicate` (names kept); a record for the simulated OpenML 46372 copy
  (`corporate_credit_rating_cat_data_set_ratings_raitings_duplicate`, AHDS); churn_telco_europa flagged
  `Ethical Issue` (Chilean national ids and mobile numbers, also on OpenML 44228); notes on OpenML 43838 (account debt),
  the Aeolus release and a paper to get for churn_telco_south_asia; related links moved out of `source_links`
  (nyc_taxi_trip_duration, melbourne_housing_market). The two dev notebooks in `_too_late_to_add` are renamed to their
  records' names, which sets `notebook_path`.
- `TODO.md` stays deleted; the links to it now point to the records and this file. `GETTING_STARTED.md` no longer
  lists datasets or counts. `verify-dataset/references/task_probes.md` has the six case rows of the 2026-10-07 run.
  `catboost_info/` is gitignored.
- Probes: `generated_probes.py` flags columns drawn independently (label included) and values drawn uniformly within
  each class; neither fires on the working copy. `leak_probes.py` screens wide data to its 300 most informative
  columns for the single-feature fits (coad: about 5 hours to 10 minutes), writes `--out` JSON, scores macro ROC AUC
  over the classes present in a test fold (as `group_probes.py` now does), and checks string columns for copies.

## 2026-10-12 (shorter curation notes for the 59 definitions of 2026-10-07)

- Lennart found the `curation_comments` of the 59 new definitions too long (79,947 words in all, median 1,304; the
  older 125 have a median of 95). They now hold 28,266 words (median 495): one bullet per step or decision of the
  code, and numbers only where they decide a call. The cut evidence (provenance, probe output, verification history,
  long quotes) stays in the curation records, `NEW_DATASETS_ISSUES.md`, the `_decisions` tables and git history. The
  house format in add-dataset's `references/dataset_patterns.md` now asks for about 400 words.
- Only the comments changed, apart from small fixes found on the way: `force_2020_…` has a bullet for its categorical
  columns; `zillow_prize` labels the post-sale tax-delinquency snapshot `Potential leak, kept on purpose:`; stale
  pointers to the comments were removed in `college_scorecard`, `differentiated_thyroid_cancer_recurrence` and
  `rosbank1`; `african_credit_scoring_challenge` no longer scores a drop the context settles; the glioma decision
  title no longer calls Primary_Diagnosis a copy of the label; `stroke_prediction` lost a stale bullet that
  contradicted the code (bmi is dropped).
- Every README was regenerated by `dataset check`: 0 errors and the warnings as before. The checksums change because
  the comments are part of the metadata; rows and splits do not. `NEW_DATASETS_ISSUES.md` carries the new checksums.
  None is built.

## 2026-10-12 (2_month_survival_rate_prediction: both phases, phase II physiology moved back into its rows)

- In SUPPORT2 (hbiostat's `support2.csv`, also UCI 880) most phase II rows hold another patient's day-3 physiology
  (the 14 columns meanbp to urine). The study's own data, ICPSR 2957 V2 parts 9 and 10 (public-use, login download by
  Lennart), show where each patient's block is: in `support2.csv` itself, at another phase II row. The definition
  links each row to its ICPSR patient on ten columns both files hold on the patient's row, finds the row that holds
  the patient's ICPSR day-3 values, and takes the block from there. Every value of the dataset comes from
  `support2.csv`; the ICPSR files are read at build time from `local-data-warehouse/2_month_survival_rate_prediction/
  icpsr_2957/` and are not in git (their terms forbid redistribution; Lennart's call to ship only support2's values).
- The dataset now holds both phases: 8,967 patients alive after day 3 (was 4,232, phase I only), 33.4% positive,
  25 features, 3 x 3 folds. adls and adlsc are dropped (Lennart's review): the interviews took place on study days
  2-7, so a missing surrogate answer depends on whether the stay lasted until the interview (46% missing for stays
  that ended by day 7, 24% for longer ones); adlp, edu and income stay. Probes: random forest ROC AUC 0.806, no flag.
- Checksum `v2:12056202e362b4fb06ec43d52b932206008964f408d086b4df896e668d524ed7` (pandas 2.3.3 and 3.0.6). Not built.
- The record drops the `Multi-target` tag (Lennart's review); its comments hold the procedure and the evidence.
- `rebuild-working-copy/scripts/build_one.py` also traces `pd.read_fwf`, which reads the ICPSR files.

## 2026-10-12 (single-column scores only where they decide a call; three new definitions)

- Lennart's rule, now in add-dataset's `references/dataset_patterns.md` §F: a column dropped for what it is (recorded
  after the prediction point, an outcome, a model output or estimate fit with the label, a field the source says not
  to use) gets its reason and no score; a correlation or ROC AUC alone is shown only where the values decide the
  call, computed with pandas `corr` and sklearn `roc_auc_score`.
- `2_month_survival_rate_prediction`: the dropped-columns table lists the reasons only, and `curation_comments` no
  longer score the drops the source advises (sps, surv2m, surv6m, aps, prg2m, prg6m). The phase I / phase II table
  keeps its numbers, now from pandas and sklearn instead of two hand-written helpers (same values). Checksum
  `v2:e6e6bc0ddd74e70913477961a93a559b4ca916013c74d13e9599dc2e60707364` (the comments are part of the metadata;
  rows and splits unchanged).
- `credit_card_customers`: the naive Bayes AUC table and its decision are removed; the column names show the two
  columns are fit with the label. Checksum `v2:ecd65d2464a44474cc2b05af6b1cff319c77271823d3fed878ca7e4ec4ab774a`.
- `phiusil_phishing`: the table of features alone uses `roc_auc_score` instead of a hand-written rank AUC; the
  README is unchanged.
- None of the three is built. `dataset check`: 0 errors, 0 warnings for each.

## 2026-10-07 (59 new definitions from the curation backlog; not built)

- Added 59 v2 definitions; none is built yet, so the table lists them as "not built":
  - 56 come from the 65 records that match the dashboard filter `suggestion = Yes`, no `DF: Yes`, not
    `AI (UNVERIFIED)`;
  - 3 come from `datasets/_maintenance/_out_of_scope/_too_late_to_add` (`african_credit_scoring_challenge`,
    `infrared_thermography_temperature`, `phiusil_phishing`).
- Each definition was checked and probed:
  - `dataset check` gives 0 errors, and pandas 2.3 and 3 give the same checksum;
  - leak, task, generated-data and hidden-group probes ran, plus group probes for grouped tasks;
  - an independent agent verified it against the `/verify-dataset` rubric, and the findings were applied or rejected
    with evidence.
- Eight `_1m` versions: `aeolus_1m`, `ashrae_great_energy_predictor_iii_1m`, `expresso_churn_prediction_1m`,
  `fraud_detection_in_electricity_and_gas_consumption_1m`, `g_research_crypto_forecasting_1m`, `huntprohibited_1m`,
  `numerai_v5_2_1m`, `pkdd_15_taxi_trip_time_prediction_ii_1m`.
- Eight are recommended not to ship, which is Lennart's call; their folders stay until he decides:
  `central_international_medical_college_and_hospital_health_risk_prediction`, `credit_card_customers`,
  `g_research_crypto_forecasting_1m`, `stroke_prediction`, `alvin_smart_money_management_classification_challenge`,
  `digicow_farmer_training_adoption_challenge`, `lgg_low_grade_glioma`, `phiusil_phishing`.
- Nine of the 65 records got no folder:
  - duplicates: `churn_telco_nigeria`, `myocardial_infarction_complications`, `numerai28_6`,
    `sasol_customer_retention_recruitment_competition`;
  - data gone: `alfa_battle_2_0_task_1`;
  - generated or injected data: `hepatitis_c_egypt`, `high_storage_system_data_for_energy_optimization`;
  - classes recorded differently, plus personal data in the files: `churn_telco_europa`;
  - a recommender task: `farm_to_feed_shopping_basket_recommendation_challenge`.
- Every issue and open decision, per dataset and across datasets, was in `NEW_DATASETS_ISSUES.md` (removed 2026-10-19; the open ones are now in the folders' `REVIEW.md` files).
  It includes two bugs in datasets already here: `mic` reads its file without `header=None` and so loses patient 1,
  and multi-line `splits_comment`s keep their code indentation.
- The records of all 68 carry a dated AI assessment comment. The records with a folder have their `v2_path` and
  `WIP (DF)`; `DF: Suspended` (ASHRAE and the six TCGA records) and `DF: Much work` (apistox) were replaced. The
  ASHRAE suspension had a reason in its v1 notebook (open judgment calls, too much time for then), which the new
  definition settles; the TCGA ones had none recorded.
  `problem_type` and `required_split` were filled only where they read `TBD` or `?`.

## 2026-10-06 (healthcare_insurance_expenses, churn and physiochemical_protein retired; generated-data probe)

- Removed `healthcare_insurance_expenses`: simulated data (`No (Retired)`, marker `AHDS`). It is the textbook data
  of Lantz's Machine Learning with R, "simulated on the basis of demographic statistics from the US Census Bureau";
  1,220 of its 1,338 charges equal a formula of the features to the cent (the record has it), the other 118 add a
  random extra cost, and the best BeyondArena methods already reach the best possible score.
- Removed `churn`: artificial data (`No (Retired)`, marker `AHDS`). MLC++ describes it as "artificial based on
  claims similar to real world"; its area codes ignore the state, its call counts share one distribution, and its
  label follows crisp rules (international-plan rules hold for 79 of 79 and 89 of 89 customers).
- Removed `physiochemical_protein`: groups that cannot be recovered (`No (Retired)`, markers `Data Quality Issue`,
  `Missing source information`). The rows are decoys of CASP target proteins, the use case needs new targets at test
  time, and no copy of the file says which target a decoy belongs to; the authors' later release (RF-PCP, Rana et al.
  2015) has target ids but other features.
- All three are TabArena v0.1 and BeyondArena datasets; the shipped collections keep them, and their containers and
  raw files stay in the warehouse. 125 datasets remain, 40 of them from TabArena v0.1 (`LEAK_AUDIT.md`, the table in
  `README.md` and the other counts are updated).
- New probe `generated_probes.py` (verify-dataset skill): a regression target that a median regression on simple
  terms fits exactly for many rows (`formula`), or a classification label that crisp rules give for a large share of
  the minority class (`rule_leaves`). On all 128 datasets of the morning's build it flags exactly the two generated
  ones. How to read it: `.claude/skills/verify-dataset/references/task_probes.md` (generated data).

## 2026-10-06 (airfoil_self_noise grouped by wind-tunnel run)

- `airfoil_self_noise` is a grouped task now (new UUID `01a11312-37c8-7cae-b6c8-c0b883fea348`; same 1,503 rows and 5
  features, new splits, scored per row). The rows are 106 wind-tunnel runs (one chord length, angle of attack and
  free-stream velocity each), each a measured spectrum of 8 to 19 frequency bands stored as one block in the raw
  file. A model is used for a configuration that was not measured; a random split gave a test row 62% of its run's
  other bands in train. R² random / grouped by run: extra trees 0.946 / 0.850, LightGBM 0.937 / 0.840, random forest
  0.926 / 0.830, kNN-5 0.755 / 0.629, ridge 0.510 / 0.490. The group column `run` is built from the three settings,
  which stay features. Task probes: no flags. The single-column hidden-group probe cannot see such a group; the
  probe reference says so now.

## 2026-10-06 (superconductivity grouped by composition)

- `superconductivity` is a grouped task now (new UUID `01a11308-e9d1-7f71-b3e3-e172887ea0d9`; same 21,263 rows and
  81 features, new splits, scored per row). The features come from the composition alone, and a model like this is
  used for compositions without a measured temperature, so a test composition must be new to it; a random split
  gave 35% of the test rows an identical row in train. The group column `composition` comes from the element counts
  in `unique_m.csv` (shipped with the release, row-aligned with `train.csv`): element shares at 6 decimals, which
  only removes floating-point noise (15,164 compositions; it joins formulas written in another order or scale). The
  cost on Tc is at most 0.009 R² (LightGBM 0.916 random, 0.913 grouped), and the ranking of five model families
  stays; the use case decided, not the gap. Not grouped by element set (new families are another task), not
  deduplicated (Stanev et al. 2018 average a material's entries; we keep the release's rows). Task probes: no
  flags. The day's interim builds: grouped with 4-decimal shares (`01a112de-6c52-714d-9186-5e0f9cdd3bdd`, merged 28
  different compositions) and IID again (`01a112f7-2990-72da-aeab-29cd3d672709`), both superseded. Evidence in the
  record and the README's "Decisions"; the rule (the split follows the real use, the gap is reported) is in
  `.claude/skills/verify-dataset/references/task_probes.md`.

## 2026-10-06 (library follow-ups done; checksum version 2; all 128 rebuilt; hidden-group probe)

- The library follow-ups of the framework review of 2026-10-01 are done (they were in `TODO.md`):
  - **Checksum version 2** (`v2:<hex>`) for every new container: it also covers each categorical column's
    categories, their order and `ordered`, and the test set through its own `test_dataset_checksum`; it leaves out the
    index and the `string` storage (`python` or `pyarrow`, which pandas versions choose differently). Checksums
    without the prefix (every shipped BeyondArena container) keep verifying with version 1. `container.verify()`
    checks either.
  - `categories.json` next to `dtypes.json` restores the categories, their order and `ordered` on load: integer
    categories with missing values no longer come back as floats, and a custom order is kept.
  - A new container needs the index `0..n-1` and string column names; the test set is saved without its index.
    `save` writes into a temporary folder and renames it; `load` skips `a.b.json` files that are not container
    metadata and ignores unknown fields of `container_metadata.json`.
  - `verify_saved_container` compares the categories (order and `ordered` included) column by column and compares
    values whatever the string storage.
  - Collections: BeyondArena is read from a pinned commit of `TabArena/BeyondArena` (`2ecfe882`, 2026-06-30; the
    newer commit changed only the README), a cached container counts only with its core files, `get_dataset(...,
    verify=True)` checks the checksum, and the 10 `_1m` entries are found by their own names
    (`get_dataset("cooking_time_1m")`).
  - `time_horizon_unit` takes only the five documented units and `time_horizon` must be a positive number; split ids
    must run 0..n-1 (all 1,100 saved containers on this machine pass).
  - `_prepare_raw_files` runs again when its code changed: the hash of the method and the helpers it calls sits in
    `.prepared_raw_files.json`. An unlabeled test set gets the training frame's categories first. A group may span
    several columns (`Grouping(on=["a", "b"])`). Plain `cutoffs` apply to a time-zone-aware time column; a numeric
    column listed as a date needs a format (pandas read it as nanoseconds since 1970); `anonymize_ids` gives `1` and
    `"1"` different codes (text keeps its codes). The README's `n_features` no longer counts the group column (15
    grouped datasets).
- `in_vehicle_coupon_recommendation` builds its respondent key with `astype("string").fillna("nan")`, the same keys
  without pandas 2's FutureWarning.
- Rebuilt all 128 datasets (new UUIDs in the table). The data is unchanged: every container's version-1 checksum
  equals the checksum the committed README stated, and rows and splits match the previous build. All 128 built `ok`,
  reload and verify, carry a `v2:` checksum, and show no new warning (61 open in 44 datasets). The two
  `_prepare_raw_files` steps ran once more (no hash recorded yet); acquire_valued_shoppers_challenge peaked at
  188 GB while doing so. A check-only build under pandas 3.0.6 from a warehouse holding only the 466 traced files
  (71.5 GB) gives the same 128 checksums. In that check the two prepare steps ran again under pandas 3 (their new
  `.prepared_raw_files.json` was not among the traced files) and wrote through the symlinks of the check's warehouse
  into the real prepared files; a pandas 2 check-only build that reads them reproduces both checksums, so they are
  intact. `minimal_inputs.py links` now copies the prepared files with their marker instead of linking them.
- The hidden-group probe (`hidden_groups.py`, verify-dataset skill) ran over the 93 IID datasets, with the 15 grouped
  ones as controls (it finds the known group in 11; the 4 it misses gain little from a random split). Four IID hits:
  amazon_employee_access (`MGR_ID`), covertype (`Soil_Type`) and mutual_funds_india (`sub_category`) need no action
  (a value every new row has); superconductivity is grouped by composition (entry above).
- Dropped the planned selection version of asp_potassco_classification (Lennart): it is gone from `TODO.md`, the
  record, `BENCHMARK_CHANGES_TODO.md` and the probe reference. Also dropped from `TODO.md`: the
  sat11_hand_algo_runtime family split (not wanted: a selector in use has other instances of a family in its data;
  the reasoning is in its record).

## 2026-10-06 (all 128 rebuilt: the row order comes from the rows' content)

- The base class now puts the rows in the order of their content (a stable sort by a hash of each row) before the
  shuffle or the time sort (`order_rows`, `content_order`). A container depends only on which rows `_clean` returns,
  not on the order it returns them in (a polars join, a file listing, a library version). Within a timestamp, the rows
  of a temporal task are now in content order too. `shuffle = False` keeps the order of `_clean`, as before.
- Rebuilt all 128 datasets (new UUIDs in the table of `README.md`; this supersedes the four rebuilt earlier today).
  The rows of 126 are in a new order, so their folds and checksums are new. california_house_prices_2020 and
  mercedes_benz_greener_manufacturing keep their checksums: their time column has no ties. The 120 datasets that
  are not sub-sampled hold the same rows as before. The eight sub-sampled `_1m` datasets draw their sample from the
  reordered frame, so they hold a different sample of the same size: amex_non_iid_1m 124,466 groups (was 124,481),
  sepsis_prediction_1m 38,968 (was 39,002), and other rows for climate_model_weather_forecasting_1m,
  consumer_complaints_1m, cooking_time_1m, delivery_eta_1m, home_credit_default_stability_1m and maps_router_eta_1m.
  From now on their sample no longer depends on the order of `_clean` either. Verification: all 128 built `ok`, every saved container reloads with its checksum, no new warning against
  the committed READMEs (61 open warnings in 44 datasets, as before), and the raw files read are the same. A
  check-only build under pandas 3.0.6 from a warehouse holding only the 466 traced files (71.5 GB) gives the same 128
  checksums, so the traced files suffice and pandas 3 reproduces the build. The backup of 2026-10-02 still holds every
  input (step 4 not re-run).
- Memory: the first version of the new order copied the frame twice, and the `_1m` datasets are ordered before they
  are sub-sampled, so maps_router_eta_1m peaked at 255 GB (17 minutes of wall time for the build). `order_rows` now
  computes the positions first and copies once; a check-only build with it gives the same 128 checksums, and
  maps_router_eta_1m peaks at 205 GB (172 GB before the content order).
- The task-probe sweep of this build (all 128, no errors) flags 8 datasets. Six carry flags already decided in the
  review (acquire_valued_shoppers_challenge, asp_potassco_classification, clock_protein_toxicity, forest_fires,
  naticusdroid_android_permissions_dataset, sepsis_survival_minimal_clinical_records; their numbers did not move
  materially). Two are new, both kept (evidence in the records and the cases table of
  `.claude/skills/verify-dataset/references/task_probes.md`): consumer_complaints_1m (`unstable`: above the dummy
  in 3 of 3 windows, the standard error over 3 windows is the drift between them) and
  electric_motor_temperature_prediction (`no_spread`: every probe model has R^2 0.94-0.97, while the tuned
  methods on BeyondArena range from RMSE 1.77 to 3.52).

## 2026-10-06 (pandas 2 and 3 build the same containers; four datasets rebuilt with nanosecond times)

- pandas 2.3.3 and pandas 3.0.6 now build the same container for every dataset: check-only builds of all 128 under
  both (scikit-learn 1.7.2) give the same checksum each. Before the changes below, pandas 3 changed 17 checksums
  (dates parsed to `us` or `s` instead of `ns`; values, metadata and splits were the same) and crashed 5 definitions.
- The standard steps store datetimes and durations in nanoseconds and pandas 3 `str` text as `object`
  (`canonical_dtypes`, after `cast_dtypes`). The loader gives text categories `object` categories under pandas 3, as
  pandas 2 does, and the object-column checks count `str` columns (`object_columns`, now in `data_foundry.v2`).
- Rebuilt the four datasets whose time column was not in nanoseconds; the values, rows and splits are unchanged, the
  checksums are new: `cooking_time_1m` (`01a11121-7e5f-7033-902e-21ba9ae0fc7a`), `delivery_eta_1m`
  (`01a11121-cd9b-7915-848b-88d944416d63`) and `maps_router_eta_1m` (`01a11122-8acf-7d20-8706-085a7edf6e23`) had
  `datetime64[us]` from polars, `sberbank_housing_market_forecasting` (`01a11120-e8e3-707d-802c-84f8fa1cae08`)
  `datetime64[ms]` from the Excel reader. The build reloads and verifies all four, with no new warnings; their raw
  inputs did not change, so the check from the traced inputs was not re-run.
- Edited for pandas 3, each with the same container as before: `blood_transfusion` (`DataFrame.map` instead of the
  removed `applymap`), `california_house_prices_2020` (`Bedrooms` cast to `object` before numbers are written into
  it), `consumer_complaints_1m` (an assert on the `Tags` values no longer goes through `astype(str)`),
  `in_vehicle_coupon_recommendation` (the respondent key writes a missing answer as `"nan"` explicitly; pandas 3's
  `astype(str)` keeps it missing), `santander_transaction_value` (`notna()` instead of `fillna(0)` on the id columns),
  and `anes_voting_2026`, `homesite_quote_conversion`, `home_credit_default_risk` (`object_columns(df)` instead of
  `select_dtypes(include="object")`, which pandas 3 deprecates for `str` columns).
- Building needs the new `build` extra (scikit-learn `>=1.6,<1.8`, scipy, liac-arff, openml, polars, the Excel
  engines, matplotlib); loading a container needs only the core install. scikit-learn 1.8 changes
  `StratifiedGroupKFold` (on 13 sample datasets, 1.9 changed the splits of in_vehicle_coupon_recommendation, emscad
  and sepsis_prediction_1m; 1.6 and 1.7 give the same splits); python-calamine 0.8 cannot open the xlsx of
  gallstone_disease. The lock stays on pandas
  2.3.3, since AutoGluon 1.5 requires pandas below 2.4; CI runs the tests under pandas 2 and 3.

## 2026-10-06 (audiology_diagnosis and eryhemato_squamous_disease changed; task-probe review complete)

- `eryhemato_squamous_disease` rebuilt with the clinical features only (new UUID `01a110c0-0a69-7edb-95e9-f96e2c752096`;
  34 → 12 features, same 366 rows and six classes). The source evaluates clinically first and takes skin samples for
  the 22 histopathological features afterwards; with them the task was close to solved (macro ROC AUC 0.999, flag
  `solved`). Before the biopsy it is the clinical differential: macro ROC AUC 0.98, 87% accuracy for logistic
  regression. Task probes: no flags. Evidence in the record.
- `audiology_diagnosis` rebuilt with a new target (new UUID `01a1109b-6cc4-7fb8-9797-facc98f95aba`; 199 → 195 rows,
  68 → 65 features). The old 3-class merge (cochlear / normal / other) was our own, made from the diagnosis names; the
  new target is the standard distinction between a hearing loss with and without a conductive part: normal 19,
  sensorineural 142, conductive_or_mixed 34. bells_palsy and the central diagnoses (possible_brainstem_disorder,
  poss_central) are dropped as not a type of hearing loss, and the brainstem-test columns that only those cases had
  (bser, viith_nerve_signs, waveform_ItoV_prolonged) with them. The duplicated cases stay dropped. The 24 original
  diagnoses are not usable (16 have 4 or fewer cases), and the four large cochlear ones are spelled out by two history
  findings. Task probes: no flags (were `no_spread`, `unstable`). Evidence in the record.
- The task-probe review of the 24 flagged datasets is complete (each record has a dated comment with the evidence;
  the rules and a table of the decisions are in `.claude/skills/verify-dataset/references/task_probes.md`): 2 retired (fitness_club, parkinsons_biomedical_voice_measurements,
  2026-10-05), 2 changed (audiology_diagnosis, eryhemato_squamous_disease, above) and 20 kept without a container
  change: forest_fires, clock_protein_toxicity, asp_potassco_classification, sepsis_survival_minimal_clinical_records,
  musk, pancreatic_cancer_mouse_detection, aps_failure, coil_2000, marketing_campaign,
  naticusdroid_android_permissions_dataset, mercari_price_suggestion, california_house_prices_2020, amex_non_iid_1m,
  acquire_valued_shoppers_challenge, gallstone_disease, indian_liver_patient_dataset,
  mercedes_benz_greener_manufacturing, coffee_rating_prediction, garments_worker_productivity and
  heart_disease_cleveland.
- Removed `TASK_PROBES.md`: the sweep of 2026-10-01 is settled, its decisions are in the records and above, and the
  probe script changed (below), so its numbers are not comparable with a new sweep. A sweep's output now stays in the
  scratch folder of the run (`rebuild-working-copy`, step 6).
- The probe tooling of the verify-dataset skill, after what the review found: `task_probes.py` picks the single
  feature on each split's training side, pairs the `no_spread` test by split and probes every split (up to 30) of a
  dataset with at most 5,000 scored units, reads `unstable` as the share of splits above the dummy and the standard
  error of the mean, encodes text columns, flags `one_feature` only when the models also remove less than a fifth of
  what the feature leaves, compares the drift baseline on log loss (binary temporal tasks included), and adds
  `few_minority`. `leak_probes.py` adds a shallow-tree probe. The new `tuned_results.py` sets a flag against the
  benchmark's tuned methods (per-fold BeyondArena results). On the datasets of the review, the false flags of
  aps_failure, coffee, garments, mercari, california, musk and heart_disease_cleveland are gone; gallstone_disease's
  untuned families still tie (its tuned methods spread).

## 2026-10-05 (fitness_club and parkinsons retired; task-probe review)

- Removed `parkinsons_biomedical_voice_measurements`: retired as too small (`No (Retired)`, marker `Too Small`;
  evidence in the record). 32 patients, 8 of them healthy: every grouped test fold scores 2 or 3 healthy people, and
  on BeyondArena the method ranks agree across folds less than on 98% of the datasets (best AUC per fold from 0.58 to
  1.0). A BeyondArena dataset; the shipped notebook and collection pin are unchanged, and its container and raw file
  stay in the warehouse. It was the only `mean` group-unit dataset: `BENCHMARK_CHANGES_TODO.md` now lists three.
  128 datasets remain, 43 of them from TabArena v0.1.
- Removed `fitness_club`: retired as trivial (`No (Retired)`, marker `Trivial`; the record's comment has the
  evidence). Ranking the members by `months_as_member` alone, with no model, gives ROC AUC 0.822 on the 30 shipped
  folds, above all 37 BeyondArena configurations (best RealTabPFN-2.5 0.821, median 0.818); every other feature lowers
  the score. The booking lead time also follows a generator's rule: `days_before` is 2 x the weekday's number in 1,251
  of the 1,500 rows. A TabArena v0.1 and BeyondArena dataset; the shipped notebook and collection pin are unchanged,
  and its container and raw file stay in the warehouse (`LEAK_AUDIT.md`, the table in `README.md`).
- The verify-dataset skill has a reference on reading the flags (`.claude/skills/verify-dataset/references/task_probes.md`).

## 2026-10-02 (getting started; the grouped-data plan and the Atlas folder removed)

- Added [`GETTING_STARTED.md`](GETTING_STARTED.md), the way in for a new curator, made from the Atlas getting-started
  guide (`datasets/_dev/atlas/`) and independent of it: set-up, this folder, the curation log, the two workflows in
  v2 (settling a record, adding a definition), worked examples from this folder, and the large-data candidates
  (`Review Prio 1 (Atlas)`, 1M–10M rows) as the priority, with their state as of today. `datasets/_dev/atlas/` is
  removed: its 11 v1 seed notebooks are v2 definitions here, and its size tracker's notes are in the candidate list.
- Removed `GROUPED_DATA_PLAN.md`: the plan is implemented. Its scoring recommendation (section 4) moved to
  [`BENCHMARK_CHANGES_TODO.md`](BENCHMARK_CHANGES_TODO.md); the use cases are in each grouping's `definition`, and
  the deferred items in `TODO.md`. The entries below still name it.
- The generated READMEs escape the characters markdown would interpret in the sample rows and the data-check
  tables (a SMILES such as `[C@H](C)` rendered as a link), and describe `explore.ipynb` as committed without
  outputs. All 130 READMEs are regenerated; no container changes.

## 2026-10-02 (README: sample rows)

- Every dataset `README.md` has a "Sample rows" section after "Dataset and task": the first 5 rows of the final frame
  (random rows after the shuffle; the oldest rows of a temporal task), the target first, at most 12 columns, cells cut
  at 40 characters. All 130 READMEs are regenerated with `dataset check`; no container or UUID changes. The
  `explore.ipynb` workbenches stay without outputs: the README is the evidence page, with a staleness check.

## 2026-10-02 (probe scripts moved into the verify-dataset skill)

- The leak, task and group probes and the collection bundle check moved from `scripts/v2/` and
  `scripts/beyond_arena/` to `.claude/skills/verify-dataset/scripts/`, next to the skill that runs them. The paths in
  this folder's `README.md`, `TASK_PROBES.md`, `LEAK_AUDIT.md` and `GROUPED_DATA_PLAN.md`, in
  `parkinsons_biomedical_voice_measurements`'s accepted-warning reason and in the "Group structure" section of the 16
  grouped READMEs follow; no container changes. The entries below keep the old paths.
- The rebuild procedure of this folder (parallel build, comparison with the previous build, the check from the traced
  inputs, the backup zip, the dataset table) is the new `rebuild-working-copy` skill, with its scripts; the README's
  "Rebuild" section points to it.

## 2026-10-02 (rebuild as container format 2; telemonitoring retired)

- Rebuilt all 131 datasets as container format 2 (`dataset build`, new UUIDs; the table in
  [`README.md`](README.md)). Every saved container reloads and verifies its checksum, and the rows, splits and
  findings are the same as in the build of 2026-10-01 (0 errors, 62 open warnings in 45 datasets, none new; 61 in 44
  after the retirement below). The build read the same raw files, and a check-only rebuild from a warehouse holding
  only the 435 of them that the 130 remaining datasets read gives the same checksums.
- Removed `telemonitoring_parkinsons_biomedical_voice_measurements`: retired (`No (Retired)`, No Good Target /
  Scientific Discovery). 88% of its target's variance lies between the 42 subjects, and the voice features barely
  track it: on unseen subjects the best model is about 2% better than the training mean (BeyondArena's best,
  CatBoost, is no better than the mean). Recast as tracking a known patient, the baseline visit does the work
  (RMSE 6.48 for the baseline plus the mean drift, 6.33 with voice). Evidence in the record and
  `GROUPED_DATA_PLAN.md`, section 10. BeyondArena dataset; the shipped notebook and collection pin are unchanged.
  `LEAK_AUDIT.md` lists it under Removed (12; 130 datasets remain).
- `amex_non_iid_1m`: unchanged. The record now holds the comparison of the per-customer aggregations (LightGBM on
  the grouped folds: `last` ROC AUC 0.958, `max` 0.949, `mean` 0.946), which supports `last` with
  `context="all_rows"`.

## 2026-10-01 (v0.2 rebuild of all 131 datasets)

- Built all 131 datasets (`dataset build`, new UUIDs, superseded by the build of 2026-10-02). Every saved container
  reloads and verifies its checksum. Rebuilding every dataset from a warehouse that holds only the 436 raw files the
  build read (traced per dataset) gives the same checksums; those files and the 33 raw inputs of the two
  `_prepare_raw_files` steps are backed up outside the repository with a manifest.
- Removed the v1 notebooks (126 files) and the migration scripts (`scripts/v2/migrate_notebook_to_v2.py`,
  `scripts/v2/check_equivalence.py`): the migration is finished. The `# MIGRATE:` notes are gone with them: v2
  shuffles the 13 datasets the v1 notebooks left in file order, and `hiva_agnostic` with seed 42 instead of 11.
- Fixed by the first build pass:
  - `ieee_fraud_detection`: `_feature_types` named 7 of the 51 categorical columns (the list stayed in `_clean`
    after the dtype casts moved), so 26 columns were `object`; it now names all 51, as the shipped container has.
  - `home_credit_default_risk`: NaNs with the sign bit set (x86 gives them for `inf - inf`, in 37 ratio features)
    did not survive the save, so the checksum did not verify. The base class now writes every float NaN as the
    standard one (`canonical_nans`); no value changes.
  - `coffee_rating_prediction`: categories of the `string` dtype came back as `object` after the save; `cast_dtypes`
    now stores text categories as `object`.
- `amex_non_iid_1m` and `sepsis_prediction_1m` accept `splits_rows_never_tested`: the 500k cap on a test fold trims
  whole groups, so 325 (0.02%) and 3,371 (0.2%) rows are in no test fold.
- Added `TASK_PROBES.md`: the task-probe sweep over the built containers (131 datasets, no crash; 25 flagged, listed
  in `TODO.md` for a decision).
- Open warnings: 62 in 45 datasets, all present in the bundle checks of the shipped containers, except
  `groups_test_groups_few` for telemonitoring (open decision, `TODO.md`).

## 2026-10-01 (framework review before the rebuild)

- Same data on every run and machine. 20 `sort_values` calls in 18 definitions now sort with `kind="stable"` (numpy's
  default sort breaks ties differently with and without AVX512: anes_voting_2026 gave three checksums on three CPU
  modes), kickstarter and home_credit_default_stability_1m sort their file listings, and the split sampler breaks
  ties explicitly (sepsis_prediction_1m kept 1,500,000 or 1,499,998 rows depending on the CPU). A new definition check
  refuses unstable sorts, unsorted listings, an unordered polars `group_by` and unseeded randomness. anes and sepsis
  now give one checksum on all three CPU modes; california_house_prices_2020 still differs in the last bit of 195
  log-scaled targets (numpy's SIMD log), with the same rows and splits.
- `acquire_valued_shoppers_challenge` and `home_credit_default_stability_1m`: `_prepare_raw_files` gives the same file
  on every run. acquire sorts by `id` within a date (only the row order varied); home_credit sorts each case's rows
  fully before `first` / `last` and the sums (about 141k values of 9 `first_` / `last_` columns varied between runs)
  and sorts its output by `case_id`. Both files were regenerated in the warehouse (the old ones are kept as
  `merged_input_data.parquet.pre-2026-10-01`); home_credit has 718 columns instead of 719, because one `first_` /
  `last_` pair is now identical and is dropped as a duplicate.
- Shipped checksums: `split_random_state`, added on 2026-09-18, entered every checksum as `null`, so no shipped
  BeyondArena container verified with the library; it is now left out while unset (all 142 verify again).
- Group statistics: the nearest neighbour of a row is never the row itself (duplicates made it so), chance is the
  share of other rows in the same group, and single-row groups no longer count towards `groups_labels_constant`.
- No definition's metadata changed apart from the sorts and listings above; the containers are rebuilt next.

## 2026-10-01 (checks that a task is worth benchmarking)

- `dataset check` gets five findings that every test fold can be scored and the target varies
  (`data_foundry.v2.task_checks`): `splits_test_single_class` and `splits_test_target_constant` (errors: the metric
  is undefined), `splits_test_minority_few` (a binary test fold with fewer than 10 rows of its rarer class),
  `splits_test_class_missing` (a multiclass test fold without some class) and `task_target_value_dominant` (one value
  holds half of a regression target). They appear when the datasets are next checked; no definition changed.
- `scripts/v2/task_probes.py`: the sweep against dummy baselines on the shipped splits (three untuned model families,
  the best single feature, a drift baseline for temporal tasks, per-group scores for group-unit tasks), with the flags
  `no_signal`, `solved`, `no_spread`, `one_feature`, `drift_baseline` and `unstable` for the curator. The add-dataset
  loop, the verify-dataset rubric (item 13) and the guidelines (criterion 4C) use it.

## 2026-10-01 (grouped data: the regime as one object, with the use case)

- Every grouped and temporal definition declares its regime as one object (`GROUPED_DATA_PLAN.md`, section 3).
  The 17 grouped definitions declare `grouping = Grouping(on, labels, time_on, prediction_unit, aggregation,
  context, definition)`, stored in the container as `task_metadata.grouping`; the `definition` cites the source's use
  case. Group unit: musk (`any`), parkinsons_biomedical_voice_measurements (`mean`), amex_non_iid_1m (`last`),
  sat11_hand_algo_runtime (`select_min`), all with `context="all_rows"`; the other 13 predict per row with
  `context="none"`. The 20 temporal definitions declare `temporal = Temporal(on, splits, horizon, horizon_unit)`.
  A migration script moved the flat attributes, and a comparison over all 131 definitions shows no change in any flat
  metadata field or temporal window: the IID and temporal checksums are unchanged, the 17 grouped ones change (the
  new block). Not built.
- Revised 2026-10-02, before the rebuild: a v2 definition builds a container of format 2
  (`container.format_version == 2`, also written to `container_metadata.json`). Its task metadata
  (`PredictiveMLTaskMetadataV2`) stores the group fields once, in `grouping`; the flat `group_on`, `group_labels` and
  `group_time_on` are no longer written (they are read-only views of the block), and `container.grouping` raises for
  a format-1 container. Every checksum changes (the task metadata type). A fixed-length window (a calendar unit, or
  `unit="rows"`) is the horizon, and declaring it again is an error: 12 definitions with calendar windows and
  `mercedes_benz_greener_manufacturing` (320 rows) dropped their `horizon` / `horizon_unit`, each equal to the window;
  `anes_voting_2026` and `garments_worker_productivity` (`unit="unique"`), `california_house_prices_2020` and `kick`
  (`window=None`) and `hotel_booking_demand` (`_make_splits`) keep theirs. No horizon changed.
- Group checks in `dataset check`: the README of a grouped task gets a "Group structure" section (the fields, groups,
  rows per group, test groups per fold, label granularity, clustering against chance) and four findings
  (`groups_test_groups_few`, `groups_largest_share_high`, `groups_labels_constant`, `groups_not_clustered`).
  `scripts/v2/group_probes.py` runs the model-based probes on demand. On the 17 grouped datasets the findings fire for
  parkinsons and telemonitoring (few test groups) and emscad (labels nearly one per poster).
- `parkinsons_biomedical_voice_measurements`: accepted `groups_test_groups_few` (per-subject ROC AUC 0.82, permutation
  test p = 0.01) and `task_group_time_on_few_unique` (`session_number` orders the recordings).
- `emscad`: accepted `groups_labels_constant` (2 of 4,441 posters have both labels, so `per_sample` stays).
- `asp_potassco_classification`: the comment no longer calls the instances of a problem class "differing only in seed
  or task configurations", and says the source split at random. `in_vehicle_coupon_recommendation`: the comment no
  longer states that the paper's 5-fold results were random splits (the paper does not say).
- Open: `telemonitoring_parkinsons_biomedical_voice_measurements` has no signal across subjects (R^2 below 0 for all
  models on the grouped splits, 0.75 on random splits); retire or recast as warm-start tracking
  (`GROUPED_DATA_PLAN.md`, section 10).

## 2026-10-01 (mice_protein retired)

- Removed `mice_protein_trisomy_discriminant`: retired (`No (Retired)`, No Good Target / Scientific Discovery). The 8
  classes are the experimental design (genotype from breeding, training protocol, memantine or saline injection), all
  known for every mouse; neither source predicts (Higuera et al. 2015 cluster with self-organising maps, Ahmed et al.
  2015 test group differences), and the learning outcome was never measured ("sacrificed at 60 minutes post training
  without measurement of freezing"). The protocol part is separated perfectly (per-mouse AUC 1.0, SOD1 alone),
  genotype reaches 0.93 and treatment 0.77; the 1,080 rows are 15 dilution-series spots of 72 mice. BeyondArena
  dataset; the shipped notebook and collection pin are unchanged. `LEAK_AUDIT.md` lists it under Removed (11; 131
  datasets remain), and the grouped-data plan and `BENCHMARK_CHANGES_TODO.md` no longer use it as an example.

## 2026-10-01 (covertype back to IID; dementia comments)

- `covertype`: IID splits on the full data instead of leave-one-wilderness-area-out on a reduced frame: all 7 cover
  types and all 4 areas, 581,012 rows instead of the 3 classes and 3 areas that a split by area allowed. The source
  (Blackard & Dean 1999) drew its cells at random; with 3 groups the split by area was three domain-shift tests rather
  than a grouped task, and it dropped 4 of the 7 cover types. The curation comments say why and note that IID is
  optimistic for land far from mapped cells (one stand of 2-80 ha spans about 20-900 cells). The record's required
  split is now IID. Checked: 0 errors, 0 warnings, IID 1x3; first `README.md`. Not built; it no longer matches its v1
  notebook.
- `dementia_prediction`: the curation comments list every feature the frame keeps (sex, age, education, SES, the
  same visit's MMSE, eTIV, nWBV and ASF, which is 1755 / eTIV), where they named only the three MRI measures. The
  record's required split is now grouped and its problem type multiclass. Metadata only, the checksum changes; not
  checked or built.

## 2026-10-01 (sat11: censored runtimes)

- `sat11_hand_algo_runtime`: the 112 of 296 instances on which all 10 algorithms time out are dropped (1,120 rows,
  2,960 -> 1,840). Every run stops at 5,000 s and a timeout is stored as that cutoff, so their labels are only lower
  bounds, and they cannot change which algorithm a selector picks (the single-best to virtual-best PAR10 gap is the
  same with or without them). The 666 timeouts of the remaining instances stay at the cutoff, which keeps the order
  within an instance and is enough for PAR10. The curation comments explain the censoring and that a survival task
  type could use every run. `source_url` now points to SAT11-HAND-ALGO, the scenario the download uses. The split
  stays grouped by instance, still 10x3. Checked: 0 errors, 1 warning (`dataset_constant_column`, 3 columns that are
  constant in the raw data too); first `README.md`. Not built; it no longer matches its v1 notebook.

## 2026-10-01 (cardiotocography: patient key)

- `cardiotocography`: a curation comment explains the grouping. The rows are overlapping segments of one exam file
  (1,706 of 1,774 consecutive pairs overlap), so a file's rows must stay together. The patient ID above the file is
  our guess from the file names (176 IDs for 352 files, 10 of them spanning exam dates up to 1,139 days apart), and
  the comment says what its errors can and cannot leak. Metadata only, the checksum changes; not checked or built.

## 2026-10-01 (pancreatic: target name and counts)

- `pancreatic_cancer_mouse_detection`: the target is renamed `HasCancer` -> `HasPanIN`: the positive mice carry
  pancreatic intraepithelial neoplasia, preinvasive lesions without invasive or metastatic disease (Hingorani et al.
  2003). The curation comments now give the download's counts (181 spectra: 80 PanIN, 101 control; 73 mouse IDs: 35
  PanIN, 38 control) against the paper's (191 spectra after quality control: 80 PanIN, 111 control; 72 mice), where
  the old comment said the spectra counts match. A new comment notes that the third file-name token (`02` control,
  `03` PanIN, some with a `t` suffix of unknown meaning) encodes the class and never enters the features. The record's
  `problem_type` is now Binary Classification (was Multiclass). Checked: 0 errors, 1 warning
  (`dataset_missing_value_sentinel`, 999 in two m/z columns, open); first `README.md`. Not built.

## 2026-10-01 (telemonitoring: test days nearest the clinic assessments)

- `telemonitoring_parkinsons_biomedical_voice_measurements`: UPDRS was assessed at baseline, 3 and 6 months and
  linearly interpolated for the weekly test days in between, so the definition keeps three test days per subject. The
  middle one is now the test day nearest the 3-month assessment, found where the subject's interpolated UPDRS bends
  (a continuous two-piece linear fit: median day 91, 77 to 115; the kept day is 5 days before to 8 days after it).
  Subjects 14 and 30 show no bend and get the test day nearest day 91. Before, it was the last session before day 130
  (median day 126), whose label was interpolated a median 35 days after the assessment. Each kept test day now keeps
  all its phonations (exact test times kept only part of a day), and the sessions are ordered by `test_time` (the
  first and last rows in file order were not the earliest and latest for 2 and 3 subjects). 502 -> 749 rows, still
  126 test days of 42 subjects. BibTeX: Tsanas et al. 2010 (IEEE TBME 57(4)) instead of the 2009 preprint. Checked:
  0 errors, 0 warnings, grouped 20x3; first `README.md`. Not built; it no longer matches its v1 notebook.

## 2026-10-01 (telemonitoring source link)

- `telemonitoring_parkinsons_biomedical_voice_measurements`: `source_url` is now the Parkinsons Telemonitoring record
  (UCI 189, 10.24432/C5ZS3N) instead of the Parkinsons dataset (UCI 174), the year 2009 instead of 2007, and the
  download command fetches UCI 189's zip (its `parkinsons_updrs.data` is the same file, md5
  4f97310e2c9fbeedb72e8a37822fee45). Metadata only, the checksum changes; not checked or built.

## 2026-10-01 (parkinsons citation)

- `parkinsons_biomedical_voice_measurements`: the BibTeX now cites Little et al. 2009 (IEEE TBME 56(4), the study that
  recorded the 195 phonations; the data file asks for it) and Little et al. 2007 (BioMedical Engineering OnLine 6:23,
  the feature methods; UCI's citation request). The 2007 entry had the wrong venue ("Nature Precedings").
  `group_time_on = "session_number"` stays: it counts up within a subject and gives the order. Metadata only, the
  checksum changes; not checked or built.

## 2026-10-01 (sepsis use case stated)

- `sepsis_prediction_1m`: the comments now state the simulated use case, a snapshot early warning for patients not seen
  in training (every hour, sepsis within 6 hours, from that hour's measurements only; trained once, no refit with a
  patient's data). The old first paragraph called the time order irrelevant because the task "predicts for one full
  patient", which read as one prediction per stay; that setting leaks the outcome through the record length (septic
  records end at most 9 hours after their first positive hour). The challenge's setting with the patient's earlier
  hours stays a possible upgrade. Comment text only, no data change; the metadata changes, so the checksum does (its
  README is stale until the re-check in `TODO.md`).

## 2026-10-01 (grouped data: design plan)

- Added `GROUPED_DATA_PLAN.md`: the use case of each of the 19 grouped datasets from its source (unit, aggregation,
  what is known when predicting), the data findings (IID vs grouped gaps; the three small grouped tasks are learnable
  and stay), the new metadata kept in data-foundry (`group_definition`, `prediction_unit`, `group_aggregation`,
  `group_context`; no weighting field), the recommended scoring for TabArena, the checks, the dataset review and the
  open decisions. Linked from `README.md` and `BENCHMARK_CHANGES_TODO.md`. Nothing implemented yet.
- `GROUPED_DATA_PLAN.md`: one structure per regime (`Grouping`, `Temporal` with its horizon) stored as one optional
  block, the flat fields kept for compatibility; amex's use case corrected (one prediction per customer from all its
  statements; Kaggle's test data holds each customer's full history, about 12 statements, not only the latest).

## 2026-10-01 (benchmark changes to do)

- Added `BENCHMARK_CHANGES_TODO.md`: the changes the TabArena harness needs for grouped tasks (group column never a
  feature, group-aware inner validation, scoring at the task's prediction unit, group context for aggregate features,
  dataset-specific metrics, effective sample size) and the frame sizes of temporal `_1m` versions. Linked from
  `README.md`.

## 2026-10-01 (temporal `_1m` versions sampled per window; climate and delivery column fixes)

- v2 split protocol: a temporal `_1m` version no longer samples its frame to 1.5M rows. The windows are built on the
  full data, then `v2.splits.sample_temporal_splits` keeps at most 500k rows of each test window (random within the
  window) and a random 1M of all earlier rows for each train side, all drawn in one random order so the train sides
  of the windows overlap; the frame keeps only the rows a split uses. Test windows stay dense, train still covers the
  whole history (as TabReD sampled it), and no shipped row is unused. A temporal `_1m` version whose windows all fit
  the budget is refused. IID and grouped `_1m` versions are unchanged (frame sampled to 1.5M rows).
- Checked all 6 temporal `_1m` datasets with it (0 errors; each train side 1M rows):

  | Dataset | Frame rows | Test rows per window |
  |---|---|---|
  | `cooking_time_1m`, `delivery_eta_1m`, `maps_router_eta_1m` | 2,500,000 each | 500,000 (capped) |
  | `climate_model_weather_forecasting_1m` | 2,115,283 | 341,169-396,122 (all rows) |
  | `consumer_complaints_1m` | 1,811,452 | 203,139-307,396 (all rows) |
  | `home_credit_default_stability_1m` | 1,224,927 | 70,497-79,743 (all rows) |

  Before, the test windows held only the frame sample's share of rows (climate: about 30k per week instead of
  341-396k). The `splits_rows_unused` warnings are gone. Peak memory of a check: 182 GB for `maps_router_eta_1m`.
- `climate_model_weather_forecasting_1m`: dropped `cmc_0_1_11_0` (0.0 or missing in every row, like the three
  `cmc_0_1_*` columns already dropped); set -9999 to missing in `gfs_soil_temperature` (31% of rows),
  `cmc_0_0_0_2_grad` (1.9%) and `gfs_temperature_sea_grad` (0.3%), a fill value (the other values lie in about
  -21..52). 0 warnings.
- `delivery_eta_1m`: dropped `num_29`, `num_36`, `num_71` (constant except the same 2 of 16.7M rows) and `num_101`
  (one value, missing exactly where 19 other columns are missing). 0 warnings.
- Not built.

## 2026-10-01 (sf_permit_time and sberbank fixes, the two `_1m` windows settled)

- `maps_router_eta_1m`: its dtype casts moved into `_feature_types` as well (the cat/bin columns, and `timestamp`,
  which the parquet file already stores as a datetime); the processed frame is identical. Processing it peaks at
  162 GB of RAM, so it needs a large machine (see `TODO.md`).
- `sf_permit_time`: `Street Number`, `Unit` and `Zipcode` are now strings of whole numbers ("1625", "0", "94116"
  instead of "1625.0", "0.0", "94116.0"); pandas read them as int or float, and the old string cast went through
  float. Only these 3 columns change; checked: 0 errors, 0 warnings; new checksum
  `dfef6e633b868d96170fdaa565f88c62b8642afe58ba485e6ae85978a085258c` (README regenerated). Not built.
- `sberbank_housing_market_forecasting`: `state` is cast in `_feature_types`, after the build-year filter, so the
  level 33.0 no longer stays as an unused category. The one row with 33 (id 10092, likely a typo for 3) also has the
  range-coded build_year 20052009 and was already dropped by that filter. Only the category levels of `state` change.
- `consumer_complaints_1m` and `home_credit_default_stability_1m`: the 3-window splits of the v2 protocol are settled
  (the `TODO(verify)` markers are now plain comments). Checked, 0 errors. consumer_complaints: 3 quarters of 2025
  (test 134,242 / 131,511 / 88,402 rows for Q2 / Q3 / Q4, train 1M each, horizon 3 months). home_credit: 3 windows of
  2 months from 2020-05-01 (test 73,349 / 78,349 / 69,338, train 1M each, horizon 2 months). Both warn
  `splits_rows_unused` (6.4% and 14.2%: rows that no capped train side drew); home_credit also warns
  `dataset_missing_value_sentinel` for -1 in 3 `avgdbd*` columns, now accepted: they are "average days past or before
  due of payment" (Kaggle `feature_definitions.csv`), negative means paid early, -1 is the mode of a smooth
  distribution (-1 4.8%, -2 4.7%, -3 4.2%, 0 3.8%), missing values are already NaN, and the default rate rises from
  2.1% (more than a day early) over 3.3% (-1) and 4.5% (on time) to 8.6% (late). READMEs regenerated. Not built.

## 2026-10-01 (dtype casts moved into `_feature_types`)

- 52 definitions: the dtype casts the migrator had left in `_clean` now live in `_feature_types`, so every dataset
  declares its categorical, string and datetime columns in one place (and the generated `README.md` lists them).
  List-and-loop string casts became `string=[...]`; target casts went (the base class casts a classification target);
  casts a later step needs stay in `_clean` with a comment and are also listed (rossmann, telemonitoring,
  micro_mass, musk, parkinsons, coffee, homesite, kickstarter, consumer_complaints, climate, anes, california).
  Column drops stay as they are: `df.drop(columns=...)` already fails on a misspelled name.
- Verified: the processed frame of all 52 datasets is identical before and after (values, column order, dtypes and
  category levels per column), so the migration check against the v1 notebooks is unaffected; the 12 checked
  datasets touched keep their checksum (their `README.md` regenerated, only the "Feature types" lines changed).
- To keep the frames identical, two quirks stay and are listed in `TODO.md`: `sf_permit_time`'s `Street Number`
  strings read "101.0" (the v1 cast went through float), and `sberbank_housing_market_forecasting`'s `state` keeps an
  unused level (33.0). `early_learning_predictors`' `child_dob` now fails on a value it cannot parse instead of
  setting it to missing (every value parses today). `maps_router_eta_1m` is not done: its frame does not fit in
  memory (see `TODO.md`).

## 2026-10-01 (v2 split protocol: always 3 folds, frames sub-sampled to 1.5M rows)

- New split protocol for v2 definitions, in the new module `src/data_foundry/v2/splits.py`. Every dataset gets 3-fold
  cross-validation (20, 10, 3 or 1 repeats by train size, as before) or at least 3 temporal windows; no split trains
  on more than 1M or tests on more than 500k rows. Only a frame above 1.5M rows is sub-sampled, to 1.5M rows (rows
  stratified on the target, or whole groups; the row order is kept), in its `_1m` version, which then gets the same 3
  folds or windows. Before, a frame of 1.25M rows or more got one 1M / 250k split. `dataset check` replaces the v1
  findings `splits_dimensions_off_protocol` and `splits_test_over_budget` with the v2 ones and adds
  `splits_too_few` (a temporal task with fewer than 3 windows).
- v2 no longer uses `curation_recommendations`: the IID and grouped cross-validation, the temporal windows
  (`TemporalSplits`, moved from `curation_recommendations.get_temporal_window_splits`) and the sub-sampling live in
  `v2/splits.py`. The v1 helpers and `bundle_checks` are unchanged, so the v1 notebooks and the shipped containers
  keep the v1 protocol. Tests pin that the v2 cross-validation gives exactly the v1 splits, and the 27 checked
  datasets this does not touch give the same checksum and the same findings as before.
- Renamed (the frame fits 1.5M rows, so it is taken fully; `version_of`, `version_comment` and
  `subsample_to_budget` removed, record `v2_path` updated): `mercari_price_suggestion_1m` -> `mercari_price_suggestion`
  (about 1.48M rows, IID 1x3), `electric_motor_temperature_prediction_1m` -> `electric_motor_temperature_prediction`
  (about 1.30M rows, grouped 1x3), `lending_club_1m` -> `lending_club` (see the next entry).
- `lending_club`: only the 36-month loans issued up to 2015 (609,544 rows, before 1,310,259), tested on the quarters
  2015 Q2-Q4 (64,222 / 73,567 / 88,667 test and 383,088 / 447,310 / 520,877 train rows, horizon 3 months). The
  source file holds only the loans that had finished by the 2018Q4 snapshot: at least 99.8% of the 36-month loans
  up to 2015Q4, but 57-93% per quarter in 2016, and only 63-97% of the 60-month loans from 2014 on (counts from
  `accepted_2007_to_2018Q4.csv.gz`). The missing loans are mostly good ones, so later or longer loans skew the labels
  (default rate among finished loans 15-16% in 2013, 24-26% in 2016). `term` is joined only for the selection and
  dropped; `disbursement_method` is dropped (one value for these loans). The `_1m` version tested on 2016, the v1
  notebook on 2016-2018. Checked: 0 errors, 0 warnings; default rate 13.9%; new `README.md`. Not built.
- Still `_1m` (frame above 1.5M rows), now 3 folds or windows on the 1.5M-row sample: `amex_non_iid_1m`,
  `sepsis_prediction_1m` (grouped 1x3); `climate_model_weather_forecasting_1m`, `cooking_time_1m`, `delivery_eta_1m`,
  `maps_router_eta_1m` (3 windows of 7 days instead of 1); `consumer_complaints_1m` (3 quarters of 2025) and
  `home_credit_default_stability_1m` (3 x 2 months). These two carry a `TODO(verify)` marker for the window
  choice (see `TODO.md`).
- `covertype`: dropped the accepted `splits_test_over_budget` (its 257k-row test fold is within the 500k budget).
  `hotel_booking_demand`: dropped a diagnostic print of the v1 split recommendation (same checksum).
- Not run: apart from `lending_club`, none of the 11 changed datasets has been checked or built; their splits change
  at the rebuild.

## 2026-10-01 (dataset pages: README.md replaces report.md)

- The generated `report.md` of each dataset folder is now its `README.md`, so GitHub shows it below the folder's
  files. It is still written by `dataset check` / `build` from `dataset.py` and never edited by hand. New on the
  page: the files of the folder and what each is, links (curation record, original source, this collection's
  `README.md` and `CHANGELOG.md`), how to rebuild (raw-file folder, download commands, `check` and `build`), the
  feature types and the BibTeX (collapsed), and the curation notes. Tables longer than 10 rows are collapsed; a
  status line at the top says whether the dataset is built, and the build record stays at the end. Frontmatter
  format `data-foundry-report-v2`: the `feature_types` column lists moved into the body, because GitHub renders the
  frontmatter as a table at the top of the page (up to 137 lines for `mic`); the other keys are unchanged.
- Decision figures moved from `report/` to `figures/` (`kick`).
- The 30 checked datasets were moved (`git mv report.md README.md`) and regenerated with `dataset check`: 0 errors in
  all. 28 give the same checksum as before, including `consumer_complaints_1m` and `lending_club_1m`, so their
  reports were not stale after the `_1m` library change (open item closed, removed from `LEAK_AUDIT.md`).
  `diabetes_130_us` and `santander_customer_transaction_prediction` give a new checksum with the same data and
  splits (identical data-check and split tables; a second run gives the same checksum): the checksum also covers
  the metadata, and their committed reports were older than the last metadata edit in their `dataset.py`.
- Text only: the first docstring line of every `dataset.py` and the links in every `explore.ipynb` now name
  `README.md`; the template, the `/add-dataset` and `/verify-dataset` skills, AGENTS.md, CLAUDE.md, the repo
  README, `TODO.md` and this folder's `README.md` too.
- `early_learning_predictors`: removed `zindi_train.csv`, which `dataset.py` never read (the new page flagged it).
  The one `explore.ipynb` cell that compares our columns with the Zindi train set now reads the identical copy next
  to the shipped v1 notebook in `datasets/beyond_iid/grouped/early_learning_predictors/`. Checksum unchanged.

## 2026-10-01 (leak audit, second pass)

- Added `LEAK_AUDIT.md`: the leak-audit summary for the benchmark team and the tech report (the 10 removed and
  21 changed datasets with severity and source collection, the 3 kept datasets that affect results, small fixes
  and open items in the appendix). Linked from `README.md`.
- Skills: the leak-audit learnings (probes, what was decided per kind of leak, where the first suggestions were
  revised) are in `.claude/skills/check-candidate/references/leak_checks.md`, linked from `/check-candidate`,
  `/add-dataset` (and its `dataset_patterns.md` §D), `/verify-dataset` and `/triage-candidates`. New
  `scripts/v2/leak_probes.py <name>` runs the cheap probes on a folder (single-feature and missingness scores, scores
  without the top features, exact copies across the split, 1-NN label agreement, nearest-neighbour distance score).

- `sf_permit_time`: right-censored target fixed. Kept permits filed before 2024 (116,954 -> 99,847 rows; recent
  filings miss their slow permits, p90 days to issue about 300 -> 97 for 2025) and switched from 6 yearly windows to
  2025 to 9 half-year windows 2019-H2..2023-H2 (train >= 55%, horizon 6 months). Swapped the latitude/longitude names
  (WKT is POINT (lon lat)); the download description now states the filed_date filter, the download date and the new
  portal domain data.sf.gov. `dataset_constant_column` accepted (Y-or-missing flags). First `report.md`
  (0 errors, 0 warnings).
- `sepsis_prediction_1m`: comment only. The rows hold no future information; the leak risk is in the evaluation
  (complete test records, septic records end shortly after onset), so predictions must be causal per patient and
  scored with the PhysioNet 2019 utility per patient (planned scorer change); Patient_ID is group metadata only.
  First `report.md` (0 errors, 2 warnings; both fixed in the library, see the next entry).
- v2 library: sub-sampled `_1m` frames now drop category levels that no longer occur (dtypes are set on the full data;
  `sepsis_prediction_1m` kept 7,740 unused Patient_ID levels), and `splits_dimensions_off_protocol` skips a single
  split that fills the 1M train budget (whole groups left the sepsis frame 6 rows below 1.25M, so the check asked for
  1x3). This changes the saved frames of all `_1m` datasets: `sepsis_prediction_1m/report.md` is regenerated
  (0 errors, 0 warnings); the reports of consumer_complaints_1m and lending_club_1m are stale until regenerated after
  the audit.
- `sdss_17`: now a photometric task. Dropped `redshift` (fitted together with the class), `plate` and `fiber_ID`
  (spectroscopic pointing and slot: they encode the targeting program and duplicate the dropped MJD; AUC 0.80 alone,
  and they make LightGBM worse); deduplicated by sky position instead of the float-rounded `obj_ID` (which had removed
  21,947 distinct objects; 78,053 -> 99,999 rows); -9999 set to missing. Not built; `report.md` regenerated
  (0 errors, 0 warnings).
- `online_shoppers_purchasing_intention_dataset`: kept only June-December sessions (12,330 -> 6,875) and dropped the
  then-constant `SpecialDay`. In February-May every buyer has `PageValues` > 0 and it alone gives AUC 0.974 (likely
  the session's own purchase in the page-value table); from June it behaves like the paper's historical page metric
  (AUC 0.814). Split stays IID. TabArena v0.1 dataset. Not built; first `report.md` (0 errors, 0 warnings).
- `mutual_funds_india`: dropped `rating`, the Value Research star rating, which ranks funds within their category on
  60% 5-year and 40% 3-year risk-adjusted return and so is computed partly from the target (`returns_3yr` is the
  trailing return of the April 2023 snapshot). R^2 0.811 -> 0.783. Not built; `report.md` regenerated.
- `kick`: comments only, splits and features unchanged. The curation comment and the split decision no longer claim
  the Kaggle split was grouped by auction location (a buggy check; 78.9% of Kaggle test rows are at a location also
  in train); the temporal split stays. Missing `WheelType` (likely blanked on kick-back; AUC 0.757 -> 0.691 without it)
  is noted as a potential leak kept on purpose. `report.md` regenerated (0 errors, 0 warnings).
- Removed `iranian_churn`: retired (`No (Retired)`, Data Quality Issue). The paper's design ends each churner's
  feature window at the churn month (Keramati & Ardabili 2011, Sec. 4.1), so the task detects customers who are
  already leaving (AUC 0.986); there are no dates to rebuild a common prediction point.
- `homesite_quote_conversion`: comment only. `PropertyField37` x `PersonalField12` may be a post-quote status code
  (AUC 0.965 -> 0.915 without it), kept on purpose: anonymised fields, set up that way by the host, not flagged in the
  Kaggle discussions; revisit if documented. First `report.md` (0 errors, 2 warnings: 13 columns constant after the
  -1 -> NaN replacement, and a `' '` level in GeographicField63; both open).
- `jm1`: dropped exact duplicate rows (1,973) and every copy of a code-metric vector that occurs with both labels
  (176 rows): 10,885 -> 8,736 rows. 25% of rows shared their vector with another row, so random splits put copies on
  both sides. TabArena v0.1 dataset. Not built; `report.md` regenerated (0 errors, 0 warnings).
- `south_africa_coronary_heart_disease`: comment on post-outcome measurement (ESL Sec. 5.2.2: risk factors measured
  after the heart attack), which weakens rather than leaks the signal; features unchanged. `report.md` regenerated.
- `home_credit_default_risk`: definition restructured without changing the data (identical frame hash): all tables
  read in `_load_raw`, one helper per kernel function, column lists as module constants, unused list removed, and
  `_feature_types` no longer lists 25 categorical columns that the feature selection drops (the definition did not
  build). `dataset_missing_value_sentinel` accepted (`POS_MONTHS_BALANCE_MAX = -1` is the month before the
  application). Not built; `report.md` regenerated (0 errors, 0 warnings).
- Removed `ghanas_indigenous_intel`: retired for now (`No (Retired)`; Too Small, Data Quality Issue; to revisit).
  Farmers submit in single-label batches, so the 10,928 rows are 626 farmer-days, and each test window holds rain from
  only 3-6 farmer-days; without the reporter's identity LightGBM is near always-NORAIN (macro-F1 0.261 vs 0.241). The
  "no rain" label likely mixes no rain with no measurement (22 of 43 farmers never record rain in the rainy season).
- Removed `customer_satisfaction_in_airline`: retired (`No (Retired)`; AHDS, Data Quality Issue, Duplicate, Missing
  source information). The passenger ratings of the base Kaggle file are generated (rating columns copied from one
  another within customer segments, e.g. wifi = gate location in 95% of one segment), and the shipped file is a
  manipulated copy of it (misnamed rating columns, replaced distances, 14,659 labels flipped by a rule on the dropped
  Gender column). TabArena v0.1 dataset; the shipped notebook and collection pin are unchanged.
- `garments_worker_productivity`: `incentive` is now the previous working day's value (`incentive_lag_1`), like the
  other end-of-day columns. The paper (Al Imran et al. 2021, Sec. 3.1) defines it as a structured incentive paid for
  achieved performance, and within teams its daily changes follow the same day's productivity (Spearman 0.53) rather
  than the previous day's (0.07). LightGBM RMSE on the 30 splits 0.134 -> 0.140 (no incentive 0.141). Not built;
  `report.md` regenerated (0 errors, 0 warnings).
- Removed `ecommerce_shipping`: retired (`No (Retired)`, AHDS + Missing source information). `Warehouse_block` is
  `ID mod 6` (cycle D, F, A, B, C, F) and `Mode_of_Shipment` a 137-ID cycle, with no exception in 10,999 rows, so the
  file is generated; the target comes in two ID blocks (IDs 1-3,135 all late, AUC 0.506 on the rest) and the source
  cannot be traced. TabArena v0.1 dataset; the shipped notebook and collection pin are unchanged.
- `consumer_complaints_1m`: rebuilt from the CFPB FOIA narratives archive (CCDB exports 1-14, exported 2026-09-14,
  in `local-data-warehouse/consumer_complaints/foia_archive/`). The CFPB removed the narratives from the live download on
  2026-09-14, so the old download description no longer reproduces the dataset. The 2026-01-23 build filtered out
  complaints still "In progress" (7-70% of Oct-Dec 2025), which censored the test window; the archive labels are
  settled. Data now ends 2025-12-31 (narratives after 2025 are rare and differently selected), test window
  Oct-Dec 2025 (203,139 rows, 3-month horizon). The dispute filter became the equivalent date filter (>= 2017-04-24)
  and the consent filter "has a narrative"; narrative line endings normalised; label-conflicting duplicates now all
  dropped, as the comments said. `dataset_pure_feature_value` accepted (Block, Inc. company response policy).
  Not built; `report.md` regenerated (0 errors, 0 warnings).
- `coffee_rating_prediction`: temporal splits changed from 5 six-month windows (the oldest trained on 44% of the rows)
  to 13 two-month windows walking back until train would fall below 50% (54-115 test rows each, horizon 2 months).
  Monthly windows (26) would match the split-count convention but hold 2-72 reviews each. Not built; `report.md`
  regenerated.
- `get_temporal_window_splits`: calendar windows without `n_windows` now stop at the start of the data (they walked
  back until the timestamp overflowed). Skills: widen temporal windows that would hold fewer than about 50 test rows.

## 2026-09-30 (leak audit: retirements and fixes)

- `diabetes_130_us`: follow the paper's cohort (Strack et al. 2014, Sec. 2.3): keep each patient's first encounter
  (sorted by `encounter_id` to make it explicit; the kept encounters are unchanged) and remove encounters ending in
  death or hospice
  (1,084 "Expired", all not readmitted; 461 hospice). 71,518 -> 69,973 rows. "?" and "NULL" set to missing. Not built;
  `report.md` regenerated (0 errors, 0 warnings).

- `hotel_booking_demand`: training now holds only bookings arriving before each prediction point (the kept
  future-arrival cancellations were 100% cancelled; `splits_temporal_leakage` resolved); dropped `BookingChanges`,
  `AssignedRoomType`, `RequiredCarParkingSpaces` (recorded after the prediction point); `Agent`/`Company` "NULL" set to
  missing; horizon 3 months. The migrated `_make_splits` dropped the outcome columns before using them (crash); they
  are now dropped after splitting. LightGBM log loss about 1.7 -> 0.33. Not built; `report.md` regenerated.

- Removed `seismic_bumps`: retired (`No (Retired)`, `Too Small`). The rows are consecutive shifts of a
  non-stationary sequence, so the IID split is wrong; under the temporal convention (30 splits, >= 50% train) the
  newest half holds only 49 of 170 positives, 0-5 per test window. TabArena v0.1 dataset; the shipped notebook and
  collection pin are unchanged.
- Skills: the temporal split convention (as many splits as an IID task of that size, >= 50% train) and a check for
  positives per test window are now in the curation guidelines and `dataset_patterns.md`.

- `california_house_prices_2020`: the deduplication reordered rows by address, so `time_index` (and the temporal
  split) was the alphabetical address rank; rows are now sorted back to the Kaggle Id (= sale order) before
  `time_index` is rebuilt. Splits unchanged in form (3 row windows, newest first). Not built; `report.md` regenerated.

- `in_vehicle_coupon_recommendation`: grouped splits on a new `respondent` column (consecutive blocks of the same
  first-part survey answers in the raw file, 587 groups), i.e. a cold-start task; AUC 0.83 IID -> 0.75 grouped.
  TabArena v0.1 dataset. Not built; `report.md` regenerated (0 errors, 0 warnings).

- `wine_quality`: dropped exact duplicate rows (6,497 -> 5,320; identical features and score, no conflicts) instead
  of the audit's grouped split; the split stays IID. `task_target_low_cardinality` accepted (median expert grade,
  modelled as regression by Cortez et al. 2009). TabArena v0.1 dataset. Not built; `report.md` regenerated.

- `emscad`: dropped reposts (identical except `job_id` and `location`, per Vidros et al. 2017 Sec. 5) and switched to
  grouped splits on a new `poster_group` (exact company profile or poster-specific masked contact hash); 17,460 ->
  16,116 rows, 4,441 groups. LightGBM AUC about 0.99 IID -> 0.938 grouped. Blank-looking text values set to missing.
  `dataset_pure_feature_value` accepted (large legitimate clients). Not built; `report.md` regenerated.

- Removed `hazelnut_spread_contaminant_detection`: retired (`No (Retired)`, `Data Quality Issue`). The 2,400 rows are
  repeated scans of about ten contaminant set-ups (Urbinati et al. 2020, Sec. IV.A); the set-up label was never
  released and the file order does not reveal it, so a grouped split cannot be built. TabArena v0.1 dataset; the
  shipped notebook and collection pin are unchanged. The outreach to the authors is noted in its record.

- `biogeographical_ancestry_prediction`: dropped the Turkey class (a separately genotyped source with an assay
  artefact at `rs3857620`: AG in 24/28 Turkey samples, GG in all others) and the two SNPs that are constant without it
  (`rs3857620`, `rs367953206`); `NN` no-calls set to missing. 635 -> 607 rows, 10 -> 9 classes, 104 -> 102 features.
  Not built; `report.md` regenerated (0 errors, 0 warnings).
- `report.md` rendering: a data-check entry that is a message instead of a table (e.g. "No numeric features to
  summarize." for an all-categorical dataset) crashed `dataset check`; it is now written as text (tested).

- `santander_customer_transaction_prediction`: dropped the 400 `var_i_has_one`/`has_zero` features (Kaggle #1
  solution), computed from the labels of all rows before splitting; 600 -> 200 features (the raw vars). LightGBM AUC
  0.903 -> 0.896. `curation_comments` note that the value-count technique is worth doing inside a pipeline, per fold.
  Not built; `report.md` regenerated (0 errors, 0 warnings).

- Removed `maternal_health_risk`: retired (`No (Retired)`, `Data Quality Issue`). Only 416 of 1,014 feature vectors
  are unique (the file's tail is copies of earlier rows), and the real group structure (six collection sites, IoT
  device and web portal; Ahmed & Kashem, STI 2020) is not in the file, so no split can be trusted. TabArena v0.1
  dataset; the shipped notebook and collection pin are unchanged. See `curation/records/maternal_health_risk.md`.

- `hepatitis_c_prediction`: rounded `ALB`, `ALT`, `AST`, `BIL`, `CREA`, `GGT`, `PROT` to integers for all rows and
  dropped `ALP`; donor and patient rows were recorded with different precision (and `ALP` is missing only for
  patients), which separated them at AUC 0.9997. 12 -> 11 features. Not built; `report.md` regenerated by
  `dataset check` (0 errors, 0 warnings).

- `heart_failure_followup_survival`: dropped `time` (follow-up days, which end at death or censoring) instead of
  converting it to `month_to_follow_up`; 12 -> 11 features. LightGBM AUC 0.90 -> 0.75.
- `mic`: predict at admission; dropped the 9 ICU day-1..3 columns (`R_AB_*`, `NA_R_*`, `NOT_NA_*`), whose
  missingness encodes death before day 2/3; 111 -> 102 features. Death AUC 0.93 -> 0.91.
- `kickstarter`: dropped the creator's project `profile` (and `profile_blurb`), present only for funded projects;
  and `staff_pick` (can be awarded mid-campaign); the task now simulates predicting at launch. 14 -> 12 features,
  187,118 -> 187,117 rows (one more exact duplicate once the profile is gone). AUC 0.924 -> ~0.886 (leak audit).
- All three: not built; `report.md` regenerated by `dataset check` (0 errors, 0 warnings). See their records.

- `anes_voting_2026`: dropped 57 post-election columns, 318 -> 261 features (not built; `report.md` regenerated by
  `dataset check`, 0 errors, 0 warnings). `VCF1005` is built from the post-election House vote (codes 1/2 exist
  only for voters); `VCF0426`/`VCF0427` list "no Post IW" and 54 `VCF92xx` list "no post data" in the Feb 2026
  codebook, which the "no post IW" filter missed. The 10 of them in `num_cols` were removed from it. LightGBM mean
  AUC on the temporal splits: 0.930 -> 0.855. See `curation/records/anes_voting_2026.md`.

- Removed `prostate_cancer_detection`: retired (`No (Retired)`, `Data Quality Issue`). The label is readable from
  sample-processing artefacts: the m/z < 1 Da channels give AUC 0.83, and two same-label groups (Benign vs NED)
  separate at 0.99; the paper's own 7 features separate those groups at 0.92-0.97 but the label only at 0.62-0.70.
  No batch IDs survive. See `curation/records/prostate_cancer_detection.md`. The shipped BeyondArena notebook and its
  collection pin are unchanged.

## 2026-09-29 (leak audit: retirements)

- Removed `video_game_fps_prediction`: retired (`No (Retired)`, `Trivial` + provisional `AHDS`). The target is a
  CPU × GPU lookup (log FPS = game + CPU + GPU, R² 0.99998) and the grouped split leaves every test CPU and GPU in
  train; Peeters et al. 2021 only assume the fpsbenchmark values are reliable. See
  `curation/records/video_game_fps_prediction.md` and the BeyondArena leak audit (2026-09-24). The shipped BeyondArena
  notebook and its collection pin are unchanged.

## 2026-09-29 (memory, stable ids, load/clean split, record links)

- Memory: `_load_raw`, `_clean` and the dtype cast run under pandas copy-on-write, and `_clean` gets a shallow copy
  of the cached raw data, so a column is copied only when it changes (half the peak memory in a 320 MB test). The
  cached raw data still never changes (tested). No definition uses the chained assignment that copy-on-write
  would silently ignore.
- `_load_raw` / `_clean` split in the 12 definitions that did all their work in `_load_raw`: asp_potassco,
  sat11_hand_algo_runtime, hazelnut, kickstarter, immoscout, miami_housing, qsar_tid_11, rossmann (its unused
  Kaggle test frame removed), polish_companies_bankruptcy, seismic_bumps, video_game_fps_prediction,
  website_phishing. biomechanical, pancreatic, prostate and jm1 already only read.
- Stable anonymous ids: asp_potassco, sat11, video_game_fps_prediction, cardiotocography and musk mapped ids to
  `uuid.uuid4()`, so the data (and, for the grouped ones, the splits) changed on every run. They use the new
  `anonymize_ids` (a hash of each value). New definition check `definition_nondeterministic` rejects random ids and
  unseeded randomness.
- `kickstarter`: ruff's auto-fix had turned `df[df["disable_communication"] == False]` into `df[not ...]` (it fails
  on a Series); restored as `.eq(False)`. E711/E712 are now unfixable in `pyproject.toml`, so `ruff --fix` cannot
  rewrite a pandas comparison again.
- Records point at both: `notebook_path` (the BeyondArena notebook) and the new `v2_path` (the definition here),
  filled by `sync-notebooks` for 141 records; the dashboard links it with 🧩.

## 2026-09-29 (temporal splits declared; decisions)

- The 17 migrated temporal datasets declare `TemporalSplits` instead of hand-written `_make_splits` (not run).
  `hotel_booking_demand` stays custom (its as-of-date filtering; open with the leak audit). Expected differences:
  - `climate_model_weather_forecasting_1m`, `cooking_time_1m`, `delivery_eta_1m`, `maps_router_eta_1m`: the test
    window is the last 7 calendar days (v1 took from `max().normalize() - 1 week`, 8 calendar days);
  - `sberbank_housing_market_forecasting`: 5 contiguous calendar 6-month windows (v1's first window was open-ended
    and `DateOffset(day=1)` left a few days in no window);
  - `california_house_prices_2020`, `mercedes_benz_greener_manufacturing`, `kickstarter`, `sf_permit_time`: the newest
    window is now split 0 (v1 was oldest first, the `splits_temporal_order` warning);
  - `home_credit_default_stability_1m`, `ghanas_indigenous_intel`: the frame is now sorted by time (v1 was not);
  - `kickstarter`: the split cell had added a `year` column (`to_period("Y")`, from exploration) to the data; gone;
  - `ieee_fraud_detection`: `time_horizon` is the integer 1 (was the string "1");
  - the others (anes, coffee, consumer_complaints, garments, ieee, rossmann, home_credit windows) should match.
- `covertype`: `splits_test_over_budget` accepted (one whole wilderness area, 257,015 test rows).
- `pva_revenue_prediction_kddcup98`: removed the regression alternative notebook; the shipped classification task
  is the folder's `dataset.py` (the regression notebook stays in `datasets/beyond_iid/` as history).

## 2026-09-29 (all datasets in the v2 format)

- Dtypes are a hook, not class attributes: `_feature_types(df)` returns `FeatureTypes(categorical=..., string=...,
  datetime=...)` for the cleaned frame (a classification target is a category without being listed), and column
  drops happen in `_clean` (`drop_columns(df, [...])` fails on a misspelled name). The five pilots were rewritten
  and give the checksums of their reports (lending_club_1m then changed, below).
- Converted the other 136 notebooks with `scripts/v2/migrate_notebook_to_v2.py` (not run; each folder keeps its
  v1 notebook until `scripts/v2/check_equivalence.py` has checked it). All 141 definitions import and pass ruff.
  The `_1m` notebooks moved to `<name>_1m/` folders. `pva_revenue_prediction_kddcup98/dataset.py` is the shipped
  classification task (`_clf.ipynb`). `rossmann_store_sales` declares `time_horizon = 42`.
- `home_credit_default_stability_1m`: `run_large_data_preprocessing.py` is now `_prepare_raw_files` (reads from
  `raw_dir`, loguru and prints removed). `sberbank_housing_market_forecasting`, `labour_inspection_compliance`,
  `ieee_fraud_detection`: sibling files are read from the definition's folder, not the working directory.
- `lending_club_1m`: drops the joint-applicant fields, which are only filled from 2017 on while this version keeps
  loans up to 2016 (checked on the raw file; not a join bug). The report has no warnings left.
- Library: a sub-sampled temporal frame is sorted by time again (no `task_time_on_not_sorted` warning);
  `raw_data_from` points a dataset at another dataset's raw files; `CuratedContainer.save()` defaults to the
  resolved warehouse (`$DATA_FOUNDRY_WAREHOUSE`). CI lints `datasets/_dev/tabarena-v0pt2/*/dataset.py`.
- Not built; the shipped containers are unchanged.

## 2026-09-29 (v2 API: flat attributes and standard steps)

- The v2 dataset class now declares everything as flat class attributes (`unique_name`, `year`, `source`,
  `download_description`, `bibtex`, `target`, `problem_type`, ...). Multi-line text is indented like code and
  dedented; the BibTeX key is parsed from the entry; the regime data tags, the metric (roc_auc / log_loss / rmse)
  and stratifying on a classification target are defaults.
- Reading and cleaning are two hooks: `_load_raw` (cached, so edits to the cleaning never re-read the files) and
  `_clean`. After `_clean` the base class drops `drop_columns`, casts `categorical_features` / `string_features` /
  `datetime_features` (unused categories removed), and fixes the row order: a stable sort by `time_on` for temporal
  tasks, else a shuffle with seed 42. The shuffle seed (42) and the split seed (4267) are fixed in the base class.
- Temporal splits are declarative: `TemporalSplits(window, unit, n_windows, step, gap, cutoffs,
  min_train_fraction)` on the new `curation_recommendations.get_temporal_window_splits`, with a generated splits
  comment and, for calendar windows, the horizon. Default splits get one comment, "Default splits.".
- `_prepare_raw_files` replaces `_prepare_raw`: the acquire_valued_shoppers_challenge polars step is now a method of
  its class (`run_large_data_preprocessing.py` removed) and reads from `raw_dir`.
- New optional hook `_decisions(raw, df)`: decisions with a table or a figure, rendered into `report.md`
  ("Decisions", figures under `report/`). `kick` has the first two.
- `explore.ipynb` starts with `ds = workbench()`, which reloads `dataset.py` on every edit and keeps the raw cache.
- Metric names are canonical (`task_metric_not_canonical`, an error, for aliases such as `root_mean_squared_error`
  or `MAPE`). `5g_energy_consumption.ipynb`: `objective_metric_name="MAPE"` -> `"mape"`.
- The five pilots are rewritten in this form. Checked with `scripts/v2/check_equivalence.py` against the notebooks
  they came from (recovered from git), which now compares content (rows as a multiset, dtypes, fold sizes,
  normalised metadata):
  - `airfoil_self_noise`, `early_learning_predictors`, `acquire_valued_shoppers_challenge`: same content.
  - `kick`: same rows; the 9 windows of 28 purchase dates are now anchored at the newest date (v1 anchored them at
    the oldest), so the fold sizes differ slightly.
  - `lending_club_1m`: same 1,310,259 rows before splitting; the stable time sort orders ties differently, so the
    capped test side draws other rows. The declarative split also fixes the discarded train positions.
- Not built; the shipped containers are unchanged.

## 2026-09-29 (v2 dataset folders: pilot)

- New format, `data_foundry.v2`: a dataset is a folder with `dataset.py` (one `AbstractCuratedDataset` subclass: the
  metadata as class attributes, the preprocessing in `_load`, hand-built splits in `_make_splits`), a free-form
  `explore.ipynb`, and a `report.md` generated by `data-foundry-curation dataset check` (no save, no UUID) or
  `dataset build` (saves; records UUID, checksum and git commit in the frontmatter). Scaffolding is the
  `/add-dataset` skill, which replaces `/process-dataset`.
- Converted five pilot datasets with `scripts/v2/migrate_notebook_to_v2.py` and removed their notebooks:
  `airfoil_self_noise` (IID), `early_learning_predictors` (grouped), `kick` (temporal),
  `acquire_valued_shoppers_challenge` (temporal, `_prepare_raw` runs `run_large_data_preprocessing.py`) and
  `lending_club_1m` (the folder is now `lending_club_1m/`, not `lending_club/`).
- Logic unchanged: `scripts/v2/check_equivalence.py` builds each definition and runs the old notebook, and all five
  give the notebook's container checksum (frame, dtypes, metadata and splits). The polish after conversion removed
  dead code (kick's unused test frame and analysis column), diagnostic prints and duplicated seeds only, and was
  re-checked the same way. Exploration cells moved to `explore.ipynb` (kick's recompute the analysis column there).
- A `_1m` definition reads its raw files from the folder of the dataset it was made from
  (`<warehouse>/lending_club/`); the v1 notebook read `<warehouse>/lending_club_1m/`, which does not exist.
- Not built; the shipped containers are unchanged.

## 2026-09-29 (one notebook per sub-sampled dataset)

- A `<name>_1m.ipynb` notebook is the sub-sampled version of a dataset (`unique_name="<name>_1m"`,
  `version_from_unique_name`, `version_comment`) and the only notebook in its folder. Removed the ten full-size
  siblings it replaced: `amex_non_iid`, `climate_model_weather_forecasting`, `consumer_complaints`, `cooking_time`,
  `delivery_eta`, `home_credit_default_stability`, `lending_club`, `maps_router_eta`, `mercari_price_suggestion`,
  `sepsis_prediction` (their originals remain in `datasets/beyond_iid/`).
- `electric_motor_temperature_prediction` is sub-sampled now, so it became `electric_motor_temperature_prediction_1m`
  (new `unique_name` and version fields; like every `_1m` notebook it reads its raw data from
  `<warehouse>/electric_motor_temperature_prediction_1m/`).
- The IID and grouped `_1m` notebooks (`amex_non_iid_1m`, `sepsis_prediction_1m`, `mercari_price_suggestion_1m`,
  `electric_motor_temperature_prediction_1m`) now build the template's recommended single split and sub-sample it with
  `curation_recommendations.subsample_split_to_budget` (whole customers / patients / profiles; rows for mercari),
  replacing a hard-coded split with hand-written group sub-sampling (amex, sepsis) and a 1.25M-row sample before
  splitting (mercari). Checked on the shipped data: all within 1M train / 250k test rows (amex was 1,000,350 train;
  sepsis 258,511 and electric motor 327,320 test), no group on both sides. The temporal `_1m` notebooks already use
  `subsample_temporal`.
- Library: `subsample_split_to_budget` added; `get_recommended_splits_dimensions` now recommends the single split for
  every dataset of 1.25M rows or more, also when it counts groups (per-group labels).
- Not re-run; the shipped containers are unchanged.

## 2026-09-29 (one split seed)

- One split seed everywhere: every notebook that builds splits defines `split_random_state = 4267` (the library's
  `SPLIT_RANDOM_STATE`), passes it to `get_recommended_iid_splits` / `get_recommended_grouped_splits` /
  `subsample_temporal` and to any sklearn splitter, and records it in `PredictiveMLSplitsMetadata(split_random_state=...)`
  (131 notebooks). Before, the IID single train/test split ignored the seed and used 42, `subsample_temporal` defaulted
  to 42, and the hand-built splitters used 42 (`amex_non_iid`, `sepsis_prediction`) or 43 (`sepsis_prediction_1m`).
- Re-running a notebook gives a different split than the shipped container where the seed changed:
  `mercari_price_suggestion(_1m)` and `amex_non_iid_1m` (42 → 4267), the 7 temporal `_1m` notebooks that call
  `subsample_temporal` (42 → 4267) and `sepsis_prediction_1m` (43 → 4267). All other IID/grouped splits are
  unchanged: 118 of the 120 shipped ones were regenerated exactly from their shipped data.
- Not re-run; the shipped containers are unchanged.

## 2026-09-29 (metadata fixes)

- `micro_mass`: set `objective_metric_name="log_loss"` (was empty, a bundle-check error). It is TabArena's default for
  multiclass tasks, so runs already fell back to it, and 23 of the 25 multiclass BeyondArena datasets use it.
- `rossmann_store_sales`: declared `time_horizon=42`, `time_horizon_unit="days"` (was missing, a bundle-check error).
  The split code already uses 42-day test windows with a 1-day planning gap, following the competition's "predicting
  their daily sales for up to six weeks in advance".
- Both pass `run_bundle_checks` on the shipped containers with the corrected metadata; not re-run or re-saved.

## 2026-09-29 (template update)

- Brought all 152 notebooks in line with `datasets/_template/_template.ipynb` without touching preprocessing or split
  logic: `run_all_checks(problem_type=task_mold.problem_type)` instead of `classification=...`; the single export cell
  replaced by the template's *Bundle* (`describe()`), *Bundle Checks* (`run_bundle_checks(...).raise_if_errors()`) and
  *Export* (`save()` + `verify_saved_container`) cells; heading typos fixed in `cardiotocography` and
  `coffee_rating_prediction`.
- `give_me_some_credit`: `RevolvingUtilizationOfUnsecuredLines` is numeric again (it was cast to a ~126k-level
  category).
- `allstate_claims_severity`: closed the unbalanced brace after `\url{...}` in the BibTeX.
- `sepsis_survival_minimal_clinical_records`: removed the stray `"` around the BibTeX entry and set
  `academic_reference_bibtex_key` to `chicco2020survival` (was `hicco2020survival`).
- `blood_tests_drink_prediction`: set the empty `academic_reference_bibtex_key` to `UCILiverDisorders2016`.
- These notebooks have not been re-run; the shipped containers are unchanged.

## 2026-09-29

- Created the folder from `datasets/beyond_iid/` at commit `72c30d4`: 141 dataset folders, one per dataset, without
  the `new_iid` / `old_iid` / `temporal` / `grouped` level. Each folder has the same files as its source folder
  (shipped notebook, sibling runs, helper files); notebook outputs and execution counts are cleared.
- Removed `homeq_default_prediction`: retired on 2026-09-24 (`No (Retired)`, class-conditional generation artefacts;
  see `curation/records/homeq_default_prediction.md` and `curation/audits/beyondarena_leak_audit_2026-09-24.md`).

- 2026-11-09 — meituan_food_delivery_time: complete fresh 15-feature qualification after Myunghwan chose forecast-free independent ETA; preserve source cohorts and all-event cutoffs, resolve issue1 with actual words, retain prior assisted evidence as sensitivity. Fresh probes and two-seed models pass; metric/warning/final inclusion pending.

- 2026-11-09 — meituan_food_delivery_time: Myunghwan approves final inclusion of the forecast-free definition, fallback RMSE in minutes and retaining 62 unused October 25 rows; record the specific accepted warning and close scientific review. No data/feature/split change or build/commit request.
