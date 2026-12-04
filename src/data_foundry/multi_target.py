"""Metrics for tasks with several targets predicted from the same inputs, and their reference implementations.

A definition may declare a target set beside its primary target (:class:`~data_foundry.schema.MultiTarget`). Its
container then holds two tasks on the same rows: the single-target task of ``target_column_name``, scored by
``objective_metric`` as before (every other target is excluded from the features), and the multi-target task of
``multi_target.targets``, scored by ``multi_target.objective_metric``, a metric of this module's registry
(:data:`MULTI_TARGET_METRICS`). Single-target code never reads the second one.

Whether a model predicts a point per target or a joint predictive distribution is decided per task, by the metric:

* ``value``: one prediction per row and target, an array ``(n_rows, n_targets)`` in target order (or a DataFrame with
  the target names as columns). ``mean_nrmse``, ``mean_rmse``: numeric targets only.
* ``samples``: draws from the joint predictive distribution, an array ``(n_rows, n_samples, n_targets)`` in target
  order, or a mapping ``{target: array (n_rows, n_samples)}`` (needed when a target is categorical, whose samples are
  class labels). ``energy_score`` scores any mix of numeric and categorical targets; ``variogram_score`` and
  ``dawid_sebastiani`` score numeric targets only. The draws of one row must be joint draws: draw ``k`` of every target
  comes from one draw of the joint distribution, or the dependence between the targets is lost.

Scales: targets of different units are standardised before a joint metric compares them. With
``params["standardize"]`` (the default) each numeric target is divided by its standard deviation over the scored rows
(1 when it is constant), so every target weighs alike; ``scales`` passes fixed ones instead (the training side's, for
example). A categorical target enters a distance as its one-hot vector divided by sqrt(2), so a wrong class counts as
distance 1, the same as one standard deviation of a numeric target.

The module depends on numpy and pandas only and imports nothing else from Data Foundry.
"""

from __future__ import annotations

import dataclasses
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd

TARGET_PROBLEM_TYPES = ("binary_classification", "multiclass_classification", "regression")
"""What one target of a target set may be."""

MULTI_TARGET_PREDICTIONS = ("value", "samples")
"""What a multi-target metric takes: a point per row and target, or joint draws."""

ORIGINS = ("source", "stand_in", "context", "fallback")

FALLBACK_MULTI_TARGET_METRICS: dict[str, str] = {"value": "mean_nrmse", "samples": "energy_score"}
"""The metric of :meth:`MultiTargetMetric.fallback` per prediction kind."""

_CHUNK = 256
"""Rows per block when a metric compares every pair of samples of a row (bounded memory)."""


# --- encoding ---------------------------------------------------------------------------------------------------------


def _is_numeric(problem_type: str) -> bool:
    return problem_type == "regression"


def _target_frame(y_true: Any, targets: Sequence[str]) -> pd.DataFrame:
    """``y_true`` as a DataFrame with the target names as columns, in target order."""
    if isinstance(y_true, pd.DataFrame):
        missing = [t for t in targets if t not in y_true.columns]
        if missing:
            raise ValueError(f"y_true lacks the target column(s) {missing}.")
        return y_true[list(targets)].reset_index(drop=True)
    array = np.asarray(y_true, dtype=object)
    if array.ndim != 2 or array.shape[1] != len(targets):
        raise ValueError(f"y_true must be (n_rows, {len(targets)}) in target order, got shape {array.shape}.")
    return pd.DataFrame(array, columns=list(targets))


def _point_array(y_pred: Any, targets: Sequence[str], n_rows: int) -> np.ndarray:
    """Point predictions as a float array ``(n_rows, n_targets)``."""
    if isinstance(y_pred, pd.DataFrame):
        missing = [t for t in targets if t not in y_pred.columns]
        if missing:
            raise ValueError(f"y_pred lacks the target column(s) {missing}.")
        y_pred = y_pred[list(targets)].to_numpy()
    array = np.asarray(y_pred, dtype=float)
    if array.shape != (n_rows, len(targets)):
        raise ValueError(f"y_pred must be (n_rows, n_targets) = {(n_rows, len(targets))}, got {array.shape}.")
    return array


def _sample_columns(y_pred: Any, targets: Sequence[str], n_rows: int) -> list[np.ndarray]:
    """Samples as one array ``(n_rows, n_samples)`` per target, in target order."""
    if isinstance(y_pred, Mapping):
        missing = [t for t in targets if t not in y_pred]
        if missing:
            raise ValueError(f"the samples lack the target(s) {missing}.")
        columns = [np.asarray(y_pred[t]) for t in targets]
    else:
        array = np.asarray(y_pred)
        if array.ndim != 3 or array.shape[2] != len(targets):
            raise ValueError(
                f"samples must be (n_rows, n_samples, {len(targets)}) or a mapping per target, got {array.shape}."
            )
        columns = [array[:, :, j] for j in range(len(targets))]
    shapes = {c.shape for c in columns}
    if len(shapes) != 1:
        raise ValueError(f"every target needs the same (n_rows, n_samples); got {sorted(shapes)}.")
    shape = shapes.pop()
    if len(shape) != 2 or shape[0] != n_rows or shape[1] < 2:
        raise ValueError(f"samples per target must be (n_rows={n_rows}, n_samples>=2), got {shape}.")
    return columns


def _require_finite(name: str, values: np.ndarray) -> None:
    bad = int((~np.isfinite(values)).sum())
    if bad:
        raise ValueError(f"{name} holds {bad} NaN or infinite value(s); a metric scores finite numbers only.")


def _scale(values: np.ndarray, given: float | None, *, standardize: bool) -> float:
    if given is not None:
        if not given > 0:
            raise ValueError(f"a target scale must be positive, got {given}.")
        return float(given)
    if not standardize:
        return 1.0
    sd = float(np.std(values))
    return sd if sd > 0 else 1.0


def _embed(
    y_true: pd.DataFrame,
    samples: list[np.ndarray],
    targets: Sequence[str],
    types: Sequence[str],
    labels: Mapping[str, Sequence[Any]] | None,
    params: Mapping[str, Any],
) -> tuple[np.ndarray, np.ndarray]:
    """Truth ``(n, D)`` and samples ``(n, m, D)`` in one Euclidean space: numeric targets scaled, categorical ones as
    one-hot vectors divided by sqrt(2).
    """
    standardize = bool(params.get("standardize", True))
    scales = dict(params.get("scales") or {})
    truth_parts, sample_parts = [], []
    for target, kind, given in zip(targets, types, samples, strict=True):
        truth = y_true[target].to_numpy()
        if _is_numeric(kind):
            truth = truth.astype(float)
            draws = given.astype(float)
            _require_finite(f"y_true[{target!r}]", truth)
            _require_finite(f"samples of {target!r}", draws)
            scale = _scale(truth, scales.get(target), standardize=standardize)
            truth_parts.append((truth / scale)[:, None])
            sample_parts.append((draws / scale)[:, :, None])
            continue
        draws = given
        classes = list((labels or {}).get(target) or sorted(pd.unique(truth)))
        index = {c: i for i, c in enumerate(classes)}
        unknown = sorted(
            {str(v) for v in np.unique(draws) if v not in index} | {str(v) for v in truth if v not in index}
        )
        if unknown:
            raise ValueError(f"target {target!r}: class(es) {unknown[:5]} not in its labels {classes[:10]}.")
        codes_true = np.vectorize(index.__getitem__, otypes=[int])(truth)
        codes_draw = np.vectorize(index.__getitem__, otypes=[int])(draws)
        eye = np.eye(len(classes)) / np.sqrt(2.0)
        truth_parts.append(eye[codes_true])
        sample_parts.append(eye[codes_draw])
    return np.concatenate(truth_parts, axis=1), np.concatenate(sample_parts, axis=2)


# --- the metrics ------------------------------------------------------------------------------------------------------


def _energy_score(truth: np.ndarray, draws: np.ndarray, beta: float) -> float:
    """Mean over rows of E||X - y||^beta - 1/2 E||X - X'||^beta, the expectations over the draws (Gneiting & Raftery
    2007, eq. 22); the second term is the V-statistic over all pairs of draws, as in ScoringBench.
    """
    total = 0.0
    n = truth.shape[0]
    for start in range(0, n, _CHUNK):
        x = draws[start : start + _CHUNK]
        y = truth[start : start + _CHUNK]
        to_truth = np.linalg.norm(x - y[:, None, :], axis=2) ** beta
        pairwise = np.linalg.norm(x[:, :, None, :] - x[:, None, :, :], axis=3) ** beta
        total += float((to_truth.mean(axis=1) - 0.5 * pairwise.mean(axis=(1, 2))).sum())
    return total / n


def _variogram_score(truth: np.ndarray, draws: np.ndarray, p: float) -> float:
    """Mean over rows of sum over target pairs j<k of (|y_j - y_k|^p - E|X_j - X_k|^p)^2 (Scheuerer & Hamill 2015),
    unweighted.
    """
    d = truth.shape[1]
    j, k = np.triu_indices(d, k=1)
    observed = np.abs(truth[:, j] - truth[:, k]) ** p
    expected = (np.abs(draws[:, :, j] - draws[:, :, k]) ** p).mean(axis=1)
    return float(((observed - expected) ** 2).sum(axis=1).mean())


def _dawid_sebastiani(truth: np.ndarray, draws: np.ndarray, ridge: float) -> float:
    """Mean over rows of log det S + (y - mu)' S^-1 (y - mu), with mu and S the mean and covariance of the draws
    (Dawid & Sebastiani 1999); ``ridge`` is added to the diagonal so that S is invertible.
    """
    d = truth.shape[1]
    if draws.shape[1] <= d:
        raise ValueError(f"dawid_sebastiani needs more samples per row than targets ({d}); got {draws.shape[1]}.")
    mu = draws.mean(axis=1)
    centred = draws - mu[:, None, :]
    cov = np.einsum("nmi,nmj->nij", centred, centred) / (draws.shape[1] - 1) + ridge * np.eye(d)
    sign, logdet = np.linalg.slogdet(cov)
    if np.any(sign <= 0):
        raise ValueError("dawid_sebastiani: a sample covariance is not positive definite; raise params['ridge'].")
    resid = truth - mu
    quad = np.einsum("ni,ni->n", resid, np.linalg.solve(cov, resid[:, :, None])[:, :, 0])
    return float((logdet + quad).mean())


def _rmse_per_target(truth: np.ndarray, pred: np.ndarray) -> np.ndarray:
    return np.sqrt(((truth - pred) ** 2).mean(axis=0))


@dataclass(frozen=True)
class MultiTargetMetricDef:
    """One metric of :data:`MULTI_TARGET_METRICS`.

    Attributes:
        name: The registry name (the spec's ``name``).
        prediction: ``value`` or ``samples``.
        greater_is_better: Whether a higher score is better.
        numeric_only: Whether every target must be numeric (``regression``).
        definition: The metric as a one-line formula.
        reference: Where the metric is defined.
        params: The params it takes, each with a short description.
        optimum: The best score any prediction can reach, or ``None`` when it has no fixed one.
        fn: ``fn(y_true, y_pred, *, targets, types, labels, params) -> float``.
    """

    name: str
    prediction: str
    greater_is_better: bool
    numeric_only: bool
    definition: str
    reference: str
    params: Mapping[str, str]
    optimum: float | None
    fn: Callable[..., float] = field(compare=False)

    def validate(self, params: Mapping[str, Any] | None, types: Sequence[str] | None = None) -> None:
        """Raise a ValueError when ``params`` (or the target types) do not fit the metric."""
        unknown = sorted(set(params or {}) - set(self.params))
        if unknown:
            raise ValueError(f"metric {self.name!r} takes the params {sorted(self.params)}, not {unknown}.")
        if types is not None and self.numeric_only and any(not _is_numeric(t) for t in types):
            raise ValueError(f"metric {self.name!r} scores numeric (regression) targets only, got {list(types)}.")


_SCALE_PARAMS = {
    "standardize": "divide each numeric target by its standard deviation over the scored rows (default true)",
    "scales": "a fixed scale per numeric target, {target: scale}; overrides standardize for that target",
}


def _sample_metric(compute: Callable[[np.ndarray, np.ndarray, Mapping[str, Any]], float]) -> Callable[..., float]:
    def fn(y_true, y_pred, *, targets, types, labels, params):
        truth = _target_frame(y_true, targets)
        samples = _sample_columns(y_pred, targets, len(truth))
        embedded_truth, embedded_draws = _embed(truth, samples, targets, types, labels, params)
        return compute(embedded_truth, embedded_draws, params)

    return fn


def _point_metric(*, normalized: bool) -> Callable[..., float]:
    def fn(y_true, y_pred, *, targets, types, labels, params):
        del types, labels
        truth = _target_frame(y_true, targets).to_numpy(dtype=float)
        pred = _point_array(y_pred, targets, len(truth))
        _require_finite("y_true", truth)
        _require_finite("y_pred", pred)
        rmse = _rmse_per_target(truth, pred)
        if normalized:
            scales = dict(params.get("scales") or {})
            sd = np.array([_scale(truth[:, j], scales.get(t), standardize=True) for j, t in enumerate(targets)])
            constant = [t for j, t in enumerate(targets) if t not in scales and np.std(truth[:, j]) == 0]
            if constant:
                return float("nan")  # undefined on these rows, as a constant target leaves R^2 undefined
            rmse = rmse / sd
        return float(rmse.mean())

    return fn


MULTI_TARGET_METRICS: dict[str, MultiTargetMetricDef] = {
    d.name: d
    for d in (
        MultiTargetMetricDef(
            name="mean_nrmse",
            prediction="value",
            greater_is_better=False,
            numeric_only=True,
            definition="mean over targets of RMSE_t / sd_t, sd_t the standard deviation of target t over the scored "
            "rows (or params['scales'][t])",
            reference="normalised RMSE averaged over targets; the aRRMSE of multi-target regression (Spyromitros-"
            "Xioufis et al. 2016) up to the reference model (the mean of the scored rows)",
            params={"scales": _SCALE_PARAMS["scales"]},
            optimum=0.0,
            fn=_point_metric(normalized=True),
        ),
        MultiTargetMetricDef(
            name="mean_rmse",
            prediction="value",
            greater_is_better=False,
            numeric_only=True,
            definition="mean over targets of RMSE_t, for targets on one scale (shares of one whole)",
            reference="RMSE averaged over targets",
            params={},
            optimum=0.0,
            fn=_point_metric(normalized=False),
        ),
        MultiTargetMetricDef(
            name="energy_score",
            prediction="samples",
            greater_is_better=False,
            numeric_only=False,
            definition="mean over rows of E||X - y||^beta - 1/2 E||X - X'||^beta over the joint draws X, X' "
            "(standardised targets; categorical ones one-hot / sqrt(2)); beta = params['beta'], default 1",
            reference="Gneiting & Raftery (2007), JASA 102:359, eq. 22; ScoringBench multivariate energy score",
            params={"beta": "exponent in (0, 2), default 1", **_SCALE_PARAMS},
            optimum=0.0,
            fn=_sample_metric(lambda t, x, p: _energy_score(t, x, float(p.get("beta", 1.0)))),
        ),
        MultiTargetMetricDef(
            name="variogram_score",
            prediction="samples",
            greater_is_better=False,
            numeric_only=True,
            definition="mean over rows of sum_{j<k} (|y_j - y_k|^p - E|X_j - X_k|^p)^2 over the joint draws "
            "(standardised targets); p = params['p'], default 0.5",
            reference="Scheuerer & Hamill (2015), Monthly Weather Review 143:1321",
            params={"p": "order, default 0.5", **_SCALE_PARAMS},
            optimum=0.0,
            fn=_sample_metric(lambda t, x, p: _variogram_score(t, x, float(p.get("p", 0.5)))),
        ),
        MultiTargetMetricDef(
            name="dawid_sebastiani",
            prediction="samples",
            greater_is_better=False,
            numeric_only=True,
            definition="mean over rows of log det S + (y - mu)' S^-1 (y - mu), mu and S the mean and covariance of "
            "the joint draws (standardised targets)",
            reference="Dawid & Sebastiani (1999), Annals of Statistics 27:65",
            params={"ridge": "added to the covariance diagonal, default 1e-6", **_SCALE_PARAMS},
            optimum=None,
            fn=_sample_metric(lambda t, x, p: _dawid_sebastiani(t, x, float(p.get("ridge", 1e-6)))),
        ),
    )
}
"""The multi-target metrics by name."""


def _check_beta(params: Mapping[str, Any]) -> None:
    beta = float(params.get("beta", 1.0))
    if not 0 < beta < 2:
        raise ValueError(f"energy_score needs beta in (0, 2), got {beta}.")


# --- what a definition declares ---------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Target:
    """One target of a target set: its column and problem type, and what it measures."""

    column: str
    problem_type: str
    definition: str | None = None

    def __post_init__(self) -> None:
        if self.problem_type not in TARGET_PROBLEM_TYPES:
            raise ValueError(f"Target {self.column!r}: problem_type is one of {TARGET_PROBLEM_TYPES}.")


@dataclass(frozen=True)
class MultiTargetMetric:
    """The metric a definition declares for its target set (``MultiTargetMetric.from_context("energy_score", ...)``).

    The constructors mirror :class:`~data_foundry.metrics.Metric`: :meth:`source`, :meth:`stand_in`,
    :meth:`from_context` and :meth:`fallback` (``mean_nrmse`` for points, ``energy_score`` for joint draws).
    """

    name: str
    origin: str
    original: str | None = None
    reference: str | None = None
    definition: str | None = None
    reason: str | None = None
    params: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.origin not in ORIGINS:
            raise ValueError(f"MultiTargetMetric origin is one of {ORIGINS}, not {self.origin!r}.")
        if self.name not in MULTI_TARGET_METRICS:
            raise ValueError(f"unknown multi-target metric {self.name!r}; known: {sorted(MULTI_TARGET_METRICS)}.")
        MULTI_TARGET_METRICS[self.name].validate(self.params)
        if self.name == "energy_score":
            _check_beta(self.params)

    @classmethod
    def source(cls, name: str, *, original: str | None = None, reference: str | None = None, **kw: Any):
        """The metric the source scored the target set by."""
        return cls(name=name, origin="source", original=original, reference=reference, **kw)

    @classmethod
    def stand_in(cls, name: str, *, original: str, reason: str, **kw: Any):
        """The closest computable metric to ``original``, which cannot be computed (``reason`` says why)."""
        return cls(name=name, origin="stand_in", original=original, reason=reason, **kw)

    @classmethod
    def from_context(cls, name: str, *, reason: str, **kw: Any):
        """No metric defined by the source, but the use case makes ``name`` the obvious one (``reason`` says why:
        a trade-off between the targets needs their joint distribution, or each target is acted on alone).
        """
        return cls(name=name, origin="context", reason=reason, **kw)

    @classmethod
    def fallback(cls, *, prediction: str, reason: str, params: Mapping[str, Any] | None = None):
        """No metric from the source or the context: ``mean_nrmse`` (points) or ``energy_score`` (joint draws)."""
        if prediction not in FALLBACK_MULTI_TARGET_METRICS:
            raise ValueError(f"prediction is one of {MULTI_TARGET_PREDICTIONS}, not {prediction!r}.")
        return cls(
            name=FALLBACK_MULTI_TARGET_METRICS[prediction], origin="fallback", reason=reason, params=dict(params or {})
        )

    def spec(self) -> dict[str, Any]:
        """The fields of a :class:`~data_foundry.schema.MetricSpec`."""
        definition = MULTI_TARGET_METRICS[self.name]
        return {
            "name": self.name,
            "kind": "custom",
            "prediction": definition.prediction,
            "greater_is_better": definition.greater_is_better,
            "origin": self.origin,
            "params": dict(self.params),
            "inputs": {},
            "original": self.original,
            "reference": self.reference,
            "definition": self.definition or definition.definition,
            "reason": self.reason,
        }


# --- scoring ----------------------------------------------------------------------------------------------------------


def _fields(spec: Any) -> dict[str, Any]:
    if isinstance(spec, Mapping):
        return dict(spec)
    if isinstance(spec, MultiTargetMetric):
        return spec.spec()
    if dataclasses.is_dataclass(spec):
        return {f.name: getattr(spec, f.name) for f in dataclasses.fields(spec)}
    raise TypeError(f"not a multi-target metric spec: {type(spec).__name__}.")


def multi_target_optimum(spec: Any) -> float | None:
    """The best score of ``spec``, or ``None`` when it has none (``dawid_sebastiani``)."""
    return MULTI_TARGET_METRICS[_fields(spec)["name"]].optimum


def score_multi_target(
    spec: Any,
    y_true: Any,
    y_pred: Any,
    *,
    targets: Sequence[str],
    types: Sequence[str],
    labels: Mapping[str, Sequence[Any]] | None = None,
) -> float:
    """Score a multi-target prediction by ``spec`` (a ``MetricSpec``, its dict, or a :class:`MultiTargetMetric`).

    Args:
        spec: The metric.
        y_true: The true values of the scored rows: a DataFrame with the target columns, or ``(n_rows, n_targets)``.
        y_pred: Points ``(n_rows, n_targets)`` or joint draws ``(n_rows, n_samples, n_targets)`` / ``{target: (n_rows,
            n_samples)}``, as the metric's ``prediction`` says (module docstring).
        targets: The target names, in order.
        types: The problem type of each target, in order.
        labels: The classes of each categorical target (default: the sorted classes of its true values).

    Returns:
        The score as a float (NaN where the metric is undefined on these rows).
    """
    fields = _fields(spec)
    name = fields["name"]
    if name not in MULTI_TARGET_METRICS:
        raise ValueError(f"unknown multi-target metric {name!r}; known: {sorted(MULTI_TARGET_METRICS)}.")
    if len(targets) != len(types):
        raise ValueError("targets and types must have the same length.")
    if len(set(targets)) != len(targets):
        raise ValueError(f"a target is listed twice: {list(targets)}.")
    definition = MULTI_TARGET_METRICS[name]
    params = dict(fields.get("params") or {})
    definition.validate(params, types)
    return definition.fn(y_true, y_pred, targets=list(targets), types=list(types), labels=labels, params=params)


def per_target_scores(y_true: Any, y_pred: Any, *, targets: Sequence[str], types: Sequence[str]) -> dict[str, float]:
    """The RMSE of each numeric target and the error rate of each categorical one, from point predictions or from
    joint draws (their mean, or their most frequent class): a per-target report beside a joint metric.
    """
    truth = _target_frame(y_true, targets)
    n = len(truth)
    is_samples = isinstance(y_pred, Mapping) or np.asarray(y_pred, dtype=object).ndim == 3
    out = {}
    if is_samples:
        columns = _sample_columns(y_pred, targets, n)
    else:
        frame = y_pred if isinstance(y_pred, pd.DataFrame) else pd.DataFrame(np.asarray(y_pred), columns=list(targets))
        columns = [frame[t].to_numpy()[:, None] for t in targets]
    for target, kind, draws in zip(targets, types, columns, strict=True):
        truth_t = truth[target].to_numpy()
        if _is_numeric(kind):
            point = draws.astype(float).mean(axis=1)
            out[target] = float(np.sqrt(((truth_t.astype(float) - point) ** 2).mean()))
        else:
            mode = pd.DataFrame(draws).mode(axis=1)[0].to_numpy()
            out[target] = float((mode != truth_t).mean())
    return out


@dataclass(frozen=True)
class TargetSet:
    """What a definition declares as ``multi_target``: its targets (the definition's ``target`` first), the metric of
    the set, and why the targets are predicted together.

    ``definition`` names the decision that needs all targets and says whether their joint distribution matters (a
    trade-off, shares of one whole, specs that must all pass) or a point per target suffices; the metric follows it
    (``samples`` or ``value``).
    """

    targets: tuple[Target, ...]
    metric: MultiTargetMetric
    definition: str

    def __post_init__(self) -> None:
        if not isinstance(self.targets, tuple) or not all(isinstance(t, Target) for t in self.targets):
            raise ValueError("TargetSet.targets must be a tuple of `Target(...)`.")
        columns = [t.column for t in self.targets]
        if len(columns) < 2:
            raise ValueError("a TargetSet has at least two targets.")
        if len(set(columns)) != len(columns):
            raise ValueError(f"a TargetSet lists a target twice: {columns}.")
        if not isinstance(self.metric, MultiTargetMetric):
            raise ValueError("TargetSet.metric must be a `MultiTargetMetric`.")
        MULTI_TARGET_METRICS[self.metric.name].validate(self.metric.params, [t.problem_type for t in self.targets])
        if not " ".join(str(self.definition or "").split()):
            raise ValueError("TargetSet.definition is required: why the targets are predicted together.")

    @property
    def columns(self) -> list[str]:
        """The target columns, in order."""
        return [t.column for t in self.targets]
