# The metric that scores a task

Part 6b of the curation rules, under P6 (worth benchmarking) in [principles.md](principles.md), after
[task_probes.md](task_probes.md): a TP rule wins a conflict with a MET rule of the same strength. The rules of earlier
parts win over this file's rules in a conflict; within this file a rule wins over the rules below it of the same
strength. How to weigh, exceptions and amendments: [principles.md](principles.md).

Which metric a dataset declares, where it comes from, and how the data is made to fit it. The curator's aim (Lennart,
2026-10-21): "keep the best metric for the task that would have been used in practice". The metric the source used is
evidence of that, strong for a competition and weak for a paper that reported accuracy because it was the field's
habit. The rules come from the curator's decisions of 2026-10-21 and the metric sweep of that day over all 173
definitions of the TabArena v0.2 working copy (it proposed the source's metric for 106, a stand-in for 12 and the
fallback for 55; 21 of the 106 are accuracy, which these rules send back to the curator).

**Why this rank.** A metric problem never excludes a dataset: every task can be scored by a fallback, so a wrong
metric is always fixed in the definition and never reaches the remedy of exclusion that a validity problem (P1-P5) can.
It also follows the higher parts and never leads them. The use case (P3) says what the metric has to measure, and the
split (P4) follows the application: a metric is matched to the split, and the split is changed for a metric only when
the use case asks for the same change (MET-2).

The evidence base, cited by short name:

* **Provost et al. 1998**: F. Provost, T. Fawcett, R. Kohavi, "The case against accuracy estimation for comparing
  induction algorithms", ICML 1998 (the reading of D. Page's CS 760 course,
  <https://pages.cs.wisc.edu/~dpage/cs760/roc.pdf>). Accuracy assumes equal error costs and a known target class
  distribution, which most real tasks and most benchmark releases do not have (a stratified or re-balanced sample
  does not show the natural distribution); on ten UCI datasets no learner's ROC curve dominated, so an accuracy
  comparison picks a model that is better at one operating point only; without costs and class distribution, no
  single threshold number supports a strong claim, while ROC analysis holds for every cost and prior.
* **Vickers & Elkin 2006**: A. Vickers, E. Elkin, "Decision curve analysis: a novel method for evaluating prediction
  models", Medical Decision Making 26(6):565-574. The threshold probability p_t at which a patient opts for treatment
  states how they weigh a false positive against a false negative; the net benefit at p_t is
  TP/n - FP/n x p_t / (1 - p_t), and a model's value is read over the range of thresholds that are reasonable for
  the decision. (Paywalled here: read from the abstract and the method's well-known formula.)
* **Gneiting & Raftery 2007**: T. Gneiting, A. Raftery, "Strictly proper scoring rules, prediction, and estimation",
  JASA 102(477):359-378. A strictly proper scoring rule (log loss, the Brier score) has its unique optimum at the true
  predictive distribution, so it rewards honest probabilities; it is a loss that can be tailored to the problem at
  hand. A probability scored by a proper rule serves every later threshold and cost. (Paywalled here: read from the
  abstract and the paper's well-known results.)
* **McDermott et al. 2024**: M. McDermott, H. Zhang, L. Hansen, G. Angelotti, J. Gallifant et al., "A closer look at
  AUROC and AUPRC under class imbalance", NeurIPS 2024, <https://arxiv.org/abs/2401.06091>. AUPRC is not in general
  better than AUROC under class imbalance: AUROC weighs every mis-ordered positive-negative pair the same, AUPRC
  weighs the mistakes among the highest scores more, which favours gains in subpopulations with more positives and
  can widen disparities; the claim that AUPRC suits imbalance is mostly repeated without a source.

## Rules

### What the metric measures

**MET-1 (Must).** The declared metric scores the real task: the decision of the use case (USE-1), at the unit the
actor acts on, the way a practitioner would have chosen a model for it in practice. Look before falling back: the
competition's evaluation page, the task description, the paper that defined the task (which may be later than the
data's first publication: TableShift for anes_voting_2026, Chicco & Jurman 2020 for
sepsis_survival_minimal_clinical_records), and record where you looked. Every definition declares a metric with its
origin (MET-11); none is left to a silent default.

**MET-2 (Must).** Match the data, the metric and the real task. Before declaring a metric, check on the shipped data
that:
* its unit of evaluation exists in our data: per row, per patient, per customer, per era, per week, per instance;
* every input it needs ships as a column and is never a feature (a group, a time, a weight, an onset hour), except
  the task's own group or time column, which the metric reads where it is (blogfeedback: the time column's test day
  groups Hits@10; sat11's instance id; a stay's hour). An input that is also a valid feature, known at the prediction
  point for train and test rows alike, stays a feature and ships a second time as a scoring column, a copy the metric
  reads, so the scoring columns are the complete set of the extra data a metric needs, and no metric reads a feature
  (amended 2026-11-02, Andrej, on liberty_mutual_fire_peril_loss_cost's sum insured `var11` and
  noaa_afsc_bottom_trawl_survey_cpue's taxon; reworded 2026-11-05, Lennart: "duplicate as needed ... so we keep a
  clean set of extra data"). A value the models must not get (a rating's output such as a premium, or a realized
  amount at risk) is a scoring column only. The test fold holds what the metric reads:
  whole patient stays for a per-patient utility, several eras or weeks per window for a per-era correlation or a
  slope over weeks, enough positives for the top k, every class the cost matrix names;
* the metric means on our task what it meant on the source's: same target, same classes, same class balance. A task
  we changed (classes merged or dropped, a balanced sample replaced by the full release, duplicates removed) keeps
  the source's metric only when its meaning survives the change.

When the data falls short, adapt the data first if the use case agrees (ship the column, ship one row per alternative
of a selection, keep whole groups in a test fold, scale a fixed k to the fold); otherwise declare a stand-in or the
fallback. The split is never changed for a
metric against the use case (P4 wins; [splits.md](splits.md)). Cases: sepsis_prediction_1m (the 500k row cap trims
3,371 rows from a test fold and can cut a stay's hours; the challenge's utility needs whole stays),
home_credit_default_stability_1m (about 9 weeks per test window for a weekly slope), coil_2000 (k = 800 of 4,000
becomes the top 20% of each fold), emscad and taiwanese_bankruptcy_prediction (the paper's accuracy was on a 1:1
sample; the release is 4.6% and 3.2% positive), naticusdroid_android_permissions_dataset (balanced with 75%
duplicates in the paper, 35% positive after we dropped them), asp_potassco_classification (the source publishes the
runtimes of all 11 configurations, and one row per instance and configuration ships them, so the source's PAR10
replaces a stand-in on the fastest configuration's label).

**MET-3 (Must).** The declared metric is the one on the scale the task means (the source's scale: the price in
dollars, the area in hectares), and the target may ship on the scale a practitioner models it on (log of a price,
log1p of a count or a duration). The spec's `target_transform` (`log`, `log1p`, `log10`; `identity` by default)
states the shipped scale, and the metric is computed after the inverse of both the true values and the predictions,
so a metric on another scale is never declared by accident (MAE on a log target is close to a median relative error,
not an error in hectares). RMSLE on a log1p target is `rmsle` with `target_transform="log1p"`, not `rmse` on the
shipped values; `rmsle` without the transform on a log1p target logs it twice. The transform is the definition's
modelling choice; the metric follows the task (Lennart, 2026-10-21: "ship the target on the modelling scale, score
on the original scale"). A target whose inverse is not the scored quantity (sberbank_housing_market_forecasting
ships log price per square metre, the competition scored the price) keeps the metric that is exact on the shipped
scale. Cases: forest_fires (MAE in hectares, target shipped as log1p), allstate_claims_severity (MAE on the raw loss,
target shipped as log), diamonds (RMSLE on the dollar price, target shipped as log), the RMSLE competitions on a log1p
target (mercari_price_suggestion, pkdd_15_taxi_trip_time_prediction_ii_1m, nyc_taxi_trip_duration_1m,
ashrae_great_energy_predictor_iii_1m, santander_transaction_value, california_house_prices_2020).

### Whose metric to trust

**MET-4 (Should).** A competition's leaderboard metric is the source's metric: declare it. The organisers chose it for
their decision and every team optimised it (Kaggle, Zindi, DrivenData, PhysioNet/CinC, KDD Cup, an industrial
challenge). It is overruled only by MET-2 or on evidence that it is biased or wrong for the use case, from the source (a
metric the forum shows was gamed) or measured on the shipped splits, written in the notes with its numbers. A
competition that scored hard labels has fixed that the decision is a hard label, so its threshold metric (F1, a cost
matrix) is kept: methods choose their threshold on the training side. Cases: zillow_prize, mercari_price_suggestion,
amex_non_iid_1m, force_2020, g_research_crypto_forecasting_1m, numerai_v5_2_1m, rossmann_store_sales; overruled:
african_credit_scoring_challenge (2026-10-26). The weight of a competition's choice follows its standing: a metric set
by a company that acts on it (Kaggle's sponsored challenges, an industrial challenge) is overruled only as above; one
from a competition of lesser standing (an old one, or one run by a community or a research group) may be replaced by
the metric the task makes obvious (MET-11 `context`) when the measurements favour it, and between the two the call is
case by case (amended 2026-11-05, Lennart, on loan_default_prediction_imperial_college, Imperial College London's
2014 challenge).

**MET-5 (Should).** A paper's metric is the source's metric only when it is one deliberate choice: the paper names it
as the criterion it ranks, tunes or selects models by, or argues why it fits the decision. A paper that reports
several metrics side by side (accuracy, precision, recall, F1, AUC) without naming the one that decides has no unique
original: declare the fallback, and list the reported metrics in the reason. "If papers report multiple metrics, they
did not have a unique one and then we should fall back" (Lennart, 2026-10-21). A headline number in the abstract is
not by itself a deliberate choice. Cases: gallstone_disease and early_stage_diabetes_risk_prediction (accuracy with
precision, recall, F-measure: fallback), forest_fires (MAD and RMSE, ranked by MAD: kept), labour_inspection_compliance
(Sec. 6.5 argues precision at the median score is "the most important statistic": a deliberate choice),
open_soil_spectral_library (tunes and cross-validates by RMSE on log1p on the same cut, grades by CCC with RPIQ: the
tuning criterion kept).

**MET-18 (Should; narrows MET-4 and MET-5).** Score inside the group when the rows come in groups the actor works
within rather than chooses between, and the group alone carries most of the score.

The case it is for: the actor is handed one group and ranks what is in it. A protein and its candidate structures, a
gene and its guides, a cross and its progeny. They never pick between groups, because they already know which group
they are in.

Two conditions, both required:

1. the rows fall into groups, and the group is a column of the table;
2. the actor acts inside one group at a time, so the ranking of the groups is not a decision they make.

These are facts about the data and the use case, and they settle the metric where the source names none: it is then
the source's metric computed within the group, or `mean_group_pearsonr` on the group column where the source names
no metric at all, with the pooled score named as the original from context (MET-11).

A third condition, and only for overruling a metric the source deliberately chose:

3. a predictor that knows nothing but each group's mean beats the models under the source's own pooled score,
   where at least one of those models has its capacity or penalty chosen on the training side. An untuned baseline
   does not meet this: a model worse than it should be makes any group mean look strong, so the test would then
   measure our modelling effort rather than the task.

Condition 3 is the bar for narrowing MET-4 and MET-5, which exist so that a field's stated criterion is not
second-guessed on taste. Where the source states no metric, 1 and 2 are enough and the group-mean measurement is
reported as evidence of size rather than as a gate.

Why: a pooled score pays a model for ranking the groups, which the actor already holds at the prediction point,
while the decision is the ranking inside one group (MET-1, the real task; MET-2, the unit the actor acts on).

What the declaration reports either way: the share of the target's variance that lies between groups, and what the
group-mean predictor scores against the models under the pooled metric, naming the models and how their capacity
or penalty was set.

When it does not apply: the actor chooses between the groups, or the rows are one pool to them. Then the pooled
score stays.

Cases: protein_model_quality_rf_pcp, huesken_sirna_efficacy and wadden_sea_sibes_macoma_abundance enter on 1
and 2, their sources naming no metric the task would use; genomic_prediction_soy_yield is so far the only
one to need 3, since its source ranks by pooled Pearson's r deliberately. Each one's measurements are in
the table below. Considered and not applicable: asp_potassco_classification and sat11_hand_algo_runtime
have the shape, since the actor is handed one problem instance and ranks the solvers for it, but their
source metric already scores inside that group (PAR-k on the selected algorithm, with the instance as a
scoring column), so there is nothing to narrow.

**MET-6 (Should).** A threshold metric (accuracy or error rate, balanced accuracy, NER or BER, F1, precision, recall,
precision at k, a misclassification cost) is declared from a paper only when the source fixes the decision (the
threshold, the k, or the cost matrix) and the task acts on hard decisions at that point. Without them a hard-label
score measures the threshold a method happened to pick (0.5 by default) as much as the model, assumes equal costs and
the test class balance (Provost et al. 1998), and is coarse on small folds. Most papers on UCI-era data report
accuracy because the field did, not because the decision called for it: "In many cases, like all that used accuracy,
the author did not know better" (Lennart, 2026-10-21). Be critical, judge each case by the use case, and declare the
fallback when the paper's threshold metric is a habit. Competitions fall under MET-4. Cases: ljubljana_breast_cancer,
clock_protein_toxicity, credit_approval (accuracy or error rate, no threshold or costs: fallback proposed),
heart_disease (reliability with accuracy over thresholds: log loss from context since 2026-11-25, confirmed by Lennart
on 2026-11-29; the MET-6/7/8/11 Cases row), covertype (a single deliberate accuracy, hard labels per map cell: kept,
proposed).

**MET-7 (Should).** When the source fixes a cost matrix, a single treatment threshold or a k from its decision, declare
that metric (`cost_matrix`, `precision_at_k`): the costs are the use case. A threshold probability p_t at which an
actor acts states the relative harm of a false positive and a false negative, odds p_t / (1 - p_t) (Vickers & Elkin
2006), so the net benefit at one fixed p_t is a cost matrix. Score the mean cost per row, not the total, since our
folds differ in size from the source's test file. The cost is scored on hard labels (the method picks its threshold),
or on probabilities turned into the decision of least expected cost (for two classes, predict positive above
c_fp / (c_fp + c_fn)); the definition says which. Never invent a cost or a threshold: a source that gives a range of
costs or thresholds (a decision curve, cost ratios 1 to 5) fixes no single one, so its task is scored by a
threshold-free metric. Cases: credit_g (Statlog's 5:1 matrix), aps_failure (IDA 2016: 10 per false alarm, 500 per
missed failure), force_2020 (12 x 12 penalty matrix), taiwanese_bankruptcy_prediction (cost ratios 1 to 5: no single
matrix).

### What to prefer for the same goal

**MET-8 (Should).** For the same goal, prefer the probabilities. When no threshold metric is fixed (MET-6, MET-7) or
the source has no unique metric (MET-5), score classification by a strictly proper scoring rule or a ranking metric:
the fallback, `roc_auc` for binary and `log_loss` for multiclass tasks, `rmse` for regression. A strictly proper rule
is optimised only by the true probabilities (Gneiting & Raftery 2007), and a probability serves any threshold and cost
a user later picks; ROC AUC holds for every cost and class prior (Provost et al. 1998). A source that scores
calibration together with hard-label accuracy (Detrano 1989's reliability and percent correctly classified) asked for
probabilities. "Probabilities are often better metrics for the same goal" (Lennart, 2026-10-21).

**MET-9 (Should).** Class imbalance alone is no reason for the area under the precision-recall curve over ROC AUC
(McDermott et al. 2024). AUROC weighs every mis-ordered positive-negative pair the same; AUPRC weighs the errors among
the highest scores and moves with the prevalence (its floor is the positive share). Declare `average_precision` when
the source chose it as its criterion and the decision acts only on the top of the ranking (the few cases a team can
follow up); when the source fixes how many it acts on, `precision_at_k` says it directly (MET-7). An AUPRC whose
positive class is the majority, or whose floor is near its ceiling on our folds, resolves models poorly: evidence to
overrule it (MET-5, MET-4). Cases: sepsis_survival_minimal_clinical_records (PR AUC on the 92.6% majority class, floor
0.926, best 0.966: fallback proposed).

**MET-10 (Weigh).** Factors on a borderline call between the source's metric and the fallback:
* the source's track record: a competition > a paper that argues its metric > a paper that reports one metric > a
  paper that reports several;
* the resolution on our folds: a hard-label score on a few dozen test units moves in steps of a few percent (musk: 34
  molecules per fold);
* the ceiling: a metric near its best for every method no longer tells methods apart;
* whether our task is still the source's (MET-2): changed classes or balance weaken the source's claim;
* diversity: the metric is chosen per dataset, never as one call for a family of datasets, and when the call stays in
  doubt, the metric that adds diversity to the collection wins (Andrej, 2026-11-02).
* a new kind of score: a metric that scores something no metric of the library scores (a fixed base rate, the low
  false-positive region, a top-k, a cost) counts for it, as it adds to what the benchmark tests; the work of adding it
  (MET-12, MET-13) counts against no option.

### How to declare it

**MET-11 (Must).** Every metric has one origin, and the notes name the original whenever the declared metric is not
exactly it:
* **source**: what the source scored, computed on our data. A metric that ranks every pair of models the same by
  identity counts (ROC AUC for a binary normalized Gini, which is 2 x AUC - 1); the `definition` says the identity.
  A shipped scale is not an identity: it is the spec's `target_transform` (MET-3).
* **stand-in**: the source has a unique metric that cannot be computed on our data (inputs not published, a task we
  changed), and the closest metric computable on our data replaces it, whether or not the metric library holds it yet
  (a new one is added under MET-13); it names the original and why the original cannot be
  computed, and the closeness is measured on the shipped splits where possible (pooled Pearson within 0.0002 of
  per-era CORR, numerai_v5_2_1m).
* **context** (Lennart, 2026-10-21, diamonds): the source defines no metric, but the task makes one obvious, so the
  default would score the wrong thing; the reason says why (a price's error matters relative to the price, so
  `rmsle` on the price in dollars). Only when the context is clear; otherwise the fallback. Amended 2026-11-03
  (Andrej, loan_default_prediction_imperial_college): it also covers a source metric overruled under MET-2 or MET-4
  ("if the source metric is bad we don't want to use it"), when the task then makes one metric obvious; the reason
  names the overruled original and why.
* **fallback**: the source defines no metric, or none the task would use in practice (MET-5, MET-6, MET-9), and the
  task makes none obvious; roc_auc, log_loss or rmse by problem type. The reason says where we looked and, when we
  rejected the source's metric, which one and why.
* For a multiclass task, prefer log loss to a multiclass ROC AUC (one-vs-rest or one-vs-one averages): an average of
  binary rankings does not score the class probabilities a decision uses (Lennart, 2026-10-21,
  biogeographical_ancestry_prediction).

**MET-12 (Must).** Standard metrics carry their standard, scikit-learn style names (`roc_auc`, `log_loss`, `mae`,
`f1_weighted`, `average_precision`). A custom metric gets a general name for what it computes (`cost_matrix`,
`precision_at_k`, `weighted_pearsonr`, `mean_group_pearsonr`, `gini_stability`,
`normalized_early_detection_utility`), never a dataset's or a competition's name; the dataset's parts (the matrix,
k, the weights, the time offsets) are its parameters. One metric has one spelling across the collection. Cases:
force_2020's `force_2020_penalty_matrix` and amex_non_iid_1m's `amex_metric` renamed to general names.

**MET-13 (Must).** A custom metric is shipped with the dataset that needs it, as a reference implementation in the
shared metric library, in the same change. It is the fastest well-tested code available: a statistics library where it
covers the metric, otherwise vectorised array code, or for a competition whose official code is slow, the faster
versions posted in its discussions, checked. It is tested to equal the official implementation on random inputs (to 1e-9
or exactly), on one case computed by hand, and timed on 1M rows. A metric only one definition holds is never shipped: a
reader of the files could not compute it. A metric undefined at the edge of its prediction domain floors the
predictions, so a method gets a score rather than none (P6). The floor is a parameter the definition states, as practice
clips a model's output before scoring (Lennart, 2026-11-04, on bemtpl97: "in pratice we would also clip to a reasonable
number"): the lowest value the use case's actor acts on (a minimum premium, the smallest amount the source records),
stated with its fact, and never above the smallest plausible mean on the scale the metric scores (amended 2026-11-09,
Andrej: "I go with your suggestion to define it per dataset"; it replaces the convention of 2026-11-06, two orders below
the smallest plausible mean, under which a floor no actor acts on ranked squared-error fits by their near-zero
outputs), and the task probe reports the share of predictions at the floor.
The floor sets the scale of a deviance's worst error (above power 1 a Tweedie deviance's cost of a near-zero prediction
grows without bound), so `min_prediction` is a required parameter of `mean_poisson_deviance`, `mean_tweedie_deviance`
and `rescaled_mean_tweedie_deviance`, with no library default. A deviance gets no per-row cap: a cap makes the metric
improper (on fremtpl2 a cap of 10 binds on honest predictions for 4% of the claim rows and moves the best constant 8%
below the portfolio rate). A metric is stable at its edges (amended 2026-11-05, Lennart): any prediction a model can
make gets a finite score that does not depend on the row order (ties count by the mean over their orderings), a NaN or
infinite prediction is an error, and a fold or group the metric cannot score gives NaN or is left out by a stated rule,
never an infinite value or a number made of rounding noise. How in Data Foundry, with the checklist:
[definitions.md](../../knowledge-data-foundry/references/definitions.md), "Metrics" and "Metric stability".

### Rates over an amount at risk, and weights

**MET-14 (Should; applies USE-5; 2026-11-06, Lennart, on fremtpl2 and bemtpl97; amended 2026-11-08, Lennart, on
spanish_motor_insurance_2015_2018 and australian_vehicle_insurance_2004_2005).** A count or amount accrued over a
varying amount at risk (time on risk, vehicle-years, area swept) ships as the rate per unit when the decision prices or
maps per unit. The count or amount leaves the frame as a part of the target (LEAK-10), and, when the source releases the
count, `_clean` asserts that target x denominator rebuilds it; when the source ships only the rate, the notes say so
(amended 2026-11-08, Lennart: boreal_postfire_lichen_biomass and wadden_sea_sibes_macoma_abundance ship a density,
noaa_afsc_bottom_trawl_survey_cpue the counts that rebuild). A per-contract target stays when the planned term is
constant and known at the prediction point and the data record each contract to its end, a cut one included. A cut known
only at the policy's end leaves the target per contract when no feature set after the quote carries it and the cut
contracts claim per contract like the full ones; the notes give the share cut short and the most a price per year in
force would differ (spanish_motor_insurance_2015_2018: 2,055 of 37,090 cut by a lapse, a claim in 35.4% of cut and full
years alike, at most about 6% between annual and half-yearly payers). When the data observe each term only in part, as
an extract window that cuts the policies at its edges, the recorded amount is the window's, not the contract's, and the
rate ships weighted by the time observed (australian_vehicle_insurance_2004_2005: 98.1% of its policies observed for
part of their year, a model of the window scoring 0.057 Gini on the cost per contract against the GLM's 0.119). For
Poisson the rate weighted by its denominator is the source's offset model (MET-11). A weighted Tweedie deviance weights
the rate by v (the compound-Poisson convention); an offset on the total corresponds to weight v^(2-p) and is used only
when the source scores that form.

**MET-15 (Must; 2026-11-06, Lennart, on fremtpl2 and bemtpl97).** When a rate target's denominator is realized and the
decision's quantity is a sum over it (a premium earned pro rata, a book's claims), the denominator is the metric's row
weight (a weight scoring column read through the metric's `weight` input) and the task's `sample_weight`, never a
feature (LEAK-41). The rule fixes the weight, not the metric: the metric is chosen per table (MET-10). When the decision
is per unit of an equal-area map, per loan or per contract, the rate is scored unweighted and no sample weight is
declared. A declared sample weight is the metric's row weight, unless it is declared for training alone (MET-16). A
metric weight that is a function of the features (liberty_mutual_fire_peril_loss_cost's `var11_weight`,
g_research_crypto_forecasting_1m's asset `Weight`, boreal_postfire_lichen_biomass's `plot_weight`, superconductivity's
`composition_weight`) needs no sample weight: the weighted score's best prediction at each input is the unweighted one.
A unit weight that gives each unit one vote (MET-17) is for scoring only also when the inputs differ within the unit
(pancreatic_cancer_mouse_detection's `mouse_weight`, dementia_prediction's `person_weight`; amended 2026-11-08,
Lennart): it is no amount at risk, and it moves the best prediction only as far as a unit's number of rows tells about
the target given the inputs (a fit with the weight: dementia -0.004 log loss, SE 0.003; pancreatic -0.015 AUC). Either
way the bundle check `task_metric_weight_without_sample_weight` is accepted with that reason. Why: an unweighted fit of
the rate estimates E[N/v | x], not the rate E[N | x] / E[v | x] that breaks even per unit; on fremtpl2 that is 1.61
times the portfolio rate (0.1186 against 0.0738 claims per year), and it scores worse than the constant rate (0.26187
against 0.25342). Why the same column is a weight and never a feature (Andrej, 2026-11-09): a realized denominator is
part of the label. It is recorded with the outcome when the period ends, and the outcome can cut it short. So it is
known when the model is trained (past periods, all closed) and when it is scored (the test periods are closed too), but
not at the prediction point, where a quote prices the period before it runs. The model therefore predicts the rate,
which does not depend on the length still to come, and the length multiplies the rate afterwards: in the score, as in a
premium earned pro rata. The training rows' weights shape the fit; the test rows' are read by the scorer only, never
when predicting (LEAK-41; [definition_fields.md](../../knowledge-data-foundry/references/definition_fields.md),
`sample_weight`). The task summary says so in `known_at_scoring` (Lennart, 2026-11-09).

**MET-16 (Should; 2026-11-06, Lennart; amended 2026-11-12, Lennart).** A survey or design weight is never a feature. The
task is scored unweighted unless the use case is a population estimate; then one weight ships as a scoring column and as
the sample weight, and folds follow the design when it is known. A weight may also be declared for training alone, when
it says how much each row's label is worth to the fit while the decision counts the rows without it: a design weight
when sampling depends on the outcome (the notes name the sampling), or a label's precision (the number of replicate
measurements behind a mean). It is the task's `sample_weight`, a weight scoring column declared `fit=True,
used_by="training"` that the metric does not read, never a feature; its description says why it trains and why it does
not score. A harness fits every model with it like any sample weight and weights a validation loss by the metric's
weight (`validation_weight`), and the score cannot show whether a model used it. What a given harness supports today
(AutoGluon ties the training and the validation weight to one column) does not limit what a dataset declares. A unit
weight of our own that gives each unit one vote (MET-17) is no survey or design weight in this sense (2026-11-08,
Lennart). Cases: anes_voting_2026 (its nine survey-weight columns dropped from the features).

**MET-17 (Should; 2026-11-08, Lennart, on boreal_postfire_lichen_biomass, superconductivity,
pancreatic_cancer_mouse_detection, dementia_prediction, asp_potassco_classification and
video_transcoding_time_prediction).** When the source's rows come in units with unequal numbers of rows, the score
counts each unit once if the actor decides once per unit and the unit's further rows are repeats the source's protocol
made (the quadrats of a plot, the SuperCon entries of a composition, the bleeds of a mouse, the visits of a person).
Each row then weighs 1 over its unit's rows, through a weight scoring column the metric reads, for scoring only
(MET-15), and the rows stay (SPLIT-26); the task declares it as its `unit_weight` (the weight scoring column with
`unit=` the unit's column), so downstream tools weight their validation loss alike. The score stays per row when each
row is a decision of its own (an instance a solver selector runs, a job a scheduler places); the notes then say how
unequal the units are and how far one vote per unit moves the ranking. The weight changes how much a prediction counts,
never what one prediction is (SPLIT-23). A score that departs this way from the source's per-row score is declared from
context and names the source's score as the original (MET-11). Why: a unit the protocol happened to measure five times
would otherwise count five times in a decision the actor makes once; on the six cases one vote per unit ranks models at
Kendall tau 0.66 to 0.98 per split against the per-row score.

## Patterns

| The source | Declare | Rules |
|---|---|---|
| A competition's leaderboard metric, computable on our data | it (`Metric.source`) | MET-4 |
| A competition's metric that needs inputs we cannot ship | the closest computable (`stand_in`) | MET-2, MET-11 |
| A paper's one deliberate metric that suits the decision | it | MET-5 |
| A pooled score over groups the actor does not choose between, beaten by the group means | the metric per group, the pooled one named as the original | MET-18 |
| A paper reporting accuracy, precision, recall, F1, AUC | the fallback | MET-5 |
| A paper's accuracy, no threshold, no costs | the fallback, unless the use case acts on hard labels at equal costs | MET-6, MET-8 |
| A cost matrix or one treatment threshold fixed by the source | `cost_matrix` (mean cost per row) | MET-7 |
| A range of costs or thresholds | the fallback | MET-7 |
| A metric on the raw scale, a target shipped transformed | the metric with `target_transform` (the inverse before scoring) | MET-3 |
| RMSLE | `rmsle` with `target_transform="log1p"` on a log1p target | MET-3, MET-11 |
| A count or amount over a realized time on risk (an offset or weight in the source) | the rate per unit; the time on risk as the metric's row weight and the `sample_weight`, never a feature | MET-14, MET-15, LEAK-41 |
| No metric anywhere | the fallback, with where we looked | MET-1, MET-11 |

## Cases

Precedents: how a rule was applied. They never change a rule; an exception is listed with the fact that set it apart.
The rows marked `proposed` come from the metric sweep of 2026-10-21 and wait for the curator; the others are
decided.

| Rule | Dataset | Decision | Decisive evidence | Kind |
|---|---|---|---|---|
| MET-4 | loan_default_prediction_challenge | context `roc_auc`, source error overruled (2026-11-08, Myunghwan) | On the same nine folds, always Good accuracy 0.782051/AUC 0.5 versus matched untuned LightGBM 0.787698/0.694156 with train-only threshold selection. After the source departure was explained, the curator preferred discrimination for this bounded timely-settlement task (P3). This is a deliberate case-specific preference, not proof accuracy is invalid or an organizer ranking mandate; no costs or threshold are invented; excluded from release for redistribution restrictions on 2026-11-12 (Myunghwan) | exception |
| MET-10 (amended 2026-11-02, Andrej) | pricing_game_2016_french_fleet, the insurance tables of the zero-inflated batch | no family call on the metric: each table's metric is decided on its own, and in doubt for diversity (2026-11-02, Andrej) | the curator, declining a family-wide Gini form (frempl issue 4, spanish coverage issue 3) | applied |
| MET-4 | zillow_prize | `mae`, the competition's metric (2026-10-21) | Kaggle scored MAE on logerror; RMSE had been kept as the house default; 0.38% of the rows (absolute logerror above 1) hold 49.9% of the squared error | applied |
| MET-4, MET-12 | g_research_crypto_forecasting_1m | `weighted_pearsonr`, each row weighted by its asset's `Weight` (a scoring column), the competition's metric (2026-10-21) | Kaggle scored a Pearson correlation weighted by asset; under RMSE more signal can lose (on the splits of 2026-10-20 a model correlating 0.058 scored R^2 -0.0090, one correlating 0.049 +0.0004) | applied |
| MET-4, MET-12 | amex_non_iid_1m | `gini_top_capture` (top 4%, negatives weighted 20), per customer | the competition's M = 0.5 (G + D); the dataset-named `amex_metric` renamed; the official pandas code is slow on 460k customers | proposed |
| MET-4, MET-10 | african_credit_scoring_challenge | fallback `roc_auc`, Zindi's F1 overruled (2026-10-26, Lennart; `f1` declared 2026-10-21) | the host asked for "the probability of loan default" and had its top 10 bin "model outputs and probabilities" into risk categories, so the decision is a risk grade; the forum shows the F1 gamed by a hand-written rule (+0.07-0.10); with about 20 defaults per window one default moves F1 by about 0.05 | overrule |
| MET-4, MET-7, MET-12 | force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition | `cost_matrix` with the competition's penalty matrix (2026-10-21) | a published 12 x 12 penalty matrix over hard labels (11 x 11 after Basement was dropped); no standard metric ranks the same; renamed from `force_2020_penalty_matrix` | applied |
| MET-4 | digicow_farmer_training_adoption_challenge | `log_loss` (2026-10-21) | Zindi's rubric (log loss 0.75, ROC AUC 0.25 over the 7-, 90- and 120-day targets) scores targets the task does not ship; on the shipped 7-day target log loss carries 0.65 of 0.80 | applied |
| MET-11 | porto_seguro | `roc_auc` for the normalized Gini (2026-10-21) | for a binary target the normalized Gini is 2 x ROC AUC - 1, so the two rank models the same | applied |
| MET-4, MET-11 | numerai_v5_2_1m | `mean_group_pearsonr` on the `era` scoring column, Numerai's CORR per era (2026-10-21); it replaces the pooled `pearsonr` declared first the same day | RMSE ranked nine untuned models against CORR at Kendall tau -0.11, 0.11 and 0.39, and one LightGBM's predictions stretched by 3 lost to the constant 0.5 in every window: for a standardised target MSE = 1 - 2 s rho + s^2 for predictions of correlation rho and spread s, so on a low-signal panel RMSE rewards shrinkage, not signal; pooled Pearson was within 0.0002 of CORR per model | applied |
| MET-3, MET-11 | mercari_price_suggestion | `rmsle` on the price, the target shipped as log1p (`target_transform="log1p"`, 2026-10-21) | Kaggle scored RMSLE on the price | applied |
| MET-3, MET-5 | forest_fires | `mae` on the burned area in hectares, the target shipped as log1p (`target_transform="log1p"`, 2026-10-21) | Cortez & Morais 2007 fit on log1p(area), report MAD and RMSE on the area and rank by MAD (SVM with 4 weather inputs, MAD 12.71; the mean predictor has the best RMSE); MAE on the shipped log1p values would be another metric | applied |
| MET-5 | gallstone_disease | fallback `roc_auc` | Esen et al. 2024 report accuracy, precision, recall, F-measure and AUC; accuracy is the headline, none is named as the criterion | proposed |
| MET-3, MET-5 | open_soil_spectral_library | `rmsle` on organic carbon in weight percent, the RMSE of the shipped log1p values, origin `source`, not the fallback `rmse` in percent of the screening (2026-11-04, Lennart; the fact filed 2026-11-05, issue 8) | Safanelli et al. 2025 tune Cubist by RMSE on log1p (inner 5-fold CV) and report the 10-fold CV on log1p for exactly this cut (KSSL MIR organic carbon, n = 75,929, RMSE 0.114, CCC 0.995, the ossl-models performance table), with the laboratory and instrument the split keeps; their percent RMSE comes from independent sets, an instrument transfer the task does not test. Unlike forest_fires, whose paper ranks by one criterion (MAD), the ranking here is a compound grade (Lin's CCC with an RPIQ cut-off of 2), so the one criterion the source tunes and selects by is taken. Unlike gallstone_disease and heart_disease, which report several criteria side by side and name none as deciding (accuracy, precision, recall, F-measure and AUC; calibration and the percent correct over the thresholds 0.2 to 0.8), the source names its tuning criterion, so it has a unique original | applied |
| MET-18, MET-5 | protein_model_quality_rf_pcp | context `mean_group_pearsonr` on `protein_id`, not the fallback; written as an exception to MET-5 before MET-18 was the rule | the paper reports four metrics side by side, but the use case ranks one protein's candidates and pooled RMSE rewards a protein's typical quality (each protein's true mean beats LightGBM, 0.134 against 0.188); CASP scores per target | applied |
| MET-18, MET-5 | huesken_sirna_efficacy | context `mean_group_pearsonr` on `target_gene`, not the fallback; written as the second exception to MET-5 before MET-18 was the rule | the later papers report pooled correlation, MAE or AUC with no unique criterion, but the use case ranks guides within a gene and pooled RMSE rewards a gene's mean (knowing it cuts RMSE from 0.1582 to 0.1378; between-gene differences are 17.1% of the target's variance) | applied |
| MET-18 | wadden_sea_sibes_macoma_abundance | context `mean_group_normalized_rmse` on `survey_year`, not the pooled RMSE fallback; declared 2026-11-10, before MET-18 was the rule, and recorded as an application of it when the register was walked on 2026-11-27 | the use case is the map of one past survey, so the ecologist works inside one year and never ranks the years; the source names no metric (Lyashevska et al. 2016 check a map within one year by several measures side by side, and the SIBES pages define none), so conditions 1 and 2 settle it with no need for 3; pooled, 2014 alone holds 75.5% of the squared deviation and decides the ranking | applied |
| MET-18, MET-5, MET-11 | genomic_prediction_soy_yield | context `mean_group_pearsonr` on the biparental family, the source's pooled Pearson's r named as the original | Azodi et al. 2019 rank by pooled r "as it is the standard metric for GP performance", a deliberate choice; on the values that ship 55.7% of the target's variance lies between families, a family-mean oracle scores pooled r 0.69 against ridge's 0.23 and exactly 0 within a family, and the breeder already holds the family ranking (the non-recurrent parent's own trial yield predicts the family mean at r 0.94); the first case where the clause overrules a unique original rather than filling a gap | applied |
| MET-6 | ljubljana_breast_cancer | fallback `roc_auc` | every 1986-1988 paper reports accuracy only, without costs or a threshold; 30% recurrence on 286 rows | proposed |
| MET-6, MET-7, MET-8, MET-11 | heart_disease (the merged heart_disease_cleveland, _hungary, _va_long_beach) | context `log_loss` (the earlier `roc_auc` fallback reversed) | Detrano 1989 scores reliability (calibration in the large and by quintiles, p. 306) and the percent correctly classified over the thresholds 0.2 to 0.8 (p. 307): two criteria, no single threshold, no ROC analysis; its finding is the disease rate misjudged at a new hospital, which ROC AUC ignores and the split by hospital poses; Statlog's 5:1 matrix belongs to a later cut of the Cleveland file (PROV-8) | applied |
| MET-5, MET-8, MET-11 | gusto_i_mi_mortality | context `log_loss`, the case study's c statistic named as the original | Steyerberg and Vergouwe 2014 score calibration-in-the-large, the calibration slope, the c statistic and net benefit side by side, none deciding, and note that "the c statistic is insensitive to systematic errors in calibration"; the treatment choice acts on the absolute risk (regional death rates 5.3% to 8.4%) | applied |
| MET-7 | credit_g | `cost_matrix` (bad as good costs 5, good as bad costs 1), scored from probabilities by the least expected cost (2026-10-21, Lennart) | Statlog's cost matrix in german.doc and the Statlog book's average cost; from probabilities, the Bayes decision is p(bad) > 1/6 | applied |
| MET-7 | aps_failure | `cost_matrix` (false alarm 10, missed failure 500), mean per row, kept (2026-10-21, Lennart) | the IDA 2016 challenge scored total cost on its 16,000-row test file; ROC AUC is at 0.99 | applied |
| MET-2, MET-7 | taiwanese_bankruptcy_prediction | fallback `roc_auc` | Liang et al. 2016: average accuracy on a 1:1 sample (the release is 3.2% bankrupt) and a cost with ratios 1 to 5: no single matrix | proposed |
| MET-9 | sepsis_survival_minimal_clinical_records | fallback `roc_auc`, PR AUC named as the original | Chicco & Jurman 2020's "principal indicator" is PR AUC with Alive (92.6%) as positive: floor 0.926, best 0.966 | proposed |
| MET-2, MET-12 | sepsis_prediction_1m | `normalized_early_detection_utility` with `Patient_ID` and `Hour` as scoring columns, after the data checks | the PhysioNet/CinC 2019 utility is per patient and hour around onset; the 500k cap trims 3,371 rows from a test fold and can cut a stay: check every test stay is whole and the onset hour is derivable; renamed from `PhysioNet2019UtilityFunction` | proposed |
| MET-4 | expresso_churn_prediction_1m | `roc_auc` kept (2026-10-21, Lennart) | the first competition (UmojaHack Ghana 2020) scored log loss, its 2021 re-run on the same files ROC AUC | applied |
| MET-4, MET-6 | hiva_agnostic | `balanced_accuracy` kept (2026-10-21, Lennart) | the challenge most likely ranked by the balanced error rate on hard labels (not verified) | applied |
| MET-7 | coil_2000 | `precision_at_k` kept (2026-10-21, Lennart) | CoIL 2000 counted the policy owners among the 800 customers selected from 4,000 | applied |
| MET-4 | rossmann_store_sales | `rmspe` kept (2026-10-21, Lennart) | Kaggle scored RMSPE, now a custom metric of `data_foundry.metrics` | applied |
| MET-1, MET-11 | churn_telco_south_asia | fallback `roc_auc` kept (2026-10-21, Lennart) | the first publication (closed access) could not be read; no metric is known | applied |
| MET-2 (amended 2026-11-02, Andrej), MET-1, MET-12 | blogfeedback | `mean_group_top_k_overlap` (k = 10) with the time column `basetime_day` as its group, Buza's Hits@10 per test day (2026-11-02, Andrej) | the source scores each test day's top 10; the day is the task's time column, which the metric reads where it is, as sat11 reads its group column | applied |
| MET-2 (amended 2026-11-02, Andrej), MET-4 | liberty_mutual_fire_peril_loss_cost | the competition's `normalized_weighted_gini`; `var11` stays a feature and its copy ships as the weight scoring column (2026-11-02, Andrej; the copy 2026-11-05, Lennart) | `var11`, the sum insured, is a policy characteristic the host shipped in the test file for every team, set at underwriting and known for train and test rows alike; on a weighted Gini the best order is by expected loss whatever the weights, and as a feature it moved an untuned model's score by -0.010 (within fold noise) | applied |
| MET-2, MET-11 | asp_potassco_classification | the source's `par_k` (PAR10 of the configuration predicted fastest per instance) in place of the stand-in log loss on the fastest configuration's label | the stand-in's reason, the 11 runtimes per instance not shipped, came from the layout, not the source: ASlib publishes them, and one row per instance and configuration ships them, the anonymised instance as the metric's `group` scoring column; the label had scored a pick 0.05 s slower as wrong as a timeout, and 96% of the single best configuration's PAR10 comes from timeouts | applied |
| MET-13 (amended 2026-11-05, Lennart) | the metric library (`gini_top_capture`, `par_k`, the correlations, the normalized Ginis, `mean_group_normalized_rmse`, `mean_group_top_k_overlap`, `gini_stability`, `rmsle`, `mape`, `mean_tweedie_deviance`, `normalized_early_detection_utility`) | every metric checked against the stability checklist on edge cases: tied predictions now count by the mean over their orderings (`gini_top_capture`, `par_k` had taken the row order), a constant prediction of a correlation scores 0, NaN predictions raise, and folds or groups the metric cannot score give NaN or are left out | a constant 0.1 group gave `mean_group_normalized_rmse` 1.2e17 from rounding; `normalized_gini` raised `ZeroDivisionError` when every loss was equal; `gini_top_capture` scored 0.447 or 0.420 on the same tied predictions in two row orders; a 6-row day lifted a random model's top-3 overlap from 0.2 to 0.6; the sepsis utility gave -inf on a fold without a septic patient | applied |
| MET-14, MET-15, MET-13 (2026-11-06, Lennart) | fremtpl2 | claims per year insured (`ClaimNb / Exposure`, uncapped); `Exposure` the weight scoring column and the `sample_weight`, never a feature; `mean_poisson_deviance` weighted by `Exposure`, `min_prediction=1e-4` claims per year, origin `source` | `Exposure` as a free feature gained 0.0040 (25% of the skill) and was never better at quotation; the weighted rate deviance equals the source's mean count deviance (Noll et al.) times n / sum(Exposure) on every fold (1.891 on the full frame), so models rank the same | applied |
| MET-14, MET-15, MET-13 (2026-11-06, Lennart) | bemtpl97 | claims per year insured (`nclaims / expo`); `expo` the weight scoring column and the `sample_weight`, never a feature; `mean_poisson_deviance` weighted by `expo`, `min_prediction=1e-4` claims per year (the floor of 1e-6 on the expected count, 2026-11-04, moved to the rate scale), origin `source` | `expo` as a free feature gained 0.0043 (17% of the skill) and was 0.0002 to 0.0011 worse at quotation; Henckaerts et al. score the count deviance of the prediction e x f (Eq. 5); this score is that deviance times n / sum(expo) (about 1.12), so models rank the same | applied |
| MET-14, MET-15 (2026-11-06, Lennart) | australian_vehicle_insurance_2004_2005 | claim cost per year insured (`claimcst0 / exposure`, identity scale); `exposure` the weight scoring column and the `sample_weight`, never a feature; `normalized_weighted_gini` on the rate (from context) | on claim counts 47 to 82% of a free model's gain over the null is the leak the row Gini hid; with the weight, reading `exposure` adds +0.09 to +0.12 weighted Gini on 9 of 9 shipped splits, and 1/exposure alone scores 0.205; kept on 2026-11-08 (Lennart, review issue 8 (a)) under the clause's window sentence: the extract's window records 98.1% of the one-year contracts only in part (0.469 of a year per contract on average), so the recorded cost is the window's; a model of the window scores 0.056 Gini on the cost per contract (GLM 0.124) and -0.034 on the cost per year | applied |
| MET-14, MET-15 (2026-11-06, Lennart; scale 2026-11-08, Lennart) | frempl_french_motor_personal_line | the loss per realized year, on the identity scale since 2026-11-08 (log1p before; its issue 7 (b): of CLEAN-16's two remedies only the identity scale keeps the length to 31 December, the part known at the start that LEAK-41 ships as its own column); the realized length the weight scoring column and the `sample_weight`; `ordered_lorenz_gini` with `per_unit=True` (the unnormalised CAS Gini on the rate) until 2026-11-09, then `normalized_weighted_gini` (Andrej, its issue 11: the same order of models on every fold, on the 0-to-1 scale of australian_vehicle_insurance_2004_2005 and spanish_motor_insurance_coverage_level_2022_2024) | under the rate a weighted constant scores 0; the honest Tweedie fit scores 0.183, squared error on the rate 0.154 (led by the tail of records as short as a day), 1/length alone 0.184 (LEAK-41's weight-alone score for a Gini; unnormalised); normalized on 2026-11-09: 0.178, 0.146 and 0.191 (other fit settings; the perfect order's Gini 0.959 to 0.966 per fold) | applied |
| MET-14, MET-15 (2026-11-06, Lennart) | pricing_game_2016_french_fleet | the claim charge per vehicle-year over the realized `Exposition_au_risque`; the realized period the weight scoring column and the `sample_weight`; `normalized_weighted_gini` (stand-in) | the honest weighted Tweedie fit scores 0.114 / 0.158 / 0.190 against 0 for the weighted constant; the windows' training sides are open (its issue 6) | applied |
| MET-15 (2026-11-06, Lennart) | spanish_motor_insurance_coverage_level_2022_2024 | `actual_exposure` stays the weight of `normalized_weighted_gini` on the log1p rate and becomes the `sample_weight`; the earned premiums are annualised; `total_exposure` dropped (LEAK-41) | the weighted fits score 0.317 (Tweedie and L2 on log1p); no proxy of the cancellation gains beyond noise through the premiums' values (0% to 6% of the leak reference); their decimals marked a cut year (ROC AUC 0.965) until the premiums were rounded to the cent on 2026-11-08 (review issue 7, Lennart; 0.565 after, the decimal counts' gain +0.0001 under weighted Tweedie); exposure as a free feature gains +0.033 under Tweedie | applied |
| MET-14 (2026-11-06, Lennart) | spanish_motor_insurance_2015_2018 | the per-contract target stays: every first year has a planned term of exactly one calendar year, known when it is written; 2,055 of 37,090 are cut short; the clause amended 2026-11-08 (Lennart), a price per year in force differing by at most about 6% (0.992 / 0.936 of the year in force for annual and half-yearly payers) | per contract cut years claim as full years (35.4%), per year at risk 1.9 times as often; the written annual premium is not prorated, so no feature set after the quote carries the cut; the quote-time factors predict it through risk selection (ROC AUC 0.71, mostly `Premium`), which LEAK-41 allows | applied |
| MET-14, LEAK-41 (2026-11-08, Lennart) | allstate_claim_prediction_challenge_1m | the renewal book: only the cars on the policy at the start of 2006 (insured in 2005 too; 2,754,936 of 4,447,729 vehicle-years) stay, filtered on a fact of 2005 known at the renewal, never on presence in 2007 (review issue 6 (B)); where no exposure exists to build a rate, the remedy ladder's filter, not an exception | the 38.1% of cars that joined during 2006 claim per row at 0.46 and 0.54 times the same cars' 2007 rate (0.98 for the carried cars), so they are part years of unknown start; their flag alone scored 0.046 to 0.052 Gini of the full model's 0.058 to 0.102; on the book untuned LightGBM scores 0.106 / 0.091 / 0.061 against 0 for the dummy | applied |
| MET-14 (2026-11-08, Lennart) | allstate_claim_prediction_challenge_1m | the per-contract target stays where a claim ends a car's cover (a write-off or a replacement): the clause as amended 2026-11-08 confirmed for a cut the claim causes (review issue 7 (A)), distinct from spanish_motor_insurance_2015_2018's lapses; without dates a cut cannot be told from a non-renewal, so the notes bound the share cut short (at most 39.3% of the renewal book's cars not seen in 2007; 15.8% of the cars of households that continued gone) and say the most a price per year would differ cannot be bounded without an exposure | the cut cars claim more per contract, not like the full ones (1.39% against 0.72% for cars insured since 2005 whose household continued into 2007), because the claim causes the cut; no feature set after the quote carries it (the in-year vehicle count dropped; `household_vehicles_carried` counts the cars of 2005 whatever their claims); counted per contract, the claim that ended the cover is the insurer's cost of the cover it wrote, counted once, and no rate can be built without an exposure | applied |
| MET-1, MET-15, SPLIT-23 (2026-11-08, Lennart) | boreal_postfire_lichen_biomass | the fallback `rmse` on kg/ha weighted by `plot_weight`, 1 over the plot's number of quadrats (0.2 in NT, 0.5 in SK), so each survey plot counts once; a weight scoring column for the metric only, no `sample_weight` (`task_metric_weight_without_sample_weight` accepted: a function of `jurisdiction`); the first weight that gives each unit one vote when units have unequal numbers of rows | every input is constant within a plot, so a model predicts one value per plot; unweighted, an NT plot (5 quadrats) counted 2.5 times an SK plot (2), a weighting the two survey protocols set, while the planner acts on stands; the weighted score ranks models exactly as the RMSE of the plot means with each plot counted once (tau 1 on 30 of 30 splits), and against the per-quadrat RMSE at tau 0.81 per split (two pairs swap, within noise) | applied |
| MET-1, MET-11, MET-17 (2026-11-08, Lennart) | superconductivity | the source's per-entry RMSE (Hamidieh 2018) overruled on the unit: `rmse` weighted by `composition_weight`, 1 over the composition's SuperCon entries, declared from context with the original named, and the task's `unit_weight`; scoring only, no `sample_weight` | every input is computed from the formula (equal within 2,416 of the 2,422 multi-entry compositions, within 3e-15 in the other 6), so a model predicts per composition and the scientist decides per composition; 15,164 compositions of 1 to 110 entries, the 2,422 with several holding 40% of the rows; Stanev et al. (2018) count each material once; ranks 8 untuned models like per entry at tau 0.98 per split (lowest 0.93) and 0.93 for the mean ranking | exception |
| MET-1, MET-15, MET-17 (2026-11-08, Lennart) | pancreatic_cancer_mouse_detection | the fallback `roc_auc` weighted by `mouse_weight`, 1 over the mouse's serum samples, each sample still read on its own; the task's `unit_weight`; scoring only, no `sample_weight`, although the weight does not follow from the inputs | 73 mice of 1 to 6 samples (median 2), the label the mouse's, each mouse one patient; tau 0.66 per split (lowest -0.07, on 24 test mice) and 0.86 for the mean ranking; training with the weight -0.015 ROC AUC (SE 0.006, lower on 39 of 60) | applied |
| MET-1, MET-15, MET-17 (2026-11-08, Lennart) | dementia_prediction | the fallback `log_loss` weighted by `person_weight`, 1 over the person's visits, follow-ups still scored as first visits; the task's `unit_weight`; scoring only, no `sample_weight` | 150 people of 1 to 5 visits, the clinic acts once per person; tau 0.94 per split (lowest 0.71) and 1.0 for the mean ranking; first visits only was the alternative (tau 0.87, 48 to 52 scored visits per fold); training with the weight -0.004 log loss (SE 0.003, within noise) | applied |
| MET-1, MET-17 (2026-11-08, Lennart) | asp_potassco_classification | per instance, unweighted, with a note on the imbalance | each instance is a decision of the selector; the held-out unit is the problem class, and the largest 10% of the 96 classes hold 51% of the instances; one vote per class ranks at tau 0.86 per split and changes the best model on 13 of 30 | applied |
| MET-1, MET-17 (2026-11-08, Lennart) | video_transcoding_time_prediction | per job, unweighted, with a note on the full-grid videos | each job is a decision of the scheduler; 80 of 1,099 videos (the experimenters' grid of 841 settings) hold 97.8% of the jobs, and one vote per video would give the 1,018 single-job videos 93% of the weight; tau 0.90 per split | applied |
| MET-13 (2026-11-08, Lennart) | pricing_game_2017_french_mtpl | `min_prediction` 0.1 EUR, two orders below the smallest plausible mean policy cost (16.8 EUR), in place of Andrej's 1 EUR (2026-11-03); a convention of the collection, not of the source, kept because the rule says so and open to change with the rule | task probe (5 of 9 splits): random forest 62.22 against the constant's 63.10, 0.1% of its predictions at the floor; linear 81.97 (6.7%) and LightGBM 90.30 (3.8%), against 66.28 and 70.90 at 1 EUR; the best family does not move | applied |
| MET-1, MET-11, MET-13 (2026-11-08, Lennart) | noaa_storm_events_damage | the target in dollars (`property_damage_usd`, no `target_transform`: CLEAN-16), scored by the mean Tweedie deviance at power 1.5 from context with `min_prediction` 1 dollar; supersedes RMSLE (Andrej, 2026-11-03: issue 3 A for the triage actor, checked again when issue 5 made the planner the actor) | the actor changed to the planner, who sums the expected damage of events: the deviance is minimised by the mean, RMSLE by a geometric mean that understates the sum (its best constant for 2024 is $16 against a mean of $355,555); trained each for its own metric the two pick different models in 3 of 3 windows; the floor is two orders below the cheapest event type's training mean ($909, Dense Smoke), rounded down to a power of ten; under the deviance the task probe flags `no_signal` and a Tweedie-fitted LightGBM beats the mean per event type clearly in one window of three (open: review issue 10) | applied |
| MET-11, MET-13 (2026-11-08, Lennart) | pricing_game_2016_french_fleet | `rescaled_mean_tweedie_deviance` (new: each scored set's predictions multiplied by sum(w y) / sum(w p), then the exposure-weighted Tweedie deviance; power 1.5, `min_prediction` 0.1 per vehicle-year), the stand-in for the game's market in place of the normalized weighted Gini (issue 8 (B): "Agree. GO with the change in metric and use it going forward"); the stand-in for a pricing game whose market rescales every tariff by one uniform factor, for later datasets of that kind | the game scaled every player's premiums to one total before each insured went to the cheapest, rewarding the relative prices, order and spread; in a simulation of that market it picks the two-player winner in 76 of 84 pairs on the windows of 2013 against 44 for the Gini (21 ties: a Gini cannot see a change of spread), 225 of 252 against 128 on the contract folds; it separates a Tweedie GLM from the constant on every fold (1.39, contract-bootstrap SE 0.46; on the folds after issue 9's join of 2026-11-08: 217 of 252 against 136, and 1.06, SE 0.65, ahead on all 9 folds, beyond 2 SE on 5) and scores an untuned LightGBM below the constant; what sets it apart from australian_vehicle_insurance_2004_2005 and spanish_motor_insurance_coverage_level_2022_2024, which keep the Gini: a market that rescaled uniformly, with the closeness measured; the factor reads the scored rows' labels, so a validation fold works the same way | applied |
| MET-1, MET-17 (2026-11-09, Andrej) | noaa_storm_events_damage | the mean Tweedie deviance weighted by `cell_weight`, 1 over the entries of the entry's county or zone, event type and year (`cell`); the task's `unit_weight`; scoring only, no `sample_weight`; an extension of the rule from repeats of one decision to entries whose dollars add | a mitigation planner decides per jurisdiction and hazard on a year's expected loss (44 CFR 201.6, FEMA's planning guide, the National Risk Index); 11,765 to 12,676 cells per test year of 3.5 to 3.7 entries, 88% of the test entries sharing a cell; summing each cell's dollars and predictions would need a `sum` aggregation the scorer lacks; one vote per cell ranks 8 models as the cell sums do (tau 1.00, 0.86, 1.00) and against per entry at tau 0.86, 0.79, 1.00; the weight moves the best prediction to the cell-weighted mean (training mean $863,406 weighted against $453,533), yet training tuned LightGBM with it scored worse in 3 of 3 windows | applied |
| MET-13 (2026-11-09, Andrej) | noaa_storm_events_damage | `min_prediction` $10, the smallest damage the source records, in place of the $1 (Lennart, 2026-11-08) that the two-orders formula gave from the $909 training mean of the cheapest event type | none of the 268,670 entries with damage lies between $0 and $10 (423 at $10, 0.17% below $100); a planner reads $1 and $10 as the same nothing; no prediction of a Tweedie-fitted LightGBM or CatBoost, a Tweedie GLM or the means falls below $10 and their scores are the same at $1 and $10; a squared-error LightGBM has 1.7% to 2.3% below and scores 12,103 at $10 against 22,656 at $1 (2023) | applied |
| MET-1, MET-11 (2026-11-10, Andrej) | wadden_sea_sibes_macoma_abundance | `mean_group_normalized_rmse` over the 15 survey years on the density (after the inverse of log1p), from context, with `survey_year` (the year of `date`) as the group scoring column; the original named is RMSE on the density pooled over the years, the fallback of 2026-11-02; each survey's map one vote, as noaa_afsc_bottom_trawl_survey_cpue gives each species' map | the use case is the map of one past survey and the source checks a map within one year; pooled, 2014 (spat patches, yearly SD 2,899 per m2 against 93 in 2008) held 75.5% of the squared deviation; 8 untuned models on the 9 splits ranked at Kendall tau 0.51 between the pooled and the per-year score, and LightGBM fit by squared error on the density beat the constant pooled but not per year; the Tweedie LightGBM was first under both; within a year a few dense cores still weigh most (the 10 densest a median 55% of a year's squared deviation) | applied |
| MET-11, MET-12, MET-13 | phreshphish_phishing_pages | `average_precision_at_base_rate` (new: average precision with each negative weighted n_pos / n_neg * (1 - base_rate) / base_rate, so the positives are `base_rate` of the weight; here 0.01, each benign page weighted so phishing pages are 1%), the stand-in for the source's average precision on subsets of its test split at fixed phishing rates of 0.05% to 5%, in place of the fallback `roc_auc` (issue 1, c: "Average precision at 1% phishing") | the source's subsets come from its test split, after our data end, and our windows hold 13.5% to 38.0% phishing, a share set by the collection; on the shipped windows the reweighted score equals the mean over 100 subsets drawn to 1% within 0.005, without the draw's noise (0.017 to 0.034 per subset); on seven untuned models it ranks them alike across the three windows (Kendall tau 0.94, as the partial ROC AUC up to a 1% false-positive rate), ROC AUC does not (0.75); one rate, not the mean over 0.1%, 1% and 5%, since at 0.1% the score rests on 22 to 40 benign pages per window | applied |

## In Data Foundry

How a definition declares the metric (`Metric.source`, `Metric.stand_in`, `Metric.fallback`), the scoring columns and
the spec in the container, and how to add a custom metric to `src/data_foundry/metrics.py` and test it:
[definition_fields.md](../../knowledge-data-foundry/references/definition_fields.md) (`metric`) and
[definitions.md](../../knowledge-data-foundry/references/definitions.md), "Metrics".
