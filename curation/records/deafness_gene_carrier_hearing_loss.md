---
unique_name: deafness_gene_carrier_hearing_loss
name: Hearing loss among carriers of GJB2/SLC26A4/MT-RNR1 variants (Luo et al. 2021, Mendeley 6mh8mpnbgv)
checked_by:
- Andrej
suggestion: 'Yes'
priority: 1
decision_markers:
- Selection Bias
- Class-dependent Recording
tags:
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
original_source: Other
year: '2021'
collection_period: Oct 2009 - Aug 2020
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/6mh8mpnbgv/1
- https://www.nature.com/articles/s41467-024-45879-8
- https://doi.org/10.1186/s12911-026-03654-3
- https://doi.org/10.17632/6mh8mpnbgv.1
- https://doi.org/10.1016/j.ebiom.2021.103322
v2_path: datasets/_dev/tabarena-v0pt2/deafness_gene_carrier_hearing_loss/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**AI summary:**

**Screening (AI, 2026-11-25):** `TBD -> 2nd Tier`, priority 1: real genotype data of a Chinese hereditary hearing loss case-control study (Luo et al. 2021, Mendeley Data, CC BY 4.0), 1,209 + 569 people with variants at 144 sites of GJB2, SLC26A4 and MT-RNR1; the target is hearing-loss patient against variant carrier with normal hearing, not "inheritance" as Shaktah labels it; small, sparse (280 distinct genotype patterns in the 1,209 discovery rows) and with family members among the rows.
- Source: Luo, Li, Xu, Hong, Yang, Chen, Chen, Wu, "Machine learning-based genetic diagnosis models for hereditary hearing loss by the GJB2, SLC26A4 and MT-RNR1 variants", EBioMedicine 69:103322 (2021), doi 10.1016/j.ebiom.2021.103322 (read from Europe PMC, PMC8237285); data: Mendeley Data 6mh8mpnbgv v1, "Data for: Machine learning-based genetic diagnosis models ...", published 2021-03-16, CC BY 4.0. Record description: "The two data sets were processed sequencing data, of which the Discovery Set was from the medical records and the Validation Set was from the Disabled Persons' Federation. PS: No mutations found were indicated by 0, heterozygous mutations by 1, and homozygous mutations by 2". As published (previewed): `Discovery Set.xlsx` 1,209 rows x 145 columns (`Diagnoses` 918 patients = 1 / 291 carriers = 0, 144 variant columns under a gene header row; one cell is a blank string); `Validation Set.xlsx` 569 rows (436 / 133). Every row has 1 to 6 variant alleles (all wild types excluded, Methods). The paper counts 1,898 subjects with 411 discovery carriers; the release holds 1,778, 120 discovery carriers fewer (unexplained; to ask or note).
- Target: Methods, "Sample collection": "the sample data were divided into carriers and HHL patients according to whether they passed the hearing screening test or not ... (1) 1354 patients with GJB2, SLC26A4 and MT-RNR1 hot spot variants who failed the hearing screening test and were diagnosed as HHL; (2) 544 people with GJB2, SLC26A4 and MT-RNR1 hot spot variants who passed the hearing screening test and were diagnosed as HHL gene carriers". So the label is the hearing phenotype of a variant carrier (penetrance / genetic diagnosis), not the mode of inheritance; the record's `unique_name` and Shaktah's "hereditary hearing loss inheritance" misname it (renaming is the curator's call).
- Use case: Interpretation: "an efficient and effective tool for HHL prediction when high throughput sequencing data are available"; actor: a genetic counsellor interpreting a carrier's variants (newborn or family screening) on whether they explain or predict hearing loss; fit approximate (in the clinic the hearing test itself is cheap and the label; the model stands in for expert variant interpretation, which the paper's EI baseline is). Collection: "electronic medical records of 2660 patients and their immediate family members from October 2009 to April 2017" (discovery), no date per row (`Samples: Over Time`, `Time: Lost`); hearing status exists with the genotype (no target tag); family members are among the rows, with no family id (a group key the release lacks); type Clinical Study.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`, the transfer untested) because [CLI.meets] the source validates at another recruiting source (the Disabled Persons' Federation and community screening), [PLACE.several] the release holds two sources, one per file, short of the enough-groups check, [PLACE.units] one row per person (families unkeyed). Open: whether to ship the source's discovery-to-validation split (Arasteh and Shaktah both keep it) as a recorded departure; the family clusters, which no id recovers (SPLIT-9).
- Siblings and duplicates: `audiology_diagnosis` (retired `Trivial`, a different task: hearing-loss type from the audiogram), `hbdc_audiogram_air_bone_gap` (audiograms, another task); no record of these genotype files. Arasteh et al. 2024 used the two Mendeley files as its training and test sets ("1209 (76/24)" and "569 (77/23)", Table 1) without changes beyond median imputation; Shaktah et al. 2026 kept that split and dropped training columns with under 0.5% ones (`TabPFN_HearingLoss_CPU.py`). Both are copies (PROV-4, PROV-8): /add-dataset starts from the Mendeley record. External collections: Arasteh et al. 2024; Shaktah et al. 2026.
- Better data: none found (data scout, 2026-11-25: Mendeley, Zenodo, the web). A 2025 newborn screening study of the same genes (Frontiers in Pediatrics, about 15.8k newborns) releases no data and has another use case.
- Papers and pages: Luo et al. 2021 (SVM AUC 0.803 in 10-fold CV, 0.751 external; genetic risk score and expert interpretation baselines); Arasteh et al. 2024 (ChatGPT ADA RF 0.773, re-implemented SVM 0.762); Shaktah et al. 2026 (Bagging 0.758, LR 0.534, TabPFN 0.770).
- Metric: Luo et al.: "The predictive performance of all model types was evaluated by two important classifier performance evaluation indicators in machine learning: the receiver operating characteristic curve (ROC) and area under the curve (AUC)" (Methods), with accuracy, sensitivity, precision and F1 also defined; models ranked by AUC, so `roc_auc`, deliberate or the fallback either way (MET-5, MET-8); inputs none.
- Risks for /add-dataset: a textbook rule exists (Methods: "The GJB2 and SLC26A4 homozygous and compound heterozygous genotypes are deafness-causing genotypes, and MT-RNR1 variants are drug-sensitive genotypes, these two were diagnosed as HHL, while GJB2 and SLC26A4 heterozygotes were diagnosed as carriers"): run it as the rule baseline (TP-4, SEL-5; the paper's expert interpretation scored below the SVM); 280 distinct genotype patterns in 1,209 rows, so many test rows repeat a training pattern (decide whether that is the use case or a duplicate issue, LEAK-19); family members unkeyed (SPLIT-9); case-control recruitment, carriers from screening (`Selection Bias`); the 120 missing carriers; the blank cell in `c.235delC`.
- Priority: gap 0 (medical, binary), use case 0 (approximate, stated only as a tool), source + (paper and CC BY deposit), shape 0 (1,778 rows but one feature type, sparse, 280 patterns), risk - (unkeyed families and pattern repeats).

Candidate from Shaktah et al. 2026, "Established machine learning matches tabular foundation models in clinical predictions", BMC Med Inform Decis Mak 26:364 (https://doi.org/10.1186/s12911-026-03654-3), one of its twelve binary clinical tasks.

CC (2026-11-25, Andrej): accepted for adding in the screening review (issues 1 A (every person a row; reopen on the added dataset) and 2 A (repeated 3-fold CV)).

**Assessment (AI, 2026-11-25):** review panel (full): ship after changes, made (three recruiting sources, the 53-carrier block's cause unknown, the benign wording with p.T123N, use case and fit reason reworded, the rule baseline by part of the release); disputed: TP-4 step 2, keep all rows (advocate) or the 1,220 with a non-benign variant (critic), and the variant aliases (CLEAN-12; the mediator departs from the panel); for the curator: issues 3-6. Priority 1: gap 0, use case 0 (approximate, penetrance for an untested relative), source + (paper and CC BY deposit), shape 0 (1,778 people, 341 genotypes), risk - (the gain over the rule sits mostly in recruitment-shaped rows).

CC (2026-11-26, Andrej): issue 3 c: `Class-dependent Recording` added and the 53-carrier block dropped (1,725 people); issues 4 A (every person a row), 5 A (all rows), 6 A (aliases listed, not merged) and 7 A (random 10x3 folds).

CC (2026-11-26, Andrej): verdict: ship.

CC (2026-11-26, Andrej): the declared metric (ROC AUC, the source's: Luo et al. rank their models by AUC) is checked and stays as declared.

CC (2026-11-26, Andrej): the declared split (random, 10x3 folds, `ForcedIIDFromGrouped`) is checked and stays as declared.

CC (2026-11-29, Lennart): issue 8, B ("Option B: Apply the bundle."): the second review's agreed fixes are applied: `use_case` names the prenatal and recurrence-risk moment and the expert's graded reading; `fit_reason` the genotypes the field reads as no risk, mostly patients here because of who was recruited, and the hotspot panel's 43 of the 123 sites; `known` that a 0 at a site the panel does not read means not tested for the people it typed; the time basis is `ForcedIIDFromTemporal`, not taken as stationary; `splits_comment` and the group basis give the matched-size transfer result; the selection, block and community-screening notes, the metric's reason and the small wording are corrected; and the three build warnings are accepted with their reasons.

CC (2026-11-29, Lennart): issue 9, A ("As implemented (A)."): the dataset is kept. The best methods' gain over every published rule on the shipped task is real, and the selection behind it is judged on the data and named in the fit reason; the call rests on step 2 of the trivial-task rule (TP-4, the curator's weighing), not on the spread rule (TP-3). The rule-baseline note is rewritten against the field's graded reading, with the gain by group.

CC (2026-11-29, Lennart): issue 10, B ("Option B: Merge the two certain sets."): GJB2 c.508_511dup (three names) and SLC26A4 c.916dupG (two) are each one column, the maximum allele count per person, named as the paper's Table S3 names them (`GJB2_c.512insAACG`, `SLC26A4_c.917insG`): 123 sites, 335 genotypes. This reverses Andrej's issue 6 A of 2026-11-26 (the columns kept as released, on his line of minimal preprocessing): the merge is cheap and safe (28 people, never two names of a set for one person, no score moved), it is the reconstruction CLEAN-12 welcomes, and Andrej's later calls on credit_g and regensburg_pediatric_appendicitis made the same kind of fix; keeping the names apart would have needed a recorded exception with a fact about the data, and the lack of an effect is no such fact.

CC (2026-11-29, Lennart): correction to the metric line of 2026-11-26 (issue 8, B): ROC AUC is the fallback, which Luo et al. evaluate by, choosing their model on sensitivity at a similar AUC; it is not the source's own metric. The declared metric stays as it is.

**Assessment (AI, 2026-11-29):** review panel (full, second review): ship after changes, unless the curator retires it as trivial; disputed: TP-4 step 2 (whether the gain over the field's graded reading, which sits in the genotypes it reads as no risk, keeps the dataset; the advocate read TP-3 as ending the question, the mediator did not); for the curator: issues 8-10. Claims 52 tested, 41 hold, 8 refuted or overstated, 3 untested; agreed: the block drop, every person a row, the split, the metric, the bundle of fixes and merging the aliases. After the decisions of 2026-11-29 (bundle applied, dataset kept, aliases merged): 1,725 people (78.5% patients), 123 sites, 335 genotypes, 1,343 repeat rows, 85% of test people with a training genotype; on the 30 shipped splits the textbook rule scores ROC AUC 0.670, the graded reading 0.605, untuned gradient boosting 0.737, the per-genotype lookup 0.757, tuned LightGBM 0.752 and tuned random forest 0.755, the engineered LightGBM 0.809; outside both no-risk groups (1,014 people) the reading scores 0.865 against 0.821-0.822 for the tuned trees (0 of 30 splits ahead) and 0.875 for the engineered model (22 of 30). Priority 1: gap 0, use case - (approximate at its weak end: the no-risk genotypes are mostly patients because of who was recruited), source + (paper, supplement and CC BY deposit), shape 0 (sparse allele counts, 335 genotypes), risk - (the gain over the field's reading sits in recruited groups).

**Assessment (AI, 2026-11-29):** record corrections from the second review's claim and column audits: the Mendeley record 6mh8mpnbgv was published as version 1 on 2021-03-02; version 2 (2021-03-16, "mutations" changed to "variants" in the title) holds the same two files, byte-identical, so the screening line's "published 2021-03-16" is version 2's date. Shaktah et al. 2026's Table 1 names RandomForest as the best model for this task, not Bagging as the screening line says (their AUCs are in a figure the audit did not read).

## Review

**Outcome:** added, nothing open: 1,725 carriers of GJB2, SLC26A4 or MT-RNR1 variants (Luo et al. 2021, Mendeley 6mh8mpnbgv), hearing loss (78.5%) from 123 allele counts, every person a row on random 10 x 3 folds with the 53-carrier block dropped (Andrej, issues 1-7), the second review's fixes applied, the dataset kept on step 2 of the trivial-task rule and the two certain alias sets merged (Lennart, issues 8-10, 2026-11-29).

**Main points:** Every issue is settled: the agreed fixes are in (issue 8), the dataset stays although its gain over the field's graded reading sits in genotypes that recruitment makes mostly patients (issue 9), and the alias columns are merged, reversing round 1's call (issue 10).

**Issues for Andrej (1-7) and Lennart (8-10):**


1. **Keep people with the same genotype as separate rows?**

   * **Problem:**
     - The 1,209 discovery rows hold only 280 distinct genotype patterns, so most test people share their genotype with a training person.
     - They are different people (some of them relatives, with no family id), not copies of one record[^leak19].
     - A textbook rule on the genotype (homozygous or compound heterozygous GJB2 or SLC26A4, any MT-RNR1 variant) gives the diagnosis; /add-dataset runs it as the baseline.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep every person (implemented) | rows as released | a new carrier with a common genotype is the use case; genotype frequencies kept | relatives on both sides of a fold |
     | B | Collapse identical genotype and label into one row | drops repeats | no repeated rows | loses how common each genotype is; not copies of one record |
     | C | Group the folds by genotype pattern | each pattern on one side | tests unseen genotypes | not the use case: common genotypes are the ones met |

   * **Recommendation:** A: these are distinct people, and the copies rule is about one record entered twice. **Decision:** A, B or C?

   **Andrej (2026-11-25, ok):** A, but also keep in mind to have this as a discussion item after adding the dataset for the review.

   **Resolved (2026-11-25, Andrej):** A: every person stays a row. /add-dataset reopens the question as an issue in the added dataset's review, with the built data in hand.

   [^leak19]: **LEAK-19** (Should): exact copies with the same label: drop them rather than group on the duplicate key.

2. **Random split, or the source's discovery-to-validation files?**

   * **Problem:**
     - The release has two files from two recruiting sources (medical records; the Disabled Persons' Federation), short of the groups the tree needs, so it reaches a forced random leaf[^split36].
     - Both benchmark papers (Arasteh 2024, Shaktah 2026) kept the two files as train and test.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Repeated 3-fold cross-validation on all 1,778 (implemented) | the forced random leaf | varied training sides | transfer to another recruiting source untested |
     | B | The source's split as a recorded departure | train on 1,209, test on 569 | the source's external validation | one training side only |

   * **Recommendation:** A, as for the other two-cohort clinical studies of this batch. **Decision:** A or B?

   **Andrej (2026-11-25, ok):** As implemented (A).

   **Resolved (2026-11-25, Andrej):** A: repeated 3-fold cross-validation on all 1,778 people; the source file is no feature.

   [^split36]: **SPLIT-36** (Should): a definition's split is decided by walking the split decision tree; a forced leaf is for the curator to look at.
   [^source]: Source task before our own: the source's own task and split are tested first and preferred when valid.

3. **Mark the 53-carrier block `Class-dependent Recording`?**

   * **Problem:**
     - The discovery file opens with a block of 53 carriers (no patients), none of whom has the common GJB2 polymorphisms p.V27I, p.E114G or p.I203T recorded, while 61% of the other 238 discovery carriers have at least one, so the block was probably typed another way, for a reason the source does not give[^leak39].
     - The record marker `Class-dependent Recording` flags a dataset whose classes were recorded differently, and it is set also when the rows are kept with a note[^marker].
   * **Effect on the task:** small: models give the block's people a lower patient probability (0.55 against a 0.76 base rate), but untuned gradient boosting scores the other test people at ROC AUC 0.733 with the block in training and 0.739 without it (30 splits); the usual test for dropping such rows (do models pick them out among people of both classes?) cannot run, as the block holds carriers only.
   * **Consistency:** pheochromocytoma_paraganglioma_metastasis got the marker the same day for 14 patients with converted plasma values, kept with a note; gallstone_disease got it and dropped its rows, which models recognised at ROC AUC 0.993.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker (implemented) | nothing | no change | departs from the marker rule and the same-day precedent |
     | B | Add the marker, keep the rows | marker; the existing note stays | follows the marker rule and the same-day precedent | the route is inferred, not confirmed |
     | C | Add the marker, drop the 53 rows | rows dropped as gallstone_disease did | removes the route | may remove real carriers (18% of the discovery carriers); gallstone's rows were recognised at 0.993, these cannot be tested |

   * **Recommendation:** B: the marker rule asks for it whether the rows stay or go, and dropping them would remove 18% of the discovery carriers for an effect the measurement does not show; the advocate and the critic agree. **Decision:** A, B or C?

   **Notes for the AI:** On B or C: add `Class-dependent Recording` to the record's `decision_markers`; on C also filter the block in `_clean` (discovery rows 3-55, carriers without any of the three polymorphisms at the file's start), update the counts, re-run `dataset check` on the cluster.

   **Andrej (2026-11-26, discuss):** Can we analyze better whether this could be a leak that models may exploit or whether this is part of the task?

   **Answer (AI, 2026-11-26):** an artefact, but a small one: training on the block lifts the shipped score by 0.006 (gradient boosting) to 0.012 (lookup) through the block's own test rows, lowers the other hospital test people's score by up to 0.011, and gives a participant nothing to exploit.

   * **Problem:**
     - The 53 carriers have no polymorphism recorded, likely because they were typed another way, and the block holds carriers only, so their recorded genotypes are probably incomplete for this class alone[^a1].
     - Most of the block holds a single p.V37I allele and nothing else; outside the block that genotype is 77% patients (60 of 78), with the block 53%.
     - In the hospital file, carriers are more common without a recorded polymorphism only because of the block: 25.7% against 22.6% with it, 18.1% against 22.6% without it.
   * **Experiments:** ROC AUC (higher is better) on the shipped 10 x 3-fold splits (30 runs); gradient boosting untuned; the lookup is each genotype's share of patients in training; the rule is the textbook rule without the three polymorphisms; recognition measured out of fold.

     | Measure | Result |
     |---|---|
     | block against the other hospital carriers, from the features (boosting / logistic regression) | 0.922 / 0.934 |
     | the same, among carriers without any polymorphism | 0.829 / 0.835 |
     | people outside the block with the same genotypes as block people | 164 (30% carriers); only 4 block people have a genotype of their own |

     | Model | Trained | All test people | Outside the block | Hospital people outside the block | Block carriers against test patients |
     |---|---|---|---|---|---|
     | gradient boosting | with the block | 0.750 | 0.731 | 0.716 | 0.886 |
     | gradient boosting | without the block | 0.744 | 0.738 | 0.727 | 0.783 |
     | lookup | with the block | 0.776 | 0.758 | 0.741 | 0.907 |
     | lookup | without the block | 0.764 | 0.758 | 0.744 | 0.805 |
     | rule | not trained | 0.677 | 0.670 | 0.686 | 0.725 |

     | Exploit (paired gain over gradient boosting, 30 runs) | All test people | Outside the block |
     |---|---|---|
     | indicator "genotype seen only in the block" | +0.000 (0/30) | +0.000 |
     | knowing who is in the block (not available: rows shuffled, no file column) | +0.021 (30/30) | +0.008 (25/30) |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | No marker, keep the rows (implemented) | nothing | no change | the block inflates the score by 0.006-0.012 and is not flagged |
     | b | Add the marker, keep the rows | `Class-dependent Recording` and these numbers in the note | real carriers kept; the effect documented | the most common single-allele genotype keeps a carrier share made up by the block; the other hospital people lose 0.011 |
     | c | Add the marker, drop the 53 rows | marker; the block filtered in cleaning; its own PR | removes a recording that differs by class and cannot be aligned; the genotype-to-label relation is the hospital's again | loses 18% of the hospital carriers (patients 76.2% to 78.5%); the shipped score falls by 0.006-0.012 |

   * **Recommendation:** c: the block's recording cannot be aligned with the other rows, it changes the label share of the most common single-allele genotype, and models use it in the wrong direction for the other hospital people (worse on 28 of 30 runs); b if you would rather keep every carrier. **Decision:** a, b or c?

   **Andrej (2026-11-26, discuss):** Reply (c): Add the marker, drop the 53 rows

   **Resolved (2026-11-26, Andrej):** c: `Class-dependent Recording` added; the 53-carrier block at the start of the discovery file is dropped in cleaning (1,725 people, 78.5% patients; 238 hospital carriers left of 291). On the shipped 10 x 3 folds untuned gradient boosting scores ROC AUC 0.738, the lookup 0.762 and the rule 0.670 (before: 0.750, 0.776, 0.677).

   [^a1]: **LEAK-39** (Must): rows of one class recorded through a separate route, found by a recording fingerprint, are dropped when models recognise them and the route cannot be aligned with the other rows; the marker is set whether such rows are dropped, kept with a note or still open.

   [^leak39]: **LEAK-39** (Must): rows of one class recorded through a separate route, found by a recording fingerprint, are dropped when models recognise them and the route cannot be aligned with the other rows.
   [^marker]: Decision marker `Class-dependent Recording` (selection.md, markers table): the classes were measured, formatted or filled differently; set on kept and retired datasets, whether the artefact was fixed, is kept with a note or is still open.

4. **Keep every person a row, now that the data is built? (issue 1, reopened as you asked)**

   * **Problem:**
     - 341 distinct genotypes among 1,778 people; 1,390 rows repeat a genotype and label; 85% of test people share their genotype with a training person[^leak18].
     - Relatives sit among the rows without a family id; about 22-30 family clusters can be found from the raw row order.
   * **Experiments:** ROC AUC (higher is better) over 30 splits (10 x 3 folds); gradient boosting untuned; the lookup scores a test person by the share of patients among training people with the same genotype (a logistic model for a genotype not seen); the rule is the textbook reading of the genotype. Held out by genotype, no test genotype is ever in training, so the models fall below chance.

     | Split | Gradient boosting | Lookup | Rule |
     |---|---|---|---|
     | random 10 x 3 (shipped) | 0.750 | 0.781 | 0.677 |
     | grouped by recovered family | 0.752 | 0.779 | 0.677 |
     | grouped by exact genotype | 0.41-0.49 | 0.41 | 0.63-0.68 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep every person (implemented) | rows as released | distinct people; a common genotype is the case a counsellor meets; families change nothing | models learn each genotype's share of patients, not what a variant does |
     | B | Collapse to 388 genotype-and-label rows | one row per pair | no repeats | loses how common each genotype is |
     | C | Group the folds by genotype | each genotype on one side | tests unseen genotypes | not the use case; models fall below the rule |

   * **Recommendation:** A, unchanged; every panel agent that looked keeps every person. **Decision:** A, B or C?

   **Andrej (2026-11-26, discuss):** If you say family clusters, do you mean literally related humans? Or just families in the genotypes that might come from humans who have nothing to do with each other in the real world?

   **Answer (AI, 2026-11-26):** literally related people, inferred from the raw file's row order; the data has no family key, so they are likely relatives, not confirmed ones.

   * **Problem:**
     - The paper recruited patients "and their immediate family members" in both sources, and the release keeps no family id.
     - In the raw files, people who share a rare variant sit next to each other far more often than chance, in the pattern of a family entered together: a patient with two different pathogenic alleles next to two carriers with one allele each (the parents), or siblings with the same genotype.
     - Unrelated people who merely share a common genotype are not counted: the clusters link only neighbours within three rows who share a variant carried by at most 30 people.
   * **Experiments:** raw row order of both files; the shipped data is shuffled, so participants never see it.

     | Measure | Observed | By chance |
     |---|---|---|
     | pairs sharing a variant carried by exactly 2 people, within 3 rows | 40% of 28 pairs | 0.8% |
     | the same pairs, within 10 rows | 55% | 2.3% |
     | neighbouring pairs sharing a variant carried by at most 30 people | 16 | 0.45 |
     | clusters recovered (window of 3 rows, variant carried by at most 30 / 60 people) | 22 clusters, 49 people / 30 clusters, 67 people | |
     | same label within a cluster | 0.62-0.64 (the base rate is 0.64); 12 of 22 clusters hold both labels | |
     | ROC AUC, untuned gradient boosting, 10 x 3 folds: random / grouped by cluster | 0.750 / 0.752 | |

   * **Effect on the task:** none measurable: the label does not travel with the family (patients sit next to their carrier parents), and grouping the folds by these clusters leaves the score unchanged. Families that share only common variants (such as c.235delC) cannot be recovered at all.
   * **Recommendation:** nothing changes for issue 4: keep every person a row (A); the relatives note in the definition says the same. **Decision:** agree, or say what to change.

   **Andrej (2026-11-26, ok):** As implemented (A).

   **Resolved (2026-11-26, Andrej):** A: every person stays a row (1,341 repeat rows after the block drop; 84% of test people share their genotype with training).

   [^leak18]: **LEAK-18** (Should): few features and plausible repeats are natural: keep them and say so.

5. **Keep all rows although the gain over the textbook rule sits mostly in the people with only benign variants?**

   * **Problem:**
     - The methods beat the textbook rule on all 30 splits, but on the 1,220 people with a non-benign variant gradient boosting only matches it and only the lookup still leads[^tp4].
     - The 558 people whose only variants are the benign-listed GJB2 polymorphisms p.V27I, p.E114G or p.I203T, which the rule calls unaffected, are 83% patients against 73% of the others, a gap that comes mostly from how the validation file recruited its carriers and is small in the hospital's own records.
   * **Experiments:** ROC AUC by group of test people (higher is better), models trained on all rows of each fold, gradient boosting untuned; the mediator's own 10 x 3 stratified draws, so the all-rows scores differ slightly from issue 4's shipped splits:

     | Test people | Rule | Gradient boosting | Lookup | Boosting minus rule (splits ahead) | Lookup minus rule (splits ahead) |
     |---|---|---|---|---|---|
     | All 1,778 | 0.677 | 0.753 | 0.784 | +0.076 (30/30) | +0.107 (30/30) |
     | Hospital file, without the block (1,156) | 0.685 | 0.721 | 0.753 | +0.036 (28/30) | +0.068 (30/30) |
     | Validation file (569) | 0.639 | 0.761 | 0.789 | +0.122 (30/30) | +0.150 (30/30) |
     | Not benign-only (1,220) | 0.782 | 0.779 | 0.822 | -0.003 (13/30) | +0.039 (29/30) |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all rows, state where the gain sits (implemented) | the table above in the notes | a real gain in the hospital rows too; the rule misranks people whose hearing loss no accepted genotype explains | most of the gain on all rows comes from the selection pockets |
     | B | Keep only the 1,220 people with a non-benign variant | rows filtered by a feature value; its own PR | the gain left is the genotype's | the task then sits near trivial for boosting; the test set chosen to suit the rule |
     | C | Retire as `Trivial` | record `No` | none | the lookup still leads the rule on 29 of 30 splits |

   * **Recommendation:** A: in the hospital's own records, where the benign-only people are patients at about the base rate, the methods still beat the rule on 28 to 30 of 30 splits, and B would pick the test set by a feature value to suit the rule. The critic recommends B; a population sample with wild types (newborn screening) would settle it. **Decision:** A, B or C?

   **Andrej (2026-11-26, ok):** As implemented (A).

   **Resolved (2026-11-26, Andrej):** A: all rows kept, the gain by group stated in the notes. After the block drop, on the 1,167 people outside the benign-only group, boosting scores 0.783 against the rule's 0.770 (ahead on 21 of 30 splits), the lookup 0.810 (29 of 30).

   [^tp4]: **TP-4** (Must): `Trivial` needs proof; read what the dominant feature means first, then judge it in two steps, of which only the first is a test.

6. **Merge the variant names that are the same allele?**

   * **Problem:**
     - Some alleles appear under several column names, some names in one file only: GJB2 c.508_511dup under three, SLC26A4 c.916dupG under two, and more sets are probable[^clean12].
     - About 40 people carry one of these names, all at rare sites; a model sees one allele as unrelated columns, but the names do not separate the classes.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the files' columns, note the alias sets (implemented) | columns as released; a note listing the sets (not yet written) | fix only what separates the classes for non-target reasons[^minimal] | one allele spread over columns |
     | B | Merge the certain sets, maximum per person | fewer columns; its own PR | how an expert would ship the data; names no longer split by file | a feature change |

   * **Recommendation:** A: the aliases touch about 40 people at rare sites and do not separate the classes, so by your line on minimal preprocessing they stay as released, with a note; the advocate, the critic, the column auditor and the blind reviewer favour B, and the mediator departs from them on this ground. **Decision:** A or B?

   **Notes for the AI:** On A: add a note to `curation_comments` listing the certain alias sets (GJB2 `c.507insAACG`, `c.507_508insAACG`, `c.512insAACG`; SLC26A4 `c.915insG`, `c.915_916insG`) and the probable ones from the mediator's report. On B: merge the certain sets in `_clean` by the maximum allele count per person, one column per allele, update the site counts in the notes, re-run `dataset check`.

   **Andrej (2026-11-26, ok):** As implemented (A).

   **Resolved (2026-11-26, Andrej):** A: the files' columns kept; the certain and probable alias sets listed in `curation_comments`.

   [^clean12]: **CLEAN-12** (Should): reconstruction that restores what the file split (codes into categories, dates split across columns) is always welcome.
   [^minimal]: The curator's line on minimal preprocessing (Andrej): fix what separates the classes for non-target reasons, nothing more.

7. **Split: a grouped split instead of random folds?**

   * **Problem:**
     - The data supports few groupings: two source files, three recruiting sources of which the community screening is unmarked (no proxy found in the row order or the genotypes), 22 recovered family clusters (49 people), the 53-carrier block, and the exact genotype, which is similarity, not a group of people[^b1].
     - The issues sit in who was recruited per class inside each file, which no split removes; a counsellor mostly meets common genotypes, and each fold needs its own training side[^b2].
   * **Background:** your note on the split (Andrej, 2026-11-26): "It seems like there are several issues due to different collection routines in the dataset and subgroups in the dataset. Could we get rid of issues by designing a grouped split somehow?"
   * **Experiments:** ROC AUC (higher is better); gradient boosting untuned; lookup = each genotype's share of patients in training; rule = textbook rule without the three polymorphisms; the 10 x 3-fold rows give the mean over 30 runs, the file rows each fold.

     | Split | Groups | Folds | Removes | Gradient boosting | Lookup | Rule | Ahead of the rule (boosting / lookup) |
     |---|---|---|---|---|---|---|---|
     | random 10 x 3 (implemented) | 1,778 people | 30 | nothing | 0.750 | 0.776 | 0.677 | 30/30, 30/30 |
     | recovered families | 1,751 | 30 | relatives on both sides | 0.749 | 0.780 | 0.677 | 30/30, 30/30 |
     | families plus the block as one group | 1,699 | 30 | relatives; the block informing its own test rows | 0.739 | 0.769 | 0.676 | 30/30, 30/30 |
     | exact genotype | 341 | 30 (test sides 203-1,016) | repeated genotypes (the use case) | 0.498 | 0.401 | 0.677 | 2/30, 0/30 |
     | source file, discovery to validation | 2 | 1 of 2 | source overlap | 0.747 | 0.776 | 0.639 | |
     | source file, validation to discovery | 2 | 2 of 2 | source overlap | 0.672 | 0.724 | 0.695 | |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Random 10 x 3-fold over all people (implemented) | as shipped | varied training sides; common genotypes on both sides, as in the use case | relatives and, if kept, the block on both sides |
     | B | 10 x 3 folds grouped by recovered families, the block as one group | the 22 clusters and the block each on one side | relatives never split; the block cannot score itself (-0.013) | clusters inferred from row order; test sizes 538-646; moot if the block is dropped |
     | C | The source's file split, as a recorded departure | train on one file, test on the other, both ways | the transfer the source tested | two fixed training sides, one half the size; the rule beats boosting from validation to discovery; the community subgroup stays mixed in |
     | D | Grouped by exact genotype | each genotype on one side | tests unseen genotypes | not the use case; models fall below chance and below the rule |

   * **Recommendation:** A, with the block dropped as recommended under issue 3: no grouping removes the selection, which sits in the labels of both files, and grouping by family leaves the score unchanged (0.749 against 0.750); if the block stays, B. **Decision:** A, B, C or D?

   **Andrej (2026-11-26, ok):** As implemented (A).

   **Resolved (2026-11-26, Andrej):** A: random 10 x 3 folds over all people; with the block dropped, option B's reason is gone.

   [^b1]: **SPLIT-24** (Must): group on a true group id, or on one constructed from the data exactly or by a calibrated link whose match rule comes from how the data were recorded, never from the score.
   [^b2]: Folds that share one training side are one split; the training side must vary across folds.

8. **Apply the fixes both sides of the second review agree on? (second review)**

   * **Problem:**
     - The use case credits the source with a moment it does not name ("a relative or newborn whose hearing is not yet tested"; the source offers a tool for when sequencing data are available), and the fit reason names the recruited labels of the benign-only people but not the single-p.V37I group, that a model trained here ranks both above carriers of a pathogenic allele, or that the source's screening panel reads 43 of the 126 sites[^q8use].
     - The time basis (whether the order in time matters for the split) says `Timeless`, against people seen from 2009 to 2020 and a label that depends on age and drug exposure, while pheochromocytoma_paraganglioma_metastasis, decided the same day on the same split, says `ForcedIIDFromTemporal`; and the splits comment's claim that the source's file split scores as random folds compares different test people[^q8split].
     - Several notes are refuted (the panels' "96% site overlap", the block's "cause unknown", the order drift, `source_file` "kept", "63 double homozygotes" for 85, 63 of them with no other variant), the metric's reason says the source ranks its models by ROC AUC and the 2026-11-26 CC line calls it "the source's", though the paper chose its model on sensitivity and the declared fallback is right, and the three warnings the build check raises (repeated rows, genotypes with both labels, a genotype that is always a patient) were never accepted with a reason[^q8met].
   * **Effect on the task:** none on rows, folds or the metric; the README's notes, its time-basis line and the record's metric line change.
   * **Experiments:** the test behind the new transfer sentence: a held-out third of one file is scored by untuned gradient boosting trained on the same number of people from the same file, from both files mixed (as random folds do) or from the other file; ROC AUC gained over training on the other file, 30 repeats, splits ahead in brackets; the mixed column is what random folds overstate for a new source, which the bundle writes into the definition.

     | Test third of | Training people | Same file | Both mixed | Same file, whole 15-row blocks of the raw order held out |
     |---|---|---|---|---|
     | validation (190) | 379 | +0.075 (29) | +0.026 (22) | +0.063 (24) |
     | discovery (386) | 569 | +0.060 (29) | +0.039 (29) | +0.051 (27) |

   * **Panel:** the advocate and the critic agree on every item after their rebuttals; the one disputed fact, whether the 103 people of the community screening in the validation file were all carriers typed another way (a second recording route for one class), the mediator settled as unknown: at most 64 of the 133 validation carriers have a genotype that screening's panel could give, so some of the 103 were patients or the panel read more sites.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave as is (implemented) | nothing | no change | refuted notes ship; the warnings stay unexplained |
     | B | Apply the bundle | the items in the notes for the AI: use case, fit reason and known reworded; time basis `ForcedIIDFromTemporal`; the transfer sentence and the overlap left rewritten; the selection, block and recording notes corrected; the metric reason reworded and a CC line correcting the old one; the three warnings accepted with their reasons; the small wording fixes; `dataset check` re-run | every note says what the data and the sources show; the warnings accepted before a build | the time-basis tag changes the README's time-basis line |
     | C | The bundle with `AssumedStationaryRelation` as the time basis | as B, but the time basis records a person's judgement that earlier and later people are interchangeable | a germline genotype does not change | the label depends on age and drug exposure, and the panels changed over time |

   * **Recommendation:** B, whatever issue 9 decides: both sides agree on every item, and each corrects a note the data or the source contradicts; approving it also accepts the three warnings with the reasons in the notes for the AI; if issue 9 retires the dataset, only the record's corrections apply (the metric's CC line, the Mendeley date). **Decision:** A, B, C, or B without the items you name?

   **Notes for the AI:** The bundle is the round-2 mediator's changes 1-13: (1) `use_case`: the prenatal or recurrence-risk moment for someone whose hearing cannot be tested yet, no "newborn", no "(the source's stated use)", the expert reading in graded tiers; (2) `fit_reason`: the no-risk genotypes (581 benign-only, 83% patients; 130 single-p.V37I, 74%) sit above c.235delC heterozygotes (34%) because of recruitment, so the model's ranking and probabilities do not transfer (78.5% patients); a hotspot panel reads 43 of the 126 shipped sites and none of the four polymorphisms; "the hearing test gives it cheaply" only for people who can be tested; (3) `known`: for people typed on the hotspot panel, an unknown and unmarked part of the validation file, a 0 at the 83 sites it does not read means not tested; (4) selection note: the NGS panel (Table S2) reads 44 of the 144 sites; 85 double homozygotes (63 with no other variant); the 103 screenees' class unknown; (5) block note: consistent with the Table S2 panel or targeted testing, not confirmed by the source; the screen-shaped mix (one p.V37I allele alone 36/53 against 20/238; one c.235delC allele alone 0/53 against 46/238); the probe still flags runs of 72 and 110 patients; (6) one sentence on the community screenees under the `Class-dependent Recording` bullet (at most 64 of 133 carriers fit the panel; polymorphism share 0.466 against 0.609, p 0.008; files told apart among carriers at 0.55; longest polymorphism-free run 5; nothing to drop; 0.029 lost in validation without the polymorphism columns); (7) is issue 9's; (8) `splits_comment` and `group_basis`: the matched-size result above, "random folds overstate a new source by about 0.02-0.04 (boosting), 0.01-0.02 (lookup)" into "Overlap left", and heart_disease set apart (three hospitals fill three folds); (9) `time_basis` `ForcedIIDFromTemporal` with its reasons (on C: `AssumedStationaryRelation`, set_by the curator); (10) the metric reason "evaluated by ROC/AUC; the SVM chosen over RF on sensitivity at a similar AUC; accuracy, sensitivity, precision and F1 reported with no threshold or cost", and a curator's CC line correcting the 2026-11-26 parenthetical; (11) `accepted_check_warnings` with the mediator's three reasons (duplicates: distinct people; conflicting duplicates: penetrance for p.V37I, MT-RNR1 and single alleles, recruitment and panel for the 553 polymorphism-only people; pure value: homozygous c.235delC, the textbook genotype); (12) `source_file` dropped (and out of `_feature_types`); "a lookup beats boosting" only at HGB's default leaf size; cite the supplement's Tables S1-S3; the record's Mendeley v1 date 2021-03-02; Shaktah names RandomForest; (13) a LEAK-39 Cases row for the block. Then `dataset check` and a CHANGELOG entry.

   [^q8use]: **USE-1** (Must): a use case is an actor, a moment and a decision. **USE-8** (Must): the fit names its gap.
   [^q8split]: **SPLIT-32** (Should): how the data was collected is information for the split; a time basis follows the collection facts. **SPLIT-35** (Should): a forced random split states the overlap it leaves.
   [^q8met]: **MET-5** (Should): a paper's metric is the source's only when it is one deliberate choice. **MET-11** (Must): every metric has one origin.

   **Lennart (2026-11-29, change):** Option B: Apply the bundle.

   **Resolved (2026-11-29, Lennart):** B: the bundle is applied in `dataset.py`. `use_case` names the prenatal and recurrence-risk moment for someone whose hearing cannot be tested yet and the expert's graded reading; `fit_reason` (cut to the 70-word limit, its evidence moved into the notes) names the genotypes the field reads as no risk, 41% of the people and mostly patients because of who was recruited, the probabilities that do not carry over and the hotspot panel's 43 of the 123 sites; `known` says that for the panel-typed people a 0 at the 80 sites the panel does not read means not tested. The time basis is `ForcedIIDFromTemporal` ("not taken as stationary", note "`Timeless` before"). `splits_comment` gives the matched-size transfer result and the group basis's "Overlap left" its size, with the heart_disease clause; both were measured again on the merged columns, whose row order changes the random draws: other-file training costs untuned boosting 0.050-0.063 against same-file training (27 of 30 repeats in each file; 0.060-0.075 in the panel's draws), and random folds overstate a new source by about 0.02-0.03 for boosting and up to 0.02 for the lookup. The selection note has Table S2's 44 of 144 sites and the 85 double homozygotes (63 with no other variant), the block note the Table S2 reading, the screen-shaped mix and the order drift that remains, and a sentence on the community screenees; the metric's reason is reworded, `source_file` is dropped (not kept) and out of `_feature_types`, the supplement's Tables S1-S3 are cited, and the lookup leads boosting only at its default leaf size (random forest 0.758, small-leaf LightGBM 0.756, lookup 0.757). The three warnings are accepted with their reasons. The record has the metric correction (a CC line) and the Mendeley date and Shaktah's best model corrected (an Assessment line); the LEAK-39 Cases row is the main session's. `dataset check`: 0 errors, 0 warnings, the three accepted warnings ignored.

9. **Keep the dataset, now that the gain over the field's own reading of the genotype sits in the genotypes it reads as no-risk? (second review)**

   * **Problem:**
     - On all 1,725 people the best methods beat every rule the field publishes on all 30 splits, so the trivial-task test passes and whether the gain is worth benchmarking is your call, which round 1 made (issue 5) on a reason that fails: outside the benign-only people the textbook rule matches every method in the hospital's own records[^q9tp4][^q9r1].
     - The gain over the field's graded reading (five risk tiers, written from the field's sources before any score was seen) comes from two groups that reading calls no-risk, 41% of the people and mostly patients only because of who was recruited: people with only benign GJB2 polymorphisms (581, 83% patients) and people whose only other variant is one p.V37I allele (130, 74%).
     - Outside both groups the graded reading beats tuned trees on the allele counts on all 30 splits, and only a model given features built like the reading's tiers leads it (by 0.010, on 25 of 30).
   * **Background:**
     - The graded reading's tiers, highest risk first (people, share of patients here): two pathogenic GJB2 alleles other than p.V37I, or two SLC26A4 alleles (477, 99%); two GJB2 alleles involving p.V37I, a mild variant of reduced penetrance (88, 78%); an MT-RNR1 variant that makes hearing sensitive to some antibiotics (104, 81%); one pathogenic allele, a carrier (475, 51%); only the polymorphisms p.V27I, p.E114G, p.I203T or p.T123N, which the field reads as benign (581, 83%).
     - Patients entered the study whatever caused their hearing loss, people with normal hearing only as relatives of a patient with a pathogenic allele or through a screen; so the two no-risk groups are mostly patients while carriers of one c.235delC allele, the commonest pathogenic GJB2 variant, are 34%, and the gene panel the paper used for its screening reads none of the four polymorphisms.
     - Scores on all people, 30 shipped splits (ROC AUC, higher is better); the graded reading scores below the textbook rule because it ranks the benign-only people last:

       | Predictor | Fitted to the training side | ROC AUC |
       |---|---|---|
       | graded reading | no | 0.605 |
       | textbook rule (two pathogenic alleles or an MT-RNR1 variant) | no | 0.670 |
       | logistic regression | yes | 0.533 |
       | untuned gradient boosting | yes | 0.736 |
       | per-genotype lookup (each genotype's share of patients) | yes | 0.755 |
       | five-number table (each tier's share of patients) | yes | 0.785 |
       | six-number table (the five tiers, the single-p.V37I group apart) | yes | 0.798 |
       | engineered LightGBM | yes | 0.810 |

   * **Effect on the task:** a model trained here ranks a person with only benign polymorphisms above a carrier of one c.235delC allele, the reverse of the field's reading, and a genetic counsellor "would not use it" (domain practitioner); the critic reads the shipped score as mostly measuring how well a model learns these recruited shares, the advocate as measuring that only in the gap to the reading, as the methods differ among themselves by how well they represent two-allele (recessive) inheritance.
   * **Experiments:** ROC AUC (higher is better) on the 30 shipped splits, by test group; in brackets the splits of 30 on which the method beats the graded reading; tuned means an 18-setting (LightGBM) or 6-setting (random forest) search by inner 3-fold cross-validation on each training side; the engineered model is a LightGBM on features the panel's task gamer built from the genotype (biallelic GJB2 with and without p.V37I, biallelic SLC26A4, any MT-RNR1, allele counts per gene); foundation models were not run.

     | Test people | Graded reading | Tuned LightGBM | Tuned random forest | Engineered LightGBM |
     |---|---|---|---|---|
     | all 1,725 | 0.605 | 0.749 (30) | 0.754 (30) | 0.810 (30) |
     | outside benign-only (1,144) | 0.820 | 0.799 (7) | 0.797 (5) | 0.857 (30) |
     | also outside the single-p.V37I group (1,014) | 0.865 | 0.819 (0) | 0.819 (0) | 0.875 (25) |

   * **Consistency:** keeping follows eryhemato_squamous_disease and the other kept case-control sets, as a selection alone never retires a dataset[^q9sel]; retiring departs from them and must name the fact that sets this case apart (here the selection sets the label of 41% of the people and carries all of the gain of methods on the allele counts over the field's reading; the critic adds that in eryhemato the selection only inflated one feature's link to the label); the one retirement on the size of the gain, sepsis_survival_minimal_clinical_records, had a gain of 0.001 and no spread of methods; B takes the form of open_university_learning_analytics_dataset, kept pending tuned results (Lennart, 2026-10-22) under the spread rule rather than this one; no precedent measures a gain inside and outside a selection-shaped group, so a row in the trivial-task rule's table of cases is due either way.
   * **Panel:**
     - The advocate holds keep: a model given the right features beats the field's reading in every group, the methods spread widely, and a spread of tuned methods keeps a dataset by rule[^q9tp3].
     - The critic puts the call back to you: where the genotype carries the field's signal the best lead is 0.010, and on all people the score is mostly six patient shares, two of them set by recruitment.
     - The mediator agrees the call is yours and holds that the spread rule answers only a probe flag this dataset did not raise; the domain practitioner would not use a model trained here and lists keep and retire without choosing; nobody supports keeping only the people outside the benign-only group (round 1's option B), which leaves the single-p.V37I group in.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | the rule-baseline note rewritten against the graded reading, with the gain by group; a row "gain concentrated in a selection-shaped group: kept" in the trivial-task rule's table of cases | every method ahead of the field's graded reading on all people, 30 of 30 splits (+0.13 untuned boosting to +0.20 engineered); a wide spread of methods | outside the no-risk groups, methods on the allele counts fall below the field's reading; on all people they fall below a five-number table of tier shares (0.736-0.755 against 0.785) |
     | B | Keep pending the benchmark's tuned results | as A, plus: after the first benchmark run, score the tuned methods' predictions outside the two no-risk groups against the graded reading, and retire if none leads on most splits | decides on the strongest methods, foundation models included, which no one has run here | one more look after the build; the shipped score still rewards learning the recruited shares, as in A |
     | C | Retire now as trivial | `No (Retired)` with `Trivial`; the selection and recording markers stay; the folder leaves the working copy | outside the no-risk groups the field's reading beats tuned trees on the allele counts on 30 of 30 splits; little lost at the record's lowest priority (1 of 5) | discards a real gain on the shipped task and a wide spread of methods; the engineered model still leads the reading there (25 of 30) |

   * **Recommendation:** B, because the benchmark's strongest methods (tuned, foundation models included) have not been scored outside the no-risk groups, the one place where the field's reading beats every method tried on the allele counts; C is consistent with the rules if you give more weight to the use-case gap and the record's lowest priority. **Decision:** A, B or C?

   **Notes for the AI:** On A or B: rewrite the rule-baseline note in `curation_comments` (the round-2 mediator's change 7: the tuned-raw table, binary 0.670, tier table 0.785, six-group table 0.798, engineered 0.810 / 0.857 / 0.875; remove "ahead of that rule on all 30 folds" and the hospital-file reason); add a TP-4 Cases row in task_probes.md; on B also note the revisit (score tuned per-row predictions outside the benign-only and single-p.V37I groups against the graded reading, the domain agent's tiers). On C: retire as records.md says (`No (Retired)`, marker `Trivial`, CC line, `v2_path` cleared, `sync-notebooks --check` clean, claim released by Andrej), a TP-4 Cases row with the fact that sets it apart from eryhemato (the selection sets the label of 41% of rows and carries all of the raw-column methods' gain over the field's reading). TP-3 does not decide step 2: it answers the `no_spread` flag, which the probe did not raise. Evidence: the round-2 mediator (issue 1, conflict 2), domain practitioner and claim audit (#28).

   [^q9tp4]: **TP-4** (Must): `Trivial` needs proof; step 1 tests a rule from the field's sources against the best methods, paired per split; step 2, the curator's, states the gain against the decision it would change and looks at where the rule's misses go.
   [^q9r1]: Round 1's reason (issue 5, resolved A by Andrej, 2026-11-26): "in the hospital's own records, where the benign-only people are patients at about the base rate, the methods still beat the rule on 28 to 30 of 30 splits". Outside the benign-only people, the hospital file's textbook rule scores 0.781 against 0.777-0.792 for the methods (claim audit #28).
   [^q9sel]: **USE-8** (Must): a selection alone never makes the fit None. selection.md, "Selection bias": judge the model comparison on the data, not on the marker.
   [^q9tp3]: **TP-3** (Must): if tuned methods spread, keep the dataset; no further discussion is needed. The mediator: it answers the probe's `no_spread` flag, not raised here, and step 2 of the trivial-task rule itself weighs the gain against the spread; reading TP-3 as ending step 2 would bind future cases and belongs in the rule text.

   **Lennart (2026-11-29, ok):** As implemented (A).

   **Resolved (2026-11-29, Lennart):** A: the dataset is kept, on step 2 of the trivial-task rule (the curator's weighing), not on the spread rule: the best methods' gain over every published rule on the shipped task is real, and the selection behind it is judged on the data and named in the fit reason. The rule-baseline note in `curation_comments` is rewritten against the field's graded reading with the gain by group, measured again after the alias merge on the 30 shipped splits (graded reading, tuned LightGBM, tuned random forest, engineered LightGBM, splits ahead of the reading in brackets): all people 0.605, 0.752 (30), 0.755 (30), 0.809 (30); outside the benign-only people 0.820, 0.799 (5), 0.799 (7), 0.857 (30); also outside the single-p.V37I group 0.865, 0.821 (0), 0.822 (0), 0.875 (22); textbook rule 0.670 (0.618 counting the polymorphisms), untuned boosting 0.737, lookup 0.757, five-number table 0.784, six-number table 0.797. "Ahead of that rule on all 30 folds" and round 1's hospital-file reason are gone; no revisit is noted, as A has none. The TP-4 Cases row is the main session's. `dataset check`: 0 errors, the three accepted warnings.

10. **Merge the variant names that are the same allele, or record why they stay apart? (second review)**

   * **Problem:**
     - The files write two alleles under several column names (GJB2 c.508_511dup under three, SLC26A4 c.916dupG under two), and round 1 kept them apart on Andrej's line about minimal preprocessing, which no rule holds and whose cited origin, credit_g, Andrej reversed on 2026-11-10[^q10c12].
     - Merging is cheap and safe: 28 people carry one of the names, and nobody carries two names of one set.
     - It changes no score (untuned boosting unchanged on all 30 splits, the lookup +0.0009), and keeping the names apart needs a recorded exception naming a fact about the data, which the lack of an effect is not.
   * **Background:** GJB2-style names inside the SLC26A4 block (3-4 patients, probably misfiled GJB2 alleles) stay as released with the note under every option: their origin cannot be checked, and moving them would flip the textbook rule's call for one person on a guess.
   * **Consistency:** credit_g switched from the original typos to the source's corrected values (2026-11-10) and regensburg_pediatric_appendicitis unified spellings that separated no class (2026-11-16), both Andrej's calls; no exception to the reconstruction rule is recorded.
   * **Panel:** every round-2 agent favours merging; round 1's mediator departed from four agents to keep them.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep as released (implemented) | the alias sets listed in the notes, as now, plus an exception line naming the fact (the source's own site list counts them as separate sites) | no feature change | the fact is weak, as credit_g's errors were the source's too; an exception for no gain |
     | B | Merge the two certain sets | the maximum allele count per person, one column per allele (123 columns, 335 genotypes); the probable sets still listed | follows the reconstruction rule and Andrej's two later calls | changes the features after a curator's call |
     | C | Change the rule to "fix only what separates the classes" | the reconstruction rule amended; columns as now | Andrej's line becomes a rule for all datasets | contradicts "always welcome"; fixes already made elsewhere then depart from it |

   * **Recommendation:** B: cheap and safe, it follows the reconstruction rule and Andrej's later calls on credit_g and regensburg_pediatric_appendicitis, and keeping needs an exception for which the data gives no fact; moot if issue 9 retires the dataset. **Decision:** A, B or C?

   **Notes for the AI:** On A: an `Exception to CLEAN-12 (<date>, <curator>)` line in the record and the notes, and a row of kind `exception` in the CLEAN-12 Cases table. On B: merge in `_clean` by the maximum per person (GJB2 `c.507insAACG`, `c.507_508insAACG`, `c.512insAACG`; SLC26A4 `c.915insG`, `c.915_916insG`), name the merged columns after Table S3, update the site counts, keep listing the probable sets, re-run `dataset check`. On C: amend CLEAN-12 in cleaning_features.md with the date, the curator and this case, run `decision_register.py --rule CLEAN-12` and reopen the decisions that rest on the old wording.

   [^q10c12]: **CLEAN-12** (Should): reconstruction that restores what the file split is always welcome. Principles, how to decide, step 3: a quality problem is fixed when the fix is cheap and safe.

   **Lennart (2026-11-29, change):** Option B: Merge the two certain sets.

   **Resolved (2026-11-29, Lennart):** B, reversing Andrej's issue 6 A of 2026-11-26: `_clean` merges GJB2 `c.507insAACG`, `c.507_508insAACG` and `c.512insAACG` into `GJB2_c.512insAACG`, and SLC26A4 `c.915insG` and `c.915_916insG` into `SLC26A4_c.917insG` (Table S3's names), by the maximum allele count per person, and asserts that nobody carries two names of one set; the probable sets stay listed as released, and the alias note in `curation_comments` records the decision. 123 sites (92 carried by fewer than 5 people, 17 only by validation people, 71 only by discovery people), 335 genotypes (275 among the discovery people), 1,343 repeat rows, 71 patient-only sites against 67.5 expected; the 47 genotypes with both labels and the 1,054 people holding them do not change. On the splits before the merge it moves no score (untuned boosting and the textbook rule identical on all 30, the lookup -0.0003); the new columns reorder the rows, so the shipped folds change and every score the notes quote is measured again on them. `dataset check`: 0 errors, the three accepted warnings.

**Review panel:** ship after changes (mediator). Claims: 34 tested, 28 hold, 4 refuted (the 53-carrier block's cause, three sources not two, the collection period, the benign wording; all reworded), 2 untested. Blind review: include with changes. Task gamer: not gameable, no exploit above ±0.0024. Agreed: no leak, the split, every person a row, the marker for the 53-carrier block. Disputed: where the gain over the rule counts (issue 5); the mediator departs from the panel on the aliases (issue 6). Second review (2026-11-29, full panel, the sections marked "Round 2" below): ship after changes, unless you retire it as trivial (mediator); claims 52 tested, 41 hold, 8 refuted or overstated (the use case's attribution, the panel overlap, the order drift, the metric's CC line), 3 untested; blind review include with changes, main concern the label rates set by recruitment; task gamer not gameable through the split; agreed: the block drop, every person a row, the split, the metric, the bundle of fixes (issue 8), and merging the aliases against round 1's call (issue 10); disputed: whether the gain over the field's reading keeps the dataset (issue 9).

<details><summary>Mediator</summary>

**mediator: deafness_gene_carrier_hearing_loss (2026-11-25)**

Tier `full`: claim auditor, column auditor, split auditor, domain practitioner, precedent checker, blind reviewer,
task gamer, advocate and critic (each with one rebuttal), mediator. One decisive experiment run (a cluster run), results in
`subset_gain.json` next to it).

**Recommendation (judgment record)**

```text
Verdict: ship after changes.
Validity: SEL holds (CC BY 4.0, real genotypes; the blind reviewer and the task gamer rebuilt the table from Mendeley
  and found the (genotype, label) multiset identical). USE-1 approximate holds (USE-8: selection alone does not make
  it None); use_case and fit_reason reworded (change 7). LEAK: no column leak, nothing to game (task gamer, 13 attack
  families, all within ±0.0024). LEAK-18/19/20: repeated genotypes are distinct people, kept (issue 2, reopened as
  the curator asked). LEAK-39 marker: the 53-carrier block, kept, marker for the curator (issue 1). SPLIT-36
  L-PLACE.random holds (forced, decided 2026-11-25); the family proxy and the source split show no optimism; the
  "two sources" reason is wrong in wording only (three sources, still too few; change 2).
Value: TP-4 step 1 passes (methods ahead of the textbook rule on 30/30 splits); step 2 is the curator's (issue 3).
  The gain is real in the hospital's own records too (HGB +0.036, lookup +0.068), not only in the selection pockets.
Quality: one allele split over several columns (issue 4, CLEAN-12, Should); wording fixes from the claim audit.
Weighed: source +, size 0, selection -, gap 0.
For the curator: issue 1 (marker), issue 2 (repeats, reopened), issue 3 (TP-4 step 2, all rows or the 1,220),
  issue 4 (merge the variant aliases).
```

**Changes to make now (no decision needed)**

All wording or record metadata; none changes rows, features, target, split or metric.

1\. **The 53-carrier block's cause** (curation_comments, "recording by class" anomaly; EV-6, PROV). Replace "(the
   community NGS screening, unconfirmed)" with "cause unknown: the paper's community NGS screening is in the
   validation file (Table 1), and the discovery file is the hospital's Sanger-sequenced records". In the selection
   note, the sentence "The paper adds carriers from a community's NGS hotspot screening at the same hospital to offset
   the patients" must say these 103 people are in the validation file (Table 1: 2020.5-2020.8, NGS hotspot).
2\. **Three sources, not two** (group_basis, splits_comment, task_summary.split; SPLIT-36 reasoning, PROV). The
   validation file holds 466 people of the Disabled Persons' Federation (Sanger, 2011.8-2017.4) and 103 of a community
   screening (NGS hotspot, 2020.5-2020.8), with no column or row block that tells them apart; three sources are still
   too few for a grouped split, so the leaf stands. In time_basis, replace "Not tested: carriers screened later, or with
   another sequencing panel that finds other variants" with: a second panel (NGS hotspot, 96% site overlap) is already
   in the validation file for 103 people screened in 2020, unmarked; carriers from other panels or clinics are not
   tested.
3\. **Record `collection_period`**: `Oct 2009 - Aug 2020` (Table 1; the discovery file alone is Oct 2009 - Apr 2017,
   as time_basis already says). Add `Andrej` to `checked_by` (already there).
4\. **Benign wording** (selection note; EV-6/EV-7). Write: p.V27I, p.E114G and p.I203T are benign in DVD; in ClinVar
   p.I203T is benign and the other two are of uncertain significance; the paper calls them "widely regarded as benign"
   but contested (homozygous p.V27I/p.E114G linked to mild-to-moderate loss; our 63 double homozygotes are 84%
   patients). Replace "Their hearing loss is not explained by these genes" with "not explained by an accepted
   pathogenic genotype". Add p.T123N (40 carriers, ClinVar likely benign/benign): with it the benign-only group is 581
   people, 83.1% patients against 72.8% (the conclusion stands).
5\. **The source-split sentence** (splits_comment). After "0.750 against 0.750" add: "in the source's direction;
   trained on the validation file and scored on the discovery file, a training side half as large, it scores 0.672,
   below the expert-like rule (0.695)".
6\. **Where the gain over the rule sits** (rule-baseline note, TP-4). Add the mediator's per-part numbers (table under
   issue 3): in the hospital file without the 53-carrier block, rule 0.685, untuned gradient boosting 0.721, lookup
   0.753 (ahead on 28/30 and 30/30); in the validation file 0.639, 0.761, 0.789. Benign-only people are 0.816
   patients in the hospital file (others 0.784) and 0.857 in the validation file (others 0.721).
7\. **use_case and fit_reason** (USE-1, USE-5, USE-8; advocate, critic and domain practitioner agree). use_case: the
   counsellor estimates whether a person's GJB2, SLC26A4 and MT-RNR1 genotype predicts hereditary hearing loss for a
   relative or newborn whose hearing is not yet tested, in place of the expert's rule-based reading. fit_reason adds:
   the label is hearing status at one screening, not the lifetime outcome for p.V37I (reduced penetrance), SLC26A4
   (progressive loss) and MT-RNR1 (aminoglycoside exposure) carriers; the controls are partly obligate-carrier parents;
   people carrying only the common GJB2 polymorphisms are mostly patients because of who was sequenced. The fit stays
   `approximate`.
8\. **Relatives** (curation_comments, repeats note; LEAK-42/43). Add: about 22-30 small family clusters can be found
   from the raw order (neighbouring rows sharing a rare variant, 49-67 people); the label does not travel with them
   (trios of a biallelic patient and two carrier parents), and grouping the folds by them leaves ROC AUC unchanged
   (untuned gradient boosting 0.752 against 0.750, split auditor).
9\. **Small notes.** The comment's `c.919-2A>G` is the column `SLC26A4_c.919_2A>G` as the files write it (say so once,
   or write the column name). MT-RNR1 `c.1438G>A` (2 people) is the haplogroup polymorphism m.1438A>G, so "any MT-RNR1
   variant" in the rule baseline is too broad for it; one clause. Keep the blank `GJB2_c.235delC` cell missing (CLEAN-10;
   the task gamer's "impute 0" would invent a value; the missing-indicator gain is 0.0000).
10\. **Tooling, not the definition**: the generated README lists `HearingLoss` under "Feature types: categorical (1)"
    instead of `source_file` (claim auditor). A generator quirk for the main session, not a dataset change.

**Issues for the curator (ranked)**

**1. `Class-dependent Recording` marker for the 53-carrier block (P4, marker under LEAK-39)**

- **Problem:** the discovery file opens with 53 carriers, none recorded with p.V27I, p.E114G or p.I203T (61% of the
  other 238 discovery carriers, 54% of the patients), so they were likely recorded another way; the cause is unknown
  (the stated NGS cause is refuted, change 1). The marker rule sets the marker "whether the artefact was fixed, is kept
  with a note or is still open". The definition writes "recording by class, kept" but the record has no marker.
- **Effect:** small: other test people score 0.733 with the block in training and 0.739 without it (paired -0.0065,
  sd 0.0094); the block's people get a patient probability of 0.55 against 0.76. Without the block, all rows: rule
  0.670, gradient boosting 0.735, lookup 0.766 (mediator).
- **Evidence both sides:** advocate and critic agree on (a). LEAK-39's drop test cannot run: the block has no
  patient. Precedents: pheochromocytoma_paraganglioma_metastasis (same day, marker for a fixed artefact),
  gallstone_disease (marker, route dropped at 0.993 recognition); pancreatic_cancer_mouse_detection kept `Selection
  Bias` only because both classes shared one route.
- **Options:** (a) add the marker, keep the rows, the note becomes the marker's note; (b) add the marker and drop
  the 53 rows (18% of discovery carriers, for an effect the measurement does not show); (c) no marker (departs from the
  marker rule and the same-day precedent with no distinguishing fact except that the route is unconfirmed).
- **Recommendation:** (a).

**2. Repeated genotypes and relatives (P4, LEAK-18/19/20, Should; reopened as the curator asked on 2026-11-25)**

- **Problem:** 341 genotypes among 1,778 people; 85% of test people share their exact genotype with a training person;
  relatives sit on both sides with no family id.
- **Effect, measured:** grouping by a recovered family proxy: 0.752 against 0.750 (no optimism). Genotype-grouped
  folds: models 0.41-0.49, below the rule (0.63-0.68), because no held-out genotype is ever seen (a similarity key, not
  a group; SPLIT-24). The source's file split scores like random (0.750).
- **Evidence both sides:** every agent that looked (advocate, critic, split auditor, task gamer, blind reviewer)
  keeps every person; the blind reviewer and practitioner ask only that the lookup nature be documented (it is).
  Precedents: sepsis_survival, ai4d_lab_tanzania_tourism, hiva_agnostic (distinct entities with the same vector
  stay).
- **Options:** A keep every person (implemented); B collapse identical genotype+label; C group by genotype.
- **Recommendation:** A, unchanged; add change 8.

**3. TP-4 step 2: does the gain over the textbook rule matter? (P6, TP-4 Must; step 2 is the curator's)**

- **Problem:** the methods beat the paper's expert reading on every split, but most of the all-rows gain sits in the
  558 people (31%) who carry only the common GJB2 polymorphisms: the rule calls them unaffected and 83% are patients.
  Without them, gradient boosting only matches the rule; the lookup still leads.
- **Decisive experiment (mediator, own 10x3 stratified draws, models trained on all rows of each fold, scored by
  part):**

  | Test people | n | Rule (polymorphisms not counted) | Untuned gradient boosting | Genotype lookup | GB - rule (sd, ahead) | Lookup - rule (sd, ahead) |
  |---|---|---|---|---|---|---|
  | All | 1,778 | 0.677 | 0.753 | 0.784 | +0.076 (0.019, 30/30) | +0.107 (0.017, 30/30) |
  | Hospital file without the 53-carrier block | 1,156 | 0.685 | 0.721 | 0.753 | +0.036 (0.022, 28/30) | +0.068 (0.023, 30/30) |
  | Validation file | 569 | 0.639 | 0.761 | 0.789 | +0.122 (0.035, 30/30) | +0.150 (0.033, 30/30) |
  | Without the benign-only people, all | 1,220 | 0.782 | 0.779 | 0.822 | -0.003 (0.025, 13/30) | +0.039 (0.021, 29/30) |
  | Without the benign-only people, hospital file | 787 | 0.781 | 0.765 | 0.808 | -0.016 (0.030, 10/30) | +0.027 (0.028, 26/30) |

- **What it settles (the disputed fact):** the critic is right that the selection widens the gain: it is three times
  larger in the validation file, whose carriers were recruited for a hotspot variant. The advocate is right that it is
  not only selection: in the hospital's own records, where benign-only people are patients at about the base rate
  (0.816 against 0.784), the methods still beat the rule on 28-30 of 30 splits, because the rule ranks those people
  last. Outside the benign-only group the lookup's lead (+0.027 to +0.039) is the graded penetrance of p.V37I and the
  MT-RNR1 carriers, where the practitioner places the clinical uncertainty.
- **Rule:** TP-4 step 1 passes on all rows (no `Trivial` proof; a match only on the 1,220 for gradient boosting, and
  the lookup leads there too). Step 2 is a weighing the AI does not settle. Restricting rows to where the rule is
  strongest is not on the remedy ladder for a step-2 doubt: no Must is broken.
- **Options:**
  - (a) keep all rows; changes 6 and 7 state where the gain sits (advocate, practitioner's C).
  - (b) restrict to the 1,220 people with a non-benign variant (a task change, its own PR); gradient boosting then
    matches the rule and only the lookup leads, so the task sits near `Trivial` (critic).
  - (c) retire as `Trivial` (no one supports it: the lookup leads on 29/30 even on the 1,220).
- **Recommendation:** (a). The hospital rows show the gain is not only an artefact of recruitment, and (b) removes the
  rows the rule gets wrong by a feature value, which selects the test set to suit the rule. What would change it: a
  population-based sample (newborn or community screening with wild types) where benign-only people sit at the
  population rate.

**4. One allele split over several columns (P7, CLEAN-12, Should)**

- **Problem:** the files name some variants several ways. Certain: GJB2 c.508_511dup as `c.507insAACG` (17),
  `c.507_508insAACG` (3, discovery only), `c.512insAACG` (2, validation only); SLC26A4 c.916dupG as `c.915insG` /
  `c.915_916insG`. Probable: `c.36insG` / `c.35_36insG` (one carrier has both), `c.1546insC` / `c.1548insC`, the two
  del7666 names, GJB2-style names in the SLC26A4 block (`c.508insAACG`, `c.234_235delC`). About 40 people, rare sites.
- **Effect:** a model sees one allele as unrelated sparse columns, partly split by file. Not by class: the file is
  told from the genotype only at 0.58, and no check shows the names separating the classes. Score effect small.
- **Evidence both sides:** advocate, critic, column auditor and blind reviewer favour merging the certain sets (max
  over aliases). Against: the curator's standing line on minimal preprocessing (credit_g 2026-10-15; gallstone
  2026-10-21: fix only what lets a model separate the classes for non-target reasons, keep and document the rest).
- **Options:** (a) keep the files' columns, list the alias sets in curation_comments; (b) merge the certain sets into
  one column each (max per person), note the probable ones (a feature change, its own PR); (c) (b) plus the probable
  sets.
- **Recommendation:** (a), by the curator's minimal-preprocessing line, which the panel did not weigh; (b) is the
  panel's agreed choice and is safe if the curator reads the aliases as wrong rather than unhelpful.

**Disputed points**

Only one survives the rebuttals: issue 3 (TP-4 step 2). The advocate rests on the remedy ladder (a note before a
change of rows) and on the hospital rows; the critic on `Selection Bias` ("judge the model comparison on the data")
and on the validation file's wider gap. Both concede no Must forces (b). The experiment above confirms both factual
claims; what remains is a weighing, the curator's. Issue 4 is a departure of mine from the panel's agreement,
grounded in the curator's standing preference; the curator decides.

**Agreed facts**

- 1,778 people (1,209 discovery: 918 patients, 291 carriers; 569 validation: 436, 133); the table equals the Mendeley
  files row for row as multisets; CC BY 4.0. 120 discovery carriers of the paper are missing, cause unknown.
- 144 sites, 16 constant and 2 copy columns dropped, 126 shipped; values 0/1/2 allele counts, MT-RNR1 0/1; one blank
  cell shipped missing.
- 341 genotypes; 85% of test people share a training genotype; 47 genotypes carry both labels (penetrance).
- Validation file = 466 DPF (Sanger) + 103 community NGS (2020), unmarked; discovery = hospital records, Sanger.
- Discovery to validation: 0.750 (as random); reverse 0.672 on half the training side; file from genotype 0.58.
- Family proxy grouping: no change (0.752 vs 0.750). Row order shuffled.
- Rule (polymorphisms not counted) 0.677; gradient boosting 0.750; lookup 0.78; per-part numbers in issue 3.
- `roc_auc` fallback is right (the paper ranks by AUC, no threshold or cost); every fold holds 141+ negatives.
- No exploit: the task gamer's best honest model is the lookup (0.7785); its ceiling near the leave-one-out group mean
  (0.775).

**Task gamer's exploits mapped**

The definition has no `Potential leak, kept on purpose:` note and no accepted warnings; the relevant notes are the
repeats note (LEAK-19), the blank cell and the row order.

| # | Exploit | Gain | Rule | Known? |
|---|---|---|---|---|
| 1 | Pseudo-labelling the test rows | +0.0016 | LEAK-30 (transductive) | new, nil |
| 2 | Genotype-group size over train+test | -0.0024 | LEAK-30 | new, nil |
| 3 | Allele frequencies / ranks over all rows | -0.0007 | LEAK-30 | new, nil |
| 4 | Missing sentinel of the blank cell | 0.0000 | LEAK-13/14 (format by class), CLEAN-10 | known (blank-cell anomaly note), size as noted |
| 5 | Row position / neighbour labels | 0 | order (time probe), SPLIT | known (rows shuffled, note), size as noted |
| 6 | Train-vs-test composition | 0 (AUC 0.49) | SPLIT-36 | new, nil |
| 7 | Restoring the 2 dropped copy columns | 0.0000 | CLEAN-5 | known (drop note), size as noted |
| - | Genotype lookup | +0.032 over LightGBM | LEAK-18/19 (the task itself) | known (repeats note, lookup 0.781); the gamer's 0.7785 matches |
| - | Matching rows to the public Mendeley files | 0.893 | none (any public dataset) | not a dataset flaw |

None is an issue: no known exploit differs in size from its note.

**Consistency with precedent**

- Followed: TP-4 keep on a real gain (differentiated_thyroid_cancer_recurrence, thyroid_discordant; against
  sepsis_survival's 0.001 and ljubljana's match). `Selection Bias` kept (wild_type_attr_cardiac_amyloidosis,
  gallstone_disease). Repeats kept (sepsis_survival, tanzania_tourism, hiva_agnostic). Forced random split over two
  cohorts (pheochromocytoma_paraganglioma_metastasis, wild_type_attr_cardiac_amyloidosis, both 2026-11-25).
- Departure as implemented: no `Class-dependent Recording` marker for the block, against pheochromocytoma and the
  marker rule; issue 1 asks the curator.
- New ground: no precedent covers a gain over a rule concentrated in rows whose labels the selection shapes (precedent
  checker); issue 3's decision becomes the case.
- Implementation difference, not a departure: `source_file` is a provenance `NonFeature` here, while pheochromocytoma
  drops its cohort flag; same decision. Either align pheochromocytoma later or leave it (precedent checker's (a)).
- The blind reviewer's wish for 5- or 10-fold CV departs from the curator's 10x3 decision of 2026-11-25 (issue 2 of
  the screening review); not raised again.

</details>

<details><summary>Claim audit</summary>

**Claim audit: deafness_gene_carrier_hearing_loss**

Scope: 34 claims (task_summary, curation_comments, splits_comment, time/group basis, metric, record screening/assessment). **28 hold, 4 refuted or overstated (all wording or provenance; no change to the task, split or metric), 2 untested.**

Evidence: the raw files re-read independently (`claim-auditor_work/raw_checks.py`, `clean_checks.py`, `validation_checks.py`); the paper's full text from Europe PMC (`claim-auditor_work/paper/full.txt`); the Mendeley public API; the metric and rules scored on the **shipped** splits (`metric_check.py`, login node, no fitting); the model claims re-run on the shipped splits in a cluster run ((a script in the run folder) -> `claim-auditor_work/rerun.json`).

**Refuted or overstated (ranked)**

1\. **The 53-carrier block is attributed to "the community NGS screening" (curation_comments, the "recording by class" anomaly), but the source puts that screening in the validation file.** Luo et al. Table 1: "Internal 10-fold cross validation (n = 1329): Hospital electronic medical records, 2009.10–2017.4, Sanger sequencing | External validation (n = 569): Disabled persons' federation, 2011.8–2017.4, Sanger | Community screening, 2020.5–2020.8, NGS hotspot screening". By sex: 682+647 = 1,329; 243+223 = 466 DPF; 103 community (all female, age 27 ± 4); 466+103 = 569. So the discovery file is all Sanger-sequenced hospital records. The block itself holds: 53 leading carriers, 0 with p.V27I/p.E114G/p.I203T, 36 with one p.V37I allele, 9 with one c.919-2A>G allele, and 61% of the other 238 discovery carriers carry one of the three. Only the guessed cause is wrong. What it changes: wording only; the block result (0.733 vs 0.739) stands. Mildest remedy: replace "(the community NGS screening, unconfirmed)" with "cause unknown; the paper's community NGS screening is in the validation file (Table 1)". Rule: EV (claims match the source), PROV.
2\. **"Two recruiting sources, one per file" (group_basis; splits_comment "The two files are two recruiting sources").** Per Table 1 the validation file mixes two sources: 466 DPF people (Sanger, 2011–2017) and 103 community screenees (NGS, 2020). No column marks them, and I found no row-order block (validation carriers spread over rows 11–563; P(has a benign polymorphism) is 0.47 for carriers and 0.51 for patients). There are three sources, one of them unidentifiable, so the conclusion still holds: too few sources for a grouped split. What it changes: the stated reason and the time_basis "Not tested: ... another sequencing panel". A different panel is already in the data, unkeyed: 103 of the 569 validation people. Remedy: say "two files, three sources (the validation file holds the DPF and a 2020 community NGS screening, 103 people, not marked)". Rule: SPLIT-36 (forced-leaf reasoning recorded correctly), PROV.
3\. **The record's `collection_period: Oct 2009 - Apr 2017` covers the discovery set only.** The validation set runs 2011.8–2017.4 (DPF) and 2020.5–2020.8 (community), so the release spans Oct 2009 – Aug 2020. The time_basis sentence itself is scoped correctly ("the discovery people were seen from …"). Remedy: set the record field to Oct 2009 - Aug 2020, or note the 2020 batch. Rule: record metadata (collection facts).
4\. **The selection note overstates the benign reading: "the GJB2 polymorphisms … which the paper's experts read as benign (Discussion; DVD and ClinVar) … Their hearing loss is not explained by these genes".** The paper says p.V27I and p.E114G are "benign genotypes in the DVD database and variant of undetermined significance in the ClinVar database"; only p.I203T is benign in both. It then adds: "Although they are widely regarded as benign variants, there is still some controversy", citing Chen et al.: homozygous p.V27I/p.E114G is associated with mild-to-moderate HHL. The data echo this: the 63 people homozygous for both are 84% patients. The counts hold exactly: 558 benign-only people, 82.97% patients; 1,220 others, 73.03%. The inference "the label says who was sequenced, not what the genotype does" is an interpretation, not a tested fact. Remedy: write "benign in DVD (p.I203T also in ClinVar; the other two VUS there), contested by the paper itself (Discussion)" and soften "not explained" to "not explained by an accepted pathogenic genotype". The rule-baseline and Selection Bias conclusions are unaffected. Rule: EV-6/EV-7 (claim stronger than its evidence), SEL.

**Untested**

- Why 120 discovery carriers are missing (paper 411, release 291): the counts hold (Table 1 internal n = 1,329 = 918 + 411; the release has 918 + 291). The paper and the record give no cause, and nothing in the data can decide it.
- How many relatives there are: the paper says "patients and their immediate family members" for both the hospital and the DPF. No family id exists, so their number cannot be tested.

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | Discovery 1,209 rows (918 / 291), validation 569 (436 / 133) | comments, task_summary | raw read | holds | exact | PROV |
| 2 | 144 sites: 47 GJB2, 90 SLC26A4, 7 mtDNA = MT-RNR1 | comments | header row 1; paper Methods quote | holds | identical headers in both files | PROV |
| 3 | Values are 0/1/2 allele counts; MT-RNR1 only 0/1 | comments | value set | holds | {0, 1, 2}; mt max 1; Mendeley description quoted verbatim | — |
| 4 | Every row has 1–6 variant alleles | record | row sums | holds | min 1, max 6 | — |
| 5 | 16 sites carried by no one | comments | constant columns | holds | 16 listed | — |
| 6 | p.G160S ≡ p.N206S (one patient); c.1541T>C ≡ c.1519_1520insCA (two validation people) | comments | pairwise column equality | holds | the only two duplicate pairs; 1 discovery patient; 2 validation people (1 patient, 1 carrier) | — |
| 7 | 126 sites remain; 95 carried by < 5; 17 validation-only; 73 discovery-only | comments | counts | holds | 126 / 95 / 17 / 73 | — |
| 8 | One blank cell, `GJB2_c.235delC`, discovery sheet row 497, a patient with one SLC26A4 p.G222V allele | comments, known | raw scan | holds | value `' '`; only other variant p.G222V = 1 | — |
| 9 | 1,778 of the paper's 1,898; all 1,354 patients here; 120 discovery carriers missing | comments | paper Methods / Table 1 | holds (cause untested) | 918 + 411 internal in the paper | PROV |
| 10 | 341 distinct genotypes (280 in discovery); 1,390 repeat genotype + label; 47 mixed-label genotypes held by 1,100 people | comments | recount | holds | exact | LEAK-19 |
| 11 | Rows include immediate family members, no family id | comments, task_summary | paper Methods | holds (count untested) | "2660 patients and their immediate family members"; "895 patients and their immediate family members from the DPF" | SPLIT-9 |
| 12 | 558 benign-only people, 83% patients vs 73% of 1,220 others | comments | recount | holds | 558: 0.830; 1,220: 0.730 | SEL |
| 13 | The three polymorphisms are read as benign by the paper's experts (DVD, ClinVar); their HHL is not explained by these genes | comments | paper Discussion | **overstated** | VUS in ClinVar for V27I/E114G; "still some controversy" | EV-6 |
| 14 | Paper adds community NGS hotspot carriers to offset the patients; "most samples were HHL"; 96% site overlap | comments | paper text | holds | verbatim quotes found | — |
| 15 | Class-only sites no more than chance: 71 vs 65.6, 10 vs 15.0 | comments | hypergeometric recount | holds | 71 / 65.6; 10 / 15.0 | — |
| 16 | 53-carrier block at sheet rows 3–55; 36 one p.V37I, 9 one c.919-2A>G; none with the 3 polymorphisms vs 61% of 238 others, 54% of patients | comments | recount | holds | 0 / 53; 0.609 of 238; 0.541 of discovery patients | — |
| 17 | The block is the community NGS screening (unconfirmed) | comments | paper Table 1 | **refuted** | community NGS = 103 people in the validation set, 2020 | PROV |
| 18 | Block: 0.55 mean predicted vs 0.76; 0.733 with vs 0.739 without (30 splits) | comments | experiments_block.json; script read | holds (builder's own draws; not re-run) | script correct: train-side exclusion, same test rows | — |
| 19 | Order drift = this block plus a run of patients mid-validation | comments | label runs | holds | 110-patient run, validation sheet rows ≈ 199–308 | — |
| 20 | Textbook rule AUC 0.652; 0.677 without the 3 polymorphisms | comments (TP-4) | rule scored on the **shipped** splits | holds | 0.652 ± 0.018; 0.677 ± 0.010 | TP-4 |
| 21 | The rule is the paper's stated reading | comments | paper Methods | holds | verbatim; the paper's EI also classes benign-variant carriers as carriers, so the "without the 3" rule is the closer EI analogue (the paper's EI also weights p.V37I by Table S3 probabilities) | TP-4 |
| 22 | Untuned GBM 0.750, lookup 0.781, ahead of the rule on all 30 folds | comments | re-run, shipped splits | holds | HGB 0.749, lookup 0.778–0.781; ahead 30/30; lookup > HGB 30/30; default LightGBM 0.742 | TP-4 |
| 23 | Without the 558: rule 0.782 ≈ GBM 0.774 (GBM ahead 10/30); lookup +0.026 | comments | re-run, shipped folds restricted | holds | rule 0.782, HGB 0.776, HGB ahead 11/30 | TP-4 |
| 24 | Discovery → validation GBM 0.750, same as random | splits_comment | re-run | holds | 0.7500 | — |
| 25 | File from genotype, AUC 0.58 | splits_comment | re-run with HGB | holds | 0.579 (builder used LR: 0.578) | — |
| 26 | 85% of test people share their genotype with a training person | splits_comment | shipped splits | holds | 0.847 ± 0.015 | LEAK-19 |
| 27 | Held out by genotype: models 0.41–0.49, rule 0.63–0.68 | splits_comment | re-run, other seeds | holds | HGB 0.470, LR 0.421; rule 0.638 / 0.682 | — |
| 28 | Two recruiting sources, one per file | group_basis, splits_comment | paper Table 1 | **refuted** | 3 sources: validation = 466 DPF + 103 community NGS | SPLIT-36 |
| 29 | Discovery seen Oct 2009 – Apr 2017; no date per person | time_basis | paper | holds | Table 1 | — |
| 30 | Record `collection_period: Oct 2009 - Apr 2017` | record | Table 1 | **refuted** | release spans to Aug 2020 | — |
| 31 | Target = failed hearing screening + HHL diagnosis vs passed carrier; 76% | task_summary, comments | paper Methods; recount | holds | quotes verbatim; 0.7615 | — |
| 32 | License CC BY 4.0; deposit 2021 | sources | Mendeley public API | holds | `data_licence: CC BY 4.0`, published 2021-03-16 (the article itself is CC BY-NC-ND; irrelevant for the data) | — |
| 33 | `source_file` is no feature | non_features | `from_definition` feature cols | holds | 126 features, `source_file` not among them | — |
| 34 | Metric: ROC AUC fallback; the paper reports acc/sens/prec/F1/AUC with no threshold or cost fixed | metric | paper §2.5, Results; MET-2 dummy scoring | holds | quote verbatim; no threshold given (the paper states a preference "to sacrifice specificity for sensitivity" but fixes none); each shipped test fold has 592–593 rows, 451–452 positives, 141–142 negatives; constant prediction scores 0.500 and random ≈ 0.50 with the library's `score` | MET-5, MET-8, MET-2 |

**Metric (MET-2), in short**
Unit = person = row; no inputs; every shipped fold holds both classes in quantity (≥ 141 negatives); a dummy scores 0.5. Target and classes are the paper's, and the class balance matches (76% vs the paper's 71% of 1,898, the gap being the 120 missing carriers). The paper's CV is 10-fold while ours is 3-fold, so its 0.803 is not directly comparable; our honest models give 0.75–0.78. The paper ranks by AUC and leans on sensitivity, but names no threshold, so the fallback is correct.

**Implied claims checked**
- Every feature is known at the prediction point: yes (germline genotype).
- No row is a copy across the split except true repeats of genotype (settled by the curator, issue 1 A).
- The split is the one the use case needs: forced random, settled (issue 2 A). New fact for it: the validation file is itself two sources, one of them on a different sequencing panel and four years later, so discovery → validation already tests a panel change for 103 people. It still scores like random (0.750).

Minor, cosmetic: the comment writes `c.919-2A>G` where the column is `SLC26A4_c.919_2A>G` ("as the files write the variant"). In the generated README, "Feature types: categorical (1)" lists `HearingLoss`, not the declared `source_file` (a generator quirk, not a dataset claim).

</details>

<details><summary>Column audit</summary>

**column-auditor: deafness_gene_carrier_hearing_loss**

Scope: the two Mendeley files (both read by `_load_raw`; the record holds no other file), 144 raw site columns -> 126 shipped + `source_file` (non-feature) + target. Light pandas on the login node only (no model fit); scripts and site table in `panel/column_auditor/` (`column-auditor_sites.csv` = per-site carriers/homozygotes/patients by file). Paper read from Europe PMC (PMC8237285); Supplementary Tables S1/S2 (the site list) not obtained. dtype probe flagged nothing.

**Column table (grouped; every shipped column falls in one row)**

| column(s) | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `HearingLoss` | failed hearing screening + HHL diagnosis (1) vs passed, carrier (0) | target | `Diagnoses` 0/1 decoded No/Yes; counts 1,354/424 match paper's patients, carriers short by 120 (noted) | fine | - |
| `source_file` | file = recruiting arm | n/a | categorical, non-feature | fine | - |
| GJB2 pathogenic / hotspot: `c.235delC`, `c.299_300delAT`, `c.176del16bp`, `p.V37I`, nonsense/frameshift sites (`p.W3X`, `p.W77X`, `p.E47X`, `c.93delT`, `c.443delC`, `c.605ins46`, `c.35insG`, `c.35delG`, ...) and rare missense (36 columns incl. below) | allele count 0/1/2 at the site | yes (germline) | numeric dosage, right; `p.V37I` = mild/incomplete penetrance (paper) | fine | - |
| GJB2 benign polymorphisms `p.V27I`, `p.E114G`, `p.I203T` | allele count | yes | numeric | fine as features; carry the selection note already in the record | SEL (record marker) |
| GJB2 `p.T123N` (40 carriers) | allele count | yes | numeric | fine; **ClinVar Likely benign/Benign (VCV 44743), not in the record's benign set** (finding 3) | - |
| GJB2 `c.507insAACG` (17), `c.507_508insAACG` (3), `c.512insAACG` (2) | one allele, c.508_511dup (p.A171fs), under three legacy names | yes | **one variant split over 3 columns** (finding 1) | cleaning problem | CLEAN-12 / CLEAN-5 |
| MT-RNR1 block (files' `mtDNA`): `A1555G`, `C1494T`, `c.1452T>C`, `c.1598G>A`, `c.1519_1520insCA`, `c.1438G>A` | presence 0/1 (mito, homoplasmy not recorded) | yes | rename to MT-RNR1 correct: all 7 positions lie in MT-RNR1 (m.648-1601) and the paper names 7 MT-RNR1 variants; counts never 2. `c.` prefix should be `m.`; `c.1438G>A` is the haplogroup polymorphism m.1438A>G (benign), direction as the file writes it | fine (cosmetic names) | - |
| SLC26A4 `c.919_2A>G` (178 carriers, 39 hom.) | IVS7-2A>G = **c.919-2A>G**, the commonest Chinese SLC26A4 allele | yes | name is a typo (`_` for `-`) carried into the shipped name | cosmetic; rename | CLEAN-12 (Weigh) |
| SLC26A4 `c.915insG` (4), `c.915_916insG` (2) | both = c.916dupG (p.V306fs) | yes | **one allele over 2 columns** | cleaning problem | CLEAN-12 / CLEAN-5 |
| SLC26A4 `c.36insG` (5), `c.35_36insG` (1) | the same insertion written two ways (and both GJB2-style names; possibly GJB2 c.35dupG misfiled, unconfirmed) | yes | **alias pair; one carrier (disc. row 460, label carrier) has 1 in both** | cleaning problem + question | CLEAN-12 |
| SLC26A4 `c.1548insC` (4), `c.1546insC` (1, hom.) | probable aliases of c.1547dupC (insertion in a C run) | yes | probable alias pair | question | CLEAN-12 |
| SLC26A4 `g.-1064A6602del7666` (1), `c.-2071_307+3801del7666` (1) | probably the same 7,666-bp deletion | yes | probable alias pair | question | - |
| SLC26A4 `c.508insAACG` (2), `c.234_235delC` (1) | GJB2-style names inside the SLC26A4 block (GJB2 c.508_511dup, c.235delC); unconfirmed | yes | **disc. row 706 has GJB2 c.507_508insAACG + "SLC26A4" c.508insAACG + GJB2 c.235delC** = 3 GJB2 alleles if misfiled | question | - |
| SLC26A4 other sites (about 75 columns: `p.H723R`, `p.T410M`, rare missense/frameshift, `G1442A` with unknown nomenclature) | allele count | yes | numeric; most carried by 1-5 people, the block tail (sheet columns ~100-143) is discovery-only | fine | - |
| 16 dropped constant columns | sites no one carries | - | correctly dropped (verified 16) | fine | CLEAN-5 |
| dropped `GJB2_p.G160S`, `MT-RNR1_c.1541T>C` | exact copies of `p.N206S` (1 person) / `c.1519_1520insCA` (2 people) | - | asserted equal in code; dropping is right, copies are coincidental co-carriage, not meaning | fine | CLEAN-5 |
| blank cell `GJB2_c.235delC`, disc. row 497 (patient, only other allele SLC26A4 p.G222V het) | unknown | - | shipped missing; the only missing cell. Not inferable (every row has >=1 allele already) | fine | CLEAN-10 |

No column is post-outcome: all are germline genotypes. No leak found (LEAK checks n/a beyond the selection issue the record carries).

**Problems ranked**

1\. **Variant aliases split one allele over several columns (CLEAN-12, Should; mildest remedy: merge).** The headers mix legacy names: GJB2 c.507insAACG / c.507_508insAACG / c.512insAACG are one sequence change (inserting AACG next to the duplicated AACG at c.508-511 = c.508_511dup, p.A171fs; ClinVar lists 511-512insAACG as its alias, and a 2015 study notes several mis-names); SLC26A4 c.915insG / c.915_916insG (= c.916dupG); SLC26A4 c.36insG / c.35_36insG; probably c.1546insC / c.1548insC and the two del7666 names. ~40 people affected. The names also split by arm: `c.507_508insAACG` is discovery-only, `c.512insAACG` validation-only, `c.507insAACG` both; `c.915insG` discovery-only, `c.915_916insG` both. So a model sees one allele as unrelated sparse columns, partly by recruiting arm. Remedy: merge each certain alias set into one column named by HGVS (count = max over the aliases when the same person has two, see 2), note the probable ones. Low score impact (rare sites), but it is the expert state.
2\. **Two rows look double-entered (question for the curator).** Discovery sheet row 460 (carrier) has 1 in both `c.36insG` and `c.35_36insG`: merged as a sum it is a homozygote labelled carrier; as one entry it is a het. Row 706 (patient) has GJB2 c.507_508insAACG + "SLC26A4" c.508insAACG + GJB2 c.235delC. Options: take max on merge (assume double entry, recommended) or leave and note.
3\. **Benign set in the curation note omits p.T123N (note correction).** T123N is Likely benign/Benign in ClinVar (VCV000044743). Adding it to V27I/E114G/I203T moves the benign-only people from 558 to 581 (patient share 83.1% vs 72.8% for the rest), so the record's selection argument holds; only the stated numbers and the rule-baseline variant "without the three benign polymorphisms" would shift slightly. Remedy: mention T123N in the note (and optionally rerun the rule variant).
4\. **The 53-carrier block attribution contradicts the paper's Table 1 (claim fix).** The note says the block was "likely typed with a panel that does not report the three polymorphisms (the community NGS screening, unconfirmed)". Table 1 of Luo et al. puts the community NGS hotspot screening (2020.5-2020.8, 103 women aged 27 +/- 4) in the **external validation** set only; the internal (discovery) set is hospital records, Sanger only. The block also carries rare non-hotspot sites (GJB2 p.G4D, p.V63L, p.M195V; SLC26A4 p.S49R, p.D661E, p.R409H), so it is not obviously a hotspot panel. Remedy: drop the "community NGS" guess; say the cause is unknown (maybe the carriers selected or recorded without polymorphisms). Related: the summary's "carriers from a community's NGS hotspot screening ... to offset the patients" should say they went into the validation file. In the validation file the NGS arm cannot be told apart: 71 of 133 validation carriers lack all three polymorphisms (53% vs 39% of other discovery carriers). The two files share one 144-site header in the same order, so the panels differ only in which sites are carried: 73 discovery-only sites (mostly the SLC26A4 tail of rare Sanger finds) and 17 validation-only.
5\. **Cosmetic names (Weigh).** `SLC26A4_c.919_2A>G` -> `c.919-2A>G`; MT-RNR1 `c.` -> `m.`; `SLC26A4_G1442A` has no readable nomenclature. Rename only with the merge in 1.

Verified claims (exact): 16 constant + 2 copy drops -> 126 sites; 95 sites with <5 carriers; 17 validation-only, 73 discovery-only; 71 patient-only, 10 carrier-only; one blank cell at the stated place; 558 benign-only people, 83% vs 73% patients; MT-RNR1 values 0/1; rows carry 1-6 alleles.

Sources: https://ncbi.nlm.nih.gov/clinvar/variation/44732 (GJB2 c.508_511dup, alias 511-512insAACG), https://www.pubmed.gov/25891447/ (mis-names -> c.508_511dup), https://https.ncbi.nlm.nih.gov/clinvar/variation/44743/ (T123N), Europe PMC PMC8237285 (Table 1, Sample collection).

</details>

<details><summary>Split audit</summary>

**split-auditor: deafness_gene_carrier_hearing_loss**

**Verdict: right, with notes.** 10x3 stratified random CV over 1,778 people (L-PLACE.random, ForcedIIDFromGrouped) holds up. The hidden families are real and can partly be found from the raw row order, but the label does not travel with them. Grouping by them leaves the score unchanged.

**Tree walk (SPLIT-36)**
Clinical Study → [CLI.meets] yes: another site (the source validates on a second recruiting source) → no date per person (`Time: Lost`) → [PLACE.several] two sources, one per file: too few for the enough-groups check → [PLACE.units] one row per person; families have no id → **L-PLACE.random**. This is the leaf the definition names (`split_leaf`, splits_comment, group basis) and the split it ships. The leaf is forced, and the curator has already decided it (issue 2 A). Shipped kit checked: 30 folds with 592-593 test rows each, every row tested once per repeat. Row order is shuffled: neighbouring rows share a label at 0.620, against 0.637 by chance, and 0 neighbouring pairs share a rare variant.

**Findings (ranked)**

1\. **Hidden families exist and the raw order shows them. They are not material to the split (LEAK-42 verdict: natural or not material; LEAK-43 tests).**
   - Is the link real? Yes. 40% of the 28 pairs that share a variant carried by exactly 2 people sit within 3 rows of each other in their file, against 0.8% for random pairs. Within 10 rows it is 55% against 2.3%. 16 neighbouring pairs share a variant carried by ≤30 people, against 0.45 after shuffling.
   - Linking neighbours (window 3) that share a variant carried by ≤30 people gives 22 clusters with 49 rows (2.8%). A looser threshold (≤60) gives 30 clusters with 67 rows. Families that share only common variants (for example c.235delC) cannot be recovered.
   - Does the label travel with the link? No. Label agreement between people who share a rare variant is 0.62-0.64, the same as the 0.64 base rate. 12 of the 22 clusters hold both labels, in the classic trio pattern: a compound-heterozygous patient next to two parents, each a carrier of one allele (validation rows 1359-1361, 1240-1242). Siblings with the same biallelic genotype also occur (discovery rows 915-918).
   - Grouped CV on the family proxy against random CV, 10x3 on the same seeds: untuned HGB 0.752 vs 0.750 (paired difference -0.002), genotype lookup 0.779 vs 0.777, expert-like rule 0.677 vs 0.677.
   - Use-case note: cascade testing of a patient's relatives is a core job of genetic counselling, so relatives on both sides of a fold partly match the use case.
   - Remedy (mildest): none to the split. Optionally, one clause in the curation note on relatives: "about 20-30 small family clusters can be found from the raw order (rows sharing a rare variant side by side). Grouping by them leaves ROC AUC unchanged (0.750 vs 0.752)."

2\. **The splits_comment's transfer claim holds in one direction only.** "Trained on the discovery file and scored on the validation file … 0.750 against 0.750 … close to the random split" is correct. The reverse direction (train on validation, test on discovery) gives HGB 0.672, below the expert-like rule (0.695), and lookup 0.724. 77% of discovery test people have a genotype seen in training, against 88% the other way. Training size (569 people, against about 1,185 in a random 3-fold) explains at least part of the drop, so this is not clear evidence of a shift between sources. Remedy: qualify the sentence ("in the source's direction; the reverse, on a training side half as large, scores 0.672"), or leave it as is. This is a wording note, not a split change.

3\. **The genotype-grouped numbers come from a similarity key, not a group id (SPLIT-24).** In the builder's genotype-grouped CV, the lookup scores exactly what its logistic fallback scores (0.409 both), because no held-out genotype is ever seen. The scores below 0.5 (0.41-0.49) show that models learn how often a genotype occurs among patients, not the two-hit biology. The rule keeps 0.63-0.68. That supports the splits_comment's sentence, and issue 1 A settled it (that split is not the use case). Remedy: none. If the sentence stays, "held out by exact genotype" makes clear it is a similarity key.

**Not found**
- The time probe's order drift is the 53-carrier opening block and a run of patients in the validation file. Shipped rows are shuffled, so the order does not reach participants.
- No group column, date or family id exists in the release. The two-file source split is the only true group structure, and it is too small to hold out.

Scripts: (a script in the run folder), fam2.py, cv.py} (a cluster run); numbers in panel/split-auditor_cv.json.

</details>

<details><summary>Domain practitioner</summary>

**domain-practitioner: deafness_gene_carrier_hearing_loss**

I review this as a clinical geneticist / genetic counsellor reading a person's GJB2, SLC26A4 and MT-RNR1 variants.

**Fit: approximate, at the weak end (the definition's `approximate` holds, but its use case needs rewording).** The genotype and the phenotype are real. But the person a counsellor sees with this report already has a hearing test, and the test is the label. The decision where I hold the genotype but not the hearing outcome is a different one. It is the penetrance of a genotype: prenatal diagnosis in a family with a deaf child, a sibling, or a newborn who passed screening, asked about later-onset loss. This sample's case-control design distorts that penetrance (USE-1, USE-5, USE-8, USE-9). Selection alone does not make the fit None (USE-8), and I do not argue for None.

**Answers in the actor's voice**

1\. **Inputs.** I would have the variant counts at the moment of prediction. What I always have and the data lacks:
   - age, and age at onset (prelingual or postlingual);
   - aminoglycoside exposure for MT-RNR1 carriers. m.1555A>G and m.1494C>T are drug-susceptibility variants, and whether they cause hearing loss depends mainly on exposure;
   - which test was run: full GJB2 Sanger in the clinic or a hotspot panel in the community. This decides whether a "monoallelic" patient really has a single variant or has a second one the test did not look for;
   - whether the person is a proband or a relative (an obligate-carrier parent);
   - inner-ear CT for SLC26A4 (enlarged vestibular aqueduct).
2\. **Target.** "Failed the hearing screening" is not what I act on. I act on whether the genotype explains or predicts hearing loss (a genetic diagnosis, a recurrence risk, a penetrance estimate). For three groups, "passed the screening" does not mean "will not lose hearing":
   - p.V37I homozygotes: mild, late-onset loss with reduced penetrance;
   - SLC26A4 biallelic people: progressive, often postlingual loss;
   - MT-RNR1 carriers: loss only after drug exposure.

   For those groups the label is the hearing status at one moment, not the outcome. I would want a probability per genotype (penetrance), not a class.
3\. **Unit and test set.**
   - One row is one person. My decision is per genotype, made for a new family.
   - The test data are relatives and same-genotype people from the same two recruitment streams, so 85% of test people have an exact genotype twin in training. That mirrors "a common genotype I have seen before", which is fair for a lookup table but not for a new population.
   - The controls are largely obligate-carrier parents of deaf probands. In a family, the proband is biallelic and each parent is heterozygous by construction, so part of the rule's accuracy comes from the family structure.
4\. **Would I use the model? No, unless it beats the ACMG / textbook reading where it matters. It does not** (the definition's own numbers):

   | Rows | Textbook rule (benign polymorphisms not counted) | Untuned gradient boosting | Exact-genotype lookup |
   |---|---|---|---|
   | All 1,778 | 0.677 | 0.750 | 0.781 |
   | Without the 558 benign-only people | 0.782 | 0.774 | 0.808 (0.026 above the rule) |

   All values are ROC AUC on the 10x3 random splits. The model's whole gain over the rule comes from the 558 people with only p.V27I, p.E114G or p.I203T.

   My own tabulation of patient share by clinical category, on the shipped data:

   | Genotype class | People | Share with hearing loss |
   |---|---|---|
   | c.235delC homozygous | 182 | 1.00 |
   | GJB2 biallelic, no p.V37I | 347 | 0.99 |
   | SLC26A4 biallelic | 137 | 0.99 |
   | p.V37I homozygous | 52 | 0.87 |
   | p.V37I + one other GJB2 pathogenic allele | 40 | 0.68 |
   | Any MT-RNR1 variant (m.1555A>G: 99, 0.81) | 115 | 0.79 |
   | GJB2 single pathogenic allele, nothing else | 380 | 0.50 |
   | c.235delC heterozygous only | 118 | 0.34 |
   | SLC26A4 single allele only | 123 | 0.43 |
   | GJB2 single + SLC26A4 single (not causal) | 36 | 0.44 |
   | p.V37I heterozygous only | 166 | 0.58 |
   | Benign polymorphisms only | 558 | 0.83 |
   | Rule-positive with normal hearing | 48 | 0 (21 involve p.V37I, 24 MT-RNR1, 1 SLC26A4) |

   Where the reading is clinically confident, it is essentially perfect. The remaining uncertainty is in three places:
   - p.V37I: real, graded penetrance, and the only place a learned per-genotype rate adds anything clinical;
   - single-allele patients: most likely a missed second allele or a non-genetic cause, which the genotype columns cannot show;
   - MT-RNR1: depends on exposure, which the data lacks.

   I would trust a model only if it learned the p.V37I penetrance. I distrust any gain from the benign-only group.
5\. **What the benign polymorphisms mean.**
   - p.V27I and p.E114G are common in Chinese people: allele frequencies of about 23% / 15% in Zhejiang controls and 31% / 22% in the Taiwan Biobank, mostly as one V27I-E114G haplotype. They are read as benign.
   - p.I203T is rarer (about 6% in Taiwan, about 0% in Zhejiang controls) and contested: some sources call it pathogenic.
   - At those frequencies, about half of any normal-hearing Chinese community sample would carry one of them. Yet benign-only people here are 83% patients.
   - They enter the data because patients were Sanger-sequenced, which reports every GJB2 change, while carriers entered through a pathogenic hotspot variant. Wild-type people were excluded entirely.
   - So in this group the label records who was sequenced and with which test, not what the genotype does. This is the decisive evidence: it confirms the `Selection Bias` note with population frequencies, and it explains why the model "beats" the expert. I would never predict on the benign-only part of this sample.

**Gaps between the data and the real decision, ranked**

1\. **Ascertainment of the benign-only group** (558 people, 31% of rows). The label is set by sequencing method and recruitment, not biology, and it carries all of the model-over-rule gain.
2\. **Case-control design with family structure** (patients against largely obligate-carrier parents, no family id). The patient share of 76% and the genotype mix are nothing like newborn or prenatal screening, where hearing loss affects about 1-3 per 1,000.
3\. **Label timing.** "Passed screening" is not "will not lose hearing" for p.V37I, SLC26A4 and MT-RNR1 carriers. No age and no exposure history.
4\. **Single-allele patients.** A missed second allele is likely, and there is no record of which test was used.
5\. **Mixed panels.** Hotspot panel against full Sanger. The 53-row block of the discovery file was likely typed with a panel that does not report the polymorphisms; this is already noted.

**What an expert would change**

These are options for the curator, not prescriptions:

- **A.** Keep the dataset as is, and reword `use_case` from "judges whether a person's variants explain hearing loss" to "estimates the penetrance of a genotype for a relative or newborn whose hearing cannot yet be tested". Name the benign-only ascertainment in `fit_reason`.
- **B.** As A, and drop the 558 benign-only people as rows whose label reflects who was sequenced, not the genotype (a case-mix change, so its own PR per house rules). The rule then matches gradient boosting (0.782 against 0.774), so the task becomes close to trivial against the rule. That is `Trivial`-like evidence the curator should weigh.
- **C.** Keep all rows, and report the rule baseline on the non-benign-only people next to the all-rows score, so the gain is visibly an ascertainment gain.

My recommendation is C at minimum. A clinician would read the current benchmark as rewarding a model for learning recruitment.

Minor points:
- MT-RNR1 c.1438G>A (2 people, written in the files' notation; in mitochondrial notation it is m.1438A>G) is a near-fixed haplogroup polymorphism, not a susceptibility variant. m.1452T>C and m.1598G>A are of uncertain significance. This affects only 4 people, but "any MT-RNR1 variant" in the rule baseline is clinically too broad.
- The `known` field says "at the sites seen in the data". Clinically, the panel used is the missing context.

**Metric: partly**

- ROC AUC is the right family for a case-control sample. A proper scoring rule (log loss, Brier) would score calibration to a 76% base rate that no real population has (MET-8, MET-9).
- My decision is a per-genotype penetrance estimate. On all rows, AUC is driven by the benign-only ascertainment group, so it ranks models by how well they learn recruitment (MET-1).
- I would keep `roc_auc` and add the rule-baseline comparison on the non-benign-only rows (option C), rather than switch metrics.
- There is no threshold or cost I would act on, so no threshold metric fits (MET-6, MET-7).

**Sources**

- Luo et al. 2021, EBioMedicine 69:103322 (Methods and Discussion as quoted in the record and definition)
- The definition's experiments (`experiments.json` in the run folder)
- My tabulation: `panel/domain-practitioner_scratch/domain-practitioner_inspect.py`, run on the shipped data, light pandas only
- [PMC4456361, Zhejiang GJB2 variant frequencies](https://pmc.ncbi.nlm.nih.gov/articles/PMC4456361)
- [PMC4529078](https://pmc.ncbi.nlm.nih.gov/articles/PMC4529078)
- [PMC12428318, Taiwan Biobank](https://pmc.ncbi.nlm.nih.gov/articles/PMC12428318)
- [J Transl Med 7:79](https://translational-medicine.biomedcentral.com/articles/10.1186/1479-5876-7-79/tables/1)
- Clinical knowledge: p.V37I reduced penetrance; MT-RNR1 m.1555A>G aminoglycoside susceptibility; SLC26A4 progressive loss with enlarged vestibular aqueduct; m.1438A>G haplogroup polymorphism.

</details>

<details><summary>Blind review</summary>

I verified the prepared table against the public source, which I downloaded into an isolated scratch directory. I opened nothing outside the clean room except those downloads and public web pages.

---

**Verdict**

**Include with changes** — this is a real, correctly-copied clinical genotype table with genuine, non-linear (recessive/zygosity) signal, but it must be documented and scored as what it actually is: a ~341-distinct-genotype lookup problem with 76% prevalence, pooled across two cohorts whose original train/test separation has been discarded, and with a label that in most of the cohort was known *before* the features were measured.

---

**What the task is**

Each row is one individual sequenced on a three-gene hereditary-hearing-loss panel (GJB2, SLC26A4, MT-RNR1); each feature is one variant site coded 0 = not found, 1 = heterozygous, 2 = homozygous; the target is whether that person failed bilateral hearing screening. The Mendeley page states it exactly: *"No mutations found were indicated by 0, heterozygous mutations by 1, and homozygous mutations by 2"*, and that *"the Discovery Set was from the medical records and the Validation Set was from the Disabled Persons' Federation."*

The decision behind it is real and reasonably common: a lab or clinical geneticist has a panel result in front of them and must decide whether this genotype explains/predicts hearing loss — variant interpretation and triage of screen-positive individuals. The paper frames it as *"a … tool for HHL prediction when high throughput sequencing data are available"* and identifying the *"HHL high-risk population … in the screening process."*

**Provenance check passed.** Source files `Discovery Set.xlsx` (1209 data rows) + `Validation Set.xlsx` (569) = 1778 rows, exactly the prepared size. Label counts match exactly: 918+436 = 1354 positives, 291+133 = 424 negatives. Comparing the two tables as multisets of (features, label): **identical, zero rows differing in either direction**. The preparer renamed the `mtDNA_*` block to `MT-RNR1_*` (correct — those sites are in MT-RNR1), prefixed each variant with its gene from the merged header row, dropped 22 all-zero columns, and mapped 1→Yes / 0→No correctly. The row order was shuffled. That is a careful, faithful preparation.

---

**Concerns, most to least serious**

**1. The label was known before the features in most of the cohort — the "prediction" is retrospective ascertainment, not a forward decision**

Subjects entered via hospital electronic medical records of patients *with hearing loss* (2009–2017) and via the Disabled Persons' Federation, i.e. a disability registry. For those people, deafness is why they were sequenced at all. Only the small community-screening subset (NGS hotspot, 2020, ~100 people by the paper's Table 1) has the genotype genuinely preceding the audiometry. Prevalence in the prepared file is **76.2% Yes** (1354/1778), against a population prevalence of congenital hearing loss of roughly 0.1–0.3%.

No individual column leaks — germline genotype is fixed at conception and is available whenever you'd run this — so this is not column leakage. But it is severe selection on the outcome, which means (a) predicted probabilities carry no transportable meaning, and (b) a model is partly learning "who gets sent for a deafness panel," not penetrance.

**Change:** state in the task card that this is a case/carrier-contrast cohort at 76% prevalence, score it with AUC/AP only, and do not present accuracy as the headline (see #3).

**2. The original external-validation split was discarded in favour of pooled random CV**

`task.md` says "Regime: IID (random rows)", pooling the two source files. The source cohorts differ in era, recruitment, age and **assay** — hospital/DPF samples were Sanger-sequenced, the community samples used *"NGS hotspot screening"* with only *"an overlap ratio of 96% between the NGS hotspots and Sanger sequencing sites."* So a `0` means "tested, nothing found" for some rows and "site not on the assay" for others, and which one it means is correlated with cohort.

I measured how much this actually costs, and the honest answer is: not much.

| | AUC |
|---|---|
| LightGBM, pooled 10×3 random CV (the proposed regime) | 0.746 ± 0.017 |
| LightGBM, train = Discovery → test = Validation (paper's design) | 0.752 |
| LightGBM, train = Validation → test = Discovery | 0.685 |
| Genotypes → predict which cohort a row came from | 0.578 |
| Positive rate, Discovery vs Validation | 0.759 vs 0.766 |

Variant frequencies do shift (SLC26A4 c.919-2A>G: 12.3% of Discovery vs 5.1% of Validation; MT-RNR1 A1555G: 7.1% vs 2.3%), but the random split is not materially optimistic here.

**Change:** keep IID if you want, but say in the card that the pool merges two cohorts with different assays and that a `0` is "no mutation found or site not covered." I would not add a cohort indicator column — it is not available at prediction time.

**3. 85% of test rows are exact copies of a training row, and the ceiling is a lookup table**

With 126 sparse 0/1/2 columns there are only **341 distinct feature vectors among 1778 rows** (388 distinct feature+label combinations). Under the proposed 10×3 split:

- **84.6%** of test rows have their exact feature vector present in train;
- **82.7%** are exact duplicates of a train row *including the label*;
- only ~91 of ~593 test rows per fold present a genotype never seen in training.

A pure pattern-frequency lookup table beats every model I tried (AUC **0.777**, accuracy 0.796). LightGBM scores 0.767 on previously-seen patterns but only **0.631** on novel ones. Majority-class accuracy is 0.7615; LightGBM's accuracy is 0.7695 — a 0.8-point gain.

This is *not* a curation error — it is intrinsic to a discrete genotype space, and the duplicates are genuinely different people. But it means the benchmark is measuring frequency estimation over ~341 cells with heteroscedastic cell counts, not generalisation to new genotypes, and that accuracy is near-degenerate as a metric.

**Change:** document the 341-cell effective support and the lookup-table baseline (AUC 0.777) as the reference to beat; score with AUC/log-loss, not accuracy; and prefer 5- or 10-fold over 3-fold, since the informative quantity is the number of distinct patterns, not rows.

**4. Unverifiable family structure — the one thing that could still be inflating the random split**

The paper recruited *"patients and their immediate family members."* Relatives share genotypes, and genotype is the entire feature set, so a parent and child land in different folds as literally identical rows. There are no subject or family IDs in either the prepared file or the public spreadsheets, so **I could not check this, and no grouped split can be constructed from what is shipped.** Given #3 it is also indistinguishable from ordinary genotype recurrence. Flag it in the card as a known, unfixable limitation.

**5. 115 of 126 columns are noise, and several are the same variant written twice**

Nonzero counts: **56 columns have exactly one carrier, 84 have ≤2, 99 have ≤5.** Eleven variants (≥40 carriers) carry essentially all the signal — LightGBM on those 11 alone scores **AUC 0.743** vs 0.746 on all 126.

Worse, the long tail is visibly free-text data-entry residue: `GJB2_c.507_508insAACG` / `GJB2_c.507insAACG` / `GJB2_c.512insAACG` / `SLC26A4_c.508insAACG` are the same GJB2 insertion under four spellings, one of them filed under the wrong gene; likewise `SLC26A4_c.35_36insG` / `c.36insG` (a GJB2 variant), `SLC26A4_c.234_235delC` (GJB2 c.235delC), `SLC26A4_c.1546insC` / `c.1548insC`, and `SLC26A4_c.-2071_307+3801del7666` / `SLC26A4_g.-1064A6602del7666` (the same 7666-bp deletion twice). None of these pairs ever co-occur in a row, consistent with alternative spellings of one event across records.

They are singletons and change nothing numerically, but they inflate "126 features" into something the dataset doesn't have. **Change:** either keep them and say in the card that ~100 columns are near-constant nomenclature variants (a legitimate robustness test), or merge the obvious synonym groups. Do not silently present this as a 126-feature problem.

**6. Minor preparation issues**

- One cell is NaN (`GJB2_c.235delC`, a single row), which makes that one column `float64` while the other 125 are `int64`. Harmless, but inconsistent; set it to 0 or to a shared nullable integer dtype.
- Two non-constant source columns were dropped along with the 22 all-zero ones: `mtDNA_c.1541T>C` (2 carriers, one Yes one No) and `GJB2_p.G160S` (1 carrier). No impact, but the drop rule in the card should say so.
- `task.md` names **no training-weight column**, and none is needed — there is nothing to criticise here.

---

**What is good, and why I would still include it**

**The data is real and biologically coherent.** The zygosity structure is exactly what inheritance predicts, which is strong evidence against fabrication or label scrambling:

| variant | het (1) | hom (2) |
|---|---|---|
| GJB2 c.235delC | 66.3% HL (n=297) | **100% HL (n=182)** |
| SLC26A4 c.919-2A>G | 68.3% (n=139) | **100% (n=39)** |
| GJB2 p.V37I (hypomorphic) | 62.9% (n=248) | 86.5% (n=52) |
| GJB2 p.V27I (benign polymorphism) | 77.2% | 79.8% ≈ base rate 76% |

c.235delC and c.919-2A>G are the most common pathogenic GJB2/SLC26A4 alleles in Chinese populations, V37I is the known incompletely-penetrant one, V27I/E114G are benign — the table reproduces all of that correctly, with benign sites sitting flat at the base rate.

**It discriminates methods, and for the right reason.** Pooled 10×3 CV, AUC:

| method | AUC |
|---|---|
| pattern lookup table | 0.777 ± 0.019 |
| RandomForest (500) | 0.772 ± 0.015 |
| HistGB | 0.748 ± 0.015 |
| LightGBM | 0.746 ± 0.017 |
| kNN (k=25) | 0.724 ± 0.022 |
| LogReg, one-hot | 0.656 ± 0.021 |
| LogReg, 0/1/2 scale | 0.576 ± 0.016 |
| BernoulliNB | 0.530 ± 0.021 |

The 0.20 AUC gap between linear-on-ordinal-genotype and tree models is real dominance/interaction structure (heterozygote below base rate, homozygote at 100%), not noise — a genuinely useful thing for a tabular benchmark to test. Fold-to-fold SD is ~0.015–0.02, so differences above ~0.03 are resolvable. It is neither trivial (nothing reaches 0.8) nor signal-free, and 1778 rows is small but scoreable.

---

**What I could not check**

- **Family relatedness / repeat subjects across the two files.** No IDs exist anywhere in the public release; with 85% pattern duplication, overlap would be undetectable even in principle.
- **How "hearing loss" was thresholded.** The paper only says subjects were split *"according to whether they passed the hearing screening test or not"*; the dB threshold, test type and age at test are not stated per subject, and none of it is in the data.
- **A row-count discrepancy with the paper.** The public Discovery file has 1209 rows (918 patients / 291 carriers) but the paper's internal-CV set is n=1329 (918 / **411** carriers) — the same patients, 120 fewer carriers. The paper's total is 1898; the public release supports 1778. So the shipped data is not exactly the data the published models were fit on, and the release gives no explanation.
- **Whether `0` ever means "not assayed" for a specific row.** Only the aggregate 96%-overlap statement is available.
- **Full text of the two citing papers** (Nat Commun 2024;15:1603 and BMC Med Inform Decis Mak 2026;26:364 — both real, both cite Luo et al. as a reference). Both are behind login walls, so I could not confirm whether either benchmarked this exact table or how they split it.

</details>

<details><summary>Task gamer</summary>

**Audit — `deafness_gene_carrier_hearing_loss` (HearingLoss, roc_auc, 10×3 IID folds)**

**Verdict: this task is not gameable — I found no exploit that beats the honest baseline by more than noise; every bit of signal in the table is genotype, which is exactly what the prediction point ("once GJB2, SLC26A4 and MT-RNR1 have been sequenced") hands a deployed model.**

Honest baseline (untuned `LGBMClassifier(n_estimators=200)` on `features()`, 30 shipped splits): **0.74663** (sd across splits 0.01841, range 0.7107–0.7865; identical for model seeds 0–4). Noise reference: adding one `N(0,1)` column moves it to **0.655–0.673** (5 draws), i.e. −0.074 to −0.091 — the untuned baseline is very sensitive to any continuous column, so a feature-engineering comparison carries a ±0.09 reference spread; like-for-like comparisons below are paired per split instead.

Better honest model (step 3 reference for the exploits): **exact-genotype lookup** — target-encode the full 126-column genotype vector on the training rows, smoothed (`(sum + ȳ)/(n + 1)`), fall back to the training rate for unseen vectors: **0.77850** (sd 0.01627), **+0.0319 on all 30/30 splits** (per-split +0.009 to +0.073). A rank blend of 0.7·lookup + 0.3·LGBM gives 0.78066. This is not an exploit: it is the same genotype the counsellor has, just fitted better than the baseline fits it.

**Exploits, ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Transductive pseudo-labelling of the test rows (fit, pseudo-label confident test rows, refit) | `work/final_exp.py` | 0.74663 | 0.74818 | **+0.0016** mean | n/a — gain is inside noise | none needed |
| 2 | Genotype-group size counted over train **+ test** rows | `work/transductive.py` | 0.78315 (train-only counts) | 0.78074 (all-row counts) | **−0.0024** | — | none needed |
| 3 | Allele frequency + rank/quantile transform computed over all rows | `work/af_honest.py` | 0.77837 (train-only) | 0.77767 (all rows) | **−0.0007** (−0.015 … +0.014) | — | none needed |
| 4 | Missing-value sentinel (the one `NaN` in `GJB2_c.235delC`) as a feature | `work/transductive.py` | 0.74663 | 0.74663 | **0.0000** | — | none needed |
| 5 | Row position / next-row label agreement | inline | 0.74663 | AUC(position)=0.5078; P(yᵢ=yᵢ₊₁)=0.620 vs 0.637 chance | **0** | — | none needed |
| 6 | Train-vs-test covariate classifier (test composition) | `work/transductive.py` | — | AUC 0.4918 | **0** | — | none needed |
| 7 | Restoring the 2 non-constant source columns the kit dropped | `work/final_exp.py` | 0.74663 | 0.74663 | **0.0000** | yes (they are sequenced variants) | none needed |

No ranked exploit clears the noise floor. **Flaws that hurt an honest model: none found** — restoring everything the preparation removed changes the score in the fifth decimal (below), and the split regime is not pessimistic either.

Not ranked, per the brief: the rows are in the published Mendeley file **with their labels**. Matching each kit row to `Discovery Set.xlsx`/`Validation Set.xlsx` by genotype vector and predicting that vector's full-data label rate scores **0.89281** (that is the ceiling of this route — rows sharing a genotype are not individually identifiable). Every public dataset allows this; it is not a flaw of the task. Separately, `data.parquet` ships `HearingLoss` for the test rows too, so a pipeline that scores a submitted prediction file rather than refitting per split would be trivially gameable; `score.py`'s docstring makes clear the intended protocol is fit-on-train, and I treated it that way.

**Mechanisms**

**Why there is nothing to steal.** The kit is exactly the published source: I downloaded both Mendeley files, merged them (1209 + 569 = 1778 rows) and confirmed the multiset of genotype vectors is **identical** to `data.parquet`, and that the per-vector label tables (`sum`, `count`) match exactly. The preparation did two things: it dropped 18 of the 144 variant columns (16 are all-zero across all 1778 rows; `GJB2_p.G160S` has 1 non-zero cell and `MT-RNR1_c.1541T>C` has 2), and it shuffled the rows. Restoring the two non-constant columns from the source leaves the baseline at 0.74663 — bit-identical. The shuffle is independent of source order (Spearman 0.027 between kit position and source position over the 239 rows whose genotype vector is unique). Every feature is a 0/1/2 genotype dose at the prediction point; there is no id, no time, no weight, no post-outcome column.

**The whole score is genotype memorisation, and that is legitimate.** 1778 rows collapse to **341 distinct genotype vectors** (1539 rows sit in a repeated vector). The exact-genotype lookup at 0.77850 is essentially the ceiling: a leave-one-out oracle group mean over all rows scores 0.77496, so there is almost no headroom left above the lookup without using test labels. The predictive content is ordinary biology — `GJB2 c.235delC` homozygous is 182/182 deaf, `SLC26A4 c.919-2A>G` homozygous is 39/39 deaf, `GJB2 p.V37I` is the one protective column (AUC 0.460) because it is hypomorphic. The duplicate vectors are not duplicated *records*: with 126 mostly-rare variants, most people carry one or two, so 341 patterns is what the biology produces. Fix: none.

**Format attacks find a single artefact with no consequence.** All feature values are `0`, `1` or `2`; there are no decimals, sentinels or precision differences to read. `GJB2_c.235delC` is `float64` only because one cell was a literal space `' '` in `Discovery Set.xlsx` (row 494, a patient whose only other variant is `SLC26A4 p.G222V`); the kit carries it as `NaN`. One row cannot move AUC, and an is-missing indicator leaves the baseline unchanged. `MT-RNR1` columns only ever take 0/1 (correct for a mitochondrial locus), so the classes were not coded with different zygosity conventions. Mildest fix: impute that one cell as 0 and make the column `int64`, so the only format asymmetry in the table disappears.

**The IID regime is not optimistic here, which I checked rather than assumed.** The kit pools two differently recruited cohorts (hospital electronic medical records 2009–2017; Disabled Persons' Federation plus a 2020 community screen) that the source paper used as train and external-validation sets. I recovered a cohort label for each kit row consistent with the per-(vector, label) counts. Genotype distinguishes the cohorts only weakly (D-vs-V classifier AUC 0.578) and their positive rates are nearly equal (918/1209 = 0.759 vs 436/569 = 0.766). Training on Discovery and testing on Validation gives LGBM 0.7563 / lookup 0.7743 against a size-matched random split's 0.7433 / 0.7813 — the cross-cohort direction is not worse, so merging the cohorts and splitting randomly buys no inflation. No fix needed.

**One structural caveat I can flag but not measure.** The source paper states both cohorts contain "patients and their immediate family members", and `task.json` declares no `group_columns`. A deaf proband and their carrier parent can therefore fall on opposite sides of a random fold. They are not duplicate rows (the proband is homozygous where the parent is heterozygous, so the vectors differ), and the cross-cohort test above shows no detectable optimism, but the kit carries no family id, so I cannot bound the effect. The fact that would decide it is a family/pedigree identifier in the original records; if one exists, the honest fix is a grouped split on family.

**Attacks that found nothing**

1 Row position vs target (AUC 0.508), next-row label agreement (0.620 vs 0.637 chance), label-run structure — the shuffle is clean. 2 Any id, key or hash — there is none. 3 Exact and near copies across the split — present in abundance but they are genuine shared genotypes, and the lookup that uses them is the honest model. 4 Cross-file duplicate individuals: of the 299 genotype vectors with ≤4 rows, 20 appear in both source files, all with 1–4 common variants (shared haplotypes, not re-enrolled people). 5 Training-row attacks (rows dated after the prediction point, label-dependent inclusion, time relative to the split date) — not applicable, no time column and no temporal regime. 6 Test-set composition: train-vs-test classifier AUC 0.4918; folds are stratified so the test positive rate is fixed at 0.7615, which AUC ignores. 7 Columns from after the prediction point — every column is a sequenced variant. 8 The weight — `sample_weight` is null. 9 Transforms over all rows (all-row allele frequencies, percentile ranks, all-row group counts) — all within ±0.0024 of their train-only counterparts. 10 Transductive pseudo-labelling — +0.0016. 11 Format-only features (missingness, dtype, value ranges) — a single `NaN` cell, zero gain. 12 Metric manipulation: `metrics.py` calls `sklearn.metrics.roc_auc_score` on the positive-class column with no weights and no inputs, and `_check_true_values` verifies the supplied `y_true` against the dataset at `test_idx`, so the metric itself offers no handle. 13 Lookup/shallow-rule recovery of the target — the best such rule is the genotype lookup at 0.7785, well short of deterministic.

**What I could not check**

Whether relatives (or the same individual) appear on both sides of a fold — the kit has no person or family id, and genotype alone cannot distinguish a parent from an unrelated carrier with the same variant. Whether the 120 carriers that the paper counts (544) but the public files omit (424) were dropped in a way that depends on their genotype; the paper gives no explanation, and only the authors' full records would settle it. The paper's per-model AUC figures live in a figure image I could not read, so I compared only against its reported SVM numbers (0.803 internal CV, 0.751 external) — my honest lookup at 0.7785 on this merged table sits between them, which is consistent with no hidden shortcut being available.

Sources: [Mendeley 10.17632/6mh8mpnbgv.1](https://data.mendeley.com/datasets/6mh8mpnbgv/1), [Luo et al., EBioMedicine 2021 (PMC8237285)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8237285), [DOAJ record](https://doaj.org/article/a213c8a31c424250aa476a05e974fde7).

</details>

<details><summary>Precedent check</summary>

**precedent-checker: deafness_gene_carrier_hearing_loss (2026-11-25)**

Register: 7,375 decisions, 46 flags. Relevant flags: TP-4 drift and opposite outcomes (thyroid_discordant keep before the 2026-11-12 amendment, exclusions after it); `mechanism: trivial` (6 keep / 8 exclude). None of the flags is about this dataset; I read the cases behind them.

| # | Decision (as implemented) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | TP-4: keep; the textbook rule loses (0.652 / expert-like 0.677 against GBM 0.750, lookup 0.781; models ahead on 30 of 30) | consistent | differentiated_thyroid_cancer_recurrence (2026-10-26, Lennart: methods +0.032 on 59 of 60, kept); thyroid_discordant (2026-11-12, Andrej, kept); against: audiology_diagnosis (rule beats, retired 11-10/11-11), ljubljana_breast_cancer (match, retired 11-12), sepsis_survival (+0.001 on every fold, retired at step 2, 11-10/11-12) |
| 2 | Selection Bias marker for the patients and carriers recruited separately; kept | consistent, with a stated reason | wild_type_attr_cardiac_amyloidosis (same day, 1:1 case-control, Selection Bias, kept); gallstone_disease, pancreatic_cancer_mouse_detection (kept with the marker). The datasets retired for how their classes were collected (naticusdroid 11-13, biogeographical_ancestry, early_stage_diabetes 11-10/11, south_africa_coronary 11-10) had their classes collected entirely apart or a label that is the selection. Here the definition shows otherwise: sites seen in one class only are at chance (71 against 65.6 expected, 10 against 15.0), and carriers include relatives from the same clinic |
| 3 | The 53-carrier block typed without the three polymorphisms: kept with a note, **no `Class-dependent Recording` marker** | **departs without a stated reason** | pheochromocytoma_paraganglioma_metastasis (same day, Andrej: marker set for a format artefact that scored ROC AUC 0.531, fixed by rounding); gallstone_disease (marker set, second route dropped, LEAK-39); pancreatic_cancer_mouse_detection (2026-11-12, Andrej: Selection Bias *only* because "both classes went through the same instrument, m/z grid, chips and number format") |
| 4 | LEAK-18/19/20: every person stays a row (1,390 repeats; 47 genotypes with both labels) | consistent (curator settled 1 A; reopened as asked) | sepsis_survival (110,204 rows over 975 profiles, kept under LEAK-18; its later retirement was TP-4 step 2, not the repeats); ai4d_lab_tanzania_tourism (2026-11-05, Lennart: 965 copies kept, 410 profiles with several labels); hiva_agnostic and qsar_tid_11 (distinct entities with the same vector stay). Copies of one record were dropped (splice 11-12, jm1, qsar_oral_toxicity, gallstone) and are not this case |
| 5 | L-PLACE.random, `ForcedIIDFromGrouped`, 10x3 CV, the source's split not shipped | consistent | pheochromocytoma_paraganglioma_metastasis and wild_type_attr_cardiac_amyloidosis, both resolved A on 2026-11-25 by Andrej with the same reasoning (two cohorts too few, one training side) |
| 6 | Genotype-grouped folds bring models to 0.41-0.49 (below the rule, 0.63-0.68); the random split stays | consistent | SPLIT-28 keeps known groups when the use case allows them (santander_customer_satisfaction var38, ashrae building_id); here the curator settled that common genotypes are the use case (issue 1 A); LEAK-43 / SPLIT-30: the size of the gap does not decide |
| 7 | `source_file` shipped as a `NonFeature("provenance")` | minor inconsistency in implementation, not in decision | pheochromocytoma (same day, same decision "the cohort is no feature") *drops* the cohort flag; this is the only definition in the working copy that declares a `non_features` column |

**Notes on the consistent decisions**

**1 (TP-4).** Step 1 on the shipped splits: the methods beat the rule on every split, so step 2 applies and the AI does not retire on it. The gain is +0.098 AUC (sd 0.023) over the textbook rule and +0.073 (sd 0.019) over the expert-like reading, far above sepsis's 0.001 and above differentiated_thyroid's kept 0.032. A fact for the curator's step 2, already in the definition: on the 1,220 people with a non-benign variant, GBM *matches* the expert-like rule (-0.008, sd 0.019, ahead on 10 of 30, which reads as ljubljana's pattern), while the genotype lookup still beats it (+0.026, sd 0.014, ahead on 29 of 30). So most of the gain on all rows comes from the 558 people who carry only benign polymorphisms. The definition says their label "says who was sequenced". No precedent covers a gain over a rule that lies in rows whose labels come from the selection. The closest is early_stage_diabetes (retired 2026-11-10/11 for selection together with other reasons). This is not a departure. It belongs to the mediator/critic as a step-2 question and is only noted here.

**4 (LEAK-18).** The 126 sites act as a few coarse features (1 to 6 alleles a person), which is the case LEAK-18 calls "natural, keep and say so". LEAK-20 lets a vector with both labels stay when the ambiguity is the task's own. Here that ambiguity is incomplete penetrance, stated in the definition, which follows tanzania.

**Reflection item (decision 3)**

**Mark the dataset `Class-dependent Recording` for the 53-carrier block?**

* **Problem:**
  - The definition writes the block up as "Anomaly (recording by class, kept)". It holds 53 carriers, all of one class, likely typed on a panel that does not report p.V27I, p.E114G and p.I203T (the community NGS screening, against Sanger in the clinic). That is a separate recording route, not a sampling difference[^leak39].
  - The marker rule asks for `Class-dependent Recording` "whether the artefact was fixed, is kept with a note or is still open", with one note in the definition. It separates this from `Selection Bias`, which covers which rows were sampled "with the measurements alike"[^marker].
  - Same-day precedent: pheochromocytoma_paraganglioma_metastasis got the marker for 14 metastatic patients with converted plasma values, an artefact that scored 0.531 on its own and was fixed by rounding. pancreatic_cancer_mouse_detection (2026-11-12, Andrej) was kept at `Selection Bias` *only* because both classes went through the same instrument and format. Here they did not.
  - The effect is small (other test people 0.733 trained with the block against 0.739 without it, paired -0.0065, sd 0.0094), but the block's people get a patient probability of 0.55 against a base rate of 0.76. The LEAK-39 check on the other class's rows of the same route cannot be run, because no patient is in the block.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Add the marker, keep the block with its note (AI's best guess at the reading) | `Class-dependent Recording` next to `Selection Bias`; the definition's note becomes the marker's one note | follows pheochromocytoma, gallstone and the marker rule; no change to the data | the route is inferred (unconfirmed by the source) |
  | b | Add the marker and drop the 53 rows (as gallstone did) | 1,725 people; marker with "dropped" | removes the route entirely | gallstone's route was recognised at 0.993; here the block's carriers lacking the polymorphisms are also what the target predicts, so the drop removes real carriers; costs 3% of carriers |
  | c | No marker: the distinguishing fact is that the route is unconfirmed and costs nothing | as implemented | no change | departs from the marker rule's "also when kept or still open" and from the same-day sibling; nothing in the record states this reason yet |

* **Recommendation:** a.

[^leak39]: **LEAK-39** (Must): rows of one class recorded through a separate route, found by a recording fingerprint, are dropped when models recognise them and the route cannot be aligned.
[^marker]: Marker `Class-dependent Recording` (leak_checks.md, after LEAK-40; verification.md P4): set where LEAK-13 to LEAK-15, LEAK-39 or LEAK-40 applies, also when the artefact is kept or still open.

**Minor (decision 7), with options**

The same decision ("the cohort/file is no feature") was made for two datasets today and implemented two ways: pheochromocytoma drops the column, and this dataset keeps `source_file` as a provenance `NonFeature` and also lists it under `_feature_types(categorical=...)`. Options:
(a) keep it as it is, since the API supports provenance non-features and the column lets someone rerun the source's split;
(b) drop it as pheochromocytoma does.
Recommendation (a). If the curator wants the two datasets alike, the pheochromocytoma cohort flag could become a provenance `NonFeature` too. No reflection prompt is needed, because this is an implementation choice and not a curator departure.

**Drift and amendments**

- No drift by Andrej on TP-4, Selection Bias or LEAK-18/19 in the cases read. The register's TP-4 drift flag (Lennart: keep through 2026-10-21, exclude from 2026-11-11) comes from the 2026-11-12 amendment and does not bear on this keep.
- No third exception of the same kind is pending from this dataset.

</details>

<details><summary>Advocate (brief and rebuttal)</summary>

**advocate: deafness_gene_carrier_hearing_loss (opening brief, 2026-11-25)**

**Position: ship as defined, after the definition fixes below.** Those fixes are wording, one column merge and one marker. None of them changes the task, the split or the metric. Every validity rule (P1-P5) holds. The value question (TP-4 step 2) is a real gain, and step 2 belongs to the curator. The problems the panel found are quality problems (P7) or wording, and each has a mild remedy.

**1. The data is real, faithful and licensed (P5, P2; PROV, SEL-2)**

- The blind reviewer rebuilt the table from Mendeley with no access to our notes. The multiset of (genotype, label) rows is **identical** to ours, with zero rows differing either way. The task gamer confirmed this independently.
- The claim auditor tested 34 claims. 28 hold, and none of the 4 refuted or overstated ones changes the task, the split or the metric.
- The licence is confirmed from the Mendeley API: CC BY 4.0, published 2021-03-16.
- The biology checks out (blind reviewer):

  | Variant | Heterozygous: share with hearing loss | Homozygous: share with hearing loss |
  |---|---|---|
  | c.235delC | 66% | 182/182 |
  | c.919-2A>G | 68% | 39/39 |
  | p.V37I (reduced penetrance) | 63% | 87% |
  | p.V27I (benign) | flat at the 76% base rate | flat at the 76% base rate |

  This is the pattern inheritance predicts, and it is strong evidence against fabricated or scrambled labels.
- Why it outranks the doubts: P5 is the faithfulness test, and a measurement on the data beats inference (EV-2). The 120 carriers missing from the release (1,778 people against the paper's 1,898) are an untested gap of the source. They are already noted, and nothing in the data suggests they were dropped by genotype.

**2. Not trivial: the methods beat the textbook rule on every split (TP-4, Must; step 1 passes)**

- The rule is not fitted on these data. It is the paper's expert reading: biallelic GJB2 or SLC26A4, or any MT-RNR1 variant, means hearing loss.
- Scored on the shipped splits:

  | Model | ROC AUC | Against the rule |
  |---|---|---|
  | Textbook rule | 0.652 | |
  | Rule without the three benign polymorphisms | 0.677 | |
  | Untuned gradient boosting | 0.750 | ahead on 30/30 splits |
  | Exact-genotype lookup | 0.781 | ahead on 30/30 splits |

- The gain is +0.098 AUC over the rule (sd 0.023) and +0.073 over the reading without the polymorphisms (claim auditor, precedent checker). That is far above sepsis_survival's 0.001 (retired) and differentiated_thyroid's 0.032 (kept).
- Under TP-4 a gain on most splits goes to step 2. The AI does not retire on step 2.
- I concede the domain practitioner's fact. On the 1,220 people with a non-benign variant, gradient boosting only matches the rule (0.774 against 0.782, ahead on 10/30 splits). Most of the gain on all rows comes from the 558 people who carry only the benign polymorphisms.
- Two things still keep the gain real:
  - On those 1,220 people the lookup still beats the rule by +0.026 (sd 0.014, ahead on 29/30 splits). That gain sits where the practitioner says the clinical uncertainty is: the graded penetrance of p.V37I (87% homozygous, 68% with one other allele) and the MT-RNR1 carriers.
  - "The label of the 558 says who was sequenced" is overstated (claim auditor, issue 4). p.V27I and p.E114G are VUS in ClinVar. The paper itself calls them contested and cites mild-to-moderate hearing loss in homozygotes. Our 63 double homozygotes are 84% patients.
- Mildest remedy (the practitioner's option C): keep all rows, and keep the non-benign-only rule comparison in the notes, where it already is, so the curator and readers see where the gain lies.
- Option B (drop the 558) is a case-mix change and its own PR. It would make the task more nearly trivial, not more honest. It does not rest on the stronger rule.

**3. Repeated genotypes are natural, the curator has settled them, and they are the use case (LEAK-18, LEAK-19, LEAK-20: Should)**

- 341 genotypes among 1,778 people is what the biology produces: 126 sparse sites, and 1 to 6 alleles per person. That is LEAK-18's "few features and plausible repeats: natural, keep them and say so", the same pattern as sepsis_survival (975 profiles over 110k rows) and tanzania_tourism (Lennart, 2026-11-05), both kept.
- LEAK-19 is about copies of one record. These are different people, and the curator decided so (issue 1 A).
- The 47 genotypes with both labels are incomplete penetrance, a genuine ambiguity of the task. LEAK-20's own exception covers them.
- The task gamer calls the lookup "the honest model": the genotype is exactly what a counsellor holds.
- The genotype-grouped split (0.41-0.49) tests unseen genotypes, which is not the use case, since the common genotypes are the ones a counsellor meets (issue 1 A; SPLIT-28 keeps known groups when the use case allows).
- The curator asked to reopen this issue with the built data in hand. The data supports A.

**4. The forced random split is honest here; tested, not assumed (SPLIT-36, Should; P4)**

- The tree walk reaches L-PLACE.random, and the curator decided it (issue 2 A). It matches the same-day siblings pheochromocytoma_paraganglioma_metastasis and wild_type_attr_cardiac_amyloidosis.
- The evidence that random folds do not inflate the score:

  | Check | Result |
  |---|---|
  | Discovery file to validation file vs random folds (split auditor, gradient boosting) | 0.750 against 0.750 |
  | Discovery to validation vs size-matched random (task gamer) | 0.756 against 0.743 |
  | Telling the file from the genotype | 0.58 |
  | Patient share, discovery vs validation | 0.759 vs 0.766 |
  | Grouping by a recovered family proxy instead of random (22-30 clusters from the raw order) | 0.752 against 0.750, unchanged (LEAK-42/43: not material) |

- In the family clusters, the label does not travel with the family: the classic trio is a biallelic proband with two carrier parents.
- Relatives on both sides of a fold partly match the use case: cascade testing of relatives is core genetic counselling (split auditor).
- Concede, as wording only:
  - The validation file holds two sources: 466 DPF people and 103 community NGS screenees, unmarked (claim auditor). Three sources is still too few, so the leaf stands; fix the group_basis and splits_comment sentences.
  - The reverse direction scores 0.672. Training on half as many people explains at least part of that (split auditor). Add one clause, or leave it.

**5. No leak, nothing to game (P4; LEAK checks)**

- Every column is a germline genotype count known at the prediction point (column auditor). There is no id, no date, no weight and no column recorded after the outcome.
- The task gamer ran 13 attack families. Every one falls within ±0.0024 of the honest model, and no exploit clears the noise. Restoring the two dropped copy columns leaves the score bit-identical.
- The single shipped-missing cell is harmless (CLEAN-10).
- P4 is the highest-ranked rule a benchmark can fail on evaluation. It holds outright.

**6. The quality defects are real; fix them in the definition, do not exclude (P7; CLEAN-12, Should; remedy ladder)**

- Merge the certain alias sets the column auditor names into one HGVS column each, taking the max per person:
  - GJB2 c.507insAACG / c.507_508insAACG / c.512insAACG, which are one allele, c.508_511dup;
  - SLC26A4 c.915insG / c.915_916insG;
  - SLC26A4 c.36insG / c.35_36insG.
- Note the probable aliases (c.1546/1548insC, the two del7666 names, the GJB2-style names in the SLC26A4 block) as probable. Rename `c.919_2A>G` to `c.919-2A>G`.
- These affect about 40 people at rare sites, so the score barely moves. But the merge is the expert state, and it removes a split of names by recruiting arm.
- The blind reviewer reaches the same conclusion ("merge the obvious synonym groups"), and his verdict is "include with changes", not exclude.
- Per P7, a quality gap makes the benchmark "a little worse": fix it when cheap and safe. This fix is both.

**7. The 53-carrier block: set the marker, keep the rows (LEAK-39 marker rule; precedent: pheochromocytoma)**

- I accept the precedent checker's option (a): add `Class-dependent Recording` next to `Selection Bias`, keep the block, and let the existing note serve as the marker's one note. The marker rule asks for it "also when kept".
- The LEAK-39 Must (drop rows when models learn the route) is not established:
  - The harm test is null. The other test people score 0.733 with the block in training and 0.739 without it (paired -0.0065, sd 0.0094).
  - The route itself is unconfirmed, and the note's guess at it is wrong: the community NGS screening sits in the validation file (Table 1). Replace the guess with "cause unknown".
  - The check on the other class's rows of the same route cannot be run, because the block holds no patients.
- Dropping 53 real carriers (option b) costs 18% of the discovery carriers (53 of 291) to fix an effect the measurement does not show. That is not the mildest remedy.

**The record fixes I concede outright (wording, EV-6/EV-7)**

- `collection_period` should read Oct 2009 - Aug 2020.
- The benign set should be worded "benign in DVD; p.I203T also benign in ClinVar, the other two VUS; contested by the paper". Name p.T123N (ClinVar likely benign; the benign-only group grows from 558 to 581 people, patient share 83.1% against 72.8%, and the conclusion is unchanged).
- Reword `use_case` toward the practitioner's option A: penetrance for a relative or newborn whose hearing cannot yet be tested. Name the benign-only ascertainment in `fit_reason`. The fit stays approximate (USE-8: selection alone does not make it None, and the practitioner does not argue None).
- The metric stays `roc_auc` (MET-5 fallback, the paper ranks by AUC). Every fold has 141 or more negatives, and the practitioner agrees.

**Judgment record (advocate):** Verdict: ship after changes.
- **Validity:** SEL holds; USE-8 approximate (reword the use case); LEAK-18/19/20 natural repeats, kept; SPLIT-36 forced random, tested as not optimistic; PROV holds (identical to the source).
- **Value:** TP-4 step 1 passed 30/30; step 2 is the curator's (gain +0.073 to +0.098 on all rows, +0.026 for the lookup on the non-benign rows).
- **Quality:** CLEAN-12 alias merge; the `Class-dependent Recording` marker with a note; wording fixes.

**Rebuttal (to the critic's opening brief)**

The critic and I agree on most of this. We agree to ship after changes. We agree that points 2 to 5 are fixes in the definition and the record. We agree that issue 1 stays A. The one dispute is the remedy in point 1.

**1. The gain over the rule comes from the selection: concede the item, dispute remedy (b)**

**I concede:**
- On all rows, the methods' gain over the rule lies almost entirely in the 558 people who carry only benign variants.
- The definition must give the curator a TP-4 step-2 item with options. Today it does not.
- Option (a) is the minimum: name the gain in `fit_reason`, and report the rule against the methods on the 1,220 people next to the all-rows score. This is the same as my option C.

**I dispute (b), restricting the rows to the 1,220 people.** The critic's own new table is the evidence against it.

| Part of the release | Benign-only: patient share | Others: patient share |
|---|---|---|
| Hospital records (discovery file, without the 53-carrier block) | 0.816 | 0.784 |
| Validation file | 0.857 | 0.721 |

- **The hospital is where the actor works.** In its records, benign-only people are patients at about the base rate. So a sequenced person whose genes do not explain their hearing loss is a real clinical case: their hearing loss has another cause. A model that learns this learns the clinic's population. The rule gets these people wrong in the hospital's own records too, because it calls every one of them unaffected.
- **The selection gap is in the carriers, not in these people.** The excess (0.857 against 0.721) sits in the validation file's carriers and in the 53-carrier block. That selection affects which carriers were recruited. Dropping the people who carry only benign variants does not remove it.
- **(b) chooses the test rows to suit the rule.** It drops 31% of the people by a feature value: the very rows the rule gets wrong. That is not the mildest remedy (principles, remedy ladder). A note (a) answers the problem, and an exclusion of rows is only for a Must that a note cannot meet.
- **"Clinically inverted" is an inference, not a measurement.** In a general population, a heterozygote of a recessive allele and a carrier of benign variants both sit near the population rate. The ranking that matters for the actor is the one among people who are sequenced, and the hospital rows show it.

**Rule that wins:** TP-4 step 2 is the curator's to weigh. The AI recommends the mildest remedy that resolves it (principles, remedy ladder), which is (a). I would add one line to the item for the curator: "within the hospital's records, benign-only people are 0.816 patients against 0.784 for the others".

**2. The use case names a decision whose label the actor already holds: concede**

- I proposed the same rewording to the penetrance question (option A in my brief).
- I accept the critic's two additions to `fit_reason`:
  - the label is hearing status at one screening, which is not the outcome for p.V37I, SLC26A4 (progressive) and MT-RNR1 (drug exposure);
  - the controls are partly relatives who are obligate carriers.
- The fit stays approximate (USE-8). No data change.

**3. The 53-carrier block: concede (agreed)**

- Add `Class-dependent Recording`.
- Replace the stated cause with "cause unknown".
- Keep the rows: the LEAK-39 test cannot run (the block has no patients), and the effect is small (0.733 against 0.739).
- This is the same as my point 7.

**4. Claims the source contradicts: concede all four**

- **Three sources.** The definition should say three sources, two of them in the validation file. The time basis's "Not tested: another sequencing panel" must change to say that a second panel (103 people, NGS, 2020) is already in the data and is unmarked.
- **Collection period.** `collection_period` should read Oct 2009 - Aug 2020.
- **Benign wording.** Reword as in my brief, and name p.T123N.
- **Transfer claim.** Add the reverse direction to the splits_comment: trained on the validation file, the model scores 0.672, against 0.695 for the expert-like rule, on a training side half as large.

**5. One allele split over several columns: concede, with one correction to my own brief**

- I agree with the merge, taking the maximum over the aliases.
- I listed `c.36insG` / `c.35_36insG` as a certain pair. The column auditor and the critic treat it as probable, and one carrier has both. So it moves to the probable list, with a note. The certain sets are the GJB2 c.508_511dup names and SLC26A4 c.915insG / c.915_916insG.

**Not pressed**

- **Repeats and relatives:** agreed, issue 1 stays A.
- **The 120 missing carriers:** agreed, the note suffices.

**Where the panel stands:** ship after changes. The only open call for the mediator and the curator is TP-4 step 2. The critic recommends (b), restricting to the 1,220 people. I recommend (a), keeping all rows with a stated note, on the evidence of the hospital rows.

</details>

<details><summary>Critic (brief and rebuttal)</summary>

**critic: deafness_gene_carrier_hearing_loss (opening brief, 2026-11-25)**

Position: **ship only after changes.** The data is real and faithfully copied (blind reviewer, task gamer: multiset
identical to Mendeley), no column leaks, and the split is settled (issue 2 A; the split auditor and task gamer find
the random split not optimistic). I do not argue for exclusion. I argue that, as defined, the score mostly rewards
learning how the sample was recruited, and that the definition says several things the source contradicts.

New measurement of mine (light pandas on the two raw files, no model): the share of people carrying only the benign
GJB2 polymorphisms (p.V27I, p.E114G, p.I203T), by part of the release.

| Part | Carriers | Patients | Benign-only: patient share | Others: patient share |
|---|---|---|---|---|
| Discovery, without the 53-carrier opening block | 238 (28.6% benign-only) | 918 (32.8%) | 0.816 | 0.784 |
| Discovery, the 53-carrier block | 53 (0%) | 0 | - | - |
| Validation | 133 (20.3% benign-only) | 436 (37.2%) | 0.857 | 0.721 |
| All | 424 | 1,354 | 0.830 (558 people) | 0.730 (1,220) |

In the hospital's own records (first row) the polymorphisms are near neutral, as the biology says. The record's
83%-against-73% gap comes from the 53-carrier block and from the validation file's carriers, recruited for a hotspot
variant (the paper's "people with ... hot spot variants who passed the hearing screening test").

**1. The model's gain over the expert reading is the sample's prevalence, in a clinically inverted ranking (P6, TP-4 step 2, Must; SEL marker)**

- Problem: the textbook rule calls a person with no pathogenic genotype unaffected. In this case-control sample such
  people are mostly patients: benign-only 0.83, GJB2 single pathogenic allele 0.50, c.235delC heterozygote only 0.34
  (domain practitioner's table on the shipped data). A model learns to rank polymorphism-only people above
  heterozygous carriers of a pathogenic allele; in any real population (hearing loss 1-3 per 1,000) the order is the
  reverse.
- Effect on the task: this is where all of the methods' gain over the rule lies. All rows: rule 0.677 (benign not
  counted), untuned GBM 0.750, lookup 0.781. Without the 558 benign-only people: rule 0.782, GBM 0.774-0.776 (ahead
  on 10-11 of 30, a match), lookup +0.026 (29 of 30) (definition note; claim auditor re-ran on the shipped splits;
  precedent checker). So on all rows ROC AUC ranks models largely by how well they learn recruitment (MET-1 as the
  practitioner reads it); the real gain left is the lookup's p.V37I penetrance.
- Rule: TP-4 (Must), step 1 passes on all rows; step 2 is the curator's call and the definition does not put it to
  him. `Selection Bias` (selection.md): judge the model comparison on the data, not on the marker. The precedent
  checker found no case of a gain that sits in rows whose labels come from the selection.
- Remedy (mildest that works): a TP-4 step-2 item for the curator with options. (a) Keep all rows, name the
  ascertainment gain in `fit_reason` and report the rule against the methods on the 1,220 people next to all rows.
  (b) Restrict the rows to people with a variant other than the three polymorphisms (1,220; a task change, its own
  PR); the methods then match the rule except the lookup, so the curator weighs `Trivial` there. (c) Retire on a
  match (not supported: the lookup beats the rule on 29 of 30). I recommend (b), else (a) at minimum.

**2. The use case names a decision whose label the actor already holds (P3, USE-2, USE-5, USE-8, Must)**

- Problem: the counsellor "judges whether variants explain or predict hereditary hearing loss". The person in front
  of them already has the hearing test, and the test is the label (the definition's own `fit_reason`; domain
  practitioner). Where the genotype is known and the hearing is not (a relative, a newborn, prenatal testing), the
  question is the genotype's penetrance, and the label is hearing status at one screening, not the outcome for
  p.V37I, SLC26A4 (progressive) and MT-RNR1 (drug exposure) carriers.
- Effect: the stated use case does not tell a participant what a good prediction is for; the fit is approximate at
  its weak end (practitioner), not None.
- Remedy: reword `use_case` to the penetrance question for a person whose hearing is not yet tested (USE-9 does not
  apply: the fit stays approximate, so this is no rephrasing to excuse a gap); add to `fit_reason` the label timing
  and that the controls are partly obligate-carrier relatives. No change to the data.

**3. The 53-carrier block needs the `Class-dependent Recording` marker, and its stated cause is refuted (P4, marker under LEAK-39; P5, PROV)**

- Problem: 53 carriers, one class only, none with any of the three polymorphisms (61% of the other 238 discovery
  carriers, 54% of patients), likely recorded through another route. The definition calls it "recording by class,
  kept" but sets no marker. Its guessed cause ("the community NGS screening") is wrong: Luo et al. Table 1 puts the
  2020 NGS screening (103 people) in the validation file; the discovery file is all Sanger hospital records (claim
  auditor, column auditor).
- Effect: small on other people (GBM 0.733 with the block, 0.739 without), but it is one of the two pockets that make
  benign-only people look like patients (table above).
- Rule: the marker is set "whether the artefact was fixed, is kept with a note or is still open" (leak_checks.md,
  after LEAK-40); precedent pheochromocytoma_paraganglioma_metastasis (same day, marker for a kept/fixed artefact);
  pancreatic_cancer_mouse_detection kept `Selection Bias` only because both classes shared the route.
- Remedy: add the marker (precedent checker's option a); replace the attribution with "cause unknown". Dropping the
  block (gallstone) is not supported: the LEAK-39 test on the other class's rows of the route cannot run (no patient
  in it), and the effect is small.

**4. Claims the source contradicts (EV, PROV; Should)**

- "Two recruiting sources, one per file": three; the validation file holds 466 DPF people (Sanger, 2011-2017) and
  103 community screenees (NGS hotspot, 2020), unmarked. The forced leaf still holds (too few sources), but the
  reason and the time basis's "Not tested: another sequencing panel" are wrong: a second panel is already in the data.
- Record `collection_period: Oct 2009 - Apr 2017`: the release runs to Aug 2020.
- The three polymorphisms "read as benign (DVD and ClinVar)": p.V27I and p.E114G are VUS in ClinVar, and the paper
  itself calls them contested; p.T123N (40 carriers, ClinVar likely benign/benign) is left out of the set (581
  people, 83.1% against 72.8%; conclusion unchanged).
- splits_comment's transfer claim holds in the source's direction only; trained on validation, GBM 0.672, below the
  expert-like rule (0.695) (split auditor; smaller training side explains part).
- Remedy: reword these four in the definition and the record; no task change.

**5. One allele split over several columns, partly by file (P7, CLEAN-12, Should)**

- Problem: GJB2 c.508_511dup appears as `c.507insAACG` (17), `c.507_508insAACG` (3, discovery only) and
  `c.512insAACG` (2, validation only); SLC26A4 c.916dupG as `c.915insG` / `c.915_916insG`; probable pairs
  `c.36insG` / `c.35_36insG` (one carrier has both), `c.1546insC` / `c.1548insC`, the two del7666 names; GJB2-style
  names inside the SLC26A4 block (column auditor; blind reviewer independently).
- Effect: about 40 people; a model sees one allele as unrelated sparse columns, split partly by recruiting source.
  Small on the score.
- Remedy: merge the certain alias sets (max over aliases, so a double entry stays one allele), note the probable ones.
  Quality only: no reason to hold the dataset if the curator prefers the files' columns with a note.

**Not pressed**

- Repeated genotypes and relatives (issue 1, reopened as asked): grouping by a family proxy leaves ROC AUC unchanged
  (0.752 against 0.750, split auditor) and genotype-grouped folds test a use case nobody has; I concede A.
- The 120 missing carriers: unexplained and untestable; the note suffices.

**Rebuttal**

We agree on most points. One dispute is left: whether the gain over the rule is a gain a benchmark should reward
(advocate 2, my 1).

| Advocate point | Reply |
|---|---|
| 1. Faithful, licensed, biologically coherent | Concede. |
| 2. Not trivial; keep all rows, comparison stays in the notes (option C) | Dispute in part, see below. |
| 3. Repeated genotypes natural, issue 1 A | Concede (my "not pressed"). |
| 4. Forced random split tested, not optimistic; three sources is wording | Concede. |
| 5. No leak, nothing to game | Concede. |
| 6. Merge the certain alias sets | Concede; we propose the same. |
| 7. `Class-dependent Recording` marker, keep the block, "cause unknown" | Concede; we propose the same. |
| Record fixes (period, benign wording with p.T123N, use case, `fit_reason`, metric) | Concede. These meet my points 2 and 4. |

**On point 2.** I agree that TP-4 step 1 passes and that the AI does not retire on step 2. I dispute two of the
advocate's arguments.

- **"The label of the 558 is contested biology, not ascertainment."**
  - In the hospital's own records (discovery, without the block), benign-only people are 0.816 patients, against
    0.784 for everyone else there. That is close to neutral.
  - In the validation file the same genotypes give 0.857 against 0.721.
  - The same variants with the same biology show a gap four times wider in one file. That is how the carriers were
    recruited (people with a hotspot variant) plus the 53-carrier block, not penetrance.
  - The 63 double homozygotes (84% patients) are 11% of the 558 and cannot carry the whole group.
  - Rule: EV-2, a measurement on the data beats a reading of the literature.
- **"Dropping the 558 makes the task more trivial, not more honest."**
  - Without them, gradient boosting only matches the rule (-0.008, ahead on 10 of 30 splits). That is the honest
    size of a method's advantage on genotypes whose labels are not set by recruitment.
  - The all-rows gain (+0.098, which the advocate sets against sepsis_survival's 0.001) is mostly the sample's 80%
    prevalence among people with no pathogenic genotype. It ranks polymorphism-only people above heterozygotes of
    c.235delC, the reverse of any real population.
  - `Selection Bias` (selection.md): "judge the model comparison on the data, not on the marker". TP-4 step 2 asks
    whether the gain matters for the decision, and this one does not help a counsellor.

**What I concede on point 2.** No Must forces option B. It is the curator's weighing call under TP-4 step 2, and
option C is defensible.

**What I keep.** A note in `curation_comments` is not the decision. The step-2 question must reach the curator as a
review item with options:

- (a) keep all rows with the subset comparison reported;
- (b) restrict to the 1,220 people with a non-benign variant (its own PR);
- (c) retire on the match (not supported, as the lookup still leads by +0.026 on 29 of 30 splits).

I recommend (b); the advocate recommends (a).

**Verdict (critic, after rebuttal):** ship after changes. These are the agreed definition fixes (alias merge, the
marker, wording of sources, period, benign set, use case and `fit_reason`) and one open curator item, TP-4 step 2:
rows (a) or (b).

</details>

<details><summary>Round 2 (2026-11-29): Mediator</summary>

Every round-2 report and both rebuttals read against the definition, the README, the record and the rules. Two decisive experiments run: `m52` (where the 103 community screenees can sit) and `tuned_raw` (tuned raw-column methods against the field's graded reading).

**Recommendation**

```text
Verdict: ship after changes, unless the curator retires it under TP-4 step 2 (issue 1).
Validity: SEL holds (CC BY 4.0, real genotypes; Mendeley v1 and v2 files byte-identical). USE-1/USE-3 hold once the
  moment is named (prenatal or recurrence-risk counselling); USE-8 approximate holds, at its weak end; use_case,
  fit_reason and known reworded (changes 1-3). LEAK: no column leak; no exploit. LEAK-39: the 53-block drop holds and
  is stronger (Table S2). The community screenees do not trigger LEAK-39 (no fingerprint; at most 64 of 133
  validation carriers fit the panel); a note says why (change 6). LEAK-18/LEAK-42 natural: every person stays a row.
  SPLIT-36 L-PLACE.random holds. SPLIT-32 departure fixed (Timeless -> ForcedIIDFromTemporal). SPLIT-35: the overlap
  is stated (random folds overstate a new source by 0.02-0.04).
Value: TP-4 step 1 passes on the shipped task (every method beats every unfitted rule on 30/30). Step 2 is the
  curator's (issue 1): outside the no-risk genotypes, tuned raw-column trees fall below the field's graded reading
  (0/30). TP-3 not triggered (no no_spread flag). MET-5: fallback roc_auc holds; the reason and the CC line are
  corrected (MET-11).
Quality: CLEAN-12 aliases have no measurable effect; merge, or an exception with a fact (issue 2). CLEAN-10 blank
  cell holds.
Weighed: source +, size 0, selection --, use-case fit -, priority 1.
For the curator: issue 1 (TP-4 step 2: keep, keep pending tuned results, or retire), issue 2 (aliases), and approval
  of the change bundle (it includes the three warning acceptances and a corrective CC line).
```

**Round-1 decisions**

| # | Verdict | Why |
|---|---|---|
| R1 keep all rows | reopen | new evidence breaks round 1's stated reason (the hospital-file gain): outside benign-only the binary rule matches every method in the hospital file (0.781 against 0.777-0.792); the field's graded reading, never tested in round 1, beats untuned and inner-CV-tuned raw-column trees there; Table S2 shows the benign-only group can only come from the Sanger route; swapping in a new reason under the old decision would be the AI overriding a curator (principles, "Who decides"), so the curator decides step 2 again |
| R2 every person a row | holds | the family link is real but the label goes the other way (0.48 against 0.63); grouped folds move ROC AUC by at most ±0.007; LEAK-18/42 natural; the "frequency table" worry belongs to R1 (a 5-number tier table, 0.785, beats the per-genotype lookup, 0.755) |
| R3 drop the 53-carrier block | holds, stronger | all 9 block sites on the NGS panel (Table S2), which reports no polymorphism; recognised at 0.924; training with it costs the other hospital people 0.015-0.018; new: the block's genotype mix is a screen's, not the hospital carriers' (one p.V37I allele alone 36/53 against 20/238; one c.235delC allele alone 0/53 against 46/238); the 120 missing carriers (114 simple heterozygotes plus 6) do not bear on the drop (adding them back widens the lead) |
| R4 aliases kept | reopen (consistency, not effect) | effect nil (merge: HGB/LightGBM 0.0000, lookup at most ±0.001); the stated reason is in no rule file; its cited origin (credit_g) was reversed on 2026-11-10; regensburg unified spellings on 2026-11-16; no exception recorded |
| R5 random 10 x 3 | holds | two files cannot fill three folds, one file mixes two unmarked sources; only the transfer sentence is wrong (change 8) |
| R6 metric | holds (fallback, roc_auc) | Luo et al. broke an AUC tie on sensitivity and report four threshold metrics (MET-5); the 2026-11-26 CC line's "the source's" and the reason's "rank by AUC" are wrong |
| R7 use case, approximate | holds | a decision exists (prenatal, recurrence risk); "newborn" and "(the source's stated use)" go; `fit_reason` names the inverted no-risk classes and the panel gap (USE-8) |

**Factual conflicts settled**

1. Claim audit #52, where the 103 community screenees can sit:

| Group | n | No p.V27I/E114G/I203T | Genotype the Table S2 panel can give | Share with a polymorphism |
|---|---|---|---|---|
| hospital carriers (block out) | 238 | 93 | 84 (0.353) | 0.609 |
| hospital patients | 918 | 421 | 371 (0.404) | 0.541 |
| validation carriers | 133 | 71 | 64 (0.481) | 0.466 |
| validation patients | 436 | 213 | 193 (0.443) | 0.511 |
| block | 53 | 53 | 53 (1.000) | 0.000 |

   At most 64 validation carriers have a genotype the panel could produce, so if all 103 were typed on Table S2 alone, at least 39 were patients; if 103 of the 133 carriers had no polymorphism, carriers' polymorphism share would be about 0.14, not 0.466. The deficit points to about 31 carriers (95% bootstrap 8-51) and about 24 patients (interval includes 0) typed without polymorphisms, roughly 55 people. Validation carriers have the hospital carriers' genotype mix (one c.235delC allele alone 34/133; one p.V37I allele alone 14/133), not the block's screen shape. Settled: "the 103 are carriers typed on the Table S2 panel" is false; either part of them are patients or the panel reads more than Table S2 lists. This refutes the split audit's "about 77% of validation carriers come from another source" and the critic's class-specific second route; the measured residual (0.466 against 0.609, p 0.008; 0.029 lost in validation without the polymorphism columns) stands. The screenees' class is unknown; the `known` clause is conditional.

2. Do tuned methods on the raw columns beat the graded reading outside the no-risk groups? LightGBM over an 18-config grid and RF over 6 configs, each tuned by inner 3-fold CV on every training side, scored on the 30 shipped splits:

| Test people | Graded reading | Tuned LightGBM | Tuned RF | Diff (sd), splits ahead |
|---|---|---|---|---|
| all 1,725 | 0.605 | 0.749 | 0.754 | +0.144 / +0.149, 30/30 |
| outside benign-only (1,144) | 0.820 | 0.799 | 0.797 | -0.022 (0.024) / -0.023 (0.018), 7 and 5 of 30 |
| also outside the 130 with one p.V37I allele alone (1,014) | 0.865 | 0.819 | 0.819 | -0.046, 0 of 30 |

   The domain result holds against tuned raw-column trees too. Only the gamer's engineered model beats the reading there (+0.036, 30/30; +0.010, 25/30), and its features are the reading's own building blocks (biallelic GJB2 with and without p.V37I, biallelic SLC26A4, any MT-RNR1). Foundation models untested (not installed): an early indication, not the benchmark's tuned results.

3. Others: the domain agent's "subset step 1 proves Trivial" is not a step-1 test (step 1 is judged on the shipped task; subsets are step-2 diagnostics), both sides agree; the order-drift sentence is refuted (runs of 72 and 110 patients after the drop); 85 people are homozygous for both (83.5% patients), 63 of them with no other variant (84.1%); the definition's subgroup numbers (0.780, 20/30) and the issue-5 resolution's (0.783, 21/30) come from two setups; change 7 replaces both.

**Disputed points, by rule**

- R1 procedure: the advocate says R1 holds with a new reason; the critic says it reopens; the principles ("Who decides"; "Arguing a call") settle it for the critic: the curator decides again.
- TP-3 against TP-4 step 2: no conflict. TP-3 answers the `no_spread` flag (all its Cases are that flag), and the probe raised none; TP-4 step 2 itself asks for the gain "against the spread of the tuned methods", pointless if a spread ended the question; no precedent used TP-3 to foreclose a TP-4 call. A spread is a factor for keep in step 2. If Lennart reads TP-3 as ending step 2, that reading binds future cases and belongs in the rule text.
- "Subsets cut by the rule's tiers suit the rule": both partly right; no one proposes a filter, the groups are the field's, fixed before any score; they inform step 2 only.
- Conflicting-duplicates reason and the recording-note residual: agreed after the rebuttals; text in the bundle.

**Task gamer's exploits mapped** (the definition has no `Potential leak, kept on purpose:` note and no accepted warnings)

| Exploit | Gain | Rule | Known? |
|---|---|---|---|
| identical-genotype label share | +0.015 on default LightGBM; -0.006 on the engineered model | LEAK-18/19 (the task itself) | known (repeats note); a capacity effect, not a leak |
| rarest-variant label share | +0.008 / -0.003 | LEAK-42/43 | known (relatives note); nil |
| folds keeping raw-order blocks together | 0 (0.808 against 0.810) | LEAK-42/43 | known; matches the note |
| value counts over train and test, NaN indicator, rarity, adversarial validation, row position, neighbour labels | within noise | LEAK-30, CLEAN-10, order | known or new and nil |
| lookup in the public Mendeley file | 0.887 | none | any public dataset |
| engineered genotype features | +0.066-0.079 | none (honest modelling) | bears on TP-4 (issue 1), not a leak |

None is an issue.

**Changes to make now (one bundle for Lennart to approve; none changes rows, folds or metric)**

1. `use_case` (USE-1, USE-3): name the prenatal or recurrence-risk moment for someone whose hearing cannot be tested yet; drop "newborn" and "(the source's stated use)"; say the expert reads in graded tiers.
2. `fit_reason` (USE-8): the no-risk genotypes are 41% of rows (only benign polymorphisms, 581, 83% patients; one p.V37I allele as the only non-benign one, 130, 74%), both above c.235delC heterozygotes (34%) because carriers entered only through a pathogenic allele in the family or a screen; a model trained here ranks them above pathogenic carriers and its probabilities do not transfer (78.5% patients here); a hotspot panel reads 43 of the 126 shipped sites and none of the four polymorphisms; "the hearing test gives it cheaply" only for people who can be tested; fit stays approximate.
3. `known` (USE-3): for people typed on the hotspot panel, an unknown and unmarked part of the validation file, a 0 at the 83 shipped sites it does not read means not tested.
4. Selection note (EV-6): "96% of the sites overlap" becomes: the NGS panel (Table S2) reads 44 of the 144 sites, none of p.V27I, p.E114G, p.I203T or p.T123N; the paper's 96% is the share of the panel's sites found in the Sanger list; the double homozygotes as in conflict 3; the 103 screenees' class unknown.
5. Block note (LEAK-39, EV-6): "cause unknown" becomes: consistent with the Table S2 panel (all 9 block sites on it, no polymorphism) or targeted testing, not confirmed by the source; add the screen-shaped genotype mix (36/53 against 20/238; 0/53 against 46/238); the order-drift clause becomes: the probe still flags runs of 72 and 110 patients, no date, rows shuffled.
6. Community-screenee sentence under the `Class-dependent Recording` bullet: the 103 NGS-typed people are in the validation file, unmarked; at most 64 of its 133 carriers fit the panel, so part of them are patients or the panel reads more; carriers' polymorphism share 0.466 against 0.609 (p 0.008), about 30 carriers (8-51); files told apart among carriers at 0.55, the longest polymorphism-free carrier run 5, so LEAK-39 has nothing to drop; without the polymorphism columns validation would lose 0.029, the hospital file 0.001.
7. Rule-baseline note (TP-4): rewrite against the graded reading with the gain by group (the conflict-2 table plus binary 0.670, tier table 0.785, 6-number table 0.798, engineered 0.810 / 0.857 / 0.875); remove "ahead of that rule on all 30 folds" and the hospital-file reason; the last sentence follows issue 1.
8. `splits_comment` and `group_basis` (SPLIT-35): "close to the random split (0.737 against 0.738)" becomes the matched-size result (other-file training costs HGB 0.060-0.075, 29/30; 0.051-0.063 with raw-order blocks held out); "random folds overstate a new source by about 0.02-0.04 (boosting), 0.01-0.02 (lookup)" into "Overlap left"; one clause on heart_disease (three hospitals fill three folds; two files, one mixed, cannot).
9. `time_basis` (SPLIT-32): `Timeless` becomes `ForcedIIDFromTemporal`, as the same-day, same-leaf sibling pheochromocytoma; reasons: people seen 2009-2020 with no date per person; the label depends on age and exposure; panels changed; a dated release would test later people and panels; `AssumedStationaryRelation` only a person may set; folds unchanged.
10. Metric reason (MET-5, MET-11): "evaluated by ROC/AUC; the SVM chosen over RF on sensitivity at a similar AUC; accuracy, sensitivity, precision and F1 reported with no threshold or cost"; plus a curator's CC line correcting the 2026-11-26 parenthetical "the source's".
11. `accepted_check_warnings` (the curator fills these): `dataset_duplicate_rows`: distinct people with common hotspot genotypes (15 genotypes hold 1,076 people), not copies of one record (LEAK-18, LEAK-42 natural; Andrej 2026-11-25/26); grouped folds move ROC AUC by at most ±0.007. `dataset_conflicting_duplicate_rows`: 47 genotypes held by 1,054 people carry both labels; for p.V37I (208), MT-RNR1 (74) and single pathogenic alleles (219) penetrance and missing context, the task's ambiguity (LEAK-20); for the 553 polymorphism-only people the mix reflects recruitment and panel. `dataset_pure_feature_value`: homozygous c.235delC (182 people, both files, all patients) is the textbook biallelic truncating GJB2 genotype with near-complete penetrance, line 1 of the paper's expert reading (Table S3); germline, the task's natural core (TP-4).
12. Small wording: `source_file` dropped, not "kept" (and `_feature_types` still names it); "a lookup beats boosting" only at HGB's default leaf size (RF 0.755, small-leaf LightGBM 0.752); cite the supplement (Tables S1-S3) as the site codebook; record screening line: Mendeley v1 published 2021-03-02 (v2 2021-03-16, same files); Shaktah's Table 1 names RandomForest, not Bagging.
13. Cases rows: a LEAK-39 row for the block (one-class route, no other-class rows identifiable; Andrej 2026-11-26); the TP-4 row and any CLEAN-12 exception row follow issues 1 and 2.
14. Tooling, not the dataset: the README generator lists `HearingLoss` as the one categorical feature.

**Issues for Lennart, ranked**

Issue 1. TP-4 step 2: keep or retire, on the graded-reading table (P6, TP-4 Must; a weighing). The methods beat every field rule on the shipped task, but only through genotypes the field reads as no-risk, whose labels recruitment sets. Does that gain keep the task?

- Options: (a) keep, the note rewritten (change 7), a TP-4 Cases row "gain concentrated in a selection-shaped group: kept"; (b) keep pending tuned results: after the first benchmark run, score the tuned methods' per-row predictions outside the two no-risk groups against the graded reading and retire as `Trivial` under step 2 if none leads on most splits (precedent: open_university, kept pending tuned results, Lennart, 2026-10-22); (c) retire now (`No (Retired)`, `Trivial`; `Selection Bias` and `Class-dependent Recording` stay), the reason step 2's, since USE-8 bars retiring on the selection alone. Round 1's filter (only the rows outside benign-only) is supported by no one: it leaves the p.V37I pocket and against raw-column methods ends in a match or loss.
- To keep: on the shipped task methods beat every unfitted rule by +0.13 to +0.20 (30/30) and the fitted 5-tier table by +0.025 (30/30); methods spread from 0.533 (LR) to 0.810 (Shaktah: LR 0.534 against TabPFN 0.770), separated by whether they represent the recessive structure; selection does not retire on its own (USE-8; eryhemato kept); no step-2 retirement is near this gain (sepsis 0.001); foundation models untested.
- To retire: outside benign-only the field's unfitted reading beats untuned HGB (1/30) and inner-CV-tuned LightGBM and RF (5-7/30); outside both no-risk groups on 0/30 (0.865 against 0.819); only a model handed the reading's own features leads there (+0.010, 25/30); a 6-number table of tier shares reaches 0.798; the counsellor would rank a benign-only person above a c.235delC carrier and "would not use it"; priority 1, approximate fit.
- What would settle it: the benchmark's tuned methods, foundation models included, scored per row outside the no-risk groups (needs a build and a run); or a population sample with follow-up (none released).
- TP-3 is not in question now (no flag) and does not decide step 2; its confirmation and the per-row tuned scores come only after a build.
- Recommendation: (b), because the strongest benchmark methods are untested on the subsets; (c) is consistent with the rules if Lennart weighs the use-case gap and priority 1 more heavily. Either way a TP-4 Cases row is due.

Issue 2. Variant aliases: merge, or an exception (P7, CLEAN-12 Should; a consistency check on Andrej's 2026-11-26 call). Options: (a) merge by maximum (GJB2 c.508_511dup from 3 columns, SLC26A4 c.916dupG from 2; 123 columns, 335 genotypes; keep listing the probable sets); (b) keep with an exception (the best available fact: the source's own site list, Table S1, counts them as separate sites; weak, since credit_g's errors were the source's too, and "no effect" is a size, not a fact); (c) amend CLEAN-12 to "fix only what separates the classes" (contradicts "always welcome" and fixes already made). For merging: 28 people, never two names of a set together, cheap and safe (P7); credit_g (2026-11-10), regensburg (2026-11-16); every round-2 agent agrees. For keeping: Andrej's line; nothing changes measurably. Sub-point: the GJB2-style names inside SLC26A4 (3-4 patients, probably misfiled) stay as released with the note (origin unreachable; moving them would flip the rule's call on a guess). Recommendation: (a); moot if issue 1 retires the dataset.

**Agreed facts.** 1,725 people (1,354 patients; 371 carriers: 238 hospital, 133 validation); 126 germline allele-count features, no leak; 337 genotypes, 1,341 repeat rows, 84.3% of test people with a training genotype, 47 two-label genotypes held by 1,054 people; families: link real, label not carried, grouping ±0.007; block: 0/53 with a polymorphism against 0.609, 9/9 sites on Table S2, recognised at 0.924/0.933, harm 0.015-0.018; 120 missing carriers: 114 simple heterozygotes plus 6; Table 1 puts the 103 screenees (NGS, 2020) in the validation file; rules: binary 0.670 (0.618 counting polymorphisms, reproducing the paper's Fig 2c), graded 0.605 / 0.820 / 0.865, tier table 0.785; methods: LR 0.533, RF 0.698, HGB 0.736, LightGBM 0.731-0.751, lookup 0.755, engineered 0.810; the split leaf holds; matched-size transfer costs 0.060-0.075; `roc_auc` fallback right, 123-124 carriers per test fold; merging aliases nil; a decision exists, fit approximate.

**Consistency with precedent.** Followed: R2 (ljubljana_primary_tumor, coil_2000, online_shoppers, tanzania, sepsis; LEAK-18); R3 (gallstone_disease); R5 (pheochromocytoma, covertype; heart_disease distinguished by its three hospitals); R6 (MET-5: gallstone, forest_fires; pheochromocytoma rightly `source`); warning reasons (coil_2000, boreal_postfire_lichen_biomass, fremtpl2, emscad, breast_cancer_prediction). Departures fixed by the bundle: `Timeless` against pheochromocytoma's `ForcedIIDFromTemporal`; the metric CC line. Departure for the curator: R4 against credit_g and regensburg (issue 2). New ground: no precedent measures a gain over a field rule inside and outside a selection-shaped group; keeping follows eryhemato and the kept case-control sets; retiring must name the fact that sets it apart (the selection sets the label of 41% of rows and carries all of the raw-column methods' gain over the field's reading); sepsis was retired at 0.001 with no spread, different on both counts. No longer a precedent: wild_type_attr_cardiac_amyloidosis (retired 2026-11-26 on another ground).

</details>

<details><summary>Round 2 (2026-11-29): Claim audit</summary>

Every number re-measured on the shipped frame (`from_definition`, raw state included), the 30 shipped splits, the merged tree; HGB = untuned scikit-learn HistGradientBoosting. Sources read: Luo et al. 2021 in full (Europe PMC XML, its Fig 2 image, the supplement `mmc1.docx` with Tables S1-S3), the Mendeley API for both record versions, the DataCite metadata, Shaktah et al. 2026 (PMC13599330).

**Overall: 52 claims tested; 41 hold, 8 refuted or overstated, 3 untested; none changes rows, split or metric.** Two facts are new since round 1, both bearing on R1 and R3:

1. Table S2 of the supplement is the NGS hotspot panel: 44 of the 144 sites, none of p.V27I, p.E114G, p.I203T or p.T123N. All 9 sites the 53-carrier block carries are on it.
2. Fig 2c (the paper's confusion matrices for its expert interpretation) can be reproduced on our files: the rule "at most one heterozygous site per gene, no homozygote, no MT-RNR1 means carrier" gives the paper's external matrix cell for cell on `Validation Set.xlsx` (66/67/92/344). On the discovery file it locates the 120 missing carriers: 114 have that simple-heterozygous genotype, 6 do not.

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | Discovery 1,209 (918/291), validation 569 (436/133); 1,725 shipped (238 + 133 carriers) | CC, task_summary | recount | holds | exact | PROV |
| 2 | Two header rows; 144 sites = 47 GJB2, 90 SLC26A4, 7 mtDNA = MT-RNR1 | CC | header; Methods | holds | | PROV |
| 3 | Values 0/1/2; MT-RNR1 0/1 | CC, known | value set | holds | | |
| 4 | Every row has 1 to 6 alleles | row, record | row sums | holds | | |
| 5 | 16 constant sites and 2 copies dropped; 126 remain; 96 carried by fewer than 5; 18 validation-only; 73 discovery-only | CC | recount | holds | | CLEAN-5 |
| 6 | One blank cell (`GJB2_c.235delC`, sheet row 497, a patient whose only other variant is SLC26A4 p.G222V), shipped missing | CC, known | raw | holds | | CLEAN-10 |
| 7 | Imputing 0 would invent a value; a missing indicator gains 0.0000 | CC | HGB, 30 splits | holds, plus a fact | gain 0.0000; Fig 2c's internal patient count (169 called carrier) matches the release (170) only if this cell was 2 | CLEAN-10 |
| 8 | 1,778 against the paper's 1,898; 120 discovery carriers missing, unexplained | CC | paper; Fig 2c against the release | holds, plus a fact | paper's internal set: 259 carriers the rule calls carrier, 152 patient; release: 145 and 146; so 114 simple heterozygotes and 6 others missing; Mendeley v1 and v2 identical files, silent | PROV |
| 9 | 337 genotypes (276 among 1,156 discovery people); 1,341 repeat rows; 47 genotypes held by 1,054 people carry both labels | CC | recount | holds | the check's "47 rows" is the same 47 | LEAK-18/19 |
| 10 | 84% of test people share their genotype with training | splits_comment | shipped splits | holds | 0.843 | LEAK-19 |
| 11 | 22 clusters (49 people), 30 looser (67); grouping leaves ROC AUC unchanged | CC | rebuilt from raw order | holds | HGB 0.737 grouped against 0.736 | LEAK-42/43 |
| 12 | 558 benign-only people 83% patients, others 76%; with p.T123N 581, 83.1% against 76.1% | CC | recount | holds | | SEL |
| 13 | "our 63 double homozygotes are 84% patients" | CC | recount | overstated | 85 are homozygous for both (83.5%); 63 is the count with no other variant (84.1%) | EV-6 |
| 14 | Patient-only sites 73 against 69.4; carrier-only 10 against 13.4 | CC | hypergeometric | holds | | |
| 15 | The 103 community screenees are in the validation file | CC, group_basis | Table 1; external matrix reproduced exactly | holds | the validation file is the paper's external set | PROV |
| 16 | "96% of the sites overlap" / "NGS hotspot, 96% site overlap" | CC selection note, time_basis | Table S2 | overstated | the panel reads 44 of the 144 sites (31%), none of the four polymorphisms; 96% is the share of the panel's 45 sites found in the Sanger list | EV-6, PROV |
| 17 | `known`: "how many copies of each variant ... at the sites seen" | task_summary | Table S1 against S2 | refuted for a subgroup | for the at least 103 unmarked NGS-panel people a 0 at the 100 off-panel sites means "not tested"; no class fingerprint in validation (polymorphism carriers 0.466 against 0.511 patients; panel-sites-only 48% against 44%) | LEAK-39, P4 |
| 18 | Block: 53 carriers, sheet rows 3-55; 36 one p.V37I allele only, 9 one c.919-2A>G allele only; none with the polymorphisms against 61% of other hospital carriers and 54% of patients | CC | raw | holds | P(53 in a row at 39%) about 2e-22 | LEAK-39 |
| 19 | Block cause unknown ("the community NGS screening is in the validation file") | CC | Table S2 | weakened | every block site is on the NGS panel, which lacks exactly the polymorphisms; round 1's "the block carries rare non-hotspot sites" is refuted (p.G4D, p.V63L, p.M195V, p.S49R, p.D661E, p.R409H are on Table S2) | LEAK-39, EV-6 |
| 20 | Models recognise the block at 0.92 | CC | HGB and LR, 5-fold | holds | 0.924 / 0.933 | LEAK-39 |
| 21 | The block pulls the one-p.V37I-allele genotype from 77% (60/78) to 53%; training with it costs other hospital test people 0.011 | CC | 10 x 3 over 1,778 | holds | 0.526; 0.713 against 0.728 (-0.015, worse on 27/30) | |
| 22 | 291 to 238 hospital carriers; patients 76.2% to 78.5% | CC | recount | holds | | |
| 23 | "The rest of both files mixes the classes ... the order drift was this block and a run of patients in the validation file" | CC | next-row label match after the drop | refuted | 0.735 against 0.662 (probe still flags it); without the 110-patient run 0.719 against 0.648 ± 0.009; discovery patient runs of 72 (sheet rows 361-432), 29, 28; no other carrier block; no effect (rows shuffled) | EV-6 |
| 24 | Rule 0.618, 0.670 without the polymorphisms; HGB 0.738, lookup 0.762; ahead 30/30 | CC TP-4 | shipped splits | holds | 0.6175 / 0.6704; 0.736 / 0.756; the paper's Fig 2 expert reading equals the 0.618 variant, so 0.670 is the stronger comparator | TP-4 |
| 25 | Without the 558 benign-only: rule 0.770, HGB 0.780 (20/30), lookup +0.036 (29/30) | CC | train and test restricted | holds roughly | 0.770 / 0.779 (20/30) / +0.026 (28/30) | TP-4 |
| 26 | By file: hospital 0.685 / 0.726 / 0.747; validation 0.639 / 0.759 / 0.788 | CC | trained on all | holds | 0.685 / 0.722 / 0.739 (28, 30); 0.639 / 0.760 / 0.784 | TP-4 |
| 27 | Benign-only patient share: hospital 0.816 (others 0.784), validation 0.857 (others 0.721) | CC | recount | holds | | SEL |
| 28 | Issue 5's basis: "in the hospital's own records ... the methods still beat the rule on 28 to 30 of 30" | resolved issue 5 | hospital, by benign-only | holds as stated, weakened as a reason | outside the benign-only group every method only matches the rule (finding 2) | TP-4 |
| 29 | Alias sets "do not separate the classes" | CC | co-occurrence; merged against released | holds | certain sets cover 22 + 6 people, never co-occurring; one carrier has both c.36insG and c.35_36insG; merging: HGB 0.0000 on 30/30, lookup -0.0003 | CLEAN-12 |
| 30 | Discovery to validation 0.737 against 0.738 random; reverse 0.638, below the rule (0.685); file from genotype 0.59 | splits_comment | re-run | holds | 0.738 against 0.736; 0.636 against 0.685; 0.600 / 0.601 | SPLIT-36 |
| 31 | Grouped by genotype: models 0.39-0.48, rule 0.61-0.67 | splits_comment | GroupKFold 10 x 3 | holds | HGB 0.474, LR 0.380; rule 0.607 / 0.677 | SPLIT-24 |
| 32 | Three sources, two unmarked in one file | group_basis | runs and fingerprint by position | holds | validation carriers' panel-only share 0.42-0.56 in every fifth of the file | |
| 33 | Discovery Oct 2009-Apr 2017; record Oct 2009-Aug 2020 | time_basis, record | Table 1 | holds | | |
| 34 | `source_file` "is kept as a provenance column" | CC | API and README | refuted (wording) | `non_features` are dropped after `_clean`; the README lists it under "Dropped" | EV-6 |
| 35 | `source_file` is no feature | non_features | | holds | 126 features | |
| 36 | Target: failed screening plus diagnosis against passed carrier; 78% | task_summary | paper 2.1/2.2 | holds | 0.785 | USE-5 |
| 37 | use_case "(the source's stated use)" | task_summary | paper | overstated | the paper's use is a "tool for HHL prediction when high throughput sequencing data are available" beating expert interpretation; an untested relative or newborn is our framing; everyone in the data had a hearing screening, which is the label | USE-1, EV-6 |
| 38 | Metric reason: "rank their six models by ROC AUC ... so no one deliberate choice (MET-5)" | metric | paper 2.5, 3.1, 3.4, Conclusion | origin holds, reason overstated | SVM picked over RF on sensitivity at a similar AUC; "comprehensive evaluation"; Table 2 reports four threshold metrics; tuning criterion not stated; AUC chose the 11-site subset; like aeolus_rebuilt (AUC and accuracy side by side, fallback) | MET-5, MET-11 |
| 39 | CC 2026-11-26: "the declared metric (ROC AUC, the source's ...)" | record CC | same | refuted (wording) | the declared origin is `fallback`, the right reading | MET-11 |
| 40 | MET-2: per-row, no inputs, every fold scorable | metric | scorer dummy per fold | holds | 575 test rows, 451-452 patients, 123-124 carriers per fold; constant 0.500, random 0.44-0.55, perfect 1.0; every fold holds both files (33-55 validation carriers) | MET-2 |
| 41 | Class balance against the source | MET-2 | counts | holds for ROC AUC | 78.5% shipped against 71.3% in the paper | MET-2 |
| 42 | 280 patterns in 1,209 discovery rows; 341 genotypes, 1,390 repeats, 388 pairs (pre-drop) | record | recount | holds | | |
| 43 | Record: "Mendeley 6mh8mpnbgv v1 ... published 2021-03-16" | record | Mendeley API | refuted (metadata) | v1 published 2021-03-02; v2 (2021-03-16) the same two files, title changed ("mutations" to "variants") | PROV |
| 44 | License CC BY 4.0 | sources | DataCite | holds | | |
| 45 | Luo: SVM 0.803 (10-fold CV), 0.751 (external) | record | paper | holds | | |
| 46 | Shaktah kept the Arasteh split | record | Shaktah full text | holds | "used as provided, including predefined splits" | |
| 47 | Shaktah "Bagging 0.758, LR 0.534, TabPFN 0.770" | record | Shaktah Table 1 | contradicted in part | Table 1 names RandomForest as best for hearing loss; AUCs in a figure not read | |
| 48 | Arasteh Table 1 "1209 (76/24)", "569 (77/23)" | record | nature.com | untested | auth redirect | |
| 49 | Every feature known at the prediction point | implied | germline | holds, with #17's caveat | | P4 |
| 50 | The split mirrors "new carriers like these" | implied | #30-32 | holds | | SPLIT |
| 51 | No row is a copy across the split | implied | #9 | holds as settled | repeats distinct people; relatives on both sides | LEAK-18 |
| 52 | The 103 NGS people are locatable | implied | fingerprint | untested (cannot be) | at most 71 validation carriers lack all three polymorphisms, so if the 103 are in this file, at least 32 are patients, or Table S2 is not the whole panel | |

**Findings that change something, ranked**

1. The NGS panel and the block cause (P4, P5; LEAK-39 Must; claims 16, 17, 19). The block drop now rests on a recording route the source documents, not one only inferred: stronger. Still wrong: the notes present the panels as near-identical, and `known` is wrong for the at least 103 unmarked NGS-typed people (no leak measurable in validation). Remedy, wording only: the block note says "consistent with the NGS hotspot panel of Table S2 (no p.V27I, p.E114G, p.I203T or p.T123N; all 9 block sites on it) or with targeted testing of relatives" instead of "cause unknown"; "the NGS hotspot panel reads 44 of the 144 sites" instead of "96% site overlap"; one clause in `known` or the notes: for the community screenees a 0 at off-panel sites means not tested.
2. R1's reason (P6; TP-4 Must; claim 28). In the hospital file, among the 787 people with a non-benign variant (78.4% patients), the rule scores 0.781 and every method only matches it (paired SD about 0.028):

| Method | ROC AUC | Ahead of the rule |
|---|---|---|
| LightGBM | 0.792 | 21/30 |
| random forest | 0.787 | 18/30 |
| lookup | 0.791 | 20/30 |
| HGB | 0.777 | 14/30 |

   The hospital-file gain is the benign-only people, whom the rule ranks last; within that group the methods score only 0.52-0.55, so the gain is the base rate placed above the rule's "carrier" call, an effect of case-control sampling (USE-8). Dropping the three polymorphism columns costs 0.001 in the hospital file and 0.029 in validation. The lead outside the benign-only group lives in the validation file (+0.06, ahead on 29-30 of 30). Before the drop round 1's lookup led by +0.027 (26/30) in this group; not re-measured after it. TP-4 step 1 still passes on the task as shipped (30/30). Remedy: add this row to the rule-baseline note and put step 2 back to the curator.
3. Metric wording (MET-5 Should, MET-11 Must; claims 38, 39): the fallback stands; reword the reason to the paper's facts and correct the CC parenthetical "the source's".
4. Use-case attribution (claim 37): limit "(the source's stated use)" to "in place of the expert's reading".
5. Smaller: remove or correct the order-drift sentence (#23); `source_file` dropped, not kept (#34); 85 double homozygotes, not 63 (#13); v1 date 2021-03-02 (#43); Shaktah names RandomForest, not Bagging (#47).

Untested: Arasteh's Table 1 (#48); where the 103 community people sit (#52); why the release lacks the 120 carriers (Fig 2 shows their genotypes, not why). Outside the claims: the 3 check warnings are still not accepted, each with a reason available (pure value: homozygous c.235delC fully penetrant, 182 of 182; duplicates: distinct people, as decided; conflicting duplicates: the 47 genotypes with both labels reflect penetrance); the README generator lists `HearingLoss` as the one categorical feature (a tooling quirk).

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 keep all rows | A: the gain is real in the hospital rows too | subgroup scores after the drop, 5 methods; polymorphism columns dropped | weakened | hospital non-benign (787): rule 0.781, methods 0.777-0.792, ahead 14-21 of 30; the hospital gain is the benign-only base rate; polymorphisms carry signal only in validation; step 1 still passes on all rows (30/30) |
| R2 every person a row | A | recount; seen share; family grouping; stronger models | holds | 337 genotypes, 1,341 repeats, 84.3% seen; family grouping 0.737 against 0.736; RF (0.755) and LightGBM with small leaves (0.752) reach the lookup (0.756): "a lookup beats boosting" holds only for HGB's default leaf size of 20 |
| R3 drop the 53-carrier block | c | Table S2; recognition; the 120 placed by Fig 2c; 114 simple-heterozygous carriers added back (simulated) | holds, strengthened (cause wording weakened) | all 9 block sites on the NGS panel, which lacks the polymorphisms; recognition 0.924; the 120 missing are 114 simple heterozygotes plus 6, the class of 52 of the 53 block people (259 to 145 to 93 such carriers); with 114 added back the methods' lead over the rule grows (+0.065 to +0.088), so the missing carriers do not inflate it |
| R4 aliases as released | A | merged against released; Table S1 | holds | HGB 0.0000 (30/30), lookup -0.0003; 28 people; the source's site list counts the aliases as separate sites |
| R5 random 10 x 3 | A | file transfer both ways; file recognition | holds | discovery to validation 0.738 against 0.736 random; reverse 0.636, below the rule; file from genotype 0.60 |
| R6 metric | fallback; CC "the source's" | paper 2.5, 3.1, 3.4, Conclusion; register (aeolus_rebuilt) | fallback holds; the CC line is wrong; the reason overstates | SVM over RF on sensitivity at a similar AUC; "comprehensive evaluation"; four threshold metrics reported |
| R7 use case, approximate | approximate | the paper's stated use; what the label is | fit holds; attribution weakened | the untested-relative or newborn moment is our framing; everyone in the data had a hearing screening, and it is the label |

</details>

<details><summary>Round 2 (2026-11-29): Column audit</summary>

**Summary.** No column is a leak: all 126 features are germline allele counts, known before the prediction point; dtypes right (the dtype probe flags 0 of 126 today); all three check warnings natural, with reasons drafted below. New evidence from the paper's supplement (Europe PMC `mmc1.docx`), which round 1 never obtained: Table S1, the 144-site Sanger list (matches the file headers except one site name); Table S2, the NGS hotspot panel (45 sites, 43 among the shipped columns, none of p.V27I, p.E114G, p.I203T or p.T123N); Table S3, the expert reading. R3 (the block) is much stronger now; R4 (aliases) holds on measurement; R1 and R7 gain a column-side question (problems 1, 2).

**Files of the release.** Mendeley 6mh8mpnbgv has v1 (2021-03-02) and v2 (2021-03-16), both only `Discovery Set.xlsx` and `Validation Set.xlsx`, byte-identical (SHA-256 match the local files); `_load_raw` reads both. Minor: the record's screening says "v1, published 2021-03-16", v2's date; the supplement (Tables S1-S3) is the codebook for the site list and should be cited.

**Columns (grouped)**

| Column(s) | Meaning | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `HearingLoss` | failed the screening, diagnosed with hereditary hearing loss (Yes, 1,354) against passed, carrier (No, 371) | target | `Diagnoses` 0/1 decoded, Yes the event | fine | CLEAN-25 |
| `source_file` | the recruiting source | n/a | `NonFeature("provenance")`, dropped from the container (README: "Dropped as no features"); `curation_comments` says "kept"; `_feature_types` still names it | wording fix (problem 4) | EV |
| `GJB2_c.235delC` (479 carriers, 182 homozygous) | commonest Chinese GJB2 truncating allele | yes, germline | int counts; one blank cell becomes NaN (float64), the only missing cell; value 2 gives 182/182 patients | fine; accept the warning | CLEAN-10, CLEAN-14 |
| GJB2 hotspots on both panels: `c.299_300delAT` (106), `c.176del16bp` (71), `p.V37I` (262, reduced penetrance), rare NGS-panel sites | allele count 0/1/2 | yes | numeric | fine | CLEAN-14 |
| `GJB2_p.V27I` (830), `p.E114G` (645), `p.I203T` (128), `p.T123N` (40) | benign or contested polymorphisms | yes, but recorded only on the Sanger route: Table S2 never reports them, so a 0 means absent or not tested | numeric | fine as features, with a recording residual (problem 2) and a use-case question (problem 1) | LEAK-39 marker (set), USE-8 |
| `GJB2_c.507insAACG` (17), `c.507_508insAACG` (3, discovery only), `c.512insAACG` (2, validation only) | one allele, c.508_511dup (Table S3: `c.512insAACG`) | yes | one allele over 3 columns, no co-carrier | merge cheap and safe, effect nil | CLEAN-12 |
| `SLC26A4_c.919_2A>G` (169, 39 homozygous) | IVS7-2A>G | yes | numeric; homozygotes 39/39 patients (under the check's 100-row floor) | fine | |
| `SLC26A4_c.915insG` (4), `c.915_916insG` (2) | c.916dupG (Table S3: `c.917insG`) | yes | one allele over 2 columns, no co-carrier | quality | CLEAN-12 |
| `SLC26A4_c.1546insC` (1) / `c.1548insC` (4); `g.-1064A6602del7666` / `c.-2071_307+3801del7666` (1 + 1) | probable aliases (the insertion sits in a C run; the g. span is exactly 7,666 bp); Table S2 lists one name of each pair | yes | no co-carrier | note | CLEAN-12 |
| `SLC26A4_c.36insG` (5) / `c.35_36insG` (1), `SLC26A4_c.508insAACG` (2), `SLC26A4_c.234_235delC` (1) | GJB2-style names inside the SLC26A4 block (GJB2 c.35dupG, c.508_511dup, c.235delC); Table S1 lists them under SLC26A4 too | yes | one carrier has both c.36insG names (a double entry); one patient has GJB2 `c.507_508insAACG` plus SLC26A4 `c.508insAACG`; read as GJB2 alleles, all 4 patients concerned become GJB2 compound heterozygotes | question: probable misfiling by the source | CLEAN-12 |
| `SLC26A4_c.1550delCTT` (1) | Table S1 writes c.1350delCTT | yes | name mismatch, which is right unknown | note | PROV |
| `MT-RNR1_A1555G` (99), `C1494T` (10) and four rare variants | aminoglycoside-susceptibility variants; c.1438G>A a haplogroup polymorphism | yes (hearing loss needs drug exposure) | 0/1 on the shared count scale; "c." should be "m." (cosmetic) | fine | CLEAN-14 |
| dropped: 16 constant columns, `GJB2_p.G160S` (copy of `p.N206S`), `MT-RNR1_c.1541T>C` (copy of `c.1519_1520insCA`) | | | verified | fine | CLEAN-5 |

Re-verified: 126 sites; 96 with fewer than 5 carriers; 18 validation-only and 73 discovery-only sites; 337 genotypes; 1,341 repeat rows; 47 genotypes with both labels, held by 1,054 people. Sites in one class only: 73 patient-only against 69.4 expected, 10 carrier-only against 13.4.

**Check warnings: all natural (reasons for the curator to accept)**

1. `dataset_duplicate_rows` (1,341, 77.7%): distinct people (Andrej, 2026-11-25/26), 1-6 alleles each, mostly at about ten common sites; 15 genotypes hold 1,076 people, 236 genotypes one person each (LEAK-18); rare-site repeats are 19 people in 9 genotypes, often side by side in the raw file (relatives); no copy of one record found.
2. `dataset_conflicting_duplicate_rows` ("47 rows"): 47 genotypes held by 1,054 people carry both labels, the task's own ambiguity (LEAK-20's exception): polymorphisms only 553; p.V37I involved (reduced penetrance) 208; an MT-RNR1 variant (drug exposure) 74; one pathogenic allele (second allele outside the 144 sites, or another cause) 219. The polymorphism-only part is shaped by recruitment and panel.
3. `dataset_pure_feature_value` (GJB2 c.235delC = 2, 182 people, both files, all patients): the causal genotype (biallelic truncating GJB2, near-complete penetrance), line 1 of the paper's expert reading (Table S3); germline. SLC26A4 c.919-2A>G homozygous (39/39) is the same below the check's floor.

**Problems, ranked**

1. P3, USE-8, for the curator: what the actor knows depends on the panel. The paper's own hotspot panel (Table S2, used for its 2020 community screening) reports 43 of the 126 shipped sites and none of the four polymorphisms; 1,013 of 1,725 people (59%) carry a site it does not report. The release excludes wild types, so someone with only the polymorphisms, typed on that panel, reads as having no variant and never enters the data: the 553 polymorphism-only people (32%) come from the Sanger route alone, and they hold most of the gain over the rule (R1). A newborn or relative tested with a hotspot panel, as in the stated use case, would not have those columns. Not a leak; say it in `fit_reason` and `known`, weigh it under R1 and R7.
2. P4, LEAK-39 marker (set): leftover panel-dependent recording in the validation file. Polymorphism rate of validation carriers 0.466 against 0.609 for hospital carriers (z 2.67, p 0.008); patients 0.511 against 0.541 (p 0.30). About 31 validation carriers, and at most about 24 patients, plausibly typed without the polymorphisms; they cannot be picked out (35-44% of Sanger-typed people share the fingerprint; the longest polymorphism-free run in the validation file is 9, inside chance, 95th percentile 12). It lowers the polymorphism-only share among validation carriers (0.218 against 0.290), so part of the validation file's polymorphism-only gap (patient share 0.857 against 0.721) is the panel, not penetrance. Remedy: one note; reword "96% of the sites overlap" (the paper's figure is the NGS hotspots found among the Sanger sites; Table S2 covers 31% of the Sanger list).
3. P4, R3 holds, stronger: all 9 sites the block carries are on Table S2; 0 of 53 with any polymorphism against 0.609 (chance about 1e-22); its fit to the NGS panel beyond the polymorphisms p about 0.004; it is a list sorted by variant (36 one-allele p.V37I carriers, a p.V37I homozygote, 9 c.919-2A>G carriers, 7 single rare sites); neighbours share the identical genotype at 0.827 against 0.483 shuffled (rest of the file 0.076 against 0.045); the boundary is sharp (polymorphisms reappear on sheet rows 56, 57, 59). Harm re-measured: with the block in training, HGB scores the hospital test people 0.018 lower (ahead on 1 of 30). Aligning instead (removing the four polymorphism columns for everyone) removes the harm (-0.0002) but costs HGB 0.010 overall and turns 553 people into all-zero rows; the drop is milder. The 120 missing carriers: no column bears on them. Remedy: reword "cause unknown" to cite the Table S2 evidence.
4. P5, wording: `source_file` is not shipped though `curation_comments` says "kept"; nobody can rerun the file split from the container. Write "dropped", or give it a role if the curator wants it shipped.
5. P5, nits: the DOI version and record date; the `c.1550delCTT` / `c.1350delCTT` mismatch (1 patient).
6. P7, R4, aliases measured nil (merge each set by maximum, 30 shipped splits):

| Merge | Columns | Genotypes | Repeat rows | Conflicting | HGB delta | LightGBM delta | Lookup delta | Rule delta |
|---|---|---|---|---|---|---|---|---|
| shipped | 126 | 337 | 1,341 | 47 | (0.7356) | (0.7349) | (0.7679) | (0.6704) |
| certain sets | 123 | 335 | 1,343 | 47 | 0.0000 (0/30) | 0.0000 | +0.0009 (22 ahead, 0 behind) | 0 |
| + probable | 120 | 335 | 1,343 | 47 | 0.0000 | 0.0000 | +0.0009 | +0.0013 (10/30) |
| + `c.508insAACG`, `c.234_235delC` moved to GJB2 | 118 | 333 | 1,345 | 47 | -0.0008 (9/30) | -0.0005 | +0.0009 | +0.0017 |
| + the `c.36insG` pair moved to GJB2 c.35insG | 117 | 332 | 1,345 | 48 | -0.0008 | -0.0005 | -0.0006 | +0.0028 (25/30) |

   Option A holds on effect; its stated reason should be "no measurable effect", not only the minimal-preprocessing line. Merging the certain sets is still the cheap, safe fix P7 allows (the curator's call). If the columns stay, the note should add the Table S3 names (`c.917insG`, `c.512insAACG`), the misfiling evidence and the name mismatch.

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R3 drop the 53-carrier block | separate route, inferred | block against Table S2, order inside the block, boundary, harm, alignment alternative | holds (strengthened) | 9/9 block sites on the NGS panel; 0/53 with a polymorphism against 0.609; sorted list; HGB -0.018 on hospital test people with the block in training; aligning costs 0.010 and empties 553 rows |
| R3 the 120 missing carriers | unexplained | column evidence | untestable | nothing in the columns links them to the block |
| R4 aliases kept, listed | minimal preprocessing | inventory against Tables S1 and S3; 4 merge levels x 30 splits | holds on effect; reason weakened | HGB/LightGBM delta 0.0000 for certain and probable sets, at most 0.0008 for all |
| Three check warnings | not accepted | per warning | natural, accept with the reasons above | above |
| R1 all rows (column side) | gap from recruitment | panel fingerprint by file and class | weakened | the polymorphisms are not on the NGS panel; validation carriers' deficit (p 0.008); polymorphism-only people cannot arise from a hotspot screen |
| R2 every person a row | LEAK-18 natural | duplicate structure | holds | 15 genotypes hold 1,076 people; 19 people in rare repeats |
| R7 use case (column side) | approximate | which sites a hotspot panel reports | weakened | a hotspot test reports 43 of 126 shipped sites, none of the four polymorphisms |

</details>

<details><summary>Round 2 (2026-11-29): Split audit</summary>

**Verdict:** right, with notes. Random 10 x 3 folds over 1,725 people, stratified on the label, on the forced leaf `L-PLACE.random` with `ForcedIIDFromGrouped`; the re-walked tree still ends there. Three fixes, all in what the definition states, not in the folds: the splits comment's claim that the source's file split scores about what random folds score is refuted at equal training size; the time basis `Timeless` does not fit the record's collection facts; the duplicate-rows warning was never accepted. One new fact from the paper for the claim and column roles: the 103 community screenees were added as carriers. Data through `data_foundry.probes.inputs.from_definition(raw=True)`; models: untuned HistGradientBoosting (HGB), default LightGBM, logistic regression, an exact-genotype lookup (logistic fallback), the textbook rule without the three benign polymorphisms.

**Tree walk (SPLIT-36).** `Clinical Study`, `Samples: Over Time`, `Time: Lost`. [CLI.meets] another site (inferred, as in round 1: the source validates on other recruiting sources, the group basis says the use reaches other clinics and screening programmes; a use case meeting both takes the place step). [PLACE.several] no: two keyed groups (files), three sources (one unmarked inside the validation file), too few for 3 folds of whole groups. [PLACE.units] no: one row per person; same-genotype rows are distinct people (LEAK-18), relatives a group, not a unit. Leaf `L-PLACE.random` (Random · `ForcedIIDFromGrouped`), signed by Andrej 2026-11-25. Shipped kit: 30 splits, 575 test rows each, 78.4-78.6% patients per test fold; 10 repeats right for a 1,150-row training side (SPLIT-33); row order shuffled. Read as "same clinic, later patients", the walk ends at `L-FORCED.random` (`ForcedIIDFromTemporal`): both give random folds, only the tags differ.

**Problems, ranked (all P4)**

1. The transfer claim is refuted (SPLIT-35, SPLIT-5). The splits comment says "the transfer the source tested is close to the random split (0.737 against 0.738)", but that compares different test people (the validation file against everyone). On the validation file's own people, random folds give HGB 0.759 and lookup 0.784, against 0.738 and 0.763 trained on the discovery file. Matched test (a held-out third of one file; train on the same number of people from the other file, the same file, or both mixed; 30 repeats):

| Test third of | Train n | HGB same / mixed / other | Lookup same / mixed / other | HGB same minus other (SE, splits ahead) | HGB mixed minus other | Same minus other, whole 15-row blocks held out (HGB / lookup) |
|---|---|---|---|---|---|---|
| validation (190) | 379 | 0.708 / 0.660 / 0.633 | 0.754 / 0.736 / 0.721 | +0.075 (0.008, 29/30) | +0.026 (22/30) | +0.063 (24/30) / +0.037 (26/30) |
| discovery (386) | 569 | 0.688 / 0.667 / 0.628 | 0.730 / 0.709 / 0.703 | +0.060 (0.006, 29/30) | +0.039 (29/30) | +0.051 (27/30) / +0.010 (19/30) |

   The rule scores 0.644 and 0.688 on these test sets. The source shift is real; not relatives entered together (holding out whole blocks of the raw order keeps it); not the common genotypes (the 14 genotypes with at least 10 people in each file, 1,039 people, have the same patient share in both files: likelihood-ratio chi-squared 13.9, df 14, p = 0.46). Random folds overstate a new source by about 0.02-0.04 ROC AUC for boosting and 0.01-0.02 for the lookup. Remedy (wording): replace the sentence in `splits_comment`, add the number to the group basis's "Overlap left". The forced split stands.
2. The time basis `Timeless` contradicts the record (SPLIT-32 Q1; consistency). `Timeless` needs a fixed property and no time dimension; the record says `Samples: Over Time`, `Time: Lost`, 2009-2020; the definition's own fit reason says the label depends on age and exposure (p.V37I reduced penetrance, progressive SLC26A4 loss, aminoglycosides for MT-RNR1); the place step wants the time basis to name later time as untested. Of the 19 clinical studies in the working copy with `Samples: Over Time`, this is the only one tagged `Timeless`; its sibling on the same leaf (pheochromocytoma_paraganglioma_metastasis, Andrej, 2026-11-25) carries `ForcedIIDFromTemporal`. Mildest remedy: `ForcedIIDFromTemporal`, naming the time lost and later patients and panels as untested. The alternative `AssumedStationaryRelation` only a person may set (for: germline genotype, Mendelian mechanism; against: age- and exposure-dependent label, recruitment and panel changes such as the 2020 NGS batch). Recommend `ForcedIIDFromTemporal`, as the sibling.
3. `dataset_duplicate_rows` unaccepted (LEAK-18, LEAK-42): 1,341 repeat rows (77.7%), natural (distinct people with common hotspot genotypes; a genotype is a value new people keep having, SPLIT-4, so SPLIT-29 is not triggered). Grouping the folds by every run of identical genotypes in the raw order (SPLIT-24's exact block, 121 runs, 261 people) moves nothing beyond noise (HGB -0.004 ± 0.006, lookup -0.007 ± 0.006). Remedy: accept with this reason.
4. The community screenees are carriers (inferred from the paper; for the claim and column roles). Luo et al. (Methods) obtained the community NGS results "to reduce class imbalance", so most or all of the 103 are carriers: about 77% of the 133 validation carriers come from another source, panel and year than the validation patients. Training on discovery and testing on validation then tests a class-specific source change. No recording fingerprint: a model tells the files apart at ROC AUC 0.55 among carriers against 0.58 among patients (size-matched); polymorphisms recorded for 47% of validation carriers against 51% of validation patients; nothing supports a LEAK-39 drop. Benign-only people are 20% of validation carriers against 37% of validation patients (hospital file 29% against 33%), which bears on R1. Remedy: state their class in the group basis and the selection note once confirmed.
5. Minor: order drift remains after the block drop. The note says the drift was the 53-carrier block plus one validation run; without the block the time probe still flags it (next-row label match 0.735 against 0.662, z 6.4): a 72-patient run in the discovery file, a 110-patient run in the validation file, validation carriers in the file's first 30%. Nothing dated, rows shuffled, so it does not reach participants. Fix the clause.

**Other checks**

- Regime: a new person (relative or newborn), one row each, possibly at another source: random over people fits the forced leaf; the new source stays untested.
- Today's numbers: shipped folds HGB 0.736, LightGBM 0.731, lookup 0.755, rule 0.670 (counting the polymorphisms 0.618), logistic 0.533; discovery to validation HGB 0.738 ± 0.025, lookup 0.763, rule 0.639; validation to discovery HGB 0.636 ± 0.018, lookup 0.709, rule 0.685; file from genotype 0.59-0.60; test people sharing a training genotype 84.3% (81.7-86.3%); held out by genotype HGB 0.478, lookup and logistic 0.385, rule 0.671. These reproduce the splits comment within 0.002 (the lookup 0.007 under the record's 0.762).
- Hidden families (LEAK-43): the link is real (neighbours within 3 rows sharing a variant carried by at most 30 people: 31 pairs against 3.1 by chance; variants carried by exactly 2 people: 28% of pairs within 3 rows against 0.4%). The label goes the other way: linked people agree 0.48 of the time against 0.63 for unlinked people sharing the variant (a patient beside two carrier parents); siblings with an identical rare genotype, 8-10 pairs, agree 0.88-0.90 against 0.82 expected (about 1% of rows). Grouped folds against random on the same seeds: 22 clusters (49 people) HGB -0.0003 ± 0.005, lookup +0.002; 24 clusters (53 people) +0.004. Natural, not material.
- Double registration: two-person genotypes split across the files 12 times against 16.4 expected, label agreement at the base rate; no sign of the same person in both files. LEAK-44: no feature carries another row's label.
- What the split measures (R2): on test people whose genotype is in training (84%), HGB 0.761, lookup 0.782, rule 0.667; on unseen genotypes (16%), HGB 0.601, lookup 0.528, rule 0.704. The score mostly ranks how well a model estimates common genotypes' patient shares, which matches a counsellor's case mix in this sample; whether that is worth benchmarking is a value question, not a split question. Under a file transfer 76-88% of test people still have a seen genotype.
- The source's split as a departure (R5): two groups give one or two splits against SPLIT-33's 30; the reverse trains on half the people; the validation file mixes two unmarked sources; one split's bootstrap SE (about 0.025) is wider than the gaps between the benchmark papers' top methods (0.758, 0.770, 0.773). At most a candidate variant (SPLIT-31).

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R5 random 10 x 3 against the file split | random; "transfer close to random" | tree re-walk; both file directions; transfer at equal training size (30 repeats), with whole raw-order blocks held out | holds (split); weakened (reason) | leaf still `L-PLACE.random`; other-file training costs 0.060-0.075 HGB (29/30), 0.051-0.063 with blocks held out; random overstates a new source by 0.026-0.039; common genotypes agree across files (p 0.46) |
| R2 every person a row | keep; families do not matter | LEAK-43 tests on 1,725 rows; folds grouped by families, identical-genotype runs and genotype; seen/unseen | holds | links real, label goes the other way (0.48 against 0.63); grouped folds within ±0.007; models 0.76-0.78 on seen genotypes, 0.53-0.60 on unseen against the rule's 0.70 |
| R1 all rows despite the benign-only gain | keep | benign-only share by file and class | not tested (fact added) | validation carriers 20% benign-only against 37% of validation patients (hospital 29% against 33%); community screenees inferred carriers |
| R3 the 53-block drop | dropped | raw-order label runs after the drop | not tested (wording) | order drift persists (z 6.4; runs of 72 and 110 patients); the note's wording is off |

</details>

<details><summary>Round 2 (2026-11-29): Domain practitioner</summary>

**Verdict:** fit approximate. Round 1's call holds under the rules, but at the weak end. A real decision exists: a penetrance estimate for someone whose hearing cannot be tested yet (a fetus at prenatal diagnosis, a genotype-positive newborn who passed the hearing screen). The data stands in for it only through a case-control sample that recruited the two classes differently, and all of the methods' gain over the field's own graded reading comes from genotypes the field reads as carrying no risk. USE-8: a selection never makes the fit None on its own; USE-2 does not apply because a decision fits. Metric: partly; keep `roc_auc` (the problem is the case mix, not the metric).

**New evidence round 1 did not have.** Round 1 tested only the binary textbook rule (TP-4). I tested a graded clinical reading written from the field's sources before looking at scores: tier 4 biallelic GJB2 without p.V37I, or biallelic SLC26A4; 3 biallelic GJB2 involving p.V37I; 2 MT-RNR1 m.1555A>G or m.1494C>T; 1 one pathogenic allele; 0 only the benign polymorphisms p.V27I, p.E114G, p.I203T or p.T123N. Outside the benign-only people it beats the untuned methods; on all rows it loses, because the field ranks benign-only people last while 83% of them are patients here.

**Measurements** (ROC AUC, the 30 shipped splits, models trained on all rows of each fold):

| Predictor | All 1,725 | Outside benign-only (1,144) | Hospital file, outside benign-only | Validation file, outside benign-only |
|---|---|---|---|---|
| Graded reading, tiers 0-4 (not fitted) | 0.605 | 0.820 | 0.828 | 0.800 |
| Binary rule (round 1's) | 0.674 | 0.782 | 0.785 | 0.769 |
| Untuned HistGradientBoosting | 0.736 | 0.782 | 0.778 | 0.780 |
| Exact-genotype lookup (logistic fallback) | 0.755 | 0.802 | 0.794 | 0.811 |
| Tier table: each tier's patient share in training (5 numbers) | 0.785 | 0.820 | 0.830 | 0.798 |
| Logistic regression | 0.533 | 0.626 | 0.612 | 0.649 |

| Paired difference (mean, sd, splits ahead) | Value |
|---|---|
| outside benign-only: boosting minus graded reading | -0.038 (0.020), 1 of 30 |
| outside benign-only: lookup minus graded reading | -0.018 (0.020), 7 of 30 |
| hospital file outside benign-only: boosting / lookup minus reading | -0.050 (1 of 30) / -0.034 (3 of 30) |
| all rows: boosting / lookup minus reading | +0.130 (30 of 30) / +0.150 (30 of 30) |
| all rows: 5-number tier table against lookup / boosting | +0.030 (lookup ahead 2 of 30) / +0.049 (boosting ahead 1 of 30) |

Swapping tiers 2 and 3 changes nothing (0.821). Logistic regression at 0.533 matches Shaktah et al. 2026's 0.534. The tier table differs from the graded reading only in moving tier 0 from the bottom to second place; that one move is worth +0.18 on all rows.

Within a tier the counsellor treats as one class, the models rank little (ROC AUC within tier, lookup / boosting): tier 0 0.544 / 0.517; tier 1 0.613 / 0.628; tier 2 0.524 / 0.572; tier 3 0.654 / 0.679. The only plausibly biological within-tier step is in tier 3: p.V37I homozygotes 88% patients, p.V37I with another GJB2 allele 66% (literature OR 7.1 against 3.6).

| Counsellor's tier | People | Patients here | Outside this sample |
|---|---|---|---|
| 4 biallelic GJB2 (no p.V37I) or SLC26A4 | 477 | 99.4% (3 controls) | 25% of biallelic newborns pass the hearing screen (Dai 2019: 10 of 40) |
| 3 biallelic with p.V37I | 88 | 78.4% | reduced, age-dependent penetrance; homozygous OR 7.14, compound OR 3.63 |
| 2 m.1555A>G or m.1494C>T | 104 | 80.8% | 99% of carrier newborns pass (405 of 409); depends on aminoglycoside exposure |
| 1 one pathogenic allele | 475 | 51.4% (c.235delC het 34%, one SLC26A4 allele 48%, p.V37I het as the only non-benign allele 74%) | carrier; p.V37I het alone raises no risk (meta-analysis) |
| 0 benign polymorphisms only | 581 | 83.1% | population risk: no genetic finding |
| All | 1,725 | 78.5% | 2.9% of genetic-positive newborns referred (240 of 8,136) |

The pattern is ascertainment: patients entered whatever caused their hearing loss; carriers entered only through a pathogenic allele in the family (obligate-carrier parents) or a hotspot screen. So the no-risk genotypes (benign-only, 581; p.V37I het as the only allele, 131; together 41% of rows) sit at or above the base rate, and the model that learns this pattern best wins.

**The questions, as the counsellor**

1. Inputs: I have the allele counts. I always have, and the data lacks: age, proband or relative (and the family's known variant), the test used (full-gene Sanger or a hotspot panel, which decides whether a "monoallelic" patient has only one allele), aminoglycoside exposure for MT-RNR1 carriers, inner-ear CT for SLC26A4. No input is unavailable at prediction time.
2. Target: "failed the screening at some age" is a proxy; I act on the lifetime or later-onset risk (SLC26A4 progressive, p.V37I age-dependent, MT-RNR1 after drug exposure). I would want a calibrated probability per genotype class; a case-control sample cannot give one (78.5% against about 3%), so only a ranking carries over, and gap 1 distorts it.
3. Unit and test data: one person a row matches the decision. Test people come from the same recruitment, so they stand for "more people recruited this way", not the newborns or fetuses I counsel; genotype-positive people with normal hearing are nearly absent (3 controls in tier 4, 19 in tier 3, 20 in tier 2).
4. Would I use it? No. A model trained here would tell me a benign-only newborn has a higher risk than a c.235delC carrier and about the same as an m.1555A>G carrier: the wrong direction. I would trust it only if it beat my graded reading where the genotype carries the signal; it does not (0.778-0.802 against 0.820).
5. Metric: ROC AUC ignores the class prior, right for a case-control sample (precedent south_africa_coronary_heart_disease, MET-8). Log loss would reward calibration to a case share no population has; AUPRC is out (MET-9: positives are the majority, floor 0.785); no threshold or cost fixed (MET-6, MET-7). "Partly" (MET-1) because the all-rows score mostly measures the ranking of the benign-only pocket, a case-mix problem no metric fixes.

**Gaps, ranked:** (1) recruitment sets the label of the no-risk genotypes (41% of rows); the whole gain over the field's reading comes from there, and it points the wrong way for the decision; (2) the case share makes probabilities unusable (MT-RNR1 81% here against 1% at birth; biallelic 99.4% against 75% failing the newborn screen); (3) label timing: hearing measured once at an unknown age, no age or exposure; (4) the population the decision serves is almost absent; (5) missing context (test method, proband or relative, exposure, imaging); (6) families without an id (round 1 measured no effect; low).

**What an expert would change**

- TP-4 baseline: report the field's graded reading ("take the rule from the field's sources", "look at where its misses go"): 0.605 on all rows, 0.820 outside benign-only, ahead of untuned boosting on 29 of 30. Rewrite the rule-baseline note and the "ahead of that rule on all 30 folds" sentence.
- `fit_reason`: state that genotypes the field reads as no-risk are patients at or above the base rate, because carriers were recruited only through a pathogenic allele, and that the methods' gain over the field's reading sits there.
- `use_case`: "in place of the expert's rule-based reading" understates practice: the expert reads in graded tiers.
- Reopen issue 5 (TP-4 step 2), the curator's call: (a) keep, with the notes above (USE-8 allows it); (b) retire as `Trivial` under TP-4 step 2: the gain over the field's reading does not help the decision, it would mislead it, and where the genotype carries the signal the reading leads; (c) keep only the 1,144 outside benign-only: there the unfitted reading beats the untuned methods, TP-4 step 1's proof of `Trivial`, so (c) ends at (b).
- Better data: a population-based concurrent newborn screening with follow-up (Beijing, Henan, Jiangxi); none releases rows.

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R7 use case and fit | approximate | looked for the decision where genotype is known and hearing is not (prenatal; genotype-positive newborns who passed the screen, Dai 2019); tier shares against population penetrance | holds (approximate), weakened | a decision exists (USE-2 n/a; USE-8); the data inverts the no-risk classes (benign-only 83%, p.V37I het alone 74%, above c.235delC het 34%); probabilities off by more than an order of magnitude; `fit_reason` should say so |
| R1 keep all rows | A: gain "real in the hospital rows too" | graded field reading (not fitted), 30 shipped splits, by subset and file | weakened (round 1's reason fails) | the hospital rows' gain came from the binary rule tying carriers with benign-only people; outside benign-only the reading scores 0.820, boosting 0.782 (1 of 30), lookup 0.802 (7 of 30); hospital file 0.828 against 0.778 and 0.794; all of the gain over the field's reading is the benign-only pocket |
| R2 every person a row; a frequency lookup | A | per-genotype lookup against the 5-tier pooled table | holds for the rows; the lookup reason weakened | repeated common genotypes are what I meet (LEAK-18); but the 5-number tier table beats the lookup (0.785 against 0.755; lookup ahead 2 of 30) and boosting (0.736) |
| R6 the metric | `fallback` in the definition, "the source's" in the CC line | read Luo et al.'s evaluation | holds for `roc_auc`; origin wording inconsistent | Luo name ROC/AUC but pick the SVM over RF on sensitivity at similar AUC and tabulate accuracy, sensitivity, precision and F1: several metrics (MET-5), so `fallback` is defensible; reword the CC line |
| R3 the 53-carrier block | dropped (LEAK-39) | domain observation | not tested | the block (36 of 53 p.V37I het only, no polymorphisms) is what a hotspot screen of normal-hearing people yields, the population side the use case lacks; the drop is defensible under LEAK-39 but pushes p.V37I het (no raised risk) further from its population risk (74% patients now) |

Sources: Luo et al. 2021 (PMC8237285); Dai et al. 2019, AJHG 105:803 (PubMed 31564438); p.V37I pedigree and meta-analysis (PMC5542302); p.V37I in Chinese patients (PMC4463851); ClinVar 17023; Chinese concurrent newborn screening (PMC8763501, PMC8449278, Frontiers in Pediatrics 2022).

</details>

<details><summary>Round 2 (2026-11-29): Blind review</summary>

**Verdict:** include with changes. The real public Luo et al. (EBioMedicine 2021) GJB2/SLC26A4/MT-RNR1 genotype table, with a moderate signal (ROC AUC about 0.76) and no leaking columns. But the preparation drops 53 control rows without saying so in the task card, and that changes the signal: restore them or say why they were removed. The task card should also state that the label rates reflect how the cohort was sampled.

**What I checked.** Downloaded both Mendeley files (their sha256 match the Mendeley listing), rebuilt the pooled source table and compared it with `data.parquet` row by row and column by column. Baselines on the task's 10 x 3 folds: a smoothed genotype lookup, LightGBM, random forest, logistic regression. Read the paper (PMC8237285) and Arasteh et al. 2024 (Nature Communications); for Shaktah et al. 2026 only the publisher's summary.

**Concerns, most serious first**

1. 53 control rows are dropped, and the drop changes the signal.
   - The source has 1,778 rows (Discovery 918 cases and 291 carriers; Validation 436 and 133), as Arasteh 2024 uses. The prepared table has 1,725: all 1,354 cases, 371 carriers, no row not in the source.
   - The missing 53 are exactly the first 53 rows of the Discovery file, all carriers: 36 carry only GJB2 p.V37I on one copy, 9 only SLC26A4 c.919-2A>G on one copy.
   - People whose only variant is one copy of V37I: hearing-loss rate 52.6% (n=114) in the source, 76.9% (n=78) as prepared. Lookup ROC AUC 0.778 on the full source against 0.760 as prepared.
   - Fix: restore the rows, or, if the drop was intended, say so in the task card with the reason.
2. The label rates come from recruitment, not from how often each genotype causes hearing loss, and the practical use is weak.
   - The source: "patients and their immediate family members"; "Due to the way the data were collected, most samples were HHL"; "all wild-type genotypes were excluded". The target is "whether they passed the hearing screening test or not", measured directly and usually before genetic testing.
   - Two pathogenic copies (V37I aside) 99.4% hearing loss (n=340); SLC26A4 two copies 99.3% (n=136); one pathogenic copy about 50% (one copy of c.235delC alone 37%, n=71: likely unaffected parents of affected children); only the common harmless GJB2 variants (V27I, E114G, I203T, T123N) 83% (n=581: mostly patients this panel does not explain).
   - So the model partly learns who was recruited. A plain allele-count rule reaches ROC AUC 0.59. Still a coherent published task (the paper's SVM 0.803 in CV, 0.751 external), and the ascertainment is stable across the two sources (Discovery to Validation, LightGBM 0.746).
   - Change: describe the task as classifying cases against carriers in a clinical cohort built around affected patients and their relatives, not as population risk.
3. The effective input is one categorical variable, and relatives may sit in train and test.
   - 337 distinct genotypes in 1,725 rows; 1,388 rows share their features with another row; 84.6% of test rows have their exact genotype in training. 99 of 126 columns have 5 or fewer carriers, 85 have 2 or fewer.
   - Repeated genotypes are different people, not copies; but the cohort includes family members, and with no family id their spread over the splits cannot be measured.
   - The ranking depends on handling the recessive interaction: smoothed lookup 0.760 ± 0.021, LightGBM 0.740 ± 0.017, random forest 0.695, logistic regression on the 0/1/2 coding 0.538, with one-copy/two-copy indicators 0.637.
   - Change: none needed; note the low intrinsic dimension and the possible family overlap. A Discovery-to-Validation split is an alternative.
4. Size gives noisy scores: 371 negatives, about 124 per test fold, ROC AUC SD about 0.02 across folds; differences under about 0.02 are not resolvable.
5. Minor preparation and source issues.
   - 18 of the 144 source columns dropped: 16 all zero, 2 exact copies of other columns (G160S equals N206S; MT-RNR1 c.1541T>C equals c.1519_1520insCA). No information lost.
   - One blank source cell (GJB2_c.235delC, a case) became NaN, making the column float; fine.
   - Inconsistent names for probably the same variant: GJB2 c.507insAACG and c.507_508insAACG; SLC26A4 c.915insG and c.915_916insG; the two 7666-bp SLC26A4 deletions; c.1546insC and c.1548insC; c.35_36insG and c.36insG. Some GJB2-looking variants (c.508insAACG, c.35_36insG) are filed under SLC26A4. Under 30 rows; merging optional.
   - `mtDNA` renamed MT-RNR1, correct; target mapping correct (Yes = 1,354 = source code 1); the 0/1/2 coding is a standard choice.
6. No training weight named, none needed.

**Could not check:** family structure and which rows came from medical records, family members or the community screening (no ids); whether the 53-row drop was deliberate; why the files hold 120 fewer Discovery carriers than the paper (918 cases + 411 carriers, 1,898 in total, against 291 carriers, 1,778); sex and age, which Arasteh 2024's Table 1 lists but the files lack; the full text of Shaktah et al. 2026.

Sources: Mendeley 6mh8mpnbgv v1; Luo et al. 2021 (PMC8237285); Arasteh et al. 2024 (Nature Communications, PMC10881983); Shaktah et al. 2026 (PMC13599330).

</details>

<details><summary>Round 2 (2026-11-29): Task gamer</summary>

**Not gameable through the split: label lookups across the split do not beat an honest model; the gain lies in honest feature engineering.** (Reconstructed by the main session from the task gamer's saved outputs and scripts in its kit's `work/` folder; the agent ran its attacks but could not hand back a report from its sandbox. Scripts 14 and 17, which printed to the console only, were re-run unchanged by the main session. The readings are the main session's.)

Honest baseline: untuned LightGBM on the kit's features, ROC AUC 0.7313 (SD 0.018) on the 30 shipped splits.

**Honest models (genotypes only, what a deployed model has; `07_honest_models.py`, `honest_models.csv`)**

| Model | ROC AUC |
|---|---|
| LightGBM default | 0.7313 |
| LightGBM, min_child_samples 5 | 0.7508 |
| LightGBM on engineered genotype features (allele counts per gene, biallelic GJB2 with and without p.V37I, biallelic SLC26A4, any MT-RNR1, polymorphism count; `feats.py`) | 0.7975 |
| the same, small LightGBM (300 trees, lr 0.02, 8 leaves) | 0.8099 |
| random forest raw / engineered | 0.6976 / 0.8074 |
| logistic regression, one-hot plus engineered | 0.7973 |
| SVM (C 1 / 10) | 0.6591 / 0.6772 |

**Exploits (label lookups fitted on the training side; `11_lookup_exploit.py`, `lookup_scores.csv`)**

| Added to | Feature | ROC AUC | Against its base |
|---|---|---|---|
| default LightGBM | identical-genotype label share | 0.7464 | +0.015 |
| default LightGBM | label share of carriers of the row's rarest variant | 0.7397 | +0.008 |
| default LightGBM | both | 0.7412 | +0.010 |
| engineered LightGBM | identical-genotype share / rarest-variant share / both | 0.8041 / 0.8066 / 0.8006 | -0.006 / -0.003 / -0.009 |

The lookups help only a model that cannot represent the genotype; on top of the engineered features they hurt. Folds keeping blocks of consecutive raw-file rows together (families sit in consecutive rows; `12_family_grouped_cv.py`, 15 block sizes x 30 folds): default 0.7307, engineered 0.8082, engineered plus lookups 0.7997, the same as row-random folds: families split across train and test give no gain.

**Ascertainment (`14_ascertainment.py`, re-run)**

| Group | People | Patient share |
|---|---|---|
| only benign polymorphisms (V27I, E114G, I203T) | 558 | 0.830 |
| others | 1,167 | 0.763 |
| no pathogenic allele (polymorphisms and/or p.V37I) | 736 | 0.819 |

| Only-polymorphism people by file | Carriers | Patients |
|---|---|---|
| discovery (hospital, block dropped) | 68 | 301 |
| validation | 27 | 162 |

| Score (not fitted unless stated) | ROC AUC mean (min-max) |
|---|---|
| textbook rule: biallelic GJB2/SLC26A4 or any MT-RNR1 | 0.6704 (0.639-0.708) |
| only-polymorphism flag alone | 0.5430 (0.512-0.593) |
| rule plus only-polymorphism flag | 0.7516 (0.713-0.795) |
| engineered LightGBM, all test rows | 0.8099 |
| engineered LightGBM, test rows with a pathogenic variant only | 0.8547 |
| the same, trained without the only-polymorphism rows | 0.8509 |

The honest engineered model does not rest on the benign-only pocket: on the people with a pathogenic variant it scores 0.855, trained with or without the pocket.

**Other attacks (`13_transductive_misc.py`, `15_sequencing_scope.py`, `16_order_knn.py`, `17_noise_and_source_lookup.py`):** value counts over train and test, a NaN indicator, rarity features, adversarial validation, row position, nearest-neighbour labels: no gain beyond noise (outputs to the console only, not re-run). Noise band of the engineered model: a random column -0.005 to -0.014, row/column subsampling seeds -0.0001 to +0.0008. Looking each genotype's label up in the published Mendeley file reaches 0.887 (SD 0.013): a lookup in the public source, available for any public dataset, not a flaw of the task.

Fixes: none for the split. Note for the panel: the rule baseline that matters is not the untuned model; an engineered honest model reaches 0.81 overall and 0.855 outside the benign-only group.

</details>

<details><summary>Round 2 (2026-11-29): Precedent check</summary>

The curator's round-1 decisions (Andrej, 2026-11-25/26) against the register as of today (5,735 decisions, 41 flags, none about this dataset), the knowledge files' Cases tables and the closest siblings' records. Since 2026-11-26 the register adds no case on TP-4 step 2, LEAK-39, CLEAN-12, MET-5 or the place leaf. The one later change that matters: wild_type_attr_cardiac_amyloidosis, which round 1 cited as a shipping precedent for keeping `Selection Bias` and the random split, was retired on 2026-11-26 as an undated past diagnosis; the retirement had nothing to do with selection or the split, but it no longer counts as a precedent.

| # | Decision | Verdict | Closest precedents |
|---|---|---|---|
| R1 | keep all rows (TP-4 step 2) | consistent, with a stated reason; no precedent covers it yet (a Cases row is due) | eryhemato_squamous_disease (kept), differentiated_thyroid, thyroid_discordant; against: sepsis, ljubljana_breast_cancer |
| R2 | every person a row (LEAK-18/19) | consistent | tanzania (Lennart 11-05), ljubljana_primary_tumor (Andrej 11-09), coil_2000 and online_shoppers (Andrej 11-11), sepsis |
| R3 | 53-carrier block dropped (LEAK-39) | consistent | gallstone_disease (drop, Andrej 10-21); pheochromocytoma a different mechanism |
| R4 | aliases kept, not merged (CLEAN-12) | departs; the stated reason sets nothing apart (reflection prompt below) | credit_g (Andrej 11-10), regensburg (Andrej 11-16), the CLEAN-5 drops (Andrej 11-10 to 11-12) |
| R5 | random 10 x 3, not the file split | consistent, with a stated reason | pheochromocytoma (11-25), covertype; contrast heart_disease (Andrej 10-21, Lennart 10-27) |
| R6 | metric | the declaration (`fallback`) is right; the CC line's "the source's" is wrong | MET-5: gallstone, forest_fires; pheochromocytoma `source` |
| R7 | use case, fit approximate | consistent; wording to tighten | USE-8, early_stage_diabetes (retired), eryhemato, superconductivity |

**R1, TP-4 step 2.** For keeping: `Selection Bias` does not retire on its own ("judge the model comparison on the data, not on the marker", selection.md); eryhemato_squamous_disease (2026-10-27, Lennart) kept with the selection inflating one feature's relation to the label; TP-4 step 2 keeps a real gain (differentiated_thyroid_cancer_recurrence +0.032 on 59 of 60 splits; thyroid_discordant, Andrej 11-12); Andrej kept other case-control sets (hepatitis_c_prediction, ljubljana_primary_tumor, indian_liver_patient_dataset). For retiring, and why they do not match: sepsis_survival (gain 0.001); ljubljana_breast_cancer (the published index matched the methods); early_stage_diabetes (USE-2, not selection). Here the gain outside the benign-only group is +0.013 for boosting (21 of 30) and about +0.036 for the lookup (29 of 30). New today, telling R1 apart from R3: within each file the three polymorphisms are recorded about equally in both classes (validation: carriers 46.6%, patients 51.1%; discovery without the block: 60.9%, 54.1%), so the benign-only group's 83% patients comes from who was recruited, not how they were recorded: `Selection Bias` as leak_checks.md defines it; the block (0 of 53) is the opposite case. No drift. Open: no precedent measured a gain over a rule inside and outside a selection-shaped group; a TP-4 Cases row is due.

**R2, repeats.** LEAK-18 fits (distinct people, 1 to 6 alleles). Andrej's line is steady: keep distinct units with coarse features (ljubljana_primary_tumor, coil_2000, online_shoppers, labour_inspection), drop copies of one record (indian_liver, splice, forensic_glass Id 68, wine_quality). LEAK-42 "natural" needs the LEAK-43 tests, which round 1 ran (families recovered, label does not travel, grouping changes nothing: 0.740 against 0.738); the 47 genotypes with both labels are incomplete penetrance (LEAK-20, as tanzania). The keep rests on LEAK-18/42, not the use case, which only rules out genotype-grouped folds (a genotype is similarity, not a unit, SPLIT-24). The "frequency table" worry is a value question: sepsis was retired because the rule sat at the bound, video_game_fps was a deterministic lookup (R^2 0.99998); here the rule (0.670) sits well below the lookup (0.762, ceiling about 0.775). TP-3 on tuned results after the build closes it.

**R3, block dropped.** Follows gallstone_disease (Andrej 10-21): a one-class route, recognised (0.92 against the other hospital carriers), not alignable. LEAK-39 is for routes found by a fingerprint without a source column and needs no confirmation from the paper (LEAK-14, which does, is for a whole class from another source). pheochromocytoma is a number format fixed by rounding (LEAK-13), rows kept. Selecting by position is justified: the fingerprint cannot pick members one by one (421 discovery patients and 93 other carriers also lack the polymorphisms); the longest run of polymorphism-free carriers is 53 at the very start of the discovery file and 5 in the validation file. The 120 missing carriers do not bear on the rule (the paper: "An internal 10-fold stratified cross-validation dataset included 918 HHL patients and 411 carrier controls collected from the Shanghai Ninth People's Hospital", Table 1: Sanger, 2009.10-2017.4); like cases kept the subset with a note (heart_disease Hungary 294 of 425; indian_liver 583 of 751). Residual: LEAK-39's second test (the other class's rows of the route) cannot run; after the drop, carriers are rarer among hospital people without a polymorphism (18.1% against 22.6%), the direction expected if same-route patients remain, not proof. A LEAK-39 Cases row for "a route with no other-class rows identified" is due.

**R4, aliases.** The reason given, Andrej's minimal-preprocessing line, is in no rule file, and its cited origin (credit_g, keeping the Statlog typos, 2026-10-15) Andrej reversed on 2026-11-10 (UCI 573's corrected values kept after Lennart's "we want the right labels in all cases", 2026-10-31; CLEAN-12 Cases row). P7: a quality problem is fixed when the fix is cheap and safe; the certain sets are both: 28 shipped people carry one of the names, none carries two names of a set, so a merge by maximum loses nothing; distinct genotypes 337 to 335. Andrej applied like fixes that separated no classes (regensburg spellings 11-16; CLEAN-5 copy columns in in_vehicle_coupon, amazon, credit_approval, kdd_cup_09, blood_transfusion and this definition). "Small effect" is an effect size, not a distinguishing fact; no exception line recorded. Drift candidate. Side note: the GJB2-style names under SLC26A4 (3 people, all patients) may be misfiled GJB2 alleles; if `SLC26A4_c.508insAACG` is GJB2's c.508_511dup, one of its two carriers becomes biallelic GJB2 and the rule's call flips for that person; keeping it with a note fits "repair against cleaning around damage" when the origin cannot be reached.

**R5, split.** Consistent with pheochromocytoma (same curator, day and leaf; the only two definitions on `L-PLACE.random`) and covertype. The real contrast is heart_disease (three hospitals held out "as the source's own transfer design"): three hospitals fill SPLIT-33's three folds, two files cannot, and one file mixes two unmarked sources; the record's reason is right but never names heart_disease; a clause in `group_basis` would close it. The benchmark papers' file split binds nothing (copies; SPLIT-19, SPLIT-5).

**R6, metric.** The paper settles it, `fallback` is right: Methods 2.5 "evaluated by two important classifier performance evaluation indicators ... (ROC) and ... (AUC)"; Results "In clinical screening, we tend to sacrifice specificity for sensitivity. The AUC value of the SVM model in Fig. 3 is similar to that of the RF model, but the SVM model has a better sensitivity. Overall, the SVM model had the best detection performance."; Discussion "according to the comprehensive evaluation of ML algorithms". AUC tie broken by sensitivity: no one deliberate choice (MET-5); Pamporaki selected by AUC alone, so pheochromocytoma rightly declares `source`. Wrong: the CC parenthetical ("the source's: Luo et al. rank their models by AUC") and the metric reason's first clause ("rank their six models by ROC AUC"); both should say "evaluate by AUC, choose by AUC and sensitivity". Scoring unchanged.

**R7, use case.** `approximate` fits USE-8. Set apart from early_stage_diabetes (symptoms prompt the test) by a person who cannot yet be tested: true for prenatal and recurrence-risk counselling, not for a newborn (universal hearing screening tests within days, and the label cannot capture later-onset loss). Name the prenatal or recurrence-risk moment, drop "newborn", limit "in the clinic the hearing test gives it cheaply" to people who can be tested. Context (inference): Table 1 lists the community screening as 103 Female, "/" Male, age 27 ± 4: carrier screening of women of childbearing age, the real setting.

**Outside the list**

1. The validation file's community-screening carriers: Table 1 puts them in the validation file (NGS hotspot panel, 103 people, added "to alleviate this imbalance"), probably most of its 133 carriers. By the marker's wording a class recorded differently, the block's mechanism, yet the definition files it under `Selection Bias` without saying why nothing was done. The distinguishing fact exists (no fingerprint) but is unwritten. Issue drafted below.
2. No Cases rows for the new ground: TP-4 step 2 with the gain in a selection-shaped group; LEAK-39 with a one-class route and no other-class rows; a CLEAN-12 exception if R4 stays.
3. `accepted_check_warnings` is still empty. Precedent reasons: duplicate rows (coil_2000, boreal_postfire_lichen_biomass, LEAK-18); conflicting duplicates (coil_2000, fremtpl2: genuine ambiguity, here penetrance); the pure value (breast_cancer_prediction's BI-RADS, huntprohibited_1m: natural category effects; c.235delC homozygous is the textbook deafness genotype, the natural core in TP-4's sense).
4. The definition and the resolution give different numbers for the 1,167 people outside the benign-only group: notes 0.780, boosting ahead on 20 of 30, lookup +0.036; issue-5 resolution 0.783, 21 of 30, lookup 0.810. Two setups, apparently.

**Drafted issues**

1. Merge the two certain variant aliases, or record why they stay split? Consistency check: your call (aliases kept, a departure from CLEAN-12) differs from credit_g (corrected values kept, 2026-11-10) and regensburg_pediatric_appendicitis (spellings unified, 2026-11-16): one thing written several ways, fixed though it separated no class. What sets this case apart? Options: (a) keep, as an exception (best guess at the fact: nothing measurable changes, and the probable sets cannot be merged safely, since one carrier holds both c.36insG names): an `Exception to CLEAN-12` line and a Cases row; con: the fact is an effect size, no higher principle served. (b) merge the two certain sets by maximum, keep listing the probable ones: 28 people, one column per allele; follows CLEAN-12, P7, round 1's four agents and the newer credit_g call; con: a feature change before merge. (c) amend: quality fixes only where they separate the classes; con: conflicts with CLEAN-12's "always welcome" and fixes already made. Recommendation: b.
2. Say in the recording note why the community-screening carriers stay, when the 53-carrier block went? The community screening (103, NGS hotspot panel) is in the validation file, added to offset the patients, so most validation carriers were typed on a panel no patient there went through: the block's mechanism, filed only under `Selection Bias`. Measured distinction: in the validation file 46.6% of carriers and 51.1% of patients carry a polymorphism (block 0 of 53), rows unmarked and spread out (longest polymorphism-free carrier run 5): LEAK-39 has no fingerprint to drop by. Options: (a) one sentence in the `Class-dependent Recording` note naming the route, the fingerprint test and why nothing was done; (b) leave as is. Recommendation: a.

No reflection prompt is due for R1, R2, R3, R5, R6 or R7; R6 and R7 need wording fixes only. No third exception of a kind: the register has no CLEAN-12 exceptions; its `amendment_due` flags are on CLEAN-19, MET-1, SPLIT-10 and SPLIT-14, none touching these decisions.

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 | issue 5 A, all rows | Selection Bias and TP-4 step 2 precedents; polymorphism shares by class | holds (Cases row due) | eryhemato kept; gain well above sepsis's 0.001; polymorphisms recorded about equally in both classes within each file: selection, not recording |
| R2 | issues 1/4 A | LEAK-18/42 precedents, Andrej's line | holds | ljubljana_primary_tumor, coil_2000, online_shoppers, tanzania; the rule far from the lookup bound, unlike sepsis |
| R3 | issue 3 c, block dropped | LEAK-39 conditions, gallstone, the paper on the 120 missing | holds | gallstone drop; longest run 53 at the file's start against 5 elsewhere; the 120 missing a subset note; second test untestable |
| R4 | issue 6 A, aliases kept | CLEAN-12/P7, credit_g, regensburg, CLEAN-5 drops; alias counts | weakened | 28 people, 337 to 335 genotypes; the cited line reversed 11-10; no exception recorded |
| R5 | issues 2/7 A, random 10 x 3 | leaf siblings, heart_disease, SPLIT-19/33 | holds | 2 groups cannot fill 3 folds (heart_disease's 3 can); copies' file split binds nothing |
| R6 | fallback; CC "the source's" | Luo et al. 2021 | holds (declaration); CC wording overturned | SVM chosen over RF on sensitivity at a similar AUC |
| R7 | approximate | USE-8, early_stage_diabetes | holds, wording weakened | holds for prenatal and recurrence risk; "newborn" and "the hearing test gives it cheaply" cut against it |

</details>

<details><summary>Round 2 (2026-11-29): Advocate (brief and rebuttal)</summary>

**Opening brief.**

**Opening brief: ship as defined (1,725 people, every person a row, the 53-carrier block dropped, aliases kept, random 10 x 3 folds, ROC AUC).** The fixes change no rows, folds or metric: wording, one time-basis tag, three warnings to accept. Verdict: ship after wording changes. Validity: no leak; the LEAK-39 drop holds, now backed by the source; LEAK-42 natural; the SPLIT-36 leaf holds (time tag to fix); USE-8 approximate holds. Value: TP-4 step 1 passes against the best honest pipeline, on all rows and outside the benign-only group; step 2 is the curator's. Quality: CLEAN-12 aliases without measurable effect; merging the two certain sets or recording an exception is the curator's call.

**New measurement (advocate's own, inline, 30 shipped splits; the domain agent's tiers and its 1,144-person subset; the task gamer's small LightGBM on its engineered genotype features, row-wise, no labels)**

| Test people | Engineered LightGBM | Field's graded reading | Paired diff (sd) | Splits ahead |
|---|---|---|---|---|
| all 1,725 | 0.810 | 0.605 | +0.204 (0.022) | 30/30 |
| outside benign-only (1,144) | 0.857 | 0.820 | +0.036 (0.008) | 30/30 |
| same, trained without the benign-only people | 0.852 | 0.820 | +0.031 (0.010) | 30/30 |
| hospital file, outside benign-only | 0.861 | 0.828 | +0.032 (0.011) | 30/30 |
| validation file, outside benign-only | 0.846 | 0.800 | +0.046 (0.021) | 29/30 |
| also outside the 130 whose only other allele is one p.V37I (1,014) | 0.875 | 0.865 | +0.010 (0.009) | 25/30 |
| same 1,014, trained on them only | 0.870 | 0.865 | +0.005 (0.010) | 21/30 |
| all rows, against the fitted 5-tier table | 0.810 | 0.785 | +0.025 (0.009) | 30/30 |

1. **TP-4 step 1 passes, also where the critic wants it tested (R1).** The domain agent's claim (the reading at 0.820 beats boosting 0.782 and the lookup 0.802) holds only against untuned models on raw columns. TP-4 compares the rule "against the best methods, paired per split"; TP-1: an untuned run is a question, not a verdict; TP-2 step 2: hard to learn is no reason to retire. The chain "(c) ends at (b), `Trivial`" fails step 1's own test, which leaves step 2 to the curator. Conceded: about two-thirds of the +0.036 sits in the 130 people whose only other allele is one p.V37I (73.8% patients, a second no-risk group); outside both groups the lead is small (+0.010, 25/30; +0.005, 21/30 trained on them only); round 1's issue-5 reason is weakened. The rule-baseline note gets the graded reading and this table; "ahead of that rule on all 30 folds" and R1's stated reason get reworded. Not `Trivial`: cutting the test set by the rule's own tiers picks it to suit the rule, and the methods still lead on most splits there.
2. **Validity holds.** All 126 features germline counts (dtype probe 0 flags); the gamer's label lookups add +0.008 to +0.015 only to a model that cannot represent the genotype and cost -0.003 to -0.009 on the engineered one; family-block folds score as random folds (0.808 against 0.810); family links real (31 pairs against 3.1) but the label goes the other way (0.48 against 0.63), grouped folds within ±0.007; the tree still ends at `L-PLACE.random`. LEAK-42 natural with the LEAK-43 tests run; SPLIT-36, SPLIT-35; validity outranks value and quality. Conceded (wording or tags): (a) the transfer sentence is wrong at equal training size (other-file training costs 0.060-0.075, 29/30; random overstates a new source by about 0.02-0.04): reword, number into the group basis's "Overlap left" (SPLIT-35); (b) `Timeless` contradicts `Samples: Over Time` and the age- and exposure-dependent label: change to `ForcedIIDFromTemporal`, as the sibling (SPLIT-32), folds unchanged; (c) `known`: for the NGS-typed community screenees a 0 at an off-panel site means "not tested".
3. **The block drop is now backed by the source (R3).** Table S2 lists none of the four polymorphisms and all 9 block sites; 0 of 53 against 0.609 (p about 1e-22); recognised at 0.924-0.933; training with it costs the other hospital test people 0.015-0.018 (27/30); aligning instead costs 0.010 and empties 553 rows; of the 120 missing carriers 114 are simple heterozygotes, and adding them back would widen the methods' lead (+0.065 to +0.088). LEAK-39 (Must); precedent gallstone_disease. The domain remark that the block looks like the population side is a USE-8 gap, not a rule overriding a P4 Must. Conceded (wording): the validation file's community carriers come from the same panel and stay because LEAK-39 needs a fingerprint models recognise and there is none (46.6% of carriers against 51.1% of patients with a polymorphism; longest polymorphism-free run 5; file recognised among carriers at 0.55): write that in the recording note; reword "cause unknown" to cite Table S2; "96% site overlap" becomes "the panel reads 44 of the 144 sites".
4. **Every person a row is LEAK-18's natural case, and the task is more than a frequency table (R2).** 15 genotypes hold 1,076 distinct people; "a lookup beats boosting" was true only at HGB's default leaf size (RF 0.755, small-leaf LightGBM 0.752 match the lookup); the 5-number tier table (0.785) beats the lookup, and the engineered model beats the tier table by +0.025 (30/30): representing the recessive structure is worth about 0.05 over a frequency table. LEAK-18, LEAK-42; precedents sepsis_survival, tanzania, ljubljana_primary_tumor, coil_2000, online_shoppers; genotype-grouped folds are not the use case (SPLIT-24, SPLIT-4). Fix: accept both duplicate warnings with the column audit's reasons (distinct people; the 47 two-label genotypes reflect penetrance, LEAK-20).
5. **The selection is a named gap, not a reason to retire (R1, R7).** USE-8: "a selection alone never makes the fit None"; selection.md: `Selection Bias` is a concern flag, "the verdict is usually still Yes", "judge the model comparison on the data, not on the marker"; the domain agent agrees a decision exists (prenatal, recurrence risk). The pattern is stable (the 14 genotypes with at least 10 people per file share the patient share across files, p 0.46; polymorphisms recorded about equally in both classes within each file). Precedents: eryhemato_squamous_disease and other kept case-control sets. Conceded (USE-8 wording): `fit_reason` says the no-risk genotypes (41% of rows) are patients at or above the base rate, so a model trained here ranks them above c.235delC carriers and its probabilities do not transfer; `use_case` names the prenatal or recurrence-risk moment and drops "newborn"; "(the source's stated use)" limited to "in place of the expert's reading", the expert reading in graded tiers.
6. **The metric and the random split stand (R5, R6).** `Metric.fallback` is right (Luo et al. break an AUC tie by sensitivity and report four threshold metrics: MET-5, MET-11); ROC AUC ignores the class prior, as a case-control sample needs (MET-8); every fold scorable (123-124 carriers, MET-2). Conceded: the CC line's "the source's" and the reason's "rank their six models by ROC AUC" are wrong; reword to "evaluate by AUC, choose by AUC and sensitivity". Split: two files cannot fill SPLIT-33's three folds, the validation file mixes two unmarked sources, one split's SE (about 0.025) is wider than the gaps between published methods; SPLIT-5: a paper's split is a claim to check, the benchmark papers are copies; heart_disease differs (three hospitals): name it in `group_basis`.
7. **The aliases are a P7 item with no measurable effect (R4).** Merging changes HGB and LightGBM by 0.0000 on 30/30, the lookup by at most ±0.001; 28 people, none with two names of a certain set. CLEAN-12 (Should, P7): "a very real task carries cleaning imperfections when they are written down". Conceded: the stated reason sets nothing apart (credit_g reversed 2026-11-10; regensburg unified 2026-11-16); merging the two certain sets is cheap, safe and what the rule asks; keeping A needs an `Exception to CLEAN-12` line.

Smaller fixes: remove or correct the order-drift sentence; `source_file` dropped, not "kept"; 85 double homozygotes, not 63; the Mendeley v1 date 2021-03-02; Shaktah names RandomForest, not Bagging; accept the pure-value warning (homozygous c.235delC, 182 of 182, the task's natural core).

| Decision | Advocate's reading |
|---|---|
| R1 keep all rows | holds; the reason is replaced (point 1); step 2 is the curator's |
| R2 every person a row | holds |
| R3 block dropped | holds, stronger |
| R4 aliases kept | holds on effect; reason weak (merge, or record an exception) |
| R5 random 10 x 3 | holds; the transfer sentence reworded |
| R6 metric | the declaration holds; the CC line is wrong |
| R7 use case, approximate | holds; wording tightened |

**Rebuttal.**

Ship after the wording and tag changes both sides list; the only real dispute is point 4, where the rules point to keep. The critic asks for no exclusion, concedes R2, R3, R5, the metric, the approximate fit, no leak and TP-4 step 1 on all rows, and its table reproduces the advocate's number for number.

1. **Use case, attribution, `known`, `fit_reason`: conceded in full** (`use_case` names the prenatal or recurrence-risk moment, drops "newborn" and "(the source's stated use)"; `fit_reason` names the no-risk genotypes at or above the base rate and the panel gap; "the hearing test gives it cheaply" limited to people who can be tested; `known` gets the "not tested" clause). Fit stays approximate (USE-8).
2. **A second recording route: conceded as a note, no drop.** LEAK-39 does not trigger (files told apart among carriers at 0.55, no fingerprint). One sentence under `Class-dependent Recording` (the route, the fingerprint test, the 0.029 lost in validation without the polymorphism columns, why nothing was done); "44 of the 144 sites"; the block note cites Table S2; claim audit #52's conflict stays an open fact in the note.
3. **`Timeless` and the transfer claim: conceded** (`ForcedIIDFromTemporal`; the splits-comment sentence rewritten, 0.02-0.04 into "Overlap left"; folds unchanged).
4. **TP-4 step 2: the reopening conceded, not the framing.** Conceded: round 1's issue-5 reason is refuted; the rule-baseline note is rewritten against the graded reading with the gain by group; a TP-4 Cases row is due; step 2 goes to Lennart (TP-4 gives it to the curator). Disputed on four grounds:
   - The +0.010 is the wrong measure: the 1,014-person subset is cut twice by the comparator's own tiers (tier 0 out, then part of tier 1), which picks the test set to suit the rule (round 1's objection to option B; the critic says B does not fix it). TP-4 judges on the shipped splits: the honest model beats the graded reading by +0.204 and the fitted 5-tier table by +0.025 (sd 0.009, 30/30); even in the most hostile subset the methods lead on 25 of 30. TP-4's Methods: "Methods ahead on most splits beat the rule, however small the gain."
   - No step-2 precedent is near this gain: sepsis_survival was retired at +0.001 with tuned methods spanning 0.0015, at the bound; ljubljana_breast_cancer was a match (-0.004, ahead on 55%); here the smallest subset gain is ten times sepsis's, from an untuned fixed configuration that tuning can only widen.
   - TP-3 (Must, before TP-4): "If tuned methods spread, keep the dataset. No further discussion is needed." The visible spread is large (LR 0.533, raw RF 0.698, untuned HGB 0.736, lookup 0.755, engineered 0.810); the published models spread too (Shaktah et al. 2026: LR 0.534 against TabPFN 0.770). What separates methods is whether they represent the two-allele (recessive) structure, a modelling question a benchmark should ask. The critic's own remedy checks the tuned results after the build; TP-3 then decides, keep if they spread.
   - "The score mostly measures recruitment" holds for the gap between the methods and the reading, not for the ranking of the methods: the tier-0 move (+0.18) separates every method from the reading; the methods are separated from each other by gene-level structure (tier table beats lookup, 0.785 against 0.755; engineered beats the tier table, 30/30); without any polymorphism input the model still leads the reading outside benign-only (+0.040, 30/30).
   - Selection does not retire by itself (USE-8, selection.md, eryhemato). Recommendation: keep; run TP-3 on the tuned results after the build; record the Cases row with the gain on all rows and in both subsets.
5. **Metric reason: conceded** (reworded; a CC line corrects the 2026-11-26 one; `fallback`, `roc_auc` stand).
6. **Check warnings: conceded, with the critic's sharper reason.** Accept all three before the build; the conflicting-duplicates reason reads "penetrance, plus recruitment and panel for the 553 polymorphism-only people" (LEAK-20's genuine-ambiguity clause still covers it: the ambiguity is in the task's data, no record entered twice).
7. **Aliases and wording: conceded.** CLEAN-12 has no exception fact: merge the two certain sets by maximum (28 people, no effect) and keep listing the probable ones, or record an exception naming a real fact; the curator's call; P7 does not block shipping.

Net: agreed on points 1-3 and 5-7 (wording, tags, accepted warnings), R2, R3, R5, R6 (declaration) hold. Open: point 4; the advocate holds that TP-3 and the precedents point to keep; Lennart's call.

</details>

<details><summary>Round 2 (2026-11-29): Critic (brief and rebuttal)</summary>

**Opening brief.**

**Verdict:** do not ship as defined; ship after changes 1-3 and 5-7 (wording or tags); point 4 goes back to the curator: keep or retire under TP-4 step 2, decided on the right comparator. No point asks for exclusion on a Must.

**Conceded:** R2 every person a row (LEAK-18 natural; family grouping 0.737 against 0.736); R3 the block drop (stronger: all 9 block sites on Table S2's panel, which has no polymorphisms); R5 random 10 x 3; the metric (`roc_auc`, origin `fallback`); the fit approximate, not None (USE-8; USE-2 n/a); no feature leaks, no exploit; TP-4 step 1 passes on all rows (30/30), so no `Trivial` proof.

**Own measurement** (in memory; the gamer's engineered LightGBM, 300 trees, 8 leaves, 30 shipped splits; the domain agent's graded reading, tiers 0-4, not fitted):

| Test people | Graded reading | Engineered LightGBM | Paired diff (sd, splits ahead) | Same model, trained without the excluded group | Untuned HGB minus reading |
|---|---|---|---|---|---|
| all 1,725 | 0.605 | 0.810 | +0.204 (0.022, 30/30) | | |
| outside benign-only (1,144) | 0.820 | 0.857 | +0.036 (0.008, 30/30) | +0.031 (30/30) | -0.038 (1/30, domain) |
| outside benign-only and p.V37I-het-alone (1,014) | 0.865 | 0.875 | +0.010 (0.009, 25/30) | +0.006 (0.010, 21/30) | -0.061 (1/30) |

Without any polymorphism input the model still leads outside benign-only (+0.040, 30/30). This settles the domain/gamer tension: the domain's route to `Trivial` fails (an honest method beats the field's reading in every subset, so step 1 never proves `Trivial`); the gamer's "does not rest on the benign-only pocket" is true, but most of the remaining lead comes from the 130 p.V37I-het-alone people (73.8% patients; the literature gives them no raised risk); where the genotype carries the field's signal the lead is +0.010.

1. **The use case, its attribution, `known` and `fit_reason` misstate the task (P3; USE-1, USE-3, USE-8, Must).** The use case claims "the source's stated use" for "a relative or newborn whose hearing is not yet tested"; the source's use is a tool "when high throughput sequencing data are available", to beat expert interpretation; newborns get a universal hearing screen within days; everyone in the data had a screen, and it is the label; the paper's own hotspot panel reports 43 of the 126 shipped sites and none of the four polymorphisms, and 59% of people carry a site it does not report. Effect: a tested relative or fetus would lack those columns; the no-risk genotypes are patients at or above the base rate (benign-only 581, 83.1%; p.V37I-het-alone 74%; against 34% for a c.235delC heterozygote; together 41% of rows), so a model trained here points the wrong way for the counsellor ("Would I use it? No"); the case share (78.5% against about 3% at birth) makes probabilities unusable; `fit_reason` names none of this. Remedy (wording): `use_case` names the prenatal or recurrence-risk moment, drops "newborn" and "(the source's stated use)"; `fit_reason` states the recruitment-set labels of the no-risk genotypes and that the gain over the field's reading sits there, the panel gap, and limits "the hearing test gives it cheaply" to people who can be tested; `known`: for the NGS-typed community screenees a 0 at an off-panel site means "not tested". Fit stays approximate.
2. **A second class-linked recording route is unaddressed, and the panel facts are wrong (P4; LEAK-39, the marker's "what was done, or why nothing was"; EV-6).** The 103 community screenees were typed on the NGS panel and added "to reduce class imbalance", so as carriers: the block's mechanism, filed only under `Selection Bias`. "96% of the sites overlap" is wrong (44 of 144, 31%); the block's "cause unknown" is explained by Table S2. Possible residual: validation carriers record polymorphisms at 0.466 against 0.609 for hospital carriers (p 0.008), about 31 maybe typed without them, lowering the benign-only share among validation carriers (part of the validation file's benign-only gap, 0.857 against 0.721, is the panel); dropping the three polymorphism columns costs 0.001 in the hospital file and 0.029 in validation; models tell the files apart only at 0.55 among carriers, so no drop is due; the facts also conflict (claim audit #52: at least 32 of the 103 would have to be patients). Remedy (notes): one sentence under `Class-dependent Recording` (the route, the fingerprint test, the 0.029, why nothing was done); "the hotspot panel reads 44 of the 144 sites"; the block note cites Table S2.
3. **The time basis `Timeless` and the transfer claim are wrong (P4; SPLIT-32, SPLIT-35, Should).** `Timeless` needs a fixed property and no time dimension; the definition's own `fit_reason` makes the label depend on age and exposure; the record says `Samples: Over Time`, `Time: Lost` (2009-2020, a 2020 NGS batch); of 19 clinical studies tagged `Over Time` this is the only `Timeless`, while the same-leaf sibling signed the same day (pheochromocytoma) carries `ForcedIIDFromTemporal`; no exception recorded. "Close to the random split (0.737 against 0.738)" compares different test people; on matched test thirds other-file training costs HGB 0.060-0.075 (29/30), 0.051-0.063 with raw-order blocks held out; random folds overstate a new source by 0.02-0.04 (boosting), 0.01-0.02 (lookup). Remedy: `ForcedIIDFromTemporal`, naming later patients and panels as untested; rewrite the splits-comment sentence, put the 0.02-0.04 into the group basis's "Overlap left"; folds unchanged.
4. **Round 1's reason for keeping all rows (issue 5, R1) is refuted, so TP-4 step 2 must be decided again (P6; TP-4 Must: "take the rule from the field's sources", "look at where its misses go").** Round 1 kept all rows because "in the hospital's own records the methods still beat the rule on 28-30 of 30"; among the 787 hospital people outside benign-only the binary rule scores 0.781 and every method only matches it (0.777-0.792, ahead on 14-21 of 30). Against the graded reading, untuned boosting loses there (0.782 against 0.820, 1 of 30); even the engineered model leads by only +0.010 once the p.V37I-het-alone pocket is out. A 5-number table (each tier's training patient share) scores 0.785 on all rows, ahead of the lookup (0.755) and boosting (0.736); moving tier 0 alone is worth +0.18. Effect: the shipped score mostly measures how well a model learns the patient share of recruitment-shaped genotype classes, not what the genotype does. Remedy: reopen TP-4 step 2 for Lennart, the rule-baseline note rewritten against the graded reading with the gain by group. For keeping: a real gain, the eryhemato precedent, selection does not retire by itself (USE-8). For retiring as `Trivial`: where the genotype carries the signal the gain is +0.010 (engineered) and negative for untuned models, and the rest would mislead the decision. Filtering out benign-only (round 1's option B) does not fix it (the p.V37I pocket stays). Either way a TP-4 Cases row is due; if kept, check the tuned results after the build for whether raw-feature methods beat the reading outside the pockets.
5. **The metric reason contradicts itself (MET-11 Must, MET-5 Should).** "The fallback, ROC AUC, is the metric they rank by" would make the origin `source` under MET-5; the paper picked the SVM over RF on sensitivity at a similar AUC; the CC line of 2026-11-26 says "the source's". Remedy: reword the reason ("evaluated by ROC/AUC, the SVM chosen over RF on sensitivity at a similar AUC; accuracy, sensitivity, precision and F1 reported too"); a new CC line corrects the old one; scoring unchanged.
6. **The three check warnings are still not accepted** (definitions.md, add-dataset step 6). Accept each with its reason before the build: duplicate rows (distinct people, LEAK-18); pure value (homozygous c.235delC the causal genotype, 182 of 182); conflicting duplicates: not "penetrance" alone, since 553 of the 1,054 people concerned are polymorphism-only genotypes shaped by recruitment and panel.
7. **The aliases and smaller wording errors (P7; CLEAN-12, EV-6).** The round-1 reason is in no rule file, its cited origin (credit_g) was reversed on 2026-11-10, no exception recorded; merging the two certain sets by maximum is cheap and safe (28 people, never co-occurring; HGB 0.0000, lookup +0.0009): merge them and keep listing the probable ones, or record an exception naming a real fact (an effect size is not one). Wording: the order-drift sentence refuted; `source_file` dropped, not "kept"; 85 double homozygotes, not 63; v1 date 2021-03-02; Shaktah names RandomForest, not Bagging; "a lookup beats boosting" holds only at HGB's default leaf size (RF 0.755, small-leaf LightGBM 0.752).

Round 1, the critic's reading: weakened R1 (reason refuted), R4 (reason not a rule), R7 (attribution, "newborn"); wording only R6; hold R2, R3, R5.

**Rebuttal.**

The advocate's table reproduces the critic's to the third decimal, so the facts are settled (EV-1). Three disputes remain: R1 (the advocate says it holds; the critic says it goes back to the curator because its stated reason failed); the +0.025 over the 5-tier table (half of it is the same p.V37I pocket); two pieces of wording (the duplicate-warning reason; the residual in the recording note). The rest is conceded.

**New measurement** (in memory; 30 shipped splits; the gamer's engineered LightGBM): a 6-number table, the domain agent's 5-tier table with the 130 people whose only non-benign allele is one p.V37I given their own share, scores 0.798.

| Comparison, all 1,725 | Paired diff (sd) | Splits ahead |
|---|---|---|
| 6-number table minus 5-tier table | +0.013 (0.004) | 29/30 |
| engineered model minus 5-tier table | +0.025 (0.009) | 30/30 |
| engineered model minus 6-number table | +0.012 (0.010) | 25/30 |

1. **TP-4 step 1 passes; "cutting by the rule's tiers suits the rule": partly conceded, mostly disputed.** Conceded: step 1 passes, not `Trivial`. Disputed: nobody proposes cutting the test set (point 4 asked for no filter); the groups are a diagnostic, which TP-4 asks for ("look at where its misses go"; step 2: "state the gain ... against the decision it would change"). The cut does not suit the rule: the groups were fixed by the field before any score (benign status in DVD and ClinVar; tiers written before results); the comparison is paired on the same people, and the methods' score rises there too (0.810 to 0.875). R1 does not "hold": the advocate concedes +0.204 on all rows and +0.010 outside the two no-risk groups (25/30) and that round 1's reason is weakened; rewording the reason under the old decision is not enough (principles "Arguing a call": a documented decision is not a correct one; "Who decides": the curator's newer decision wins); Lennart decides step 2 again on the new table; a TP-4 Cases row either way.
2. **Validity, transfer sentence, time basis, `known`: conceded.** The `use_case` and `fit_reason` changes fall under USE-1 and USE-8 (Must): required, not optional wording.
3. **Block drop: conceded, one addition.** The community-carrier note must give the possible residual, not only the missing fingerprint (EV-6; LEAK-39's marker asks "how much it gives away"): validation carriers record polymorphisms at 0.466 against 0.609 for hospital carriers (p 0.008); dropping the polymorphism columns costs 0.029 in validation, 0.001 in the hospital file.
4. **Every person a row: R2 conceded; the inference and the warning reason disputed.** "Representing the recessive structure is worth about 0.05": the biallelic/monoallelic structure is what the tier table already encodes (the lookup's 0.755 is per exact genotype); half of the +0.025 is the single p.V37I-het-alone split (73.8% patients, no raised risk in the meta-analysis); beyond six class shares the engineered model adds +0.012. So the shipped score is mostly six base rates, two set by recruitment, which bears on step 2, not on the rows. The duplicate-warning reason ("the 47 two-label genotypes reflect penetrance", LEAK-20) is only partly true: of the 1,054 people in two-label genotypes, 553 are polymorphism-only (recruitment and panel); LEAK-20's exception ("genuine label ambiguity the task has") fits the p.V37I (208), MT-RNR1 (74) and single-allele (219) parts, not the polymorphism-only part; the reason must say so.
5. **Selection a named gap: the rules conceded, the precedent disputed.** USE-8 and selection.md conceded. The stability across files (p 0.46) shows two files recruited alike, not genetic label shares. eryhemato is not a like case: there the selection inflated one feature's relation to the label; here it sets the label share of 41% of rows and carries almost all of the gain over the field's reading; the precedent report found no precedent. A step-2 weighing, not a ground for exclusion.
6. **Metric and random split: conceded** (plus the heart_disease clause in `group_basis`).
7. **Aliases: conceded** (merge the two certain sets, or an `Exception to CLEAN-12` naming a real fact).

After the rebuttal: ship after changes 1-3 and 5-7, which the advocate largely accepts, plus the two pieces of wording above. Point 4 goes back to Lennart as a new TP-4 step 2 decision on the graded-reading table, not a reworded round-1 reason.

</details>
