"""The metrics that score a task, and their reference implementations.

A container of format 2 stores its metric as data, the ``objective_metric`` spec of its task metadata
(:class:`data_foundry.schema.MetricSpec`): a name, its kind, what it takes, its origin, and the params and input
columns it needs. This module holds the registry of names (:data:`METRICS`) and scores a prediction by a spec:

* :class:`Metric`: what a v2 definition declares (``metric = Metric.source("rmse", reference=...)``), turned into a
  spec when the dataset is built (:meth:`Metric.spec`).
* :func:`score`: score ``y_pred`` against ``y_true`` by a spec (a :class:`~data_foundry.schema.MetricSpec`, the plain
  ``dict`` of the JSON file, or a :class:`Metric`).
* :func:`scorer`: a scorer for one container that looks up the scoring columns' values by row index, so a benchmark
  passes only the test indices: ``scorer(container)(y_test, y_pred, test_idx)``.
* :func:`to_sklearn_scorer`: a scikit-learn scorer, for ``cross_val_score`` and the like.

The module depends on numpy, pandas, scikit-learn and scipy only, and imports nothing else from Data Foundry (the
containers it reads are duck-typed), so it can be copied out on its own into code that reads the container files with
plain ``json``. scikit-learn and scipy are imported when a metric is computed, not when the module is imported.

Conventions of the predictions:

* ``proba``: class probabilities, with the columns in ``labels`` order. Binary: the probability of the positive
  class, ``labels[1]``, as a vector (or a two-column array). Multiclass: one column per class. ``labels`` defaults to
  the sorted classes of ``y_true``; :func:`scorer` passes the sorted categories of the container's target column.
  Both are scikit-learn's convention (``classes_``, the column order of ``predict_proba``), for every target: the
  declared order of an ordered target (low < high) is type information, never the column order. Probabilities passed
  as a pandas DataFrame whose columns are the class names are matched by name and reordered to ``labels``; a missing
  or unknown class name is an error. A plain array is read in ``labels`` order.
* ``label``: predicted classes, in the values of ``y_true``. Binary metrics that need a positive class
  (``f1``, ``precision``, ``recall``) take ``labels[1]``.
* ``value``: a number per row (regression).

The scale of a regression target: a target may ship on the scale a practitioner models it on (``log`` of a price,
``log1p`` of a count) while the task means the original scale. The spec's ``target_transform`` (``identity``, the
default, ``log``, ``log1p`` or ``log10``) says how the target ships transformed for modelling; :func:`score` (and so
:func:`scorer` and :func:`to_sklearn_scorer`) applies the inverse (``exp``, ``expm1``, ``10**``) to both ``y_true``
and ``y_pred`` before the metric, so the metric is computed on the original scale. Predictions are passed on the
shipped scale, as the model makes them. RMSLE of a ``log1p``-shipped target is thus the RMSE of the shipped values,
and the declared metric is always the one on the original scale.

Every implementation is the fastest well-tested one available: scikit-learn or scipy where they cover the metric,
otherwise vectorised numpy; each is tested against the reference implementation (``tests/test_v2_metrics.py``; the
custom metrics against their official code, vendored in ``tests/test_v2_metrics_custom.py``).

Every metric is stable at its edges (``tests/test_v2_metrics_stability.py`` checks each registered one): any
prediction a model can make (constant, tied, zero, negative, huge, probabilities of 0 and 1) gets a finite score that
does not depend on the row order, ties counting by the mean over their orderings; a NaN or infinite prediction raises
a ValueError in :func:`score`; a fold whose truth leaves the metric undefined (one class, a constant target, no loss)
gives NaN, and a group that cannot tell models apart is left out by a stated rule.

The custom metrics (``kind="custom"``): ``cost_matrix``, ``precision_at_k``, ``average_precision_at_k``,
``average_precision_at_base_rate``, ``rmspe``, ``net_revenue_at_cost``, ``gini_top_capture``, ``normalized_gini``,
``normalized_weighted_gini``,
``ordered_lorenz_gini``, ``rescaled_mean_tweedie_deviance``, ``weighted_pearsonr``, ``mean_group_pearsonr``,
``mean_group_normalized_rmse``, ``hierarchical_balanced_accuracy``, ``gini_stability``, ``par_k``,
``mean_group_top_k_overlap``, ``mean_group_roc_auc``, ``mean_group_popt`` and
``normalized_early_detection_utility``. Each :class:`MetricDef` holds its formula, its reference, its prediction kind,
its input roles and its params. A metric with inputs takes the values of the scored rows by role: ``group`` (rows of
one unit: an era, a patient, an instance), ``order`` (sorts rows in time: a week, an hour; rows arrive in any order,
so no metric relies on row position), ``weight`` and ``effort`` (what acting on a row costs: a file's lines of code).
A metric scores the rows it receives: when a task's prediction unit is a group (the grouping's ``aggregation``, e.g. a
customer's last statement), the caller aggregates the predictions first; :func:`scorer` does not.

TabArena (later, no change there now) would wrap a spec in an AutoGluon scorer::

    from autogluon.core.metrics import make_scorer

    ag_metric = make_scorer(
        spec["name"],
        lambda y_true, y_pred: score(spec, y_true, y_pred),
        optimum=metric_optimum(spec),  # the metric's best value: 1 for roc_auc, 0 for rmse
        greater_is_better=spec["greater_is_better"],
        needs_proba=spec["prediction"] == "proba",
        needs_class=spec["prediction"] == "label",
    )

A metric with ``inputs`` (a group or weight column) needs the test rows' values of those columns as well: wrap
:func:`scorer` instead, which takes the rows from the index of a pandas ``y_true`` when it gets no ``row_index``. The
task view (``container.task()``, :mod:`data_foundry.task`) gathers the scorer, the optimum and the error.
"""

from __future__ import annotations

import dataclasses
import difflib
import math
import warnings
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd

PROBLEM_TYPES = ("binary_classification", "multiclass_classification", "regression")

FALLBACK_METRICS: dict[str, str] = {
    "binary_classification": "roc_auc",
    "multiclass_classification": "log_loss",
    "regression": "rmse",
}
"""The metric of :meth:`Metric.fallback` per problem type (TabArena's defaults)."""

ORIGINS = ("source", "stand_in", "context", "fallback")
PREDICTIONS = ("proba", "label", "value")

INVERSE_TRANSFORMS: dict[str, Callable[[np.ndarray], np.ndarray]] = {
    "identity": lambda v: v,
    "log": np.exp,
    "log1p": np.expm1,
    "log10": lambda v: np.power(10.0, v),
}
"""The inverse of each ``target_transform`` a spec may declare: the target ships transformed for modelling, and the
metric is computed after this inverse of both the true values and the predictions."""
TARGET_TRANSFORMS = tuple(INVERSE_TRANSFORMS)


def _sklearn_metrics() -> Any:
    import sklearn.metrics  # noqa: PLC0415 - imported when a metric is computed, not with the module

    return sklearn.metrics


def _scipy_stats() -> Any:
    import scipy.stats  # noqa: PLC0415 - imported when a metric is computed, not with the module

    return scipy.stats


# --- prediction helpers -------------------------------------------------------------------------------------------


def _labels(y_true: np.ndarray, labels: Any) -> list:
    """The class labels in their column order: ``labels`` as given, else the sorted classes of ``y_true``."""
    if labels is not None:
        return list(labels)
    return sorted(pd.unique(pd.Series(np.asarray(y_true)).dropna()))


def _codes(y_true: Any, labels: list) -> np.ndarray:
    """``y_true`` as positions in ``labels``; a class not in ``labels`` is an error."""
    lookup = pd.Index(list(labels))
    if not lookup.is_unique:
        raise ValueError(f"labels must be unique, got {list(labels)}.")
    values = np.asarray(y_true)
    codes = lookup.get_indexer(values)
    if (codes < 0).any():
        bad = values[np.flatnonzero(codes < 0)[0]]
        raise ValueError(f"y_true holds the class {bad!r}, which is not in labels {list(labels)}.")
    return codes.astype(np.int64)


def _named_proba(y_pred: pd.DataFrame, labels: list) -> np.ndarray:
    """Probabilities in a DataFrame whose columns are the class names, as an array with its columns in ``labels``
    order; a missing or unknown class name is an error.
    """
    columns, classes = pd.Index(y_pred.columns), pd.Index(list(labels))
    if not columns.is_unique:
        raise ValueError(f"the probability columns must be unique class names, got {list(columns)}.")
    if not classes.is_unique:
        raise ValueError(f"labels must be unique, got {list(labels)}.")
    unknown = [c for c, i in zip(columns, classes.get_indexer(columns), strict=True) if i < 0]
    missing = [c for c, i in zip(classes, columns.get_indexer(classes), strict=True) if i < 0]
    if unknown or missing:
        raise ValueError(
            "the probability columns are matched to the classes by name and need one column per class: "
            f"unknown {unknown}, missing {missing} (the classes: {list(labels)})."
        )
    return y_pred.iloc[:, columns.get_indexer(classes)].to_numpy(dtype=float)


def _positive_proba(y_pred: Any) -> np.ndarray:
    """The probability of the positive class: a vector as is, or the second column of a two-column array."""
    proba = np.asarray(y_pred, dtype=float)
    if proba.ndim == 2:
        if proba.shape[1] != 2:
            raise ValueError(f"a binary metric takes one or two probability columns, got {proba.shape[1]}.")
        return proba[:, 1]
    return proba


def _class_proba(y_pred: Any, n_classes: int) -> np.ndarray:
    proba = np.asarray(y_pred, dtype=float)
    if proba.ndim == 1 and n_classes == 2:
        return np.column_stack([1 - proba, proba])
    if proba.ndim != 2 or proba.shape[1] != n_classes:
        raise ValueError(f"expected one probability column per class ({n_classes}), got shape {proba.shape}.")
    return proba


def _binary_truth(y_true: np.ndarray, labels: Any) -> np.ndarray:
    """``y_true`` as 0/1, with ``labels[1]`` as the positive class."""
    labels = _labels(y_true, labels)
    if len(labels) != 2:
        raise ValueError(f"a binary metric needs two classes, got {len(labels)}: {labels[:10]}.")
    return _codes(y_true, labels)


def _positive_label(y_true: np.ndarray, y_pred: np.ndarray, labels: Any) -> Any:
    """The positive class of F1, precision and recall: ``labels[-1]``, else the sorted-last of exactly two classes.

    Without ``labels`` the classes are those in ``y_true`` and ``y_pred``; a fold that holds one class (truth and
    prediction all negative) cannot tell which one is positive, so it raises instead of scoring that class as positive.
    """
    if labels is not None:
        return list(labels)[-1]
    classes = sorted(pd.unique(pd.Series(np.concatenate([y_true, y_pred])).dropna()))
    if len(classes) != 2:
        raise ValueError(
            f"the positive class is ambiguous: y_true and y_pred hold {len(classes)} class(es) {classes[:10]}, not "
            "two; pass `labels` (the classes, the positive one last)."
        )
    return classes[-1]


# --- the standard metrics -----------------------------------------------------------------------------------------


def _roc_auc(y_true, y_pred, *, labels=None, weight=None, **_):
    """ROC AUC, the rows weighted by the optional ``weight`` input (scikit-learn's ``sample_weight``: a pair of a
    positive and a negative row counts with the product of their weights); NaN when the scored rows hold one class.

    A weight of 1 over a unit's number of rows counts each unit once (pancreatic_cancer_mouse_detection: each mouse
    once, whatever its number of serum samples).
    """
    truth = _binary_truth(y_true, labels)
    if truth.min() == truth.max():
        return float("nan")
    return float(_sklearn_metrics().roc_auc_score(truth, _positive_proba(y_pred), sample_weight=_row_weight(weight)))


def _check_max_fpr(params: Mapping[str, Any]) -> None:
    _require(params, "max_fpr")
    rate = params["max_fpr"]
    if isinstance(rate, bool) or not isinstance(rate, (int, float)) or not 0 < rate < 1:
        raise ValueError(f"max_fpr is a number in (0, 1), not {rate!r}.")


def _partial_roc_auc(y_true, y_pred, *, labels=None, params, **_):
    """The ROC AUC up to a false positive rate of ``params["max_fpr"]``, standardised by McClish (1989) so that a
    random ranking scores 0.5 and a perfect one 1: scikit-learn's ``roc_auc_score(max_fpr=...)``. NaN when the scored
    rows hold one class.

    Tied scores form one point of the curve, so the score does not depend on the row order. The region holds
    ``max_fpr`` times the negatives' count of false positives, so a small region over few negatives is noisy.
    """
    truth = _binary_truth(y_true, labels)
    if truth.min() == truth.max():
        return float("nan")
    return float(_sklearn_metrics().roc_auc_score(truth, _positive_proba(y_pred), max_fpr=float(params["max_fpr"])))


def _average_precision(y_true, y_pred, *, labels=None, **_):
    """Average precision; NaN when the scored rows hold one class (no positive, or no negative to rank against)."""
    truth = _binary_truth(y_true, labels)
    if truth.min() == truth.max():
        return float("nan")
    return float(_sklearn_metrics().average_precision_score(truth, _positive_proba(y_pred)))


def _log_loss(y_true, y_pred, *, labels=None, weight=None, **_):
    """Log loss, the rows weighted by the optional ``weight`` input: ``sum(w * -log p(true class)) / sum(w)``,
    scikit-learn's ``sample_weight``; without one every row weighs 1 (dementia_prediction: each person once).
    """
    labels = _labels(y_true, labels)
    proba = _class_proba(y_pred, len(labels))
    with warnings.catch_warnings():
        if _sums_to_one_as_given(y_pred, proba):
            warnings.filterwarnings("ignore", message="The y_prob values do not sum to one", category=UserWarning)
        return _sklearn_metrics().log_loss(
            _codes(y_true, labels), proba, labels=list(range(len(labels))), sample_weight=_row_weight(weight)
        )


def _sums_to_one_as_given(y_pred: Any, proba: np.ndarray) -> bool:
    """Whether probabilities stored in a narrower float than float64 sum to one within the precision of that float.

    The loss is computed in float64 whatever the predictions are stored in, and scikit-learn holds the row sums
    against the float64 tolerance. float32 rows miss it by about 1e-7, which is no fault of the prediction.
    """
    dtype = getattr(y_pred, "dtype", None)
    if dtype is None or not np.issubdtype(dtype, np.floating) or np.finfo(dtype).eps <= np.finfo(float).eps:
        return False
    return bool(np.allclose(proba.sum(axis=1), 1.0, rtol=math.sqrt(np.finfo(dtype).eps), atol=0.0))


def _roc_auc_multiclass(multi_class: str) -> Callable:
    def fn(y_true, y_pred, *, labels=None, **_):
        labels_ = _labels(y_true, labels)
        proba = _class_proba(y_pred, len(labels_))
        return _sklearn_metrics().roc_auc_score(
            _codes(y_true, labels_),
            proba,
            multi_class=multi_class,
            average="macro",
            labels=list(range(len(labels_))),
        )

    return fn


def _label_metric(func_name: str, *, takes_labels: bool = False, **kwargs: Any) -> Callable:
    """A scikit-learn metric of predicted labels; ``takes_labels`` passes ``labels`` on, so an average over the classes
    (F1 macro, weighted) counts every class of the task, also one a fold's truth and prediction both lack.
    """

    def fn(y_true, y_pred, *, labels=None, **_):
        extra = {"labels": list(labels)} if takes_labels and labels is not None else {}
        return getattr(_sklearn_metrics(), func_name)(y_true, y_pred, **kwargs, **extra)

    return fn


def _positive_label_metric(func_name: str) -> Callable:
    def fn(y_true, y_pred, *, labels=None, **_):
        y_pred = np.asarray(y_pred)
        pos_label = _positive_label(y_true, y_pred, labels)
        # zero_division=0.0 is scikit-learn's value for no predicted (or no true) positive, without its warning
        return getattr(_sklearn_metrics(), func_name)(
            y_true, y_pred, pos_label=pos_label, average="binary", zero_division=0.0
        )

    return fn


def _value_metric(func_name: str) -> Callable:
    def fn(y_true, y_pred, **_):
        return getattr(_sklearn_metrics(), func_name)(np.asarray(y_true, dtype=float), np.asarray(y_pred, dtype=float))

    return fn


def _floored(y_pred: Any, params: Mapping[str, Any]) -> np.ndarray:
    """The predicted means floored at ``params["min_prediction"]``; NaN and infinite predictions are left to raise."""
    floor = float(params["min_prediction"])
    y_pred = np.asarray(y_pred, dtype=float)
    return np.where(np.isfinite(y_pred), np.maximum(y_pred, floor), y_pred)


def _row_weight(weight: Any) -> np.ndarray | None:
    """The optional row weight of a deviance, RMSE, ROC AUC or log loss: finite, >= 0 and with a positive sum, or
    ``None`` (every row weighs 1).
    """
    if weight is None:
        return None
    w = np.asarray(weight, dtype=float)
    if not np.isfinite(w).all() or (w < 0).any():
        raise ValueError("weight holds NaN, infinite or negative values; a row weight is a finite number >= 0.")
    if w.sum() <= 0:
        raise ValueError("weight sums to 0 over the scored rows: no row carries weight.")
    return w


def _poisson_deviance(y_true, y_pred, *, params, weight=None, **_):
    """``mean_poisson_deviance`` with the predicted means floored at ``params["min_prediction"]``, the rows weighted by
    the optional ``weight`` input (``sum(w * d) / sum(w)``, scikit-learn's ``sample_weight``).

    The floor is required: a mean at or below 0 is no valid Poisson mean, and in practice a model's output is clipped
    at a small mean before it is scored. The definition states it at the lowest value the use case's actor acts on,
    never above the smallest plausible mean on the scale the metric scores (MET-13). With a weight the target is a rate
    per unit of the weight (claims per year insured, the weight the years) and the score equals the count deviance of
    the same predictions times ``n / sum(w)`` (the Poisson model with the weight as offset).
    NaN and infinite predictions still raise.
    """
    return _sklearn_metrics().mean_poisson_deviance(
        np.asarray(y_true, dtype=float), _floored(y_pred, params), sample_weight=_row_weight(weight)
    )


def _rmse(y_true, y_pred, *, weight=None, **_):
    """RMSE, the rows weighted by the optional ``weight`` input: ``sqrt(sum(w * (y - p)^2) / sum(w))``, scikit-learn's
    ``sample_weight``; without one every row weighs 1.

    A weight sets how much each row counts in the score, e.g. 1 over the number of rows of a unit, so that each unit
    counts once (boreal_postfire_lichen_biomass: one vote per survey plot, whatever its number of quadrats).
    """
    return _sklearn_metrics().root_mean_squared_error(
        np.asarray(y_true, dtype=float), np.asarray(y_pred, dtype=float), sample_weight=_row_weight(weight)
    )


def _check_min_prediction(params: Mapping[str, Any]) -> None:
    if "min_prediction" in params:
        value = params["min_prediction"]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            raise ValueError(f"min_prediction is a finite number above 0, not {value!r}.")


def _check_poisson(params: Mapping[str, Any]) -> None:
    _require(params, "min_prediction")
    _check_min_prediction(params)


def _correlation(func_name: str) -> Callable:
    """A correlation in the house convention of ``mean_group_pearsonr``: NaN when the truth does not vary (fewer than
    two rows, or one value: nothing to rank), 0 for a prediction that does not vary (a constant baseline has no skill,
    where scipy warns and returns NaN). Both are decided on the values as given, so rounding noise in a float constant
    is not read as a ranking.
    """

    def fn(y_true, y_pred, **_):
        y = np.asarray(y_true, dtype=float)
        p = np.asarray(y_pred, dtype=float)
        if len(y) < 2 or np.ptp(y) == 0:
            return float("nan")
        if np.ptp(p) == 0:
            return 0.0
        return float(getattr(_scipy_stats(), func_name)(y, p).statistic)

    return fn


def _rmsle(y_true, y_pred, **_):
    """RMSLE with predictions below 0 counted as 0: a negative count or price is no valid prediction of a non-negative
    target, and on the log1p scale 0 is never farther from a true value >= 0 than a negative prediction, so the floor
    only spares a model the error scikit-learn raises (it refuses predictions at or below -1).
    """
    return _sklearn_metrics().root_mean_squared_log_error(
        np.asarray(y_true, dtype=float), np.maximum(np.asarray(y_pred, dtype=float), 0.0)
    )


def _mape(y_true, y_pred, **_):
    """scikit-learn's MAPE, NaN when a true value is 0: its divisor ``max(|y|, eps)`` turns such a row into an error
    of about 1e15 that swamps every other row, so the score would be meaningless; a target with zeros needs another
    metric (``rmspe`` leaves those rows out, as Rossmann's competition did).
    """
    y = np.asarray(y_true, dtype=float)
    if (y == 0).any():
        return float("nan")
    return _sklearn_metrics().mean_absolute_percentage_error(y, np.asarray(y_pred, dtype=float))


def _check_tweedie(params: Mapping[str, Any]) -> None:
    _require(params, "power", "min_prediction")
    power = params["power"]
    if isinstance(power, bool) or not isinstance(power, (int, float)) or not 1 <= power < math.inf:
        raise ValueError(f"power is a finite number >= 1 (1 Poisson, 1-2 compound Poisson-gamma), not {power!r}.")
    _check_min_prediction(params)


def _tweedie_deviance(y_true, y_pred, *, params, weight=None, **_):
    """``mean_tweedie_deviance`` at ``params["power"]``, the predicted means floored at ``params["min_prediction"]``,
    the rows weighted by the optional ``weight`` input (``sum(w * d) / sum(w)``).

    The floor is required: above power 1 a mean near 0 costs about ``y * p^(1-q)``, which grows without bound (a 2000
    EUR claim at a floor of 1e-6 costs about 2e6, at 1 EUR about 2e3), so the floor sets the scale of the worst error
    and the definition states it. With a weight the target is an amount per unit of the weight and the weight is the
    unit count (the compound-Poisson convention); an offset on the total corresponds to the weight ``w^(2-q)``, so a
    source that scores totals with an offset needs that form stated. NaN and infinite predictions still raise.
    """
    return _sklearn_metrics().mean_tweedie_deviance(
        np.asarray(y_true, dtype=float),
        _floored(y_pred, params),
        power=float(params["power"]),
        sample_weight=_row_weight(weight),
    )


@dataclass(frozen=True)
class MetricDef:
    """One metric of the registry: what it takes and how it is computed.

    Attributes:
        name: The registry name (the spec's ``name``).
        problem_types: The problem types it scores.
        prediction: ``proba``, ``label`` or ``value``.
        greater_is_better: Whether a higher score is better.
        fn: ``fn(y_true, y_pred, *, labels=None, params, **inputs) -> float``.
        implementation: The function it calls, for the reader (``sklearn.metrics.roc_auc_score``).
        definition: The metric as a one-line formula.
        kind: ``standard`` (a scikit-learn / scipy function) or ``custom`` (implemented here).
        inputs: The input roles it needs (``group``, ``weight``): columns of the frame passed by role.
        params: The params it takes, each with a short description (the params schema).
        predictions: Other prediction kinds it takes, chosen by ``params["prediction"]``.
        check_params: Raises a ValueError on invalid params (a missing matrix, a bad ``k``).
        reference: Where the metric is defined, and the official implementation it is tested against.
        prediction_domain: The values a ``value`` prediction must take, on the original scale: ``None`` (any finite
            value) or ``positive`` (an expected mean, as for ``mean_poisson_deviance``). The metric-computes check
            draws its test predictions in this domain.
        optional_inputs: Input roles it may take but does not need (the ``weight`` of a deviance or of RMSE); without
            one every row weighs the same.
        row_weight: Whether its ``weight`` input is a row weight (each row counts in proportion to it), the kind a
            task may also train with (:func:`row_weight_column`); ``False`` for a weight read another way.
        weighted_definition: The one-line formula of a spec that maps the optional ``weight``, when
            :attr:`definition` is the unweighted one (``rmse``); ``None`` when :attr:`definition` covers both (the
            deviances). It keeps the spec of an unweighted metric, and so a built container's checksum, unchanged.
        rank_only: Whether it reads the predictions only through their order: a Gini sorted by the prediction, and
            ROC AUC and average precision, which read the order of the positive class's probability. An increasing
            function of the predictions leaves such a metric as it is. The inverse of a ``target_transform`` is one,
            so the transformed predictions are scored as they are, which keeps a large log-scale prediction from
            overflowing on the way back. A rescaling of the probabilities of a binary task is another, so a caller
            may skip a calibration that such a metric cannot see (:func:`rank_only`).
        one_class_undefined: Whether a test fold of one class leaves it undefined (SPLIT-16): it ranks the predictions
            against both classes (ROC AUC, average precision, a Gini), or normalises by what alarms could gain (the
            early-detection utility). Under such a metric a single-class test fold is an error, not a warning.
        optimum: The best score any prediction can reach, a bound no score passes: 1 for the AUCs, the
            correlations, the accuracies and the normalized Ginis, 0 for the losses and deviances. A function of the
            params where the bound depends on them (``cost_matrix``: the smallest cost of its matrix). ``None`` for a
            metric whose best value changes with the scored rows (``net_revenue_at_cost``, ``ordered_lorenz_gini``),
            which has no error ``optimum - score`` (:meth:`optimum_for`).
        best_is_truth: Whether the true target, handed in as the prediction, reaches the best score any prediction
            can reach on every set of rows. Stated for a metric without a fixed :attr:`optimum`: the score of the
            truth is then the reference value of the scored rows, and the error of a prediction its distance to it.
    """

    name: str
    problem_types: tuple[str, ...]
    prediction: str
    greater_is_better: bool
    fn: Callable[..., float]
    implementation: str
    definition: str
    kind: str = "standard"
    inputs: tuple[str, ...] = ()
    params: Mapping[str, str] = field(default_factory=dict)
    predictions: tuple[str, ...] = ()
    check_params: Callable[[Mapping[str, Any]], None] | None = field(default=None, compare=False)
    reference: str | None = None
    prediction_domain: str | None = None
    optional_inputs: tuple[str, ...] = ()
    row_weight: bool = False
    weighted_definition: str | None = None
    rank_only: bool = False
    one_class_undefined: bool = False
    optimum: float | Callable[[Mapping[str, Any]], float] | None = field(default=None, compare=False)
    best_is_truth: bool = field(default=False, compare=False)

    def optimum_for(self, params: Mapping[str, Any] | None) -> float | None:
        """The best score under ``params`` (:attr:`optimum`), or ``None`` when the metric has no fixed one."""
        if callable(self.optimum):
            return float(self.optimum(dict(params or {})))
        return self.optimum

    def definition_for(self, inputs: Mapping[str, str] | None) -> str:
        """The one-line formula of a spec that maps ``inputs``: :attr:`weighted_definition` when the spec maps the
        ``weight`` and the metric has one, else :attr:`definition`.
        """
        if self.weighted_definition is not None and "weight" in (inputs or {}):
            return self.weighted_definition
        return self.definition

    def prediction_for(self, params: Mapping[str, Any] | None) -> str:
        """The prediction kind under ``params``: :attr:`prediction`, or ``params["prediction"]`` when the metric
        also takes one of :attr:`predictions` (``cost_matrix`` scores labels, or probabilities by their least
        expected cost).
        """
        chosen = (params or {}).get("prediction", self.prediction)
        allowed = (self.prediction, *self.predictions)
        if chosen not in allowed:
            raise ValueError(f"metric {self.name!r} takes the prediction kind(s) {list(allowed)}, not {chosen!r}.")
        return chosen

    def validate(self, params: Mapping[str, Any] | None) -> None:
        """Raise a ValueError when ``params`` do not fit the metric (unknown names, missing or invalid values)."""
        params = dict(params or {})
        unknown = sorted(set(params) - set(self.params))
        if unknown:
            raise ValueError(f"metric {self.name!r} takes the params {sorted(self.params)}, not {unknown}.")
        self.prediction_for(params)
        if self.check_params is not None:
            self.check_params(params)


def _standard(name, problem_types, prediction, greater_is_better, fn, implementation, definition, **extra) -> MetricDef:
    return MetricDef(name, tuple(problem_types), prediction, greater_is_better, fn, implementation, definition, **extra)


_BIN = ("binary_classification",)
_MULTI = ("multiclass_classification",)
_CLF = (*_BIN, *_MULTI)
_REG = ("regression",)
_HIGHER, _LOWER = True, False  # greater_is_better

METRICS: dict[str, MetricDef] = {
    d.name: d
    for d in (
        # binary classification
        _standard(
            "roc_auc",
            _BIN,
            "proba",
            _HIGHER,
            _roc_auc,
            "sklearn.metrics.roc_auc_score",
            "area under the ROC curve",
            optional_inputs=("weight",),
            row_weight=True,
            rank_only=True,
            weighted_definition="area under the ROC curve, each positive-negative pair counted with w_i * w_j, w the "
            "weight input (finite, >= 0)",
            one_class_undefined=True,
            optimum=1.0,
        ),
        _standard(
            "partial_roc_auc",
            _BIN,
            "proba",
            _HIGHER,
            _partial_roc_auc,
            "sklearn.metrics.roc_auc_score(max_fpr=max_fpr)",
            "area under the ROC curve up to the false positive rate max_fpr, standardised by McClish (1989): "
            "0.5 * (1 + (A - A_min) / (A_max - A_min)), A the partial area, A_min = max_fpr^2 / 2 (the diagonal) and "
            "A_max = max_fpr (a perfect ranking)",
            params={
                "max_fpr": "the false positive rate the area is taken up to, in (0, 1); required: the low-rate region "
                "a detector operates in"
            },
            check_params=_check_max_fpr,
            reference="McClish 1989, Medical Decision Making 9(3):190-195, doi 10.1177/0272989X8900900307; "
            "scikit-learn's roc_auc_score(max_fpr=...)",
            one_class_undefined=True,
            optimum=1.0,
        ),
        _standard(
            "average_precision",
            _BIN,
            "proba",
            _HIGHER,
            _average_precision,
            "sklearn.metrics.average_precision_score",
            "area under the precision-recall curve (step-wise)",
            rank_only=True,
            one_class_undefined=True,
            optimum=1.0,
        ),
        _standard(
            "log_loss",
            _CLF,
            "proba",
            _LOWER,
            _log_loss,
            "sklearn.metrics.log_loss",
            "mean of -log p(true class)",
            optional_inputs=("weight",),
            row_weight=True,
            weighted_definition="sum(w * -log p(true class)) / sum(w), w the weight input (finite, >= 0)",
            optimum=0.0,
        ),
        _standard(
            "accuracy",
            _CLF,
            "label",
            _HIGHER,
            _label_metric("accuracy_score"),
            "sklearn.metrics.accuracy_score",
            "share of rows with the right class",
            optimum=1.0,
        ),
        _standard(
            "balanced_accuracy",
            _CLF,
            "label",
            _HIGHER,
            _label_metric("balanced_accuracy_score"),
            "sklearn.metrics.balanced_accuracy_score",
            "mean of the per-class recalls",
            optimum=1.0,
        ),
        _standard(
            "f1",
            _BIN,
            "label",
            _HIGHER,
            _positive_label_metric("f1_score"),
            "sklearn.metrics.f1_score(pos_label=labels[1])",
            "harmonic mean of precision and recall of the positive class",
            optimum=1.0,
        ),
        _standard(
            "mcc",
            _CLF,
            "label",
            _HIGHER,
            _label_metric("matthews_corrcoef"),
            "sklearn.metrics.matthews_corrcoef",
            "Matthews correlation coefficient",
            optimum=1.0,
        ),
        _standard(
            "precision",
            _BIN,
            "label",
            _HIGHER,
            _positive_label_metric("precision_score"),
            "sklearn.metrics.precision_score(pos_label=labels[1])",
            "TP / (TP + FP) of the positive class",
            optimum=1.0,
        ),
        _standard(
            "recall",
            _BIN,
            "label",
            _HIGHER,
            _positive_label_metric("recall_score"),
            "sklearn.metrics.recall_score(pos_label=labels[1])",
            "TP / (TP + FN) of the positive class",
            optimum=1.0,
        ),
        # multiclass classification
        _standard(
            "f1_macro",
            _MULTI,
            "label",
            _HIGHER,
            _label_metric("f1_score", takes_labels=True, average="macro", zero_division=0.0),
            "sklearn.metrics.f1_score(average='macro')",
            "unweighted mean of the per-class F1",
            optimum=1.0,
        ),
        _standard(
            "f1_micro",
            _MULTI,
            "label",
            _HIGHER,
            _label_metric("f1_score", takes_labels=True, average="micro", zero_division=0.0),
            "sklearn.metrics.f1_score(average='micro')",
            "F1 of the pooled counts (equals accuracy for single-label data)",
            optimum=1.0,
        ),
        _standard(
            "f1_weighted",
            _MULTI,
            "label",
            _HIGHER,
            _label_metric("f1_score", takes_labels=True, average="weighted", zero_division=0.0),
            "sklearn.metrics.f1_score(average='weighted')",
            "mean of the per-class F1 weighted by class support",
            optimum=1.0,
        ),
        _standard(
            "roc_auc_ovo_macro",
            _MULTI,
            "proba",
            _HIGHER,
            _roc_auc_multiclass("ovo"),
            "sklearn.metrics.roc_auc_score(multi_class='ovo', average='macro')",
            "mean ROC AUC over all pairs of classes",
            one_class_undefined=True,
            optimum=1.0,
        ),
        _standard(
            "roc_auc_ovr_macro",
            _MULTI,
            "proba",
            _HIGHER,
            _roc_auc_multiclass("ovr"),
            "sklearn.metrics.roc_auc_score(multi_class='ovr', average='macro')",
            "mean ROC AUC of each class against the rest",
            one_class_undefined=True,
            optimum=1.0,
        ),
        # regression
        _standard(
            "mean_poisson_deviance",
            _REG,
            "value",
            _LOWER,
            _poisson_deviance,
            "sklearn.metrics.mean_poisson_deviance(sample_weight=weight), the predictions floored at min_prediction",
            "2*sum(w*(y*log(y/p)-y+p))/sum(w), w the optional weight input (1 without it); finite y>=0; p below "
            "min_prediction counts as it",
            prediction_domain="positive",
            params={
                "min_prediction": "required floor on the predictions, on the original scale (after the inverse of "
                "target_transform): a smaller prediction counts as this value; a finite number above 0, the lowest "
                "value the actor acts on, never above the smallest plausible mean"
            },
            check_params=_check_poisson,
            optional_inputs=("weight",),
            row_weight=True,
            optimum=0.0,
        ),
        _standard(
            "rmse",
            _REG,
            "value",
            _LOWER,
            _rmse,
            "sklearn.metrics.root_mean_squared_error(sample_weight=weight)",
            "sqrt(mean((y - p)^2))",
            optional_inputs=("weight",),
            row_weight=True,
            weighted_definition="sqrt(sum(w * (y - p)^2) / sum(w)), w the weight input (finite, >= 0)",
            optimum=0.0,
        ),
        _standard(
            "mae",
            _REG,
            "value",
            _LOWER,
            _value_metric("mean_absolute_error"),
            "sklearn.metrics.mean_absolute_error",
            "mean(|y - p|)",
            optimum=0.0,
        ),
        _standard(
            "mse",
            _REG,
            "value",
            _LOWER,
            _value_metric("mean_squared_error"),
            "sklearn.metrics.mean_squared_error",
            "mean((y - p)^2)",
            optimum=0.0,
        ),
        _standard(
            "r2",
            _REG,
            "value",
            _HIGHER,
            _value_metric("r2_score"),
            "sklearn.metrics.r2_score",
            "1 - SS_res / SS_tot",
            optimum=1.0,
        ),
        _standard(
            "rmsle",
            _REG,
            "value",
            _LOWER,
            _rmsle,
            "sklearn.metrics.root_mean_squared_log_error, the predictions floored at 0",
            "sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0",
            optimum=0.0,
        ),
        _standard(
            "mape",
            _REG,
            "value",
            _LOWER,
            _mape,
            "sklearn.metrics.mean_absolute_percentage_error",
            "mean(|y - p| / |y|); NaN when a true value is 0 (scikit-learn divides by eps there)",
            optimum=0.0,
        ),
        _standard(
            "median_absolute_error",
            _REG,
            "value",
            _LOWER,
            _value_metric("median_absolute_error"),
            "sklearn.metrics.median_absolute_error",
            "median(|y - p|)",
            optimum=0.0,
        ),
        _standard(
            "pearsonr",
            _REG,
            "value",
            _HIGHER,
            _correlation("pearsonr"),
            "scipy.stats.pearsonr",
            "Pearson correlation of y and p",
            optimum=1.0,
        ),
        _standard(
            "spearmanr",
            _REG,
            "value",
            _HIGHER,
            _correlation("spearmanr"),
            "scipy.stats.spearmanr",
            "Spearman rank correlation of y and p",
            optimum=1.0,
        ),
        MetricDef(
            "mean_tweedie_deviance",
            _REG,
            "value",
            _LOWER,
            _tweedie_deviance,
            "sklearn.metrics.mean_tweedie_deviance(sample_weight=weight), the predictions floored at min_prediction",
            "sum(w * 2 * (y^(2-q) / ((1-q)(2-q)) - y p^(1-q) / (1-q) + p^(2-q) / (2-q))) / sum(w) at power q (1 "
            "Poisson; 1 < q < 2 a compound Poisson-gamma cost, y >= 0; q >= 2 needs y > 0), w the optional weight "
            "input (1 without it); p below min_prediction counts as it",
            params={
                "power": "the Tweedie power q >= 1, required (1.5 for a pure premium with many zero claims)",
                "min_prediction": "required floor on the predictions, on the original scale (after the inverse of "
                "target_transform): a smaller prediction counts as this value; a finite number above 0",
            },
            check_params=_check_tweedie,
            prediction_domain="positive",
            optional_inputs=("weight",),
            row_weight=True,
            optimum=0.0,
        ),
    )
}
"""Every metric a spec may name, by name."""


# --- the custom metrics -------------------------------------------------------------------------------------------
#
# Each takes ``fn(y_true, y_pred, *, labels=None, params, **inputs)`` with the inputs by role, as numpy arrays of the
# scored rows in any order: a metric that needs an order sorts by its ``order`` input, never by row position. A metric
# scores the rows it receives; a task whose prediction unit is a group (a customer's last statement, an instance's
# selected algorithm) is aggregated by the caller as the task's grouping declares, except where the metric itself
# defines the per-group step (``par_k``, ``mean_group_pearsonr``, ...). Each is tested against the official or
# reference implementation in ``tests/test_v2_metrics_custom.py``.


def _require(params: Mapping[str, Any], *names: str) -> None:
    missing = [n for n in names if n not in params]
    if missing:
        raise ValueError(f"missing param(s) {missing}.")


def _group_codes(values: Any) -> tuple[np.ndarray, int]:
    """Group ids as codes 0..G-1 (NaN is an error) and the number of groups."""
    codes, uniques = pd.factorize(np.asarray(values), use_na_sentinel=True)
    if (codes < 0).any():
        raise ValueError("a group or order input holds missing values.")
    return codes.astype(np.int64), len(uniques)


def _positive_mask(y: Any, labels: Any, y_true: np.ndarray) -> np.ndarray:
    """Whether each value of ``y`` (true or predicted labels) is the positive class, ``labels[1]``."""
    labels = _labels(y_true, labels)
    if len(labels) != 2:
        raise ValueError(f"a binary metric needs two classes, got {len(labels)}: {labels[:10]}.")
    return np.asarray(y) == labels[1]


def _top_k(params: Mapping[str, Any], n: int) -> int:
    """The cut-off ``k`` for ``n`` scored rows: ``params["k"]``, or ``ceil(k_fraction * n)``; at most ``n``."""
    k = int(params["k"]) if "k" in params else math.ceil(float(params["k_fraction"]) * n - 1e-09)
    return max(1, min(k, n))


def _check_top_k(params: Mapping[str, Any]) -> None:
    if ("k" in params) == ("k_fraction" in params):
        raise ValueError("give exactly one of k (a number of rows) and k_fraction (a share of the scored rows).")
    if "k" in params and not (isinstance(params["k"], int) and params["k"] >= 1):
        raise ValueError(f"k is a positive integer, not {params['k']!r}.")
    if "k_fraction" in params and not 0 < float(params["k_fraction"]) <= 1:
        raise ValueError(f"k_fraction is in (0, 1], not {params['k_fraction']!r}.")


# cost_matrix


def _check_cost_matrix(params: Mapping[str, Any]) -> None:
    _require(params, "labels", "matrix")
    labels, matrix = list(params["labels"]), np.asarray(params["matrix"], dtype=float)
    if len(set(labels)) != len(labels):
        raise ValueError(f"cost_matrix labels must be unique, got {labels}.")
    if matrix.shape != (len(labels), len(labels)):
        raise ValueError(f"cost_matrix matrix must be {len(labels)} x {len(labels)} (labels), got {matrix.shape}.")
    if not np.isfinite(matrix).all():
        raise ValueError("cost_matrix matrix must be finite.")


def _cost_matrix_optimum(params: Mapping[str, Any]) -> float:
    """The smallest cost of the matrix: the mean cost of a fold cannot fall below it."""
    return float(np.asarray(params["matrix"], dtype=float).min())


def _cost_matrix(y_true, y_pred, *, labels=None, params, **_):
    """Mean of ``matrix[true][pred]`` over the rows; from probabilities, ``pred`` is the least expected cost class."""
    cost_labels = list(params["labels"])
    matrix = np.asarray(params["matrix"], dtype=float)
    truth = _codes(y_true, cost_labels)
    if params.get("prediction", "label") == "proba":
        proba_labels = _labels(y_true, labels)
        proba = _class_proba(y_pred, len(proba_labels))
        columns = {label: i for i, label in enumerate(proba_labels)}
        unknown = [label for label in proba_labels if label not in set(cost_labels)]
        if unknown:
            raise ValueError(f"probability columns {unknown} are not in the cost matrix labels {cost_labels}.")
        in_cost_order = np.zeros((len(proba), len(cost_labels)))
        for j, label in enumerate(cost_labels):
            if label in columns:
                in_cost_order[:, j] = proba[:, columns[label]]
        predicted = np.argmin(in_cost_order @ matrix, axis=1)  # expected cost of predicting each class; ties: first
    else:
        predicted = _codes(y_pred, cost_labels)
    return float(matrix[truth, predicted].mean())


# precision_at_k / average_precision_at_k


def _precision_at_k(y_true, y_pred, *, labels=None, params, **_):
    """Share of positives among the ``k`` highest scores; rows tied at the cut-off count by their expected share."""
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    scores = _positive_proba(y_pred)
    k = _top_k(params, len(scores))
    cut = np.partition(scores, len(scores) - k)[len(scores) - k]  # the k-th highest score
    above = scores > cut
    tied = scores == cut
    slots = k - int(above.sum())
    hits = positive[above].sum() + slots * positive[tied].mean()
    return float(hits / k)


def _average_precision_at_k(y_true, y_pred, *, labels=None, params, **_):
    """AP@k: sum over ranks i <= k of precision@i * rel_i, over min(k, #positives); ties keep the row order."""
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    scores = _positive_proba(y_pred)
    k = _top_k(params, len(scores))
    n_positive = positive.sum()
    if n_positive == 0:
        return 0.0
    cut = np.partition(scores, len(scores) - k)[len(scores) - k]  # the k-th highest score
    candidates = np.flatnonzero(scores >= cut)  # the top k and the rows tied at the cut-off, in row order
    order = candidates[np.argsort(-scores[candidates], kind="stable")[:k]]
    rel = positive[order]
    precision = np.cumsum(rel) / np.arange(1, k + 1)
    return float((precision * rel).sum() / min(k, n_positive))


# average_precision_at_base_rate: average precision with the positives' share set to a fixed rate


def _check_base_rate(params: Mapping[str, Any]) -> None:
    _require(params, "base_rate")
    rate = params["base_rate"]
    if isinstance(rate, bool) or not isinstance(rate, (int, float)) or not 0 < rate < 1:
        raise ValueError(f"base_rate is a number in (0, 1), not {rate!r}.")


def _average_precision_at_base_rate(y_true, y_pred, *, labels=None, params, **_):
    """Average precision as if the positives were ``base_rate`` of the rows: each negative row weighs
    ``n_pos / n_neg * (1 - base_rate) / base_rate``, each positive 1, so recall is unchanged and precision is the one
    a set with that positive share would see. It is scikit-learn's ``average_precision_score`` with that
    ``sample_weight``, and close to the mean average precision of subsets that keep every negative and draw the
    positives to the rate, without the draw's noise.

    Tied scores form one threshold and enter the curve together (scikit-learn's rule), so the score does not depend
    on the row order. NaN when the scored rows hold one class: without a positive or a negative there is no share to
    set.
    """
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    n_positive = positive.sum()
    n_negative = positive.size - n_positive
    if n_positive == 0 or n_negative == 0:
        return float("nan")
    rate = float(params["base_rate"])
    negative_weight = n_positive / n_negative * (1.0 - rate) / rate
    _, block = np.unique(-_positive_proba(y_pred), return_inverse=True)  # thresholds by descending score
    n_blocks = block.max() + 1
    block_positive = np.bincount(block, weights=positive, minlength=n_blocks)
    block_negative = np.bincount(block, weights=1.0 - positive, minlength=n_blocks)
    hits = np.cumsum(block_positive)
    precision = hits / (hits + negative_weight * np.cumsum(block_negative))  # each block holds a row, so > 0 below
    return float((block_positive * precision).sum() / n_positive)


# rmspe


def _rmspe(y_true, y_pred, **_):
    """sqrt(mean(((y - p) / y)^2)) over the rows with y != 0."""
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    keep = y != 0
    if not keep.any():
        return float("nan")
    return float(np.sqrt(np.mean(((y[keep] - p[keep]) / y[keep]) ** 2)))


# net_revenue_at_cost: act on every row whose predicted value exceeds the cost of acting


def _check_net_revenue_at_cost(params: Mapping[str, Any]) -> None:
    _require(params, "cost")
    cost = params["cost"]
    if isinstance(cost, bool) or not isinstance(cost, (int, float)) or not math.isfinite(cost) or cost < 0:
        raise ValueError(f"net_revenue_at_cost cost is a finite number >= 0, got {cost!r}.")


def _net_revenue_at_cost(y_true, y_pred, *, params, **_):
    """Mean over the rows of (y - cost) where the predicted value is over the cost, 0 elsewhere.

    The rows acted on are those with ``p > cost`` (strictly: a prediction equal to the cost is not acted on), so the
    score does not depend on the row order. Divided by all scored rows, not by the rows acted on: the net revenue per
    row of the fold, comparable across folds of different sizes (MET-7).
    """
    cost = float(params["cost"])
    y = np.asarray(y_true, dtype=float)
    act = np.asarray(y_pred, dtype=float) > cost
    return float(np.where(act, y - cost, 0.0).sum() / len(y))


# gini_top_capture: the AmEx default-prediction metric


def _check_gini_top_capture(params: Mapping[str, Any]) -> None:
    if not 0 < float(params.get("top_fraction", 0.04)) <= 1:
        raise ValueError("top_fraction is in (0, 1].")
    if float(params.get("negative_weight", 20)) <= 0:
        raise ValueError("negative_weight is positive.")


def _amex_gini(positive: np.ndarray, weight: np.ndarray, scores: np.ndarray) -> float:
    """The AmEx weighted Gini, sum of w_i (L_i - R_i) over the rows by descending score, L and R the cumulative shares
    of the weighted positives and of the weight through row i. Rows tied in score take the mean over the orderings of
    the tie: a tied row's expected cumulative share is the share before its block plus half of the block's and half of
    its own, so without ties the official value is unchanged.
    """
    _, block = np.unique(-np.asarray(scores, dtype=float), return_inverse=True)
    n_blocks = block.max() + 1
    hits = weight * positive
    block_w = np.bincount(block, weights=weight, minlength=n_blocks)
    block_h = np.bincount(block, weights=hits, minlength=n_blocks)
    before_w = (np.cumsum(block_w) - block_w)[block]
    before_h = (np.cumsum(block_h) - block_h)[block]
    random = (before_w + (block_w[block] + weight) / 2) / weight.sum()
    lorentz = (before_h + (block_h[block] + hits) / 2) / hits.sum()
    return float((weight * (lorentz - random)).sum())


def _amex_top_capture(positive: np.ndarray, weight: np.ndarray, scores: np.ndarray, top_fraction: float) -> float:
    """Share of the positives within the top ``top_fraction`` of the weight by descending score. A row counts when the
    cumulative weight through it fits in ``int(top_fraction * total weight)``, as in the official code; a block of
    tied rows across the cut-off counts its positives by the share of its weight that fits (about the mean over the
    orderings of the tie; the official code takes the row order).
    """
    _, block = np.unique(-np.asarray(scores, dtype=float), return_inverse=True)
    n_blocks = block.max() + 1
    block_w = np.bincount(block, weights=weight, minlength=n_blocks)
    block_p = np.bincount(block, weights=positive, minlength=n_blocks)
    block_n = np.bincount(block, minlength=n_blocks)
    cutoff = int(top_fraction * weight.sum())
    before = np.cumsum(block_w) - block_w
    fits = np.clip((cutoff - before) / block_w, 0.0, 1.0)
    fits = np.where(block_n == 1, (before + block_w <= cutoff).astype(float), fits)
    return float((fits * block_p).sum() / positive.sum())


def _gini_top_capture(y_true, y_pred, *, labels=None, params, **_):
    """0.5 * (normalized weighted Gini + share of positives in the top ``top_fraction`` of the weight); NaN when the
    scored rows hold one class. Tied scores take the mean over their orderings (see :func:`_amex_gini`), so the score
    does not depend on the row order.
    """
    top_fraction = float(params.get("top_fraction", 0.04))
    negative_weight = float(params.get("negative_weight", 20))
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    if positive.min() == positive.max():
        return float("nan")
    scores = _positive_proba(y_pred)
    weight = np.where(positive == 0, negative_weight, 1.0)
    gini = _amex_gini(positive, weight, scores)
    gini_max = _amex_gini(positive, weight, positive)
    return float(0.5 * (gini / gini_max + _amex_top_capture(positive, weight, scores, top_fraction)))


# normalized_gini and normalized_weighted_gini: the insurers' Kaggle metrics (Allstate 2011, Liberty Mutual 2014)


def _descending_groups(y_sort, *columns: np.ndarray) -> list[np.ndarray]:
    """Sums of each column per value of ``y_sort``, the values in descending order (tied rows form one group).

    The official codes break ties by row order, so their score depends on how the rows are stored (a constant
    prediction scores up to 0.1 on a claims table). Treating tied rows as one group gives the mean score over the
    orderings of the ties: a constant prediction scores 0, and without ties the official value is unchanged.
    """
    _, inverse = np.unique(-np.asarray(y_sort, dtype=float), return_inverse=True)
    n_groups = inverse.max() + 1
    return [np.bincount(inverse, weights=c, minlength=n_groups) for c in columns]


def _gini(actual: np.ndarray, y_sort) -> float:
    n = actual.size
    count, total = _descending_groups(y_sort, np.ones(n), actual)
    mean_position = np.cumsum(count) - (count - 1) / 2.0  # 1-based, a tie group at its mean position
    return float(((total * (n + 1 - mean_position)).sum() / actual.sum() - (n + 1) / 2.0) / n)


def _normalized_gini(y_true, y_pred, **_):
    """Gini of the losses ordered by the prediction over the Gini of the perfect order (Kaggle's normalized Gini)."""
    actual = np.asarray(y_true, dtype=float)
    if actual.sum() == 0:
        return float("nan")
    best = _gini(actual, actual)
    if best == 0:  # every loss equal (or one row): no order can be better than another
        return float("nan")
    return _gini(actual, y_pred) / best


def _weighted_gini(actual: np.ndarray, weight: np.ndarray, y_sort) -> float:
    w, aw = _descending_groups(y_sort, weight, actual * weight)
    random = np.cumsum(w) / w.sum()
    lorentz = np.cumsum(aw) / aw.sum()
    return float(lorentz[1:] @ random[:-1] - lorentz[:-1] @ random[1:])


def _normalized_weighted_gini(y_true, y_pred, *, weight, **_):
    """Liberty Mutual's weighted Gini of the prediction over the weighted Gini of the perfect order."""
    actual = np.asarray(y_true, dtype=float)
    w = np.asarray(weight, dtype=float)
    if (actual * w).sum() == 0 or w.sum() == 0:
        return float("nan")
    best = _weighted_gini(actual, w, actual)
    if best == 0:  # every loss equal (or one row): no order can be better than another
        return float("nan")
    return _weighted_gini(actual, w, y_pred) / best


def _ordered_lorenz_gini(y_true, y_pred, *, weight, params=None, **_):
    """Frees et al.'s Gini of the losses ordered by the relativity score / base premium (the base is ``weight``).

    With ``params["per_unit"]`` the target and the prediction are already per unit of ``weight`` (a loss per year
    insured, the weight the years): the rows are ordered by the prediction and weighted by ``weight``, the same score
    as the totals ``y * weight`` and ``p * weight`` on the base ``weight`` (the unnormalised weighted Gini).
    """
    loss = np.asarray(y_true, dtype=float)
    base = np.asarray(weight, dtype=float)
    if not np.isfinite(base).all() or (base <= 0).any():
        raise ValueError("ordered_lorenz_gini needs a positive, finite base (or weight) in every row.")
    pred = np.asarray(y_pred, dtype=float)
    if not (params or {}).get("per_unit"):
        loss, pred = loss / base, pred / base
    if (loss * base).sum() == 0:
        return float("nan")
    # the raw sum is negative for an order better than the base (Liberty's normalisation divides two such sums)
    return -_weighted_gini(loss, base, pred)


def _check_ordered_lorenz_gini(params: Mapping[str, Any]) -> None:
    if "per_unit" in params and not isinstance(params["per_unit"], bool):
        raise ValueError(f"per_unit is True or False, not {params['per_unit']!r}.")


# rescaled_mean_tweedie_deviance: a market that scales every tariff by one factor to the same total


def _rescaled_tweedie_deviance(y_true, y_pred, *, params, weight, **_):
    """The weighted Tweedie deviance of the predictions after one uniform rescaling that balances them with the truth
    on the scored rows: ``c = sum(w * y) / sum(w * p)``, then ``mean_tweedie_deviance(y, c * p, sample_weight=w)``.

    A pricing game whose market scales every player's premiums by one factor to a common total before each insured
    goes to the cheapest (the 2016 actuarial pricing game: "un facteur d'inflation appliqué uniformément") rewards the
    relative prices, their order and their spread, and not their level. This score does the same: it is invariant to
    a common positive scale of the predictions (while they stay above the floor), so it cannot reward the level, and,
    unlike a Gini, it sees a change of spread. ``c`` is the balance of the premiums with the claims of the scored rows,
    an oracle scale read from their labels as the deviance reads them; the model never sees it. It is the scale that
    minimises the deviance only at power 1 (at power q that is ``sum(w y p^(1-q)) / sum(w p^(2-q))``).

    The predictions are floored at ``params["min_prediction"]`` before the factor, as a model's output is clipped
    before it is scored. NaN when the scored rows carry no loss (``sum(w * y) = 0``): there is no total to share.
    NaN and infinite predictions still raise.
    """
    y = np.asarray(y_true, dtype=float)
    w = _row_weight(weight)
    p = _floored(y_pred, params)
    loss = float(w @ y)
    if loss == 0:
        return float("nan")
    scale, power = loss / float(w @ p), float(params["power"])
    return float(_sklearn_metrics().mean_tweedie_deviance(y, scale * p, power=power, sample_weight=w))


# weighted_pearsonr


def _check_weights(params: Mapping[str, Any]) -> None:
    weights = params.get("weights")
    if weights is not None:
        if not isinstance(weights, Mapping) or not weights:
            raise ValueError("weights maps each value of the weight column to its weight: {'Bitcoin': 6.78, ...}.")
        if not all(isinstance(w, (int, float)) and w >= 0 for w in weights.values()):
            raise ValueError("weights are non-negative numbers.")


def _row_weights(weight: Any, params: Mapping[str, Any]) -> np.ndarray:
    mapping = params.get("weights")
    if mapping is None:
        return np.asarray(weight, dtype=float)
    mapped = pd.Series(np.asarray(weight)).astype(object).map(dict(mapping))
    if mapped.isna().any():
        missing = sorted({str(v) for v in pd.Series(np.asarray(weight))[mapped.isna().to_numpy()]})[:10]
        raise ValueError(f"weight column values {missing} have no entry in params['weights'].")
    return mapped.to_numpy(dtype=float)


def _weighted_pearsonr(y_true, y_pred, *, weight, params, **_):
    """Pearson correlation of y and p with the rows weighted by ``weight`` (or ``params['weights'][weight]``). As
    :func:`_correlation`, over the rows of positive weight: NaN when the truth does not vary there (or no row has
    weight), 0 when the prediction does not.
    """
    w = _row_weights(weight, params)
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    weighted = w > 0
    if weighted.sum() < 2 or np.ptp(y[weighted]) == 0:
        return float("nan")
    if np.ptp(p[weighted]) == 0:
        return 0.0
    sum_w = w.sum()
    dy = y - (w * y).sum() / sum_w
    dp = p - (w * p).sum() / sum_w
    cov = (w * dy * dp).sum()
    return float(cov / np.sqrt((w * dy * dy).sum() * (w * dp * dp).sum()))


# mean_group_pearsonr


def _group_center(values: np.ndarray, codes: np.ndarray, n_groups: int) -> np.ndarray:
    means = np.bincount(codes, weights=values, minlength=n_groups) / np.bincount(codes, minlength=n_groups)
    return values - means[codes]


def _group_range(values: np.ndarray, codes: np.ndarray, n_groups: int) -> np.ndarray:
    """Per group, the largest value minus the smallest (0 for a group whose values are all equal)."""
    high = np.full(n_groups, -np.inf)
    low = np.full(n_groups, np.inf)
    np.maximum.at(high, codes, values)
    np.minimum.at(low, codes, values)
    return high - low


def _signed_power(values: np.ndarray, power: float) -> np.ndarray:
    return np.sign(values) * np.abs(values) ** power


def _check_group_corr(params: Mapping[str, Any]) -> None:
    if params.get("method", "pearson") not in ("pearson", "numerai_corr"):
        raise ValueError(f"method is 'pearson' or 'numerai_corr', not {params.get('method')!r}.")


def _mean_group_pearsonr(y_true, y_pred, *, group, params, **_):
    """Mean over groups of the per-group Pearson correlation; ``method="numerai_corr"`` first transforms as Numerai's
    CORR (predictions: per-group rank, gaussianized, signed power 1.5; target: per-group centred, signed power 1.5).

    A group whose target is constant (one row, or one value) is left out of the mean: no prediction can rank it. A
    group whose target varies but whose predictions are all equal scores 0, so a constant baseline gets a score (0)
    instead of NaN, and a group a model declines to rank counts as no skill instead of leaving the mean (Lennart,
    2026-11-05, huesken_sirna_efficacy issue 6). Both are decided on the values as given, before any transform, so a
    float constant such as 0.3 is not mistaken for a ranking by rounding noise. ``numerai_tools`` returns NaN for such
    an era instead of 0; on every other era the two agree.
    """
    codes, n_groups = _group_codes(group)
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    target_varies = _group_range(y, codes, n_groups) > 0
    constant_prediction = _group_range(p, codes, n_groups) == 0
    if params.get("method", "pearson") == "numerai_corr":
        from scipy.special import ndtri  # noqa: PLC0415 - imported when a metric is computed, not with the module

        frame = pd.DataFrame({"g": codes, "p": p})
        ranks = frame.groupby("g", sort=False)["p"].rank(method="average").to_numpy()
        counts = np.bincount(codes, minlength=n_groups)[codes]
        p = _signed_power(ndtri((ranks - 0.5) / counts), 1.5)
        y = _signed_power(_group_center(y, codes, n_groups), 1.5)
    dy = _group_center(y, codes, n_groups)
    dp = _group_center(p, codes, n_groups)
    cov = np.bincount(codes, weights=dy * dp, minlength=n_groups)
    var = np.bincount(codes, weights=dy * dy, minlength=n_groups) * np.bincount(
        codes, weights=dp * dp, minlength=n_groups
    )
    with np.errstate(invalid="ignore", divide="ignore"):
        corr = np.where(constant_prediction, 0.0, cov / np.sqrt(var))
    corr = corr[target_varies]
    return float(corr.mean()) if len(corr) else float("nan")


# mean_group_normalized_rmse


def _mean_group_normalized_rmse(y_true, y_pred, *, group, **_):
    """Mean over groups of the group's RMSE divided by the standard deviation of its true values (population, ddof 0),
    so each group counts once whatever its scale; equal to the mean over groups of sqrt(1 - R^2). Groups whose true
    values do not vary (one row, or all equal) are left out of the mean. That is decided on the values as given, not
    on the computed variance: a constant such as 0.1 leaves a variance of about 1e-34 from rounding in the mean, which
    would divide the group's error into about 1e17. A range below 1e-12 of the group's largest absolute value counts
    as constant too, as values equal but for float noise (0.1 and 0.1 + 1e-17) would blow up the same way.
    """
    codes, n_groups = _group_codes(group)
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    count = np.bincount(codes, minlength=n_groups)
    mse = np.bincount(codes, weights=(y - p) ** 2, minlength=n_groups) / count
    var = np.bincount(codes, weights=_group_center(y, codes, n_groups) ** 2, minlength=n_groups) / count
    scale = np.zeros(n_groups)
    np.maximum.at(scale, codes, np.abs(y))
    keep = _group_range(y, codes, n_groups) > 1e-12 * scale
    return float(np.sqrt(mse[keep] / var[keep]).mean()) if keep.any() else float("nan")


# hierarchical_balanced_accuracy


def _hierarchical_balanced_accuracy(y_true, y_pred, *, group, **_):
    """Accuracy per group (fine level, e.g. strain), averaged over the groups of each true class (coarse level, e.g.
    species), then averaged over the classes present.
    """
    truth = np.asarray(y_true)
    correct = (truth == np.asarray(y_pred)).astype(float)
    class_codes, _ = _group_codes(truth)
    group_codes, _ = _group_codes(group)
    pair_codes, pairs = pd.factorize(pd.MultiIndex.from_arrays([class_codes, group_codes]))
    n_pairs = len(pairs)
    per_group = np.bincount(pair_codes, weights=correct, minlength=n_pairs) / np.bincount(pair_codes, minlength=n_pairs)
    pair_class = pairs.get_level_values(0).to_numpy()
    per_class = pd.Series(per_group).groupby(pair_class).mean()
    return float(per_class.mean())


# gini_stability (Home Credit 2024)


def _rank_auc_per_group(positive: np.ndarray, scores: np.ndarray, codes: np.ndarray, n_groups: int) -> np.ndarray:
    """ROC AUC per group by the rank-sum (Mann-Whitney) formula, ties at half; NaN for a group with one class."""
    ranks = pd.DataFrame({"g": codes, "s": scores}).groupby("g", sort=False)["s"].rank(method="average").to_numpy()
    n_pos = np.bincount(codes, weights=positive, minlength=n_groups)
    n_all = np.bincount(codes, minlength=n_groups)
    n_neg = n_all - n_pos
    rank_sum = np.bincount(codes, weights=ranks * positive, minlength=n_groups)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (rank_sum - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)


def _gini_stability(y_true, y_pred, *, labels=None, params, order, **_):
    """Per period (sorted ``order`` value) gini = 2 AUC - 1; a least-squares line over the period index (0, 1, ...);
    mean(gini) + slope_weight * min(0, slope) - residual_std_weight * std(residuals). Periods with one class are
    left out (the official code fails on them); the others keep their positions on the line, so a period left out
    does not shift the later ones and bend the slope.
    """
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    scores = _positive_proba(y_pred)
    codes, uniques = pd.factorize(np.asarray(order), sort=True)
    if (codes < 0).any():
        raise ValueError("the order input holds missing values.")
    gini = 2 * _rank_auc_per_group(positive, scores, codes, len(uniques)) - 1
    x = np.flatnonzero(np.isfinite(gini))  # each kept period at its own position, so a dropped one leaves a gap
    gini = gini[x]
    if len(gini) < 2:
        return float("nan")
    slope, intercept = np.polyfit(x, gini, 1)
    residuals = gini - (slope * x + intercept)
    return float(
        np.mean(gini)
        + float(params.get("slope_weight", 88.0)) * min(0.0, slope)
        - float(params.get("residual_std_weight", 0.5)) * np.std(residuals)
    )


# par_k


def _check_par_k(params: Mapping[str, Any]) -> None:
    _require(params, "cutoff")
    if float(params["cutoff"]) <= 0:
        raise ValueError("cutoff is a positive runtime.")
    if float(params.get("k", 10)) <= 0:
        raise ValueError("k is positive.")


def _par_k(y_true, y_pred, *, group, params, **_):
    """Per group (instance) select the row (algorithm) with the lowest prediction; its true runtime counts as is, or
    as ``k * cutoff`` when it timed out (runtime >= cutoff * (1 - rel_tol)); mean over groups. Rows tied at the lowest
    prediction count as the mean of their penalized runtimes, the expected value when the tie is broken at random, so
    the score does not depend on the row order (a constant prediction scores the mean over the algorithms).
    """
    cutoff = float(params["cutoff"])
    k = float(params.get("k", 10))
    rel_tol = float(params.get("timeout_rel_tol", 1e-9))
    runtime = np.asarray(y_true, dtype=float)  # on the original scale: score() inverts the spec's target_transform
    penalized = np.where(runtime >= cutoff * (1 - rel_tol), k * cutoff, runtime)
    codes, n_groups = _group_codes(group)
    predicted = np.asarray(y_pred, dtype=float)
    lowest = np.full(n_groups, np.inf)
    np.minimum.at(lowest, codes, predicted)
    chosen = (predicted == lowest[codes]).astype(float)
    per_group = np.bincount(codes, weights=penalized * chosen, minlength=n_groups) / np.bincount(
        codes, weights=chosen, minlength=n_groups
    )
    return float(per_group.mean())


# mean_group_top_k_overlap


def _check_group_top_k(params: Mapping[str, Any]) -> None:
    _require(params, "k")
    if isinstance(params["k"], bool) or not isinstance(params["k"], int) or params["k"] < 1:
        raise ValueError(f"k is a positive integer, not {params['k']!r}.")


def _top_k_membership(values: np.ndarray, codes: np.ndarray, k: np.ndarray) -> np.ndarray:
    """Per row, the probability that it is among its group's ``k`` highest values when ties are broken at random:
    1 above the cut-off, 0 below, and for a block of tied values across the cut-off the free places over its size.
    """
    ranks = pd.DataFrame({"g": codes, "v": values}).groupby("g", sort=False)["v"]
    first = ranks.rank(method="min", ascending=False).to_numpy()  # 1 = the highest; a tied block spans first..last
    last = ranks.rank(method="max", ascending=False).to_numpy()
    return np.clip((k - first + 1) / (last - first + 1), 0.0, 1.0)


def _mean_group_top_k_overlap(y_true, y_pred, *, group, params, **_):
    """Per group, the share of its ``k`` highest true values that are among its ``k`` highest predictions, averaged
    over the groups. A group of ``k`` rows or fewer is left out: all its rows are in both top sets, so every model
    scores 1 there; NaN when no group is larger. Ties at either cut-off are broken at random and the expected share
    is taken, so the score does not depend on the row order; without ties it is the plain overlap.
    """
    codes, n_groups = _group_codes(group)
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    k = int(params["k"])
    keep = np.bincount(codes, minlength=n_groups) > k
    if not keep.any():
        return float("nan")
    k_rows = np.full(len(codes), float(k))
    overlap = _top_k_membership(y, codes, k_rows) * _top_k_membership(p, codes, k_rows)
    return float((np.bincount(codes, weights=overlap, minlength=n_groups)[keep] / k).mean())


# mean_group_roc_auc


def _mean_group_roc_auc(y_true, y_pred, *, labels=None, group, **_):
    """Mean over groups of the ROC AUC within the group (rank-sum formula, ties at half, as scikit-learn's
    ``roc_auc_score``). A group whose rows hold one class is left out of the mean: no prediction can rank it; NaN when
    every group holds one class. A group whose predictions are all equal scores 0.5, as a constant does pooled.
    """
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    codes, n_groups = _group_codes(group)
    auc = _rank_auc_per_group(positive, _positive_proba(y_pred), codes, n_groups)
    auc = auc[np.isfinite(auc)]
    return float(auc.mean()) if len(auc) else float("nan")


# mean_group_popt (effort-aware ranking)


#: The ranking keys ``mean_group_popt`` reads a submission by.
POPT_RANK_BY = ("score", "score_per_effort")
#: The effort a row of no effort is read as, so that ``score / effort`` orders it first and ties among such rows keep
#: their order by the score.
POPT_EFFORT_FLOOR = 1e-12


def _check_group_popt(params: Mapping[str, Any]) -> None:
    for name in ("min_group_rows", "min_group_positives"):
        if name in params:
            value = params[name]
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise ValueError(f"{name} is a positive integer, not {value!r}.")
    if "rank_by" in params and params["rank_by"] not in POPT_RANK_BY:
        raise ValueError(f"rank_by is one of {POPT_RANK_BY}, not {params['rank_by']!r}.")


def _effort_curve_area(
    key: np.ndarray, codes: np.ndarray, effort_share: np.ndarray, hit_share: np.ndarray, n_groups: int
) -> np.ndarray:
    """Per group, the area under the curve of the cumulative ``hit_share`` against the cumulative ``effort_share``,
    rows read by ``key`` from the highest. Rows of one group with the same key form one segment: the mean area over
    the orderings of a tied block (a row's expected share found before it is the block's start plus half the rest of
    the block's), so the area does not depend on the row order.
    """
    order = np.lexsort((-key, codes))
    c, k = codes[order], key[order]
    new = np.ones(len(c), dtype=bool)
    new[1:] = (c[1:] != c[:-1]) | (k[1:] != k[:-1])
    block = np.cumsum(new) - 1
    block_effort = np.bincount(block, weights=effort_share[order])
    block_hits = np.bincount(block, weights=hit_share[order])
    block_group = c[new]
    before = np.cumsum(block_hits) - block_hits  # hits found before each block, over all groups
    first = np.flatnonzero(np.r_[True, block_group[1:] != block_group[:-1]])  # each group's first block
    before -= np.repeat(before[first], np.diff(np.r_[first, len(block_group)]))
    area = block_effort * (before + block_hits / 2)
    return np.bincount(block_group, weights=area, minlength=n_groups)


def _mean_group_popt(y_true, y_pred, *, labels=None, params, group, effort, **_):
    """Mean over groups of Popt (Mende and Koschke 2010; Kamei et al. 2013): the files of a group are read by the
    predicted score from the highest, and the area under the curve of the share of the group's positives found against
    the share of its effort spent is normalised between the worst and the optimal order,
    ``(A_model - A_worst) / (A_optimal - A_worst)``. The optimal order reads the rows by positives per unit of effort
    from the highest (the positives from the smallest effort), the worst from the lowest. ``rank_by`` says what the
    model's order is: ``"score"`` reads the rows by the submitted score, ``"score_per_effort"`` by the score divided
    by the row's effort, the order a budget in effort implies and the one the optimal curve is built on. Tied keys
    count by the mean over their orderings. A group is left out when its rows hold one class, its effort sums to 0,
    or it holds fewer than ``min_group_rows`` rows or ``min_group_positives`` positives (a scoring filter, such as
    the source's release filter); NaN when no group is left. Effort must be finite and not negative.
    """
    positive = _binary_truth(np.asarray(y_true), labels).astype(float)
    scores = _positive_proba(y_pred)
    work = np.asarray(effort, dtype=float)
    if not np.isfinite(work).all() or (work < 0).any():
        raise ValueError("the effort input must be finite and not negative.")
    codes, n_groups = _group_codes(group)
    n_rows = np.bincount(codes, minlength=n_groups)
    n_pos = np.bincount(codes, weights=positive, minlength=n_groups)
    total = np.bincount(codes, weights=work, minlength=n_groups)
    keep = (
        (n_pos > 0)
        & (n_pos < n_rows)
        & (total > 0)
        & (n_rows >= int(params.get("min_group_rows", 1)))
        & (n_pos >= int(params.get("min_group_positives", 1)))
    )
    if not keep.any():
        return float("nan")
    with np.errstate(invalid="ignore", divide="ignore"):
        effort_share = work / total[codes]
        hit_share = positive / n_pos[codes]
        density = np.where(positive > 0, np.divide(positive, work), 0.0)  # a positive of no effort: +inf, read first
    effort_share = np.nan_to_num(effort_share)
    hit_share = np.nan_to_num(hit_share)
    rank_by = params.get("rank_by", "score")
    if rank_by not in POPT_RANK_BY:
        raise ValueError(f"rank_by is one of {POPT_RANK_BY}, not {rank_by!r}.")
    key = scores if rank_by == "score" else scores / np.maximum(work, POPT_EFFORT_FLOOR)
    model = _effort_curve_area(key, codes, effort_share, hit_share, n_groups)
    best = _effort_curve_area(density, codes, effort_share, hit_share, n_groups)
    worst = _effort_curve_area(-density, codes, effort_share, hit_share, n_groups)
    span = best - worst
    keep &= span > 0
    if not keep.any():
        return float("nan")
    return float(((model[keep] - worst[keep]) / span[keep]).mean())


# normalized_early_detection_utility (PhysioNet/CinC 2019)

_UTILITY_DEFAULTS = {
    "dt_early": -12.0,
    "dt_optimal": -6.0,
    "dt_late": 3.0,
    "max_u_tp": 1.0,
    "min_u_fn": -2.0,
    "u_fp": -0.05,
    "u_tn": 0.0,
}


def _check_utility(params: Mapping[str, Any]) -> None:
    p = {**_UTILITY_DEFAULTS, **{k: v for k, v in params.items() if k in _UTILITY_DEFAULTS}}
    if not p["dt_early"] < p["dt_optimal"] < p["dt_late"]:
        raise ValueError("dt_early < dt_optimal < dt_late.")
    if "threshold" in params and params.get("prediction", "label") != "proba":
        raise ValueError("threshold applies to prediction='proba' only.")


def _row_utility(predicted: np.ndarray, septic: np.ndarray, dt: np.ndarray, p: Mapping[str, float]) -> np.ndarray:
    """The official per-hour utility (``compute_prediction_utility``), vectorised; ``dt = t - t_sepsis``."""
    m_1 = float(p["max_u_tp"]) / float(p["dt_optimal"] - p["dt_early"])
    b_1 = -m_1 * p["dt_early"]
    m_2 = float(-p["max_u_tp"]) / float(p["dt_late"] - p["dt_optimal"])
    b_2 = -m_2 * p["dt_late"]
    m_3 = float(p["min_u_fn"]) / float(p["dt_late"] - p["dt_optimal"])
    b_3 = -m_3 * p["dt_optimal"]
    early = dt <= p["dt_optimal"]
    in_window = dt <= p["dt_late"]
    tp = np.where(early, np.maximum(m_1 * dt + b_1, p["u_fp"]), m_2 * dt + b_2)
    fn = np.where(early, 0.0, m_3 * dt + b_3)
    septic_u = np.where(in_window, np.where(predicted, tp, fn), 0.0)
    return np.where(septic, septic_u, np.where(predicted, p["u_fp"], p["u_tn"]))


def _normalized_early_detection_utility(y_true, y_pred, *, labels=None, params, group, order, **_):
    """PhysioNet/CinC 2019 normalized utility: (U - U_no_alarm) / (U_best - U_no_alarm), summed over the hours of
    all groups (patients). Hours are each patient's rows sorted by ``order``; ``t`` is the position in that order and
    the onset is ``t_sepsis = first positive position - dt_optimal``, as in the official code.
    """
    p = {**_UTILITY_DEFAULTS, **{k: float(v) for k, v in params.items() if k in _UTILITY_DEFAULTS}}
    y_true = np.asarray(y_true)
    truth = _positive_mask(y_true, labels, y_true)
    if params.get("prediction", "label") == "proba":
        predicted = _positive_proba(y_pred) >= float(params.get("threshold", 0.5))
    else:
        predicted = _positive_mask(y_pred, labels, y_true)
    codes, n_groups = _group_codes(group)
    rows = np.lexsort((np.arange(len(codes)), np.asarray(order), codes))
    codes, truth, predicted = codes[rows], truth[rows], predicted[rows]
    starts = np.flatnonzero(np.r_[True, codes[1:] != codes[:-1]])
    position = np.arange(len(codes)) - np.repeat(starts, np.diff(np.r_[starts, len(codes)]))
    first_positive = np.full(n_groups, -1, dtype=np.int64)
    positive_groups, first_index = np.unique(codes[truth], return_index=True)
    first_positive[positive_groups] = position[truth][first_index]
    septic = first_positive[codes] >= 0
    dt = position - (first_positive[codes] - p["dt_optimal"])
    observed = _row_utility(predicted, septic, dt, p).sum()
    best = _row_utility(septic & (dt >= p["dt_early"]) & (dt <= p["dt_late"]), septic, dt, p).sum()
    inaction = _row_utility(np.zeros(len(codes), dtype=bool), septic, dt, p).sum()
    if best == inaction:  # no septic patient: no alarm can gain anything, the normalisation is undefined
        return float("nan")
    return float((observed - inaction) / (best - inaction))


def _custom(name, problem_types, prediction, greater_is_better, fn, definition, reference, **extra) -> MetricDef:
    return MetricDef(
        name=name,
        problem_types=tuple(problem_types),
        prediction=prediction,
        greater_is_better=greater_is_better,
        fn=fn,
        implementation=f"data_foundry.metrics.{fn.__name__}",
        definition=definition,
        kind="custom",
        reference=reference,
        **extra,
    )


_TOP_K_PARAMS = {
    "k": "the cut-off as a number of rows (give k or k_fraction)",
    "k_fraction": "the cut-off as a share of the scored rows, k = ceil(k_fraction * n)",
}

_CUSTOM_METRICS = (
    _custom(
        "cost_matrix",
        _CLF,
        "label",
        _LOWER,
        _cost_matrix,
        "mean over rows of matrix[true][pred] (lower is better; a source that reports -mean or the total cost is a "
        "sign or a scale away)",
        "FORCE 2020 score(): https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition (starter notebook); "
        "Statlog German credit cost matrix; IDA 2016 APS challenge",
        params={
            "labels": "the classes in the order of the matrix rows and columns",
            "matrix": "matrix[i][j]: the cost of predicting labels[j] for a row of class labels[i]",
            "prediction": "'label' (default): hard predictions; 'proba': probabilities, each row predicted as the "
            "class of least expected cost, argmin_j sum_i p_i matrix[i][j]",
        },
        predictions=("proba",),
        check_params=_check_cost_matrix,
        optimum=_cost_matrix_optimum,
    ),
    _custom(
        "precision_at_k",
        _BIN,
        "proba",
        _HIGHER,
        _precision_at_k,
        "share of positives among the k highest-scored rows; rows tied at the cut-off count by their expected share",
        "CoIL Challenge 2000 (https://kdd.ics.uci.edu/databases/tic/tic.task.html); Flogard & Mengshoel 2022",
        params=_TOP_K_PARAMS,
        check_params=_check_top_k,
        optimum=1.0,
    ),
    _custom(
        "average_precision_at_k",
        _BIN,
        "proba",
        _HIGHER,
        _average_precision_at_k,
        "sum_{i<=k} precision@i * rel_i / min(k, #positives) over the rows by descending score (ties: row order); 0 "
        "without positives",
        "AP@K, https://www.kaggle.com/competitions/avito-prohibited-content/overview/evaluation",
        params=_TOP_K_PARAMS,
        check_params=_check_top_k,
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "average_precision_at_base_rate",
        _BIN,
        "proba",
        _HIGHER,
        _average_precision_at_base_rate,
        "sum over thresholds by descending score of (recall_t - recall_(t-1)) * precision_t, each negative weighted "
        "n_pos / n_neg * (1 - base_rate) / base_rate and each positive 1, so the positives count as base_rate of the "
        "rows; tied scores form one threshold; NaN with one class",
        "average precision at fixed positive rates, as scored on test subsets at phishing rates of 0.05% to 5% by "
        "Dalton et al. 2025, PhreshPhish, arXiv 2507.10854, Sec. 5.1; tested against "
        "sklearn.metrics.average_precision_score with that sample_weight",
        params={"base_rate": "the share of positives the score is computed at, in (0, 1); required"},
        check_params=_check_base_rate,
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "rmspe",
        _REG,
        "value",
        _LOWER,
        _rmspe,
        "sqrt(mean(((y - p) / y)^2)) over the rows with y != 0",
        "https://www.kaggle.com/competitions/rossmann-store-sales/overview/evaluation",
        optimum=0.0,
    ),
    _custom(
        "net_revenue_at_cost",
        _REG,
        "value",
        _HIGHER,
        _net_revenue_at_cost,
        "mean over rows of (y - cost) * [p > cost]: act on (mail) every row whose predicted value exceeds the cost of "
        "acting; the source's total net revenue divided by the number of scored rows",
        "KDD Cup 1998 evaluation rules, https://kdd.ics.uci.edu/databases/kddcup98/epsilon_mirror/cup98doc.txt: "
        "'Sum (the actual donation amount - $0.68) over all records for which the expected revenue (or predicted value "
        "of the donation) is over $0.68'",
        params={"cost": "the cost of acting on one row (the KDD Cup 1998: $0.68 per mailed piece)"},
        check_params=_check_net_revenue_at_cost,
        optimum=None,
        best_is_truth=True,  # acting on exactly the rows worth more than the cost
    ),
    _custom(
        "gini_top_capture",
        _BIN,
        "proba",
        _HIGHER,
        _gini_top_capture,
        "0.5 * (normalized weighted Gini + share of the positives in the top top_fraction of the total weight), "
        "negatives weighted negative_weight (AmEx: 0.04 and 20); tied scores averaged over their orderings",
        "https://www.kaggle.com/code/inversion/amex-competition-metric-python",
        params={
            "top_fraction": "the share of the total weight that counts as the top (default 0.04)",
            "negative_weight": "the weight of a negative row, a positive weighs 1 (default 20)",
        },
        check_params=_check_gini_top_capture,
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "normalized_gini",
        _REG,
        "value",
        _HIGHER,
        _normalized_gini,
        "G(y, p) / G(y, y), G = (sum of the cumulative share of the losses sorted by descending p - (n + 1) / 2) / n "
        "(tied p averaged over their orderings, so a constant p scores 0; the Kaggle code takes row order)",
        "https://www.kaggle.com/competitions/ClaimPredictionChallenge/overview/evaluation (normalized Gini, the "
        "reference code posted on Kaggle)",
        rank_only=True,
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "normalized_weighted_gini",
        _REG,
        "value",
        _HIGHER,
        _normalized_weighted_gini,
        "WG(y, p) / WG(y, y), WG = sum L_i R_(i-1) - sum L_(i-1) R_i over rows sorted by descending p, R the "
        "cumulative weight share, L the cumulative share of weight * y (tied p form one step, the mean over their "
        "orderings)",
        "https://www.kaggle.com/competitions/liberty-mutual-fire-peril/overview/evaluation (the corrected code of "
        "forum thread 9880)",
        inputs=("weight",),
        row_weight=True,
        rank_only=True,
        optimum=1.0,
    ),
    _custom(
        "ordered_lorenz_gini",
        _REG,
        "value",
        _HIGHER,
        _ordered_lorenz_gini,
        "twice the area between the ordered Lorenz curve and the diagonal: rows sorted by the relativity p / B (B the "
        "base premium, the weight), x the cumulative share of B, y the cumulative share of the losses y; 0 when p adds "
        "nothing to B (tied relativities form one step); per_unit: y and p are per unit of B, rows sorted by p and x "
        "the cumulative share of B (the unnormalised weighted Gini of a rate)",
        "Frees, Meyers and Cummings (2011), Summarizing Insurance Scores Using a Gini Index, JASA 106(495), "
        "doi:10.1198/jasa.2011.tm10506; Frees, Lee and Yang (2016) on the Wisconsin property fund",
        inputs=("weight",),
        params={
            "per_unit": "True: y and p are per unit of the weight (a loss per year insured), the weight a row weight; "
            "False (default): y and p are totals and the weight is the base premium they are compared against"
        },
        check_params=_check_ordered_lorenz_gini,
        optimum=None,
        best_is_truth=True,  # no order of the rows bends the Lorenz curve further than the order of the losses
    ),
    _custom(
        "rescaled_mean_tweedie_deviance",
        _REG,
        "value",
        _LOWER,
        _rescaled_tweedie_deviance,
        "p' = max(p, min_prediction); c = sum(w * y) / sum(w * p') over the scored rows; then sum(w * d(y, c * p')) / "
        "sum(w), d the Tweedie unit deviance at power q, 2 * (y^(2-q) / ((1-q)(2-q)) - y m^(1-q) / (1-q) + m^(2-q) / "
        "(2-q)) for the mean m (q = 1 Poisson); invariant to a common scale of p above the floor; NaN when sum(w * y) "
        "= 0",
        "the market of the 2016 actuarial pricing game (https://actinfo.hypotheses.org/69; its rules, Sec. 4, scale "
        "every player's premiums by one uniform factor to the same total); the deviance is "
        "sklearn.metrics.mean_tweedie_deviance, tested against a direct computation of the formula",
        inputs=("weight",),
        params={
            "power": "the Tweedie power q >= 1, required (1.5 for a pure premium with many zero claims)",
            "min_prediction": "required floor on the predictions before the rescaling, on the original scale (after "
            "the inverse of target_transform): a smaller prediction counts as this value; a finite number above 0, "
            "the lowest value the actor acts on, never above the smallest plausible mean",
        },
        check_params=_check_tweedie,
        prediction_domain="positive",
        row_weight=True,
        optimum=0.0,
    ),
    _custom(
        "weighted_pearsonr",
        _REG,
        "value",
        _HIGHER,
        _weighted_pearsonr,
        "sum w (y - ybar_w)(p - pbar_w) / sqrt(sum w (y - ybar_w)^2 * sum w (p - pbar_w)^2)",
        "https://www.kaggle.com/competitions/g-research-crypto-forecasting/overview/evaluation",
        inputs=("weight",),
        row_weight=True,
        params={
            "weights": "optional {value: weight}: the weight input holds a key per row (an asset), mapped to its "
            "weight; without it the weight input holds the weights"
        },
        check_params=_check_weights,
        optimum=1.0,
    ),
    _custom(
        "mean_group_pearsonr",
        _REG,
        "value",
        _HIGHER,
        _mean_group_pearsonr,
        "mean over groups of the Pearson correlation within the group; an optional method first ranks and "
        "gaussianizes the predictions and powers both sides, as a tournament's correlation does",
        "https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html (per group); the optional "
        "method follows https://docs.numer.ai/numerai-tournament/scoring/correlation-corr",
        inputs=("group",),
        params={
            "method": "'pearson' (default) or 'numerai_corr': per group, predictions ranked (average ties, "
            "(rank - 0.5) / n), gaussianized and raised to the signed power 1.5; the target centred and raised to the "
            "signed power 1.5"
        },
        check_params=_check_group_corr,
        optimum=1.0,
    ),
    _custom(
        "mean_group_normalized_rmse",
        _REG,
        "value",
        _LOWER,
        _mean_group_normalized_rmse,
        "mean over groups of RMSE within the group / standard deviation of the group's true values (ddof 0); groups "
        "whose true values do not vary are left out",
        "Laman et al. 2022, NOAA-TM-AFSC-459 (RMSE per species, https://repository.library.noaa.gov/view/noaa/48659)",
        inputs=("group",),
        optimum=0.0,
    ),
    _custom(
        "hierarchical_balanced_accuracy",
        _CLF,
        "label",
        _HIGHER,
        _hierarchical_balanced_accuracy,
        "mean over true classes of the mean over the class's groups of the group's accuracy",
        "Vervier et al. 2015, arXiv:1506.07251",
        inputs=("group",),
        optimum=1.0,
    ),
    _custom(
        "gini_stability",
        _BIN,
        "proba",
        _HIGHER,
        _gini_stability,
        "per period gini = 2 AUC - 1; fit gini = a * index + b; mean(gini) + 88 * min(0, a) - 0.5 * std(residuals)",
        "https://www.kaggle.com/competitions/home-credit-credit-risk-model-stability/overview/evaluation "
        "(gini_stability in the hosts' starter notebook, jetakow/home-credit-2024-starter-notebook)",
        inputs=("order",),
        params={
            "slope_weight": "the weight of min(0, slope) (default 88.0)",
            "residual_std_weight": "the weight subtracted per unit of the residuals' std (default 0.5)",
        },
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "par_k",
        _REG,
        "value",
        _LOWER,
        _par_k,
        "mean over groups of the true runtime of the row with the lowest prediction, a timeout counted as k * cutoff; "
        "rows tied at the lowest prediction count as the mean of theirs",
        "Bischl et al. 2016, ASlib (PAR10); llama::parscores (https://cran.r-project.org/package=llama)",
        inputs=("group",),
        params={
            "cutoff": "the runtime limit; a true runtime >= cutoff * (1 - timeout_rel_tol) is a timeout",
            "k": "the penalty factor of a timeout (default 10)",
            "timeout_rel_tol": "relative tolerance of the timeout test (default 1e-9)",
        },
        check_params=_check_par_k,
        optimum=0.0,
    ),
    _custom(
        "mean_group_top_k_overlap",
        _REG,
        "value",
        _HIGHER,
        _mean_group_top_k_overlap,
        "mean over groups of more than k rows of |top_k(p) & top_k(y)| / k; ties at either cut-off broken at random "
        "and the expected overlap taken (k times it is Hits@k per group)",
        "Buza 2014, Feedback Prediction for Blogs, doi:10.1007/978-3-319-01595-8_16, Sec. 5.1 (Hits@10 per test day, "
        "averaged over the days); Singh, Sandhu and Kumar 2015, Comment Volume Prediction using Neural Networks and "
        "Decision Trees (Hits@10)",
        inputs=("group",),
        params={"k": "how many rows per group are the top (Buza: the 10 posts of a day)"},
        check_params=_check_group_top_k,
        optimum=1.0,
    ),
    _custom(
        "mean_group_roc_auc",
        _BIN,
        "proba",
        _HIGHER,
        _mean_group_roc_auc,
        "mean over groups of the ROC AUC within the group; groups whose rows hold one class are left out",
        "https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html (per group); "
        "Herbold et al. 2022, doi:10.1007/s10664-021-10092-4, Sec. 5.9 (each test release scored on its own)",
        inputs=("group",),
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "mean_group_popt",
        _BIN,
        "proba",
        _HIGHER,
        _mean_group_popt,
        "mean over groups of Popt = (A_model - A_worst) / (A_optimal - A_worst), A the area under the share of the "
        "group's positives found against the share of its effort spent, rows read by the submitted score or by that "
        "score per unit of effort (rank_by; ties by the mean over their orderings), by positives per effort "
        "(optimal) or by its reverse (worst); groups with one class, "
        "no effort, or fewer than min_group_rows rows or min_group_positives positives are left out",
        "Mende and Koschke 2010, Effort-aware defect prediction models, doi:10.1109/CSMR.2010.18; Kamei et al. 2013, "
        "A large-scale empirical study of just-in-time quality assurance, doi:10.1109/TSE.2012.70 (Popt = 1 - "
        "Delta_opt); Herbold et al. 2022, doi:10.1007/s10664-021-10092-4, Sec. 5.2 (effort in logical lines) and "
        "Sec. 5.9 (the release filter)",
        inputs=("group", "effort"),
        params={
            "min_group_rows": "the fewest rows a group must hold to be scored (default 1)",
            "min_group_positives": "the fewest positives a group must hold to be scored (default 1)",
            "rank_by": "the model's reading order: the submitted score, or score_per_effort, the score divided by "
            "the row's effort (default score)",
        },
        check_params=_check_group_popt,
        rank_only=True,
        one_class_undefined=True,
        optimum=1.0,
    ),
    _custom(
        "normalized_early_detection_utility",
        _BIN,
        "label",
        _HIGHER,
        _normalized_early_detection_utility,
        "PhysioNet 2019 utility per patient-hour by its time to onset, summed and normalized as (U - U_no_alarm) / "
        "(U_best - U_no_alarm)",
        "https://github.com/physionetchallenges/evaluation-2019/blob/master/evaluate_sepsis_score.py",
        inputs=("group", "order"),
        params={
            **{
                name: f"the official utility parameter (default {value:g})" for name, value in _UTILITY_DEFAULTS.items()
            },
            "prediction": "'label' (default): hard predictions; 'proba': probabilities, positive at >= threshold",
            "threshold": "the probability at which a 'proba' prediction raises an alarm (default 0.5)",
        },
        predictions=("proba",),
        check_params=_check_utility,
        one_class_undefined=True,
        optimum=1.0,
    ),
)
METRICS.update({d.name: d for d in _CUSTOM_METRICS})


def known_metrics() -> dict[str, set[str]]:
    """The metric names per problem type, from :data:`METRICS`."""
    return {p: {name for name, d in METRICS.items() if p in d.problem_types} for p in PROBLEM_TYPES}


def _check_input_roles(name: str, inputs: Mapping[str, str]) -> None:
    """Refuse an input role the registry metric does not read: it would be ignored without notice."""
    definition = METRICS[name]
    allowed = [*definition.inputs, *definition.optional_inputs]
    unknown = [role for role in inputs if role not in allowed]
    if unknown:
        raise ValueError(f"metric {name!r} takes the input role(s) {allowed}, not {unknown}.")


def _unknown_name_message(name: str) -> str:
    close = difflib.get_close_matches(str(name).lower(), METRICS, n=3)
    hint = f" Did you mean {', '.join(close)}?" if close else ""
    return (
        f"unknown metric {name!r}.{hint} A custom metric is added to data_foundry.metrics under a general name; "
        f"the known names are {sorted(METRICS)}."
    )


# --- what a definition declares -----------------------------------------------------------------------------------


@dataclass(frozen=True)
class Metric:
    """The metric a v2 definition declares (``metric = Metric.source(...)``), built into the container's spec.

    Use a constructor:

    * :meth:`source`: the metric the source scored (the competition's evaluation page, the paper, the task
      description).
    * :meth:`stand_in`: the closest computable metric to an original that cannot be computed.
    * :meth:`from_context`: the source defines no metric, but the task makes one obvious (a relative error for a
      price).
    * :meth:`fallback`: the source defines no metric the task would use in practice, and none is obvious; roc_auc /
      log_loss / rmse by problem type.
    """

    name: str | None
    origin: str
    original: str | None = None
    reference: str | None = None
    definition: str | None = None
    reason: str | None = None
    params: Mapping[str, Any] = field(default_factory=dict)
    inputs: Mapping[str, str] = field(default_factory=dict)
    target_transform: str = "identity"
    """Regression only: the target ships transformed for modelling (``log``, ``log1p``, ``log10``); the metric is
    computed after the inverse of both the true values and the predictions, on the original scale."""

    def __post_init__(self) -> None:
        if self.origin not in ORIGINS:
            raise ValueError(f"Metric origin is one of {ORIGINS}, not {self.origin!r}.")
        if self.target_transform not in INVERSE_TRANSFORMS:
            raise ValueError(f"target_transform is one of {TARGET_TRANSFORMS}, not {self.target_transform!r}.")
        if self.target_transform != "identity":
            prediction = None
            if self.name is not None and self.name in METRICS:
                prediction = METRICS[self.name].prediction_for(self.params)
            if prediction is not None and prediction != "value":
                raise ValueError(
                    f"target_transform={self.target_transform!r} is for a regression metric, not {self.name!r} "
                    f"(it takes {prediction!r})."
                )
        if self.name is not None:
            if self.name not in METRICS:
                raise ValueError(_unknown_name_message(self.name))
            METRICS[self.name].validate(self.params)
        if not isinstance(self.inputs, Mapping) or not all(isinstance(c, str) for c in self.inputs.values()):
            raise ValueError("Metric inputs map each role to a column name: {'group': 'era'}.")
        if self.name is not None:
            _check_input_roles(self.name, self.inputs)

    # --- constructors ---
    @classmethod
    def source(
        cls,
        name: str,
        *,
        original: str | None = None,
        reference: str | None = None,
        params: Mapping[str, Any] | None = None,
        inputs: Mapping[str, str] | None = None,
        definition: str | None = None,
        target_transform: str = "identity",
    ) -> Metric:
        """The metric the source scored, under its registry name; ``reference`` links where the source defines it.

        ``target_transform``: the scale the target ships on for modelling (regression); the metric is computed after
        its inverse, on the original scale.
        """
        return cls(
            name=name,
            origin="source",
            original=original,
            reference=reference,
            definition=definition,
            params=dict(params or {}),
            inputs=dict(inputs or {}),
            target_transform=target_transform,
        )

    @classmethod
    def stand_in(
        cls,
        name: str,
        *,
        original: str,
        reason: str,
        reference: str | None = None,
        params: Mapping[str, Any] | None = None,
        inputs: Mapping[str, str] | None = None,
        definition: str | None = None,
        target_transform: str = "identity",
    ) -> Metric:
        """The closest computable metric to ``original``, which cannot be computed (``reason`` says why)."""
        return cls(
            name=name,
            origin="stand_in",
            original=original,
            reason=reason,
            reference=reference,
            definition=definition,
            params=dict(params or {}),
            inputs=dict(inputs or {}),
            target_transform=target_transform,
        )

    @classmethod
    def from_context(
        cls,
        name: str,
        *,
        reason: str,
        params: Mapping[str, Any] | None = None,
        inputs: Mapping[str, str] | None = None,
        definition: str | None = None,
        target_transform: str = "identity",
    ) -> Metric:
        """No metric defined by the source, but the task makes ``name`` the obvious one (``reason`` says why, e.g.
        "a price's error matters relative to the price"). Used instead of the fallback only when the context is clear.
        ``target_transform``: the scale the target ships on (e.g. ``log`` of a price scored by RMSLE on the price).
        """
        return cls(
            name=name,
            origin="context",
            reason=reason,
            definition=definition,
            params=dict(params or {}),
            inputs=dict(inputs or {}),
            target_transform=target_transform,
        )

    @classmethod
    def fallback(
        cls, *, reason: str, target_transform: str = "identity", inputs: Mapping[str, str] | None = None
    ) -> Metric:
        """No metric defined by the source (``reason``: where we looked); roc_auc / log_loss / rmse at build.

        ``target_transform`` (regression only) makes the fallback rmse the RMSE on the original scale, after the
        inverse; a log target whose relative error is the obvious goal declares :meth:`from_context` ``rmsle``
        instead. ``inputs`` maps a scoring column to an input the fallback takes, such as the regression fallback's
        optional ``weight`` (a row weight: each row counts in proportion to it).
        """
        return cls(
            name=None, origin="fallback", reason=reason, target_transform=target_transform, inputs=dict(inputs or {})
        )

    # --- resolution ---
    def resolve(self, problem_type: str) -> Metric:
        """The metric with its name set: a fallback takes the problem type's default."""
        if self.name is not None:
            return self
        if problem_type not in FALLBACK_METRICS:
            raise ValueError(f"unknown problem type {problem_type!r}.")
        return dataclasses.replace(self, name=FALLBACK_METRICS[problem_type])

    def spec(self, problem_type: str) -> dict[str, Any]:
        """The fields of the container's spec (:class:`data_foundry.schema.MetricSpec`) for ``problem_type``."""
        resolved = self.resolve(problem_type)
        if resolved.target_transform != "identity" and problem_type != "regression":
            raise ValueError(
                f"target_transform={resolved.target_transform!r} is for a regression target, not {problem_type}."
            )
        definition = METRICS[resolved.name]
        kind, greater_is_better = definition.kind, definition.greater_is_better
        prediction = definition.prediction_for(resolved.params)
        return {
            "name": resolved.name,
            "kind": kind,
            "prediction": prediction,
            "greater_is_better": greater_is_better,
            "origin": resolved.origin,
            "params": dict(resolved.params),
            "inputs": dict(resolved.inputs),
            "original": resolved.original,
            "reference": resolved.reference,
            "definition": resolved.definition or definition.definition_for(resolved.inputs),
            "reason": resolved.reason,
            "target_transform": resolved.target_transform,
        }


# --- scoring ------------------------------------------------------------------------------------------------------


def _as_dict(spec: Any) -> dict[str, Any]:
    """A spec as a plain dict: a MetricSpec (a dataclass), a dict from the JSON file, or a resolved :class:`Metric`."""
    if isinstance(spec, Mapping):
        return dict(spec)
    if isinstance(spec, Metric):
        if spec.name is None:
            raise ValueError("a fallback Metric has no name before it is resolved: use metric.resolve(problem_type).")
        definition = METRICS[spec.name]
        return {f.name: getattr(spec, f.name) for f in dataclasses.fields(spec)} | {
            "kind": definition.kind,
            "prediction": definition.prediction_for(spec.params),
            "greater_is_better": definition.greater_is_better,
        }
    if dataclasses.is_dataclass(spec):
        return {f.name: getattr(spec, f.name) for f in dataclasses.fields(spec)}
    raise TypeError(f"not a metric spec: {type(spec).__name__}.")


def metric_fn(spec: Any) -> Callable[..., float]:
    """The function that computes ``spec``, from the registry (:data:`METRICS`)."""
    fields = _as_dict(spec)
    if fields["name"] not in METRICS:
        raise ValueError(_unknown_name_message(fields["name"]))
    return METRICS[fields["name"]].fn


def metric_optimum(spec: Any) -> float | None:
    """The best score of ``spec`` (:meth:`MetricDef.optimum_for` under its params), or ``None`` when the metric has
    no fixed one (``net_revenue_at_cost``, ``ordered_lorenz_gini``: their best value changes with the scored rows).
    """
    fields = _as_dict(spec)
    if fields["name"] not in METRICS:
        raise ValueError(_unknown_name_message(fields["name"]))
    return METRICS[fields["name"]].optimum_for(fields.get("params"))


def best_is_truth(spec: Any) -> bool:
    """Whether the best score of ``spec`` on a set of rows is the score of their true target
    (:attr:`MetricDef.best_is_truth`): the reference value of a metric without a fixed optimum.
    """
    fields = _as_dict(spec)
    if fields["name"] not in METRICS:
        raise ValueError(_unknown_name_message(fields["name"]))
    return METRICS[fields["name"]].best_is_truth


def rank_only(spec: Any) -> bool:
    """Whether ``spec`` reads the predictions only through their order (:attr:`MetricDef.rank_only`), so an
    increasing function of them leaves the score as it is.
    """
    fields = _as_dict(spec)
    if fields["name"] not in METRICS:
        raise ValueError(_unknown_name_message(fields["name"]))
    return METRICS[fields["name"]].rank_only


def row_weight_column(spec: Any) -> str | None:
    """The column ``spec`` reads as a row weight, or ``None``.

    A row weight makes each row count in proportion to it (``normalized_weighted_gini``, ``weighted_pearsonr``,
    ``rescaled_mean_tweedie_deviance``, a deviance or ``rmse`` with its ``weight`` input, ``ordered_lorenz_gini`` with
    ``per_unit``). The base premium of ``ordered_lorenz_gini`` on totals is no row weight, and neither is the key column
    of ``weighted_pearsonr`` with ``params["weights"]``. A task's ``sample_weight`` is this column (MET-15) unless it is
    declared for training alone (MET-16).
    """
    fields = _as_dict(spec)
    column = dict(fields.get("inputs") or {}).get("weight")
    name = fields.get("name")
    if column is None or name not in METRICS:
        return None
    params = dict(fields.get("params") or {})
    if name == "ordered_lorenz_gini":
        return column if params.get("per_unit") else None
    if name == "weighted_pearsonr" and params.get("weights") is not None:
        return None
    return column if METRICS[name].row_weight else None


def _require_finite(name: str, values: Any, where: str = "") -> None:
    """Raise a ValueError naming ``name`` when ``values`` hold NaN or infinite numbers: a metric never scores them
    silently (one NaN prediction would otherwise give NaN, or a finite score that just skipped the row).
    """
    array = np.asarray(values, dtype=float)
    bad = int((~np.isfinite(array)).sum())
    if bad:
        raise ValueError(f"{name} holds {bad} NaN or infinite value(s){where}; a metric scores finite numbers only.")


def score(spec: Any, y_true: Any, y_pred: Any, *, labels: Any = None, **inputs: Any) -> float:
    """Score ``y_pred`` against ``y_true`` by ``spec``.

    Args:
        spec: A :class:`~data_foundry.schema.MetricSpec`, the ``objective_metric`` dict of the JSON file, or a
            :class:`Metric` (resolved).
        y_true: The true values of the scored rows, on the scale the target ships on.
        y_pred: The predictions (see the module docstring for the ``proba`` / ``label`` / ``value`` conventions), on
            the shipped scale; a spec's ``target_transform`` is inverted on both before the metric. There are no
            metric-specific branches here: a metric that needs another scale takes it itself (``rmsle``), so the
            inverse is the same for every metric. Probabilities as a DataFrame whose columns are the class names are
            matched to ``labels`` by name; a missing or unknown class name is an error.
        labels: The class labels in the order of the probability columns (classification); default the sorted
            classes of ``y_true``, the order of scikit-learn's ``classes_``.
        **inputs: The values of the spec's input columns for the scored rows, by role (``group=...``). An input the
            metric does not take is an error, so a weight is never dropped without notice.

    Returns:
        The score as a float.
    """
    fields = _as_dict(spec)
    fn = metric_fn(spec)
    needed, optional = METRICS[fields["name"]].inputs, METRICS[fields["name"]].optional_inputs
    missing = [role for role in needed if role not in inputs]
    if missing:
        raise ValueError(f"metric {fields['name']!r} needs the input(s) {missing} (pass them by role).")
    unknown = [role for role in inputs if role not in needed and role not in optional]
    if unknown:
        raise ValueError(
            f"metric {fields['name']!r} takes the input(s) {[*needed, *optional]}, not {unknown}: it would ignore them."
        )
    y_true = np.asarray(y_true)
    if isinstance(y_pred, pd.DataFrame) and fields.get("prediction") == "proba":
        y_pred = _named_proba(y_pred, _labels(y_true, labels))
    if fields.get("prediction") in ("value", "proba"):  # labels may be strings; values and probabilities are numbers
        _require_finite("y_pred", y_pred)
    if fields.get("prediction") == "value":
        _require_finite("y_true", y_true)
    transform = fields.get("target_transform") or "identity"
    if transform != "identity":  # the target ships transformed for modelling: score on the original scale
        if transform not in INVERSE_TRANSFORMS:
            raise ValueError(f"target_transform is one of {TARGET_TRANSFORMS}, not {transform!r}.")
        inverse = INVERSE_TRANSFORMS[transform]
        rank_only = fields.get("name") in METRICS and METRICS[fields["name"]].rank_only
        with np.errstate(over="ignore"):
            y_true = inverse(y_true.astype(float))
            if not rank_only:  # an increasing inverse keeps the order a rank-only metric reads
                y_pred = inverse(np.asarray(y_pred, dtype=float))
        _require_finite("y_true", y_true, f" after the inverse of target_transform={transform!r} (an overflow)")
        _require_finite("y_pred", y_pred, f" after the inverse of target_transform={transform!r} (an overflow)")
    values = {role: np.asarray(v) for role, v in inputs.items()}
    return float(fn(y_true, y_pred, labels=labels, params=dict(fields.get("params") or {}), **values))


def scorer(container: Any, *, metric: Any = None) -> Callable[..., float]:
    """A scorer for one container: ``score(y_true, y_pred, row_index=None, labels=None)``.

    ``row_index`` are the positions of the scored rows in ``container.dataset`` (the test side of a split, as in
    ``experiment_metadata.splits``); the scorer takes the values of the spec's input columns from those rows, so a
    benchmark passes only the test indices. It is needed when the metric has inputs or the task predicts one value
    per group. Without it, a pandas ``y_true`` gives the rows by its index: ``container.dataset`` has the index
    ``0..n-1``, so ``y = container.dataset[target].iloc[test_idx]`` carries the positions, and a caller that passes
    only ``(y_true, y_pred)``, as AutoGluon's scorer interface does, still scores a metric with inputs. Such an index
    must be the container's: the scorer checks that ``y_true`` is the target on those rows.

    ``labels``, the column order of the probabilities, defaults to the sorted categories of the target column: the
    column order of scikit-learn's ``predict_proba`` (``classes_``) for a model trained on every class, for every
    target. An ordered target keeps its declared order (low < high) in the container as type information; the scorer
    does not read its columns in that order. Probabilities as a DataFrame whose columns are the class names are
    matched by name, in any order (a missing or unknown class name is an error); a plain array is read in the sorted
    order. Values are passed on the shipped scale: a per-group aggregation works on it, and :func:`score` then inverts
    the spec's ``target_transform``.

    Args:
        container: A format-2 container (anything with ``dataset`` and ``task_metadata.objective_metric``).
        metric: Score by this spec or :class:`Metric` instead of the container's.
    """
    task = container.task_metadata
    spec = metric if metric is not None else task.objective_metric
    fields = _as_dict(spec)
    frame = container.dataset
    target = frame[task.target_column_name] if frame is not None else None
    default_labels = None
    if target is not None and isinstance(target.dtype, pd.CategoricalDtype):
        default_labels = sorted(target.cat.categories)  # scikit-learn's classes_, whatever the declared order
    input_columns = dict(fields.get("inputs") or {})
    grouping = getattr(task, "grouping", None)
    per_group = grouping is not None and getattr(grouping, "prediction_unit", "row") == "group"
    needs_rows = frame is not None and (bool(input_columns) or per_group)

    def score_rows(
        y_true: Any, y_pred: Any, row_index: Any = None, *, labels: Any = None, aggregate: bool = True
    ) -> float:
        labels = labels if labels is not None else default_labels
        if row_index is None and needs_rows and isinstance(y_true, (pd.Series, pd.DataFrame)):
            row_index = _index_positions(y_true.index, len(frame))
        y_true = np.asarray(y_true)
        if isinstance(y_pred, pd.DataFrame) and fields.get("prediction") == "proba":  # by name, before the names go
            y_pred = _named_proba(y_pred, _labels(y_true, labels))
        y_pred = np.asarray(y_pred)
        rows = None if row_index is None else np.asarray(row_index)
        if rows is not None and target is not None:
            _check_true_values(y_true, target.iloc[rows].to_numpy(), task.target_column_name)
        if per_group and aggregate:
            if rows is None:
                raise ValueError("the task predicts one value per group: pass the rows' row_index to aggregate them.")
            y_true, y_pred, rows = _aggregate(frame, grouping, y_true, y_pred, rows)
        values = {}
        if input_columns:
            if rows is None:
                raise ValueError(f"metric {fields['name']!r} uses {input_columns}: pass the rows' row_index.")
            values = {role: frame[column].iloc[rows].to_numpy() for role, column in input_columns.items()}
        return score(spec, y_true, y_pred, labels=labels, **values)

    return score_rows


def _index_positions(index: pd.Index, n_rows: int) -> np.ndarray:
    """The row positions a pandas ``y_true`` carries in its index (the container's ``0..n-1``)."""
    if not pd.api.types.is_integer_dtype(index):
        raise ValueError(
            f"y_true has a {index.dtype} index, not the container's row positions: pass row_index (the scored rows' "
            "positions in container.dataset)."
        )
    positions = index.to_numpy()
    if len(positions) and (positions.min() < 0 or positions.max() >= n_rows):
        raise ValueError(f"y_true's index holds positions outside the container's {n_rows:,} rows: pass row_index.")
    return positions


def _check_true_values(y_true: np.ndarray, expected: np.ndarray, target: str) -> None:
    """Raise when ``y_true`` is not the container's target on the scored rows (a column read from an older build, the
    count where the task predicts a rate): the metric would score the wrong thing without notice.
    """
    if len(y_true) != len(expected):
        raise ValueError(f"y_true has {len(y_true)} values for {len(expected)} rows of row_index.")
    try:
        same = np.allclose(y_true.astype(float), expected.astype(float), rtol=1e-9, atol=1e-12, equal_nan=True)
    except (TypeError, ValueError):
        same = bool((pd.Series(y_true).astype(str).to_numpy() == pd.Series(expected).astype(str).to_numpy()).all())
    if not same:
        raise ValueError(
            f"y_true is not the container's target {target!r} on the rows of row_index: pass "
            f"container.dataset[{target!r}] of those rows, on the scale it ships."
        )


def _aggregate(frame: pd.DataFrame, grouping: Any, y_true: np.ndarray, y_pred: np.ndarray, rows: np.ndarray) -> tuple:
    """One prediction per group, as the task's grouping says (``prediction_unit="group"``).

    ``mean`` averages the rows' predictions (probabilities column by column) and keeps the group's one label; ``any``
    takes the maximum; ``last`` keeps the row latest in ``grouping.time_on``; ``select_min`` / ``select_max`` keep the
    row with the lowest / highest prediction and score that row's true value. Returns the group-level ``y_true``,
    ``y_pred`` and the representative row of each group (whose input columns the metric then reads).
    """
    on = [grouping.on] if isinstance(grouping.on, str) else list(grouping.on)
    keys = (
        frame[on].iloc[rows].astype(str).agg("\x1f".join, axis=1).to_numpy()
        if len(on) > 1
        else (frame[on[0]].iloc[rows].astype(str).to_numpy())
    )
    codes, _ = pd.factorize(keys)
    how = grouping.aggregation
    score_1d = y_pred if y_pred.ndim == 1 else y_pred[:, -1]
    order = np.arange(len(rows))
    if how == "last":
        order = np.lexsort((frame[grouping.time_on].iloc[rows].to_numpy(), codes))
        pick = order[np.r_[codes[order][1:] != codes[order][:-1], True]]
    elif how in ("select_min", "select_max"):
        sign = 1.0 if how == "select_min" else -1.0
        order = np.lexsort((sign * score_1d, codes))
        pick = order[np.r_[True, codes[order][1:] != codes[order][:-1]]]
    else:
        pick = np.unique(codes, return_index=True)[1]  # the group's first row: its label and its inputs
    pick = pick[np.argsort(codes[pick])]
    if how in ("mean", "any"):
        n = codes.max() + 1
        reduce = np.add if how == "mean" else np.maximum
        cols = y_pred.reshape(len(rows), -1).astype(float)
        out = np.full((n, cols.shape[1]), 0.0 if how == "mean" else -np.inf)
        for j in range(cols.shape[1]):
            reduce.at(out[:, j], codes, cols[:, j])
        if how == "mean":
            out /= np.bincount(codes, minlength=n)[:, None]
        pred = out[:, 0] if y_pred.ndim == 1 else out
        true = y_true[pick] if how == "mean" else pd.Series(y_true).groupby(codes).max().to_numpy()
        return true, pred, rows[pick]
    return y_true[pick], y_pred[pick], rows[pick]


def to_sklearn_scorer(spec: Any, *, labels: Any = None) -> Callable[..., float]:
    """A scikit-learn scorer (``make_scorer``) for a metric without inputs.

    scikit-learn hands a binary ``predict_proba`` scorer the positive class's column (``classes_[1]``) and a
    multiclass one every column in ``classes_`` order (sorted), the defaults here; pass ``labels`` otherwise.
    """
    fields = _as_dict(spec)
    if fields.get("inputs"):
        raise ValueError(f"metric {fields['name']!r} has inputs {fields['inputs']}: use scorer(container).")

    def fn(y_true: Any, y_pred: Any) -> float:
        return score(spec, y_true, y_pred, labels=labels)

    response_method = {"proba": "predict_proba", "label": "predict", "value": "predict"}[fields["prediction"]]
    return _sklearn_metrics().make_scorer(
        fn, greater_is_better=bool(fields["greater_is_better"]), response_method=response_method
    )


def dummy_prediction(
    prediction: str, y_train: Any, n: int, *, labels: Any = None, seed: int = 0, domain: str | None = None
) -> np.ndarray:
    """A random prediction for ``n`` rows that matches the kind: draws of the training values (``label`` /
    ``value``) or random probabilities over ``labels`` (``proba``; a vector for two classes). Used to check that a
    metric computes on every split; not a baseline.

    ``domain="positive"`` (a metric's :attr:`MetricDef.prediction_domain`) replaces the draws at or below zero by the
    mean of the positive training values (1 if there are none): an observed count of 0 is a valid label but not a
    valid expected mean. A positive value on the shipped scale is positive on the original scale under every
    ``target_transform``.
    """
    rng = np.random.default_rng(seed)
    y_train = np.asarray(y_train)
    if prediction == "proba":
        labels = _labels(y_train, labels)
        proba = rng.dirichlet(np.ones(len(labels)), size=n)
        return proba[:, 1] if len(labels) == 2 else proba
    if prediction in ("label", "value"):
        draws = rng.choice(y_train, size=n, replace=True)
        if domain == "positive":
            positive = y_train[y_train > 0]
            draws = np.where(draws > 0, draws, positive.mean() if len(positive) else 1.0)
        elif domain is not None:
            raise ValueError(f"domain is None or 'positive', not {domain!r}.")
        return draws
    raise ValueError(f"prediction is one of {PREDICTIONS}, not {prediction!r}.")


def is_finite(value: float) -> bool:
    """Whether a score is a finite number."""
    return isinstance(value, (int, float)) and math.isfinite(value)
