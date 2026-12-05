"""Group probes for a grouped task: does the grouping matter, and is there signal across groups?

Tooling-independent: ``run`` takes a pandas frame, its target column and problem type, the group columns and the
grouped splits (one list of ``(train_idx, test_idx)`` folds per repeat), prints and returns:

* the split gap: untuned LightGBM on 3-fold IID splits (stratified for classification) against the grouped splits of the
  first repeat, with the spread over folds. A clear drop under grouped splits means rows of a group inform each other
  (an IID split would leak); a gap within the fold spread means the grouping changes little;
* learnability across groups: the untuned model families of the task probe (``models.families``: regularised linear,
  random forest, LightGBM) and kNN on the first ``n_repeats`` repeats, scored on the out-of-fold predictions per row
  and, for one label per group, per group (the mean of a group's predictions), against the baseline of always predicting
  the prior; only the rows some fold of the repeat tests are scored (a holdout or a row budget leaves rows untested);
* for one label per group: a permutation test that shuffles the labels across groups and re-runs the grouped CV with the
  best model; its p-value says whether the per-group score could come from chance;
* for a regression whose untuned families all score at or below the mean: models specified for the problem
  (``SPECIFIED``: a ridge whose penalty an inner grouped cross-validation chooses on each training side, and a shrunk
  LightGBM), since untuned models alone cannot trigger SPLIT-28 (no signal across groups): an under-regularised fit
  scores below the mean where a specified one clears it (maize_nam_flowering_time, issue #177).

Scores are ROC AUC or R^2; a multiclass ROC AUC is the mean of the one-vs-rest ROC AUCs over the classes present in
the scored rows (a grouped fold can lack a class). Group, target and string columns are not features, nor the columns
``feature_cols`` leaves out; the inputs are those of the task probes (``encode.numeric``: categoricals as codes,
datetimes and durations as seconds). A frame over ``max_rows`` keeps a random set of whole groups. The
numbers are indicative (untuned models) and meant for the curation decision. A version with a row budget (``_1m``) is
probed on the rows the benchmark scores: the benchmark's draw of each train side (whole groups) and the stored test
sides (``inputs.within_row_budget``); ``max_rows`` then keeps whole groups of those.

With a training weight (``sample_weight``, such as the years insured of a claims-per-year target), every model is
fitted with it as each row's weight (kNN takes none and is fitted without it) and every score weights the rows by it,
a group by the sum of its rows' weights.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold, KFold, StratifiedKFold
from sklearn.pipeline import make_pipeline

from data_foundry.probes import inputs, models, scoring
from data_foundry.probes.encode import numeric


def out_of_fold(
    make, X: pd.DataFrame, y: np.ndarray, folds: list, n_classes: int, weight: np.ndarray | None = None
) -> np.ndarray:
    """Out-of-fold predictions of one repeat: class probabilities, or values for regression (``n_classes=0``); each
    model fitted with the rows' ``weight`` when given. A row no fold tests (a holdout, the rows a row budget or a time
    window leaves out) keeps NaN: score only the rows of ``tested``.
    """
    pred = np.full((len(X), max(n_classes, 1)), np.nan)
    for train, test in folds:
        if n_classes:
            pred[test] = 0.0  # a class the training side lacks gets probability 0
        model = models.fit(make(), X.iloc[train], y[train], scoring.take(weight, train))
        if n_classes:
            pred[np.ix_(test, model.classes_)] = model.predict_proba(X.iloc[test])
        else:
            pred[test, 0] = model.predict(X.iloc[test])
    return pred


def per_group(
    pred: np.ndarray, y: np.ndarray, groups: np.ndarray, weight: np.ndarray | None = None
) -> tuple[np.ndarray, np.ndarray, np.ndarray | None]:
    """The mean prediction, the label and (with ``weight``) the summed weight of every group (labels are one per
    group).
    """
    frame = pd.DataFrame(pred).assign(_y=y, _g=groups).groupby("_g", sort=True)
    summed = None if weight is None else pd.Series(weight).groupby(groups, sort=True).sum().to_numpy()
    return frame.mean().drop(columns="_y").to_numpy(), frame["_y"].first().to_numpy(), summed


def tested(folds: list, n_rows: int) -> np.ndarray:
    """Whether some fold of one repeat tests each row."""
    mask = np.zeros(n_rows, dtype=bool)
    for _, test in folds:
        mask[np.asarray(test, dtype=int)] = True
    return mask


def evaluate(make, X, y, groups, repeats, n_classes, *, by_group: bool, weight=None) -> tuple[float, float | None]:
    """Mean score over the repeats, per row and (with ``by_group``) per group, on the rows some fold of the repeat
    tests; weighted by ``weight`` when given.
    """
    rows, grouped = [], []
    for folds in repeats:
        seen = tested(folds, len(X))
        pred = out_of_fold(make, X, y, folds, n_classes, weight)[seen]
        w = scoring.take(weight, seen)
        rows.append(scoring.auc_or_r2(y[seen], pred, n_classes, w))
        if by_group:
            gp, gy, gw = per_group(pred, y[seen], groups[seen], w)
            grouped.append(scoring.auc_or_r2(gy, gp, n_classes, gw))
    return float(np.mean(rows)), (float(np.mean(grouped)) if by_group else None)


RIDGE_PENALTIES = tuple(10.0**k for k in range(-2, 6))
"""The ridge penalties the inner grouped cross-validation chooses from."""
INNER_FOLDS = 3


def grouped_ridge(categorical: list[str]):
    """A ridge whose penalty an inner grouped cross-validation chooses on the training side (``fit_grouped``)."""
    return lambda alpha: make_pipeline(models.linear_inputs(categorical), Ridge(alpha=alpha))


def shrunk_lightgbm(rows: int):
    """LightGBM with shallow trees, many rows a leaf, a slow rate and an L2 penalty (``models.regularised``)."""
    return models.lightgbm(regression=True, n_jobs=1, n_estimators=500, **models.regularised(rows))


def ridge_out_of_fold(make, X, y, groups, folds, weight=None) -> tuple[np.ndarray, list[float]]:
    """Out-of-fold predictions of one repeat by the grouped ridge, each training side choosing its penalty by an inner
    ``INNER_FOLDS``-fold grouped cross-validation on its own rows; returns the predictions and the penalties chosen.
    """
    pred = np.full(len(X), np.nan)
    chosen = []
    for train, test in folds:
        inner = GroupKFold(min(INNER_FOLDS, len(np.unique(groups[train]))))
        scores = []
        for alpha in RIDGE_PENALTIES:
            inner_pred = np.full(len(train), np.nan)
            for itr, ite in inner.split(train, groups=groups[train]):
                model = models.fit(make(alpha), X.iloc[train[itr]], y[train[itr]], scoring.take(weight, train[itr]))
                inner_pred[ite] = model.predict(X.iloc[train[ite]])
            scores.append(scoring.auc_or_r2(y[train], inner_pred[:, None], 0, scoring.take(weight, train)))
        alpha = RIDGE_PENALTIES[int(np.nanargmax(scores))]
        chosen.append(alpha)
        model = models.fit(make(alpha), X.iloc[train], y[train], scoring.take(weight, train))
        pred[test] = model.predict(X.iloc[test])
    return pred, chosen


def specified(X, y, groups, repeats, categorical, weight=None) -> dict:
    """R^2 per row of the models specified for the problem (SPLIT-28), mean over the repeats, with the folds above the
    mean and, for the ridge, the penalties chosen.
    """
    out = {}
    ridge = grouped_ridge(categorical)
    rows, folds_above, penalties = [], 0, []
    for folds in repeats:
        seen = tested(folds, len(X))
        pred, chosen = ridge_out_of_fold(
            ridge, X, y, groups, [(np.asarray(tr), np.asarray(te)) for tr, te in folds], weight
        )
        penalties += chosen
        rows.append(scoring.auc_or_r2(y[seen], pred[seen][:, None], 0, scoring.take(weight, seen)))
        folds_above += sum(
            scoring.auc_or_r2(y[te], pred[te][:, None], 0, scoring.take(weight, te)) > 0 for _, te in folds
        )
    n_folds = sum(len(folds) for folds in repeats)
    out["ridge_grouped_cv"] = {
        "row": float(np.mean(rows)),
        "folds_above": int(folds_above),
        "folds": n_folds,
        "penalties": sorted(set(penalties)),
    }
    shrunk = lambda: shrunk_lightgbm(len(X))  # a factory, as `models.families` gives
    rows, folds_above = [], 0
    for folds in repeats:
        seen = tested(folds, len(X))
        pred = out_of_fold(shrunk, X, y, folds, 0, weight)
        rows.append(scoring.auc_or_r2(y[seen], pred[seen], 0, scoring.take(weight, seen)))
        folds_above += sum(scoring.auc_or_r2(y[te], pred[te], 0, scoring.take(weight, te)) > 0 for _, te in folds)
    out["lightgbm_shrunk"] = {"row": float(np.mean(rows)), "folds_above": int(folds_above), "folds": n_folds}
    return out


def run(  # noqa: PLR0913
    df: pd.DataFrame,
    target: str,
    problem_type: str,
    group_cols: list[str],
    splits: list[list],
    *,
    per_group_labels: bool,
    name: str = "dataset",
    n_repeats: int = 3,
    permutations: int = 100,
    max_rows: int = 200_000,
    n_jobs: int = 8,
    sample_weight: np.ndarray | None = None,
    feature_cols: list[str] | tuple[str, ...] | None = None,
) -> dict:
    """Print the probes of the module docstring for one grouped frame and return their numbers.

    Args:
        df: The rows, with the target and the group columns.
        target: The target column.
        problem_type: ``"regression"``, or a classification type.
        group_cols: The group columns (a missing value is a group of its own).
        splits: The grouped splits, one list of ``(train_idx, test_idx)`` row positions per repeat.
        per_group_labels: Whether the label is one per group (adds the per-group scores and the permutation test).
        name: The dataset's name in the first line.
        n_repeats: Repeats to use, from the first.
        permutations: Runs of the permutation test (0 skips it).
        max_rows: Rows kept (whole groups, at random).
        n_jobs: Processes for the model families and the permutation runs.
        sample_weight: The task's training weight, one value per row of ``df`` (never a column of it), or None.
        feature_cols: The model inputs, when not every column but the target and the groups is one (a time column
            that dates the label, the unit of a unit weight).
    """
    groups = df.groupby(group_cols, sort=False, observed=True, dropna=False).ngroup().to_numpy()
    rng = np.random.default_rng(0)
    keep = np.arange(len(df))
    if len(df) > max_rows:  # whole groups, at random
        order = rng.permutation(groups.max() + 1)
        sizes = np.bincount(groups)
        chosen = order[: np.searchsorted(np.cumsum(sizes[order]), max_rows) + 1]
        keep = np.flatnonzero(np.isin(groups, chosen))
    position = np.full(len(df), -1)
    position[keep] = np.arange(len(keep))

    def remap(idx: list[int]) -> np.ndarray:
        mapped = position[np.asarray(idx, dtype=int)]
        return mapped[mapped >= 0]

    repeats = [[(remap(tr), remap(te)) for tr, te in folds] for folds in splits[:n_repeats]]
    df, groups = df.iloc[keep].reset_index(drop=True), groups[keep]
    weight = None if sample_weight is None else np.asarray(sample_weight, dtype=float)[keep]
    regression = problem_type == "regression"
    labels_of = df[target]
    if regression:
        y, n_classes = labels_of.to_numpy(dtype=float), 0
    else:
        classes = sorted(labels_of.astype(str).unique())
        y, n_classes = labels_of.astype(str).map({c: i for i, c in enumerate(classes)}).to_numpy(), len(classes)
    inputs = df[list(feature_cols)] if feature_cols is not None else df.drop(columns=[target, *group_cols])
    X, names, _ = numeric(inputs, [target, *group_cols])  # string columns are left out
    by_group = per_group_labels
    weighted = ", weighted by the training weight" if weight is not None else ""
    print(
        f"{name}: {len(df):,} rows, {X.shape[1]} features, {len(np.unique(groups)):,} groups, "
        f"{len(repeats)} repeat(s) x {len(repeats[0])} folds; metric {'R^2' if regression else 'ROC AUC'}{weighted}"
    )
    result: dict = {"name": name, "rows": len(df), "features": X.shape[1], "groups": len(np.unique(groups))}
    result["weighted"] = weight is not None

    lgbm = models.families(regression=regression, n_jobs=1)["lightgbm"]
    iid_cv = KFold(3, shuffle=True, random_state=0) if regression else StratifiedKFold(3, shuffle=True, random_state=0)

    def fold_score(tr: np.ndarray, te: np.ndarray) -> float:
        pred = out_of_fold(lgbm, X, y, [(tr, te)], n_classes, weight)[te]
        return scoring.auc_or_r2(y[te], pred, n_classes, scoring.take(weight, te))

    iid = [fold_score(tr, te) for tr, te in iid_cv.split(X, y)]
    grouped = [fold_score(tr, te) for tr, te in repeats[0]]
    print(
        f"split gap (LightGBM, per fold): IID {np.mean(iid):.3f} +- {np.std(iid):.3f}, "
        f"grouped {np.mean(grouped):.3f} +- {np.std(grouped):.3f}, gap {np.mean(iid) - np.mean(grouped):.3f}"
    )
    result["split_gap"] = {"iid": iid, "grouped": grouped, "gap": float(np.mean(iid) - np.mean(grouped))}

    baseline = 0.0 if regression else 0.5
    print(f"learnability across groups (baseline {baseline:.1f}), per row" + (" / per group" if by_group else ""))
    categorical = [f"f{i}" for i, column in enumerate(names) if isinstance(df[column].dtype, pd.CategoricalDtype)]
    candidates = models.families(regression=regression, n_jobs=1, categorical=categorical, knn=True)
    results = Parallel(n_jobs=min(n_jobs, len(candidates)))(
        delayed(evaluate)(make, X, y, groups, repeats, n_classes, by_group=by_group, weight=weight)
        for make in candidates.values()
    )
    for model, (row, grp) in zip(candidates, results, strict=True):
        print(f"  {model:>14}: {row:.3f}" + (f" / {grp:.3f}" if grp is not None else ""))
    result["learnability"] = {m: {"row": r, "group": g} for m, (r, g) in zip(candidates, results, strict=True)}
    if regression and all(np.nan_to_num(row, nan=-np.inf) <= baseline for row, _ in results):
        print("  every untuned family is at or below the mean; models specified for the problem (SPLIT-28):")
        result["specified"] = specified(X, y, groups, repeats, categorical, weight)
        for model, score in result["specified"].items():
            extra = f", penalties {score['penalties']}" if "penalties" in score else ""
            print(
                f"  {model:>16}: {score['row']:.3f} ({score['folds_above']} of {score['folds']} folds above 0{extra})"
            )
        above = any(score["row"] > baseline for score in result["specified"].values())
        print(
            "  SPLIT-28: "
            + (
                "a specified model clears the mean, so the untuned scores are no evidence of no signal"
                if above
                else "the specified models fail too; a retirement under SPLIT-28 still needs the check by "
                "another model family (tuned families, TP-3) written into the record"
            )
        )

    if not by_group or permutations <= 0:
        return result
    best = max(candidates, key=lambda n: results[list(candidates).index(n)][1])
    real = results[list(candidates).index(best)][1]
    labels = pd.Series(y).groupby(groups).first()

    def shuffled(seed: int) -> float:
        permuted = pd.Series(np.random.default_rng(seed).permutation(labels.to_numpy()), index=labels.index)
        return evaluate(
            candidates[best],
            X,
            permuted.loc[groups].to_numpy(),
            groups,
            repeats,
            n_classes,
            by_group=True,
            weight=weight,
        )[1]

    null = np.array(Parallel(n_jobs=n_jobs)(delayed(shuffled)(s) for s in range(permutations)))
    p_value = (1 + (null >= real).sum()) / (1 + len(null))
    print(
        f"permutation test ({best}, labels shuffled across groups, {len(null)} runs): per-group score {real:.3f}, "
        f"null mean {null.mean():.3f}, null 95% quantile {np.quantile(null, 0.95):.3f}, p = {p_value:.3f}"
    )
    result["permutation"] = {"model": best, "score": real, "null_mean": float(null.mean()), "p_value": p_value}
    return result


# On a dataset: `data-foundry probe group`


def probe(name: str, root: Path, args: argparse.Namespace) -> dict:
    """Run ``run`` on one grouped dataset: the definition's frame and split plan (rebuilt from the raw files), or with
    ``--built`` the built container; a task without a grouping is skipped.
    """
    started = time.time()
    if args.built:
        data = inputs.load(name, root, built=True)
    else:
        ds = inputs.definition(name, root)
        if ds.task_metadata.grouping is None:
            return {"name": name, "skipped": "not a grouped task"}
        data = inputs.from_definition(ds)
    if data.grouping is None:
        return {"name": name, "origin": data.origin, "skipped": "not a grouped task"}
    data = data.sample_features(inputs.feature_cap(args))
    sample = {}
    if data.feature_sample is not None:
        print(data.feature_sample.line())
        sample = {"feature_sample": data.feature_sample.as_dict()}
    if data.row_sample is not None:
        print(data.row_sample.line())
        sample |= inputs.row_sample_fields(data)
    result = run(
        data.df,
        data.target,
        data.problem_type,
        data.group_cols,
        data.repeats(),
        per_group_labels=data.grouping.labels == "per_group",
        name=name,
        n_repeats=args.repeats,
        permutations=args.permutations,
        max_rows=args.max_rows,
        n_jobs=args.n_jobs,
        sample_weight=data.weights,
        feature_cols=data.features,
    )
    return result | sample | {"origin": data.origin, "seconds": round(time.time() - started)}


def render(result: dict) -> str:
    """The closing line of one dataset (``run`` prints the report as it goes)."""
    if "skipped" in result:
        return f"{result['name']}: skipped ({result['skipped']})"
    learn = result.get("learnability", {})
    best = max(learn, key=lambda m: np.nan_to_num(learn[m]["row"], nan=-np.inf), default=None)
    gap = result["split_gap"]["gap"]
    cell = f"; best across groups {best} {learn[best]['row']:.3f}" if best else ""
    spec = result.get("specified")
    if spec:
        top = max(spec, key=lambda m: spec[m]["row"])
        cell += f"; specified {top} {spec[top]['row']:.3f}"
    return f"{result['name']}: split gap {gap:+.3f}{cell}; {result.get('seconds', '?')} s"
