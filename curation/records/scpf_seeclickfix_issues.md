---
unique_name: scpf_seeclickfix_issues
name: SeeClickFix issue views, votes and comments (Mulan scpf, Kaggle)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Features: Read Later'
original_source: Kaggle
year: '2013'
collection_period: Jan 2012 - Dec 2012
problem_type: Regression
source_links:
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://www.openml.org/d/41487
- https://www.openml.org/d/41555
- https://www.kaggle.com/c/see-click-predict-fix
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1: Mulan's 1% sample (1,137 issues) of the SeeClickFix 311 issues of Kaggle's See Click Predict Fix (2013), views, votes and comments of an issue from its source, type, place and city; a real civic task (the host: "predict which 311 issues are most important to citizens"), but three count targets where the format ships one, a target that accrues while the issue stays online, and the original competition holds about a hundred times the rows with dates and text: that is the better source.
- Source: Kaggle "See Click Predict Fix" (2013, hosted with SeeClickFix, https://www.kaggle.com/c/see-click-predict-fix; winners announced 2014-02-24, 313 teams, SeeClickFix blog). The Mulan/OpenML copy (41487, re-uploaded as 41555 with the same text): "a random 1 percent sample of the data"; "three target variables that represent the number of views, clicks and comments that a specific 311 issue will receive"; "collected from 4 cities (Oakland, Richmond, New Haven, Chicago) ... span a period of 12 months (01 2012-12 2012)"; features: "the number of days that an issues stayed online, the source ... the type of the issue ... the geographical co-ordinates ... the city ... and the distance from the city center", one-hot encoded, rare indicators dropped. As published there: 1,137 rows x 23 features + 3 targets (`num_views`, `num_votes`, `num_comments`; "clicks" is `num_votes`).
- Use case: SeeClickFix or a city, when an issue is reported, predicts how much attention it will draw to rank which issues matter to citizens; fit approximate (the host names its aim, not the decision). Collection: issues reported through 2012; each row's date survives in the Mulan copy only through `daysUntilLastIssue` (days online until the extract, a value that encodes the report date, so `Time: Dated`; the Kaggle files keep a creation timestamp, unchecked), read at the extract (`Features: Read Later`); views, votes and comments accrue while the issue is online (`Target: Revised Later`: the newest issues have had the least time); type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] issues reported after the data, [ORDER.order] the report date rebuilt from `daysUntilLastIssue`; open: whether that rebuild holds (it is measured from one extract date), and whether 1,137 rows give three windows; a new city ([LOG.meets] a place the data does not contain) is the other reading, with only 4 cities.
- Siblings and duplicates: no other record of SeeClickFix, scpf/scfp or OpenML 41487/41555 (grep see.click, seeclickfix, scpf, scfp, 41487, 41555); no other 311 record found. Mulan siblings as in `concrete_slump_test`. External collections: the `multitarget_datasets` repository behind ScoringBench holds it (`data/tabular/dataset_mulan_scpf`, source `openml:41487`, at 6293f47), but its screen does not select it (`kci_screen_d2.csv`: `noncontinuous_target`, not selected), so the collection `ScoringBench (multivariate)` is not set; Mulan; OpenML.
- Better data: none found for the same targets (data scout, 2026-12-18): city SeeClickFix exports on data.gov (Philadelphia, Chapel Hill) carry no vote or comment counts; city 311 data fits another task (time to resolve). The screener's pointer stands: the original Kaggle See Click Predict Fix (2013, about 100x this 1% sample) is the better source of these rows, no record yet.
- Papers and pages: Kaggle competition (pages not readable without a sign-in); SeeClickFix blog, "Congratulations to winners of first ..." (2014-02, https://seeclickfix.blogspot.com/2014/02/congratulations-to-winners-of-first.html); 2nd-place code, https://github.com/beegieb/kaggle_see_click_fix (uses the summary and description text); Spyromitros-Xioufis et al., Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z.
- Metric: likely RMSLE over the three counts, the leaderboard metric as community code computes it (https://gist.github.com/jkuruzovich/7650448); the Evaluation tab was not read (no sign-in), so unconfirmed (MET-4 once read); for one shipped target `rmsle` on it; inputs none.
- Risks for /add-dataset: three count targets where the format ships one (views is the main one; votes and comments have 11 and 9 distinct values); `daysUntilLastIssue` is the exposure time that the target accrues over, read at the extract (LEAK-10: known at the prediction point only as zero; a target that grows with it); a 1% sample of a larger public set (the original is the better build); whether views and votes are popularity ranking (SEL-9) rather than a triage task, to weigh; the original files sit behind Kaggle's competition rules (a sign-in and the rules accepted).
- Priority: gap 0 (regression, temporal; domain civic/technology not thin as read), use case 0 (the host's aim, no decision named), source 0 (Kaggle with a named host, but this copy is Mulan's processed 1% sample), shape 0 (1,137 rows, one-hot columns), risk - (accruing target with its exposure as a feature, multi-target).
