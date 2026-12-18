---
unique_name: polymer_test_plant
name: Polymer test plant, 4 product properties from 10 process measurements (Ungar chemdata)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Anonymized
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- Tiny Data
original_source: Other
domain: industry & manufacturing
problem_type: Regression
source_links:
- ftp://ftp.cis.upenn.edu/pub/ungar/chemdata/
- https://arxiv.org/abs/math/0608576
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1: 61 runs of a polymer test plant, 10 controlled process variables and 4 product properties whose names are withheld "due to confidentiality reasons"; tiny, anonymized, multi-target, and the only download (Ungar's UPenn FTP) no longer answers.
- Source: the chemdata archive of Lyle Ungar, University of Pennsylvania (ftp://ftp.cis.upenn.edu/pub/ungar/chemdata/), used by De Veaux, Psichogios and Ungar (1993, MARS against neural networks; not opened, attribution from the batch brief) and in Borchani et al. 2015 (survey on multi-output regression). Krämer, Boulesteix and Tutz, "Penalized partial least squares based on B-splines transformations" (2006, https://arxiv.org/abs/math/0608576): the data "come from a polymer test plant" with p = 10 predictors, four responses and n = 61, downloadable from that FTP; the predictors are "measurements of controlled variables in a polymer processing plant (e.g. temperatures, feed rates ...)", and "no more details on the variables are given due to confidentiality reasons". The batch brief mentions 41 or 61 rows; Krämer et al. give 61 (Borchani's count unchecked).
- Use case: a process engineer sets the plant's controlled variables to reach product specifications; ours, the source names none; fit approximate (anonymous variables of one test plant). Collection: plant runs, no dates published (`Samples: Unknown`); type Experimental Results.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new run of the same plant and [EXP.repeated] unknown; open: whether the runs are a sequence in time (then the Order and windows step), and what the rows are at all.
- Siblings and duplicates: no record of this data (grep polymer, Ungar, chemdata; the polymer records are property catalogues such as `bicerano_polymer_tg`, another task). External collections: Borchani et al. 2015 survey; not on OpenML, Mulan or the ScoringBench multivariate set as far as checked.
- Better data: no open hit (data scout, 2026-12-18); existing records hold the same kind of task (process measurements to product quality) at larger size: `tablet_manufacturing_batch_quality` (1,005 batches), `mining_flotation_silica_quality`, `sulfur_debutanizer`.
- Papers and pages: De Veaux et al. 1993 (not opened); Krämer et al. 2006 (leave-one-out error of PLS, penalized PLS and GAM per normalised response); Borchani, Varando, Bielza and Larrañaga, "A survey on multi-output regression", WIREs Data Mining and Knowledge Discovery 5(5):216-233 (2015).
- Metric: Krämer et al. 2006 report leave-one-out mean squared error on normalised responses, per response (one of several methods compared, habit); so the fallback `rmse` on one response (MET-1); inputs none.
- Risks for /add-dataset: **how the data is fetched**: the FTP timed out on 2026-12-18 and the Wayback Machine holds no capture of `ftp.cis.upenn.edu/pub/ungar/chemdata/`; no mirror found (two web searches), so it is `blocked on data` unless the authors or a paper's supplement supply it; 61 rows (`Tiny Data`, TP-5); variables withheld (`Anonymized`); `Multi-target` (one of four responses).
- Priority: gap 0, use case 0, source 0 (a paper names it; the variables are not documented), shape - (61 rows), risk - (no download, anonymized); floor 1.
