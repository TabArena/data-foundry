---
unique_name: credit_approval
name: Credit Approval
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
- BeyondArena
suggestion: Yes (Disagreement)
decision_markers:
- Outdated
- Not Representative
- Anonymized
tags:
- Tiny Data
- 'Samples: Over Time'
- 'Time: Lost'
- Database Snapshot
collections:
- New (BeyondArena)
original_source: UCI
year: '1987'
collection_period: Unknown
domain: finance
required_split:
- Random (IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.24432/C5FS30
- https://doi.org/10.24432/C5259N
notebook_path: datasets/beyond_iid/new_iid/credit_approval/credit_approval.ipynb
v2_path: datasets/_dev/tabarena-v0pt2/credit_approval/dataset.py
source_row: 775
type_adapter_id: curation-record-v1
---

## Comments

The UCI source contains two datasets, this is the crx dataset in the data

Credit Approval (690 rows), From a Japanese

**Assessment (AI, 2026-10-14):** The 690 rows are `crx.data`, Quinlan's Credit Approval (UCI 27; the source is "confidential", so the lender and country are not stated), not Japanese data. The same UCI zip holds the Japanese Credit Screening data (UCI 28, `credit.lisp`, 125 examples, Chiharu Sano 1992; the second source link, 10.24432/C5259N), which we do not use. Statlog (Australian Credit Approval) (UCI 143) is the same 690 applications with recoded values and filled-in missing values: its rows are those of `crx.data` in another order (four numeric columns and the label match as a multiset).

**Assessment (AI, 2026-10-21):** Metric declared under MET-1..13: fallback roc_auc — Quinlan 1987 and the Statlog Australian study score error rate without costs or a threshold; accuracy rejected.

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found better data for the same task: `hmda_mortgage_application_decision` (TBD -> Yes, priority 2). Each is screened in its own record; this record's verdict stays the curator's.

CC (2026-11-11, Andrej): Review marks applied (Review issues 1, 2 and 3); 15 attributes to 14, the 690 applications and the random split unchanged.

- Issue 1 (`ok`): ship as defined; nothing to change beyond issues 2 and 3.
- Issue 2 (B, "Option B: Drop A4."): `A4` is a relabelled copy of `A5` (u is always g in 519 rows, y always p in 163, l always gg in 2, and the same 6 rows are missing in both), so it is dropped and the categorical list no longer names it. Statlog's recoding of these applications (Australian Credit) also lacks the column.
- Issue 3 (B, "Option B: Forced from temporal."): `ForcedIIDFromTemporal` with the `Time basis:` line: applications decided by a bank over a period Quinlan does not state, `crx.data` carrying no date or id and ordered in blocks of one class, so random applications stand in for the applications to come. A dated release would allow a split by application date. Split unchanged.

CC (2026-11-17, Andrej): the declared split (random, 20x3 folds, `ForcedIIDFromTemporal`) is checked: the split decision tree, walked without the current split, reaches the split it ships (blind split walk, cross-dataset item).

CC (2026-11-18, Andrej): the forced tag stays (Review issue 5, A; stationarity reasoning, SPLIT-32 as amended today): no reason to take later samples as interchangeable. A lender's approval decision follows credit policy and markets, the data is decades old and anonymized; there is no domain reason for interchangeability.

## Review

**Outcome:** added. `crx.data` of UCI 27 (Quinlan 1987): 690 credit card applications to a confidential bank, the
label its past approval decision (44% `+`), all attributes disguised as symbols. Reviewed without a panel, from the
gathered evidence: the record, the earlier experiments of October, model runs on the shipped data, and one descriptive
check on 2026-11-04. Validity: the label imitates the bank's decision rather than repayment, and the disguised
attributes cannot be checked for timing (`fit` approximate, `Anonymized`); Andrej kept it on 2026-10-15, agreeing with
Lennart, and found no exclusion reason. Value: logistic regression 0.925, random forest 0.933 and TabPFN 0.939 ROC AUC
on 60 splits, TabPFN ahead of the random forest on 53; `A9` alone gives 0.862, so not `Trivial`; of the 40 benchmark
methods the best scores 0.940 and the median 0.936, logistic regression 0.918 to 0.923. Quality: `A4` and `A5` were one
coding twice; `A4` is dropped (issue 2), leaving 14 attributes. Weighed: a documented source and a real lending
decision +; 1987, a disguised bank, an approval label, a crowded finance block, and a candidate with better data for
the same kind of task -. Time basis: forced from temporal (issue 3, 2026-11-11); a question on `CrossSectional`
(2026-11-13) was withdrawn when the prototype was dropped (issue 4); the forced tag stays after the stationarity
reasoning of 2026-11-18 (issue 5, A, Andrej).

**Main points:** Open: issue 6 for Lennart (2026-12-17), retire as replaced by better credit data? Decided: Issues 1-3 settled on 2026-11-11: ship as defined (issue 1), `A4` dropped (issue 2), the
random split tagged forced from temporal (issue 3). Issue 4 withdrawn on 2026-11-13. Issue 5 resolved on 2026-11-18:
`ForcedIIDFromTemporal` stays, not `AssumedStationaryRelation`. Needs a rebuild.

**Record judgment:** valid. Quinlan's own description (MIT AI Memo 930, 1986, p. 12: "provided by a large bank",
"two decision classes") confirms the label is the bank's decision; the markers `Outdated`, `Not Representative` and
`Anonymized` say what is weak. Statlog Australian Credit Approval (UCI 143) holds the same 690 applications recoded and
is rejected as `Duplicate`; this copy keeps the original values and the real missing values. A data scout found
`hmda_mortgage_application_decision` (screened `TBD -> Yes`, not added) as better data for a lender's approve-or-deny
decision; by our pattern this record keeps the verdict its own data earns.

**Issues for Andrej (1-5) and Lennart (6):**

1. **Ship in TabArena v0.2 as defined?**

   * **Problem:**
     - Andrej's review (CC 2026-10-15) kept the dataset, agreeing with Lennart, after weighing each possible reason to
       exclude it, and nothing found since contradicts that call.
     - The label imitates a bank's approval decision of the 1980s, and Statlog Australian Credit Approval (UCI 143)
       holds the same 690 applications recoded, which we do not ship.
     - Ship as defined, or name what is missing?
   * **Background:** the reasons Andrej weighed on 2026-10-15:
     - Disguised attributes are no requirement for inclusion and carry the `Anonymized` tag and marker (on `main`
       with PR #17).
     - The dominant `A9` (t/f; unofficial names call it "prior default", a community reading, not from Quinlan or
       UCI) leaves much to the other features: logistic regression without it scores 0.850.
     - The age of the data and the unnamed bank are the `Outdated` and `Not Representative` markers.
     - Finance's weight in the benchmark is a question of composition, not a defect of the data.
   * **Experiments:**
     - October 2026, 20 x 3 splits on `crx.data`: logistic regression 0.925, random forest 0.933, TabPFN 0.939 ROC
       AUC; TabPFN beats the random forest on 53 of 60 splits; `A9` alone 0.862.
     - Model runs on the shipped data (20 x 3 splits): the best benchmark method scores 0.940, the median
       0.936, logistic regression 0.918 to 0.923. A penalised additive scorecard with separate slopes for `A9` = t
       ranks 5th of 41 on its own and 1st blended with a small CatBoost (0.941), so the task is close to a scorecard
       and its spread is mainly linear against the rest.
   * **Consistency:** credit_g (small, old consumer credit) was kept after its code-table fix (2026-10-15); a
     `Duplicate` rejection of another copy is no precedent against this one.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship as defined (implemented) | 690 applications, 15 attributes, ROC AUC | a real lender's decisions with native missing values and mixed categoricals; methods separate | 1987, disguised attributes, an approval label; finance already has many tasks |
     | B | Retire | `No (Retired)`, a CC line, the folder removed | less weight on finance; leaves room for a modern approval task once one is added | no defect of the data found; reverses Andrej's and Lennart's keep |

   * **Recommendation:** A, Andrej's keep of 2026-10-15 stands: the methods spread, and no feature is shown to give
     the label away[^1a][^1b]. **Decision:** A or B?

   [^1a]: **TP-3** (Must): if tuned methods spread, keep the dataset.
   [^1b]: **TP-4** (Must): `Trivial` needs proof; the raw feature has to match the methods fold by fold.

   **Resolved (2026-11-11, Andrej):** A: ship as defined; nothing to change beyond issues 2 and 3.

2. **Drop `A4`, a relabelled copy of `A5`?**

   * **Problem:**
     - `A4` (u, y, l) maps one to one onto `A5` (g, p, gg): u is always g (519), y always p (163), l always gg (2), and
       the same 6 rows are missing in both.
     - The definition ships both, so every model sees one attribute twice.
     - Drop `A4`, or keep both?
   * **Background:** Statlog's recoding of these applications (Australian Credit) has 14 attributes, and the one it
     lacks is this column: its counts 519, 163 and 2 match `A4` (Michie D, Spiegelhalter DJ, Taylor CC, eds. Machine
     Learning, Neural and Statistical Classification. Ellis Horwood, 1994, Sec. 9.2.2; matched by an earlier check).
     `A10` (t/f) is exactly `A11` > 0 (295 and 395 rows), a flag derived from a count rather than a copy, so it
     stays.
   * **Effect on the task:** none on what can be predicted; a copied column gives methods that sample or weigh
     columns a double vote for one attribute.
   * **Experiments:** check of 2026-11-04 on `crx.data` (690 rows): the crosstab above, no exception. The
     model runs on the shipped data found the same and drop `A5` in their simple models.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both (implemented) | `A4` and `A5` as published | the file as Quinlan released it | one attribute twice |
     | B | Drop `A4` | 14 attributes, as in Statlog | no exact copy; the remaining column holds all its information | the checksum changes; a rebuild |

   * **Recommendation:** B, an exact copy of another column goes[^2a]. **Decision:** A or B?

   **Notes for the AI:** on B, add `"A4"` to a `df.drop(columns=...)` in `_clean` and remove it from the categorical
   list; a `curation_comments` bullet with the crosstab; `dataset check`; CHANGELOG entry; rebuild on the curator's
   ask.

   [^2a]: **CLEAN-5** (Should): drop constant columns, all-missing columns and exact copies of another column.

   **Andrej (2026-11-11, change):** Option B: Drop A4.

   **Resolved (2026-11-11, Andrej):** B: `_clean` drops `A4` and the categorical list no longer names it; a curation
   bullet gives the crosstab; the task summary's `known` now says fourteen attributes, eight categorical. `dataset
   check` re-run.

3. **Time basis: name the random split forced from temporal (`ForcedIIDFromTemporal`)?**

   * **Problem:**
     - Applications reached the bank over a period Quinlan never states, and the release keeps no time: no date or
       id, and `crx.data` is ordered in blocks of one class (the next row has the same label in 97.8% of rows,
       against 50.6% by chance), an assembly order, not time.
     - The record's collection facts fit what was found (`Samples: Over Time`, `Time: Lost`, no target fact, as the
       label is the bank's decision on the application), but the definition names no time basis.
     - The use case decides the applications to come, and a bank's approval policy can change with the credit
       climate, so of the time bases only the forced tag fits: name it, or another one?
   * **Background:** the questions that tell the time bases apart[^3a]:
     - Can time affect the target? Yes: an approval follows the bank's policy of its day.
     - Does the use case predict for a time after its data? Yes: the lender decides new applications by imitating
       past decisions.
     - One shared prediction moment? No: each application at its own date, decided on arrival.
     - Does arrival over time move the target? Argued from the source, as nothing dated can measure it: lending
       policies change; with the time lost that is the forced case[^3b].
     - Is it one moment after all? The 690 could be one short batch, but no source says so; even then a `Snapshot`
       would fit only a use case that fills in decisions of that batch, not one that decides new applications.
     - A stationary relation would need the bank's policy to be unchanged over the period, which no source states.
   * **Experiments:** today's time probe on `crx.data`: no date-like column and no id, the raw order sorted by the
     class. The leak test across a forced split: no two applications share a feature vector, and no file order
     reaches the frame; whether applications of one period share their outcome cannot be tested without dates.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No time basis (implemented) | `data_tags = ("Anonymized",)`; `dataset check` notes a split that is not temporal and does not say why | nothing changes | the score's meaning in time is not stated |
     | B | Forced from temporal | the tag `ForcedIIDFromTemporal` and a `Time basis:` line naming the unstated period, the class-sorted file and what a dated release would change | says what the random score stands for; the leak test finds nothing | none found |
     | C | Stationary relation | the tag `StationaryRelation` and a line arguing that the bank decided the same way throughout | none found | no source states an unchanged policy; no dated data to measure it on |

   * **Recommendation:** B: a forward use case whose time is lost is what the forced tag names. **Decision:** no time
     basis (A), forced (B) or stationary relation (C)?

   **Notes for the AI:** on B: `data_tags = ("ForcedIIDFromTemporal", "Anonymized")` and the
   curation bullet "- Time basis: ForcedIIDFromTemporal: credit card applications decided by a bank over a period
   Quinlan does not state; `crx.data` has no date or id and is ordered in blocks of one class (assembly, not time), so
   random applications stand in for the applications to come. A dated release would allow a split by application
   date."; no `splits_comment` (default split); the record's facts stay.

   [^3a]: **SPLIT-32** (Should): how and when samples, features and the target arrive is information for the split;
     the record keeps the source's collection facts, and a definition can name the use-case prototype it follows
     (`Timeless`, `Snapshot`, `DelayedTarget`, `StationaryRelation`) with a `Time basis:` line stating the fact behind
     it; a forward task whose time is lost or too short is forced.
   [^3b]: **SPLIT-8** (Must): a task temporal by its use case whose release cannot give the windows ships in the
     closest regime that keeps the rows, tagged as forced from temporal, after a leak test across the split; it says
     what a dated release would change.

   **Andrej (2026-11-11, change):** Option B: Forced from temporal.

   **Resolved (2026-11-11, Andrej):** B: `data_tags = ("ForcedIIDFromTemporal", "Anonymized")` and the drafted `Time
   basis: ForcedIIDFromTemporal:` line (now the definition's `time_basis`); default split, no `splits_comment`; the
   record's facts stay. Kept after the stationarity reasoning of 2026-11-18 (issue 5).

4. **`CrossSectional` instead of `ForcedIIDFromTemporal`?**

   * **Problem:**
     - The definition is tagged `ForcedIIDFromTemporal`, a forward use case whose time was lost[^fo-1].
     - The target is a present state measured with the features: the application's decision, read from the application itself, and the use case reads it for new units at their own present[^cs-1].
     - The tag alone changes: the split stays random.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Stay `ForcedIIDFromTemporal` (implemented) | the tag and its line stay | the decision stands | the tag claims a forecast the use case does not make |
     | B | `CrossSectional` | the tag and a `Time basis:` line naming the present state, the untested drift for later units and what a dated release would show | names the use case; no claim of a lost forward split | a new prototype on a decided tag |

   * **Recommendation:** B. **Decision:** A or B?

   **Notes for the AI:** on B, swap the tag, write the line, add a CC line; the split does not change.

   [^cs-1]: **SPLIT-32** (Should, 2026-11-13): a target measured together with the features, which the use case reads for new units at their own present, is `CrossSectional`, whether the dates survive or not; its line says whether the drift of the relation was measured or is untested. A label that only arrives later is no present state.
   [^fo-1]: **SPLIT-8** (Must): a forward use case without usable time ships in the closest regime, tagged forced from temporal, with a `Time basis:` line naming the reason.

   **Resolved (2026-11-13, Andrej):** withdrawn: `CrossSectional` was dropped the same day (it named no split the existing prototypes do not give: a present state used later is forced or a measured `StationaryRelation`, used within the covered time `Retrospective`). The tag stays.

5. **Keep `ForcedIIDFromTemporal`, or tag `AssumedStationaryRelation`?**

   * **Problem:**
     - Time: crx.data (Quinlan 1987) has no date or id and is ordered in class blocks (assembly, not time); no dated parent exists.
     - Use: A lender imitates its past approve/decline decisions on new applications; any use today is almost four decades after collection.
     - Mechanism: The label is a lender's decision (meaning not even documented), so it follows that lender's credit policy and the market at the time; policy and applicant populations change, and an old one-time study used today is a long span.
   * **Background:** similar datasets[^asr].

     | Similar dataset or source | What was measured | Verdict | Why similar |
     |---|---|---|---|
     | lending_club (this collection, matched-v2 stationary-relation test) | 36-month LendingClub loans, issue years 2013-2015 each tested forward vs contemporaneous on the same test half (LightGBM, whole half) | not flat: forward worse by 0.0043-0.0059 ROC AUC (2.4-4.2 floors, beyond 2 SD) in all three years; default rate 10.0-15.2% by year | consumer credit default from application/bureau data, outcome over months after the grant |
     | Kelly, Hand & Adams, 'The impact of changing populations on classifier performance', KDD 1999 (doi 10.1145/312129.312285); Hand, 'Classifier technology and the illusion of progress', Statistical Science 2006 (arXiv math/0606452) (literature, cited from memory: check) | scorecard performance on UK bank unsecured personal loans 1993-1998 as the applicant population drifts | not flat: population drift degrades scorecards; Hand names drift as a particular concern in credit scoring because defaults arrive long after the grant | application scoring of consumer credit |

   * **For a stationary use case:**
     - None found beyond the absence of dates (no reason under the rule).
   * **Against:**
     - The target is a lending decision: changed rules and credit policy move it directly.
     - Old one-time study (1987 or earlier) used today: a long span for a market domain.
     - Anonymized features and undocumented label leave no mechanism to argue stability from.
     - Similar measured credit data (lending_club) and credit-scoring literature show drift.
   * **Earlier views:**
     - Resolved (2026-11-13, Andrej): CrossSectional withdrawn, the forced tag stays.
     - CC (2026-11-17, Andrej): blind split walk: the decision tree, walked without the current split, reaches the forced split it ships.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `ForcedIIDFromTemporal` (implemented) | The folds stay; the Time basis line names the reasoning below | Claims only what is known | The split stands for later samples only as far as the use case is stationary |
     | B | `AssumedStationaryRelation` | The folds stay; you give the reason (eight words or more) | Documents why random folds stand for later samples | The target is a lending decision: changed rules and credit policy move it directly.; Old one-time study (1987 or earlier) used today: a long span for a market domain. |

   * **Recommendation:** A, a lender's approval decision follows credit policy and markets, the data is decades old and anonymized; there is no domain reason for interchangeability. Confidence: high. **Decision:** A or B?

   [^asr]: **SPLIT-32** (Should; amended 2026-11-18, Andrej): "where it holds none, the review reasons whether the use case can be taken as stationary, from the domain's mechanism and from similar datasets ..., where the AI offers `AssumedStationaryRelation` with a recommendation for a person to decide." `AssumedStationaryRelation` keeps the forced split's folds and replaces only the tag; its line opens `AssumedStationaryRelation (<person>, <date>): <reason>`.

   **Andrej (2026-11-18, ok):** as implemented.

   **Resolved (2026-11-18, Andrej):** A, as implemented: the forced tag stays; the `Time basis:` line gives the reasoning (A lender's approval decision follows credit policy and markets, the data is decades old and anonymized; there is no domain reason for interchangeability.)

6. **Retire credit_approval from v0.2 as replaced by better credit data?**

   * **Problem:**
     - 690 credit card applications to an unnamed bank (Quinlan 1987), every attribute disguised as a symbol (`Anonymized`), the label the bank's own approve-or-decline decision rather than repayment (`Not Representative`), already marked `Outdated`.
     - v0.2 holds twelve consumer-credit default tasks of 9,871 to 1,526,659 rows with named features (table below); for the approve-or-deny decision itself, `hmda_mortgage_application_decision` (the US regulator's register, about 10 million applications a year) was screened `TBD -> Yes` and is not added.
     - The methods bunch: of the 40 benchmark methods the best scores 0.940 ROC AUC and the median 0.936, logistic regression 0.918 to 0.923, so 690 rows say little between methods.
     - The record is the only one of the credit block marked `Yes (Disagreement)`.
     - Retire it now, keep it until the HMDA record is added, or keep it?
   * **Background:**
     - The task (screening credit applications) is still done today; the data for it are what aged, and its features cannot be checked[^6outdated]. Consumer-credit default tasks in v0.2 and in this PR:

     | Dataset | Lender and product | Rows | Split | Status |
     |---|---|---|---|---|
     | home_credit_default_stability_1m | Home Credit, consumer loans | 1,526,659 | temporal | ships in v0.2 |
     | alfa_battle_2_0_task_2 | Alfa-Bank, retail credit products | 963,811 | temporal | ships in v0.2 |
     | lending_club | LendingClub, US personal loans | 609,544 | temporal | ships in v0.2 |
     | home_credit_default_risk | Home Credit, cash and revolving loans | 307,507 | random | ships in v0.2 |
     | bondora_p2p_loan_default | Bondora, P2P consumer loans (Estonia, Finland, Spain) | 300,246 | temporal | verdict ship (2026-12-16), not on main |
     | lt_vehicle_loan_default_prediction | L&T, vehicle loans (India) | 233,154 | temporal | ships in v0.2 |
     | give_me_some_credit | an unnamed lender, consumer credit | 150,000 | random | ships in v0.2 |
     | cobranded_credit_card_default | a co-branded credit card | 79,984 | grouped | verdict ship (2026-12-17), not on main |
     | prosper_loan_data | Prosper, US personal loans | 67,783 | temporal | verdict ship (2026-12-17), not on main |
     | african_credit_scoring_challenge | African lenders, consumer loans | 52,826 | temporal | ships in v0.2 |
     | credit_card_clients_default | a Taiwanese card issuer | 30,000 | random | ships in v0.2 |
     | heloc | FICO sample, home equity lines | 9,871 | random | ships in v0.2 |

   * **Effect on the task:** none on the definition under A. Under B, v0.2 has no approve-or-deny task until a decision task such as HMDA is added; the credit use case stays covered by the default tasks. BeyondArena keeps it as shipped.
   * **Consistency:** the better-data pattern keeps an old record at the verdict its own data earn until the curator decides[^6better]; option B is that decision. body_density_prediction was retired as replaced on 2026-11-26 (`No (Retired)`, no new decision marker), fiat_500 and thyroid_discordant_archive were kept next to their better data. This round asks the same question for credit_g and bad_customer_detection, each in its own record.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | credit_approval ships in v0.2 as it is | the only approval-decision label; the verdict its own data earn | 690 disguised rows from 1987, a label that imitates a decision, methods within 0.02 AUC |
     | B | Retire as replaced by better data | `No (Retired)`, definition moved to the maintenance folder | the credit block rests on documented, larger data; no symbol-coded task left in it | no approval-decision task until one is added; departs from the default of the better-data pattern |
     | C | Keep until `hmda_mortgage_application_decision` is added, then retire | a CC line names HMDA as the replacement; B follows when HMDA ships | never leaves the benchmark without an approval task | waits on an add nobody has scheduled; HMDA is a mortgage decision with post-decision fields to drop |

   * **Recommendation:** B: the approval label imitates one bank's 1980s decision on attributes nobody can read, and the lending use case is covered by twelve larger default tasks; an approval task, if wanted, enters on its own merits (HMDA), not as a condition for retiring this one. Confidence: high. **Decision:** A, B or C?

   **Notes for the AI:** On B: `suggestion: No (Retired)`, no new decision marker (the body_density precedent); the concern markers already on the record stay; `data_foundry_status` keeps `BeyondArena` (shipped collections stay as shipped). The definition moves unchanged to `datasets/_maintenance/_out_of_scope/_replaced_by_better_data/credit_approval/` (the convention of 2026-12-12 for retired v0.2 definitions; the bucket lists in `datasets/_maintenance/_deprecated/README.md` and `datasets/README.md` name the new subfolder), `v2_path` cleared, a CHANGELOG entry, and the Outcome starts "added, then retired". A task change: named in the PR description.

   [^6better]: Pattern "Small or dated, and the task is still done today": a larger or newer public dataset with the same target and use case is its own record; the old record is not rejected automatically and keeps the verdict its own data earn until the curator decides.
   [^6outdated]: SEL-18: `Outdated` alone does not leave a dataset out; a dataset leaves for being outdated only when the task is gone, and the record then names what replaced it. `Anonymized` is a concern flag, no exclusion reason.

## Reference

@article{quinlan1987simplifying,
  title={Simplifying decision trees},
  author={Quinlan, J. Ross},
  journal={International journal of man-machine studies},
  volume={27},
  number={3},
  pages={221--234},
  year={1987},
  publisher={Elsevier}
}
