# The split protocol: rows, splits and the row budget

How a v2 dataset of the TabArena v0.2 working copy turns its rows and groups into the splits a model is trained and
scored on, from the definition to the fit. It implements the split rules of knowledge-curation
([splits.md](../../knowledge-curation/references/splits.md)); how to declare the splits in a `dataset.py` is in
[definitions.md](definitions.md). The code is
[`src/data_foundry/definition/splits.py`](../../../../src/data_foundry/definition/splits.py) (the protocol),
[`src/data_foundry/checks/protocol.py`](../../../../src/data_foundry/checks/protocol.py) (its numbers and checks),
[`src/data_foundry/sampling.py`](../../../../src/data_foundry/sampling.py) (the train sampler) and the base class in
[`src/data_foundry/definition/dataset.py`](../../../../src/data_foundry/definition/dataset.py); the working copy sets
its budget once in [`collection.py`](../../../../datasets/_dev/tabarena-v0pt2/collection.py).

- Every task has at least 3 test folds: IID and grouped data get repeated 3-fold cross-validation, temporal data at
  least 3 time windows.
- IID and grouped tasks get 20, 10, 3 or 1 repeats by the units on the train side, at any size of the frame: the
  groups when one label covers a group, else the scored units (set by the metric's `group` input) when all rows of
  each are in one group (SPLIT-33), else the rows.
- The row budget (1M train, 500k test rows per split) applies after the split, and only to a version named
  `<name>_1m`: its container caps each test side, and the benchmark samples the train side before each fit.
- A definition declares no budget; the build refuses a name that does not match what its splits need.
- The folds, the repeats and the budget are defaults: a dataset whose task needs other splits deviates on purpose and
  says why ([Defaults and deviations](#defaults-and-deviations)).

## The decision tree

```mermaid
flowchart TD
    A["A definition in the working copy, on its full frame"] --> Q1{"Which regime?"}
    Q1 -->|IID| U1["Unit: a row"]
    Q1 -->|Grouped| U2["Unit: a group if labels='per_group',<br/>else a scored unit if all its rows are in one group,<br/>else a row; folds keep groups whole"]
    Q1 -->|Temporal| W["At least 3 windows, newest last;<br/>train side: every earlier row minus the gap"]
    U1 --> R["Repeats of 3-fold CV by the units on the train side (2/3):<br/>under 500: 20 × 3 = 60 splits<br/>under 2,500: 10 × 3 = 30 splits<br/>under 250,000: 3 × 3 = 9 splits<br/>otherwise: 1 × 3 = 3 splits"]
    U2 --> R
    W --> S["One split per window"]
    R --> Q2{"A train side over 1M rows,<br/>or a test side over 500k?"}
    S --> Q2
    Q2 -->|No| N["Name: name<br/>splits as drawn, no budget recorded"]
    Q2 -->|Yes| Y["Name: name_1m<br/>each test side cut to 500k in the container,<br/>train sides kept whole,<br/>row_budget and train_sampling recorded"]
    N -.->|"named _1m"| E1["Build stops: take the dataset fully"]
    Y -.->|"no _1m in the name"| E2["Build stops: it names the folder to make"]
    N --> F1["Fit on the whole train side"]
    Y --> F2["Fit on 1M train rows the benchmark samples,<br/>score on the stored test side"]
```

**Splits.** IID: stratified 3-fold cross-validation over the rows. Grouped with `per_group` labels: the folds are
drawn over the groups and stratified by each group's label. Grouped with `per_sample` labels: shuffled group k-fold, a
new draw per repeat. Temporal: the windows of `TemporalSplits`, one split each. Every split and sample uses the seed
4267.

**The `_1m` version.** It reads the raw files of `<name>` and gets the budget from `collection.py` by its name. Each
test side keeps at most 500,000 rows: stratified rows (IID), whole groups (grouped), rows or whole time values
(temporal). In IID and grouped folds the test rows over the cap train in that fold; a temporal frame keeps only the
rows some split uses. For IID and grouped data this happens above about 1.5M rows (3 × 500k); for temporal data it
depends on the windows, since the newest train side holds almost the whole frame.

**At fit time.** When the container records a budget, `subsample_train(container, repeat, fold)` draws the 1M training
rows: stratified rows (IID), whole groups (grouped), or the newest year before the window, extended back in time until
it holds 1M rows, then a random 1M of those (temporal). Without a budget the model trains on the whole train side.
The score is taken on the test side as stored. The probes (`data-foundry probe ...`) run on the same rows: each train
side is this draw and each test side the stored one; only the exact-copy check (against the whole train side) and the
checks of the frame itself read past them ([checks_and_probes.md](checks_and_probes.md), the row budget section).

## The units counted (SPLIT-33)

A grouped task has two units. A group is a value of `grouping.on`, and a fold keeps it whole. A scored unit is the
rows the metric combines into one term of its score, set by the metric's `group` input (an instance, a patient, a
survey year) and shipped as a scoring column; one row when the metric scores rows. A scored unit can be the group
itself, sit inside a group, or cut across groups:

```text
+-----+  group (a fold keeps it whole)   [...]  scored unit (one term of the score)   x  a row

Same: the scored unit is the group
  sat11: group = scored unit = an instance; rows: its 10 solver runs, one PAR10
  +-----------+  +-----------+  +-----------+
  | [x x x x] |  | [x x x x] |  | [x x x x] |        counted: the 184 instances, 20 x 3
  +-----------+  +-----------+  +-----------+

Nested: scored units sit inside a group
  asp: groups = 96 problem classes; scored units = 1,212 instances
  +-----------+  +-----------+
  | [x x x x] |  | [x x x x] |
  | [x x x x] |  | [x x x x] |                       counted: the 1,212 instances, 10 x 3
  | [x x x x] |  | [x x x x] |
  +-----------+  +-----------+

Crossing: scored units cut across groups
  wadden: groups = 5,092 stations; scored units = 15 survey years, each across many stations
     +---+  +---+  +---+  +---+  +---+
  [==| x |==| x |==| x |==| x |==| x |==]  2008
  [==| x |==| x |==| x |==| x |==| x |==]  2009     every fold holds part of every year,
  [==| x |==| x |==| x |==| x |==| x |==]  2010     so counted: the 59,044 rows, 3 x 3
     +---+  +---+  +---+  +---+  +---+
     columns: stations (groups); bands: survey years (scored units)
```

The repeats follow the scored units only when all rows of each are in the same group (same or nested). A crossing
scored unit is scored on part of its rows in every fold: a new draw of the folds moves stations, not years, so the years
say little about how much the score moves between draws, and the rows count. For a grouped task,
`recommended_dimensions` asks in this order (`scored_units_within_groups` answers the last question on the data);
an IID task counts rows:

```mermaid
flowchart TD
    A["A grouped task, its units from small to big:<br/>a row;<br/>a scored unit: the rows the metric combines into one term of its score,<br/>set by its group input (an instance, a gene, a survey year), one row by default;<br/>a group: the rows a fold keeps together, a value of grouping.on"]
    A --> Q1("Labels: does one label<br/>cover each group?<br/>(labels='per_group')")
    Q1 -->|No| Q2("Metric: is a scored unit<br/>more than one row?")
    Q2 -->|Yes| Q3("Inside: are all rows of each<br/>scored unit in the same group?")
    Q2 --->|No| C3["Count the rows<br/>(one row each, or units<br/>that span several groups)"]
    Q3 -->|"No: crossing"| C3
    Q3 -->|"Yes: same or nested"| C2["Count the scored units<br/>(same: sat11's instances,<br/>nested: asp's instances)"]
    Q1 ---->|Yes| C1["Count the groups<br/>(one label each; scored<br/>units inside share it)"]
    C3 --> R["Repeats of 3-fold CV by the counted units on the train side (2/3):<br/>under 500: 20 × 3, under 2,500: 10 × 3, under 250,000: 3 × 3, otherwise 1 × 3"]
    C2 --> R
    C1 --> R
```

The labels come first: one label covers a whole group, so the scored units inside it add no labels and the groups
count. No dataset has `per_group` labels with scored units of several rows other than its groups, so the order changes
no count today.

The count reads the split's group column, the labels and the metric's `group` input, never the weights; the row
budget caps the sides after the split and leaves the count alone. Temporal tasks are not counted (their windows are
declared). The counts in the figure are the train-side inputs of the ladder: 184 instances give 122 on the train side,
1,212 give 808, 59,044 rows give 39,362.

## Defaults and deviations

The protocol is the default, not a constraint on the task (SPLIT-1 in
[splits.md](../../knowledge-curation/references/splits.md): the split mirrors the application).

- **Other splits.** A definition whose task needs other folds or repeats declares them where it can
  (`GroupedSplits(kind="leave_one_group_out")`; for windows, `TemporalSplits(window=None, cutoffs=...)`,
  `Temporal(label_known_on=...)` (with `label_known_by="train_end"` for a snapshot gap) and
  `Temporal(exclude_test_entities_on=...)`, in
  [definitions.md](definitions.md#the-split-declarations)), else implements `_make_splits` (returning a `SplitPlan`);
  it says why in `splits_comment` and accepts the check `splits_dimensions_off_protocol` with that reason in
  `accepted_check_warnings` (leave one group out needs no acceptance: the check knows the pattern). Precedent:
  heart_disease holds out one hospital at a time, 3 splits, since more repeats would draw the same three folds
  again. Temporal windows are chosen per dataset anyway (`TemporalSplits`, SPLIT-15).
- **The splits comment.** The container and the README describe the splits from the code (the windows or folds, the
  repeats, the gap, the budget and the train sampling); the definition's `splits_comment` follows as the reason and
  never restates them ([definitions.md](definitions.md#the-splits-comment)).
- **Another budget for every dataset.** The budget is the collection's: change `row_budget` in `collection.py` (and
  `TABARENA_V0PT2_ROW_BUDGET`), and every version follows on its next build; a new train budget renames the versions
  (`RowBudget.suffix`: `_1m`, `_2p5m`, `_10m`).
- **Another budget for one dataset.** Not possible today: a definition has no budget of its own, so all of TabArena
  v0.2 trains and tests on the same budget. A custom `_make_splits` keeps its sides
  within the budget itself (sample there), since the build refuses a plain name whose splits go over it.

## Examples

| Dataset | Regime and units | Splits | Budget | Fits on |
|---|---|---:|---|---:|
| `blood_transfusion` | IID, 748 rows | 60 | no | about 499 rows |
| `covertype` | IID, 581,012 rows | 3 | no | about 387,341 rows |
| `wadden_sea_sibes_macoma_abundance` | grouped `per_sample`, 59,044 rows (5,092 stations) | 9 | no | about 39,363 rows |
| `electric_motor_temperature_prediction` | grouped `per_sample`, 1,296,316 rows (69 profiles) | 3 | no | about 864,211 rows |
| `fraud_detection_in_electricity_and_gas_consumption_1m` | grouped `per_group`, 81,531 clients (1,862,650 rows) | 9 | test sides 500,000 | 1,000,000 rows |
| `amex_non_iid_1m` | grouped `per_group`, 458,913 customers (5,531,451 rows) | 3 | test sides 500,000 | 1,000,000 rows |
| `kick` | temporal, 9 windows (72,983 rows) | 9 | no | up to 69,278 rows |
| `nyc_taxi_trip_duration_1m` | temporal, 3 windows (about 1.45M rows) | 3 | train sides 1.28M to 1.39M | 1,000,000 rows |

Sizes are from each dataset's `README.md`, and for the `_1m` versions from the full-frame counts their definitions
state (their containers were built before the budget moved after the split, issue #70).

## What stops a wrong split

| Guard | When | What it stops |
|---|---|---|
| The build | `dataset check`, `dataset build` | a name that does not match what the splits need |
| Protocol checks | every container | other repeats or folds (warning), a test side over the budget (warning), a budget without its train sampling (error), fewer than 3 windows (warning) |
| README test | `pytest` | a `README.md` over the budget, or one that does not record it |
| Collection check | `verify=True`, `check_collection_bundles.py` | a container that breaks the budget, once the collection is registered |

## Where it is set

| What | Value | Set in |
|---|---|---|
| Folds per repeat | 3 | `N_FOLDS` |
| Repeats by train-side units | under 500: 20, under 2,500: 10, under 250,000: 3, else 1 | `REPEATS_BY_TRAIN_SIZE` |
| Temporal windows | at least 3 | `MIN_TEMPORAL_SPLITS` |
| Row budget | 1,000,000 train, 500,000 test rows per split | `TABARENA_V0PT2_ROW_BUDGET`, via [`collection.py`](../../../../datasets/_dev/tabarena-v0pt2/collection.py) |
| Name of a version with the budget | `<name>_1m` | `RowBudget.suffix`, `effective_row_budget` |
| Seed | 4267 | `SPLIT_RANDOM_STATE` |

**Open:** a grouped task whose metric scores rows, with `per_sample` labels, counts rows, although its folds move
whole groups. Counting the held-out groups for every grouped task would change the repeats of 14 more of the 39
grouped datasets (electric_motor and the FORCE 2020 well logs from 3 splits to 60).
