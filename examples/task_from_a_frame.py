"""A task of your own data: a frame, a target, a metric and outer splits.

``python examples/task_from_a_frame.py`` (no network). ``Task.from_frame`` gives the same ``Task`` a shipped dataset
gives, so code written against a task runs on your data unchanged. The frame here holds four orders per customer and
asks whether an order is returned. The customer is declared as the group:

* it is no feature, so ``train.X`` and ``test.X`` do not hold it;
* ``train.groups`` hands it to the method, which keeps the orders of a customer on one side of its inner validation
  split, as the outer splits do;
* ``train.scorer`` is the task's metric bound to the train rows, so the validation error is computed as the test
  error is.

Other roles are declared the same way (``time="date"``, ``sample_weight="exposure"``), and ``metric`` takes any name
of ``data_foundry.metrics.METRICS`` or a full spec.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GroupKFold

from data_foundry.task import Predictions, Task


def orders(n_customers: int = 150, seed: int = 0) -> pd.DataFrame:
    """Four orders per customer; customers differ in how often they return one."""
    rng = np.random.default_rng(seed)
    customer = np.repeat(np.arange(n_customers), 4)
    habit = rng.normal(size=n_customers)[customer]
    df = pd.DataFrame(
        {
            "customer_id": customer,
            "basket_value": rng.gamma(2.0, 40.0, size=len(customer)).round(2),
            "channel": pd.Categorical(rng.choice(["app", "shop", "web"], size=len(customer))),
            "items": rng.integers(1, 9, size=len(customer)),
        }
    )
    signal = habit + 0.3 * df["items"] - 0.01 * df["basket_value"] + rng.normal(scale=0.5, size=len(customer))
    df["returned"] = pd.Categorical(np.where(signal > signal.median(), "yes", "no"))
    return df


def main(folder: str | None = None) -> list[float]:
    """Make the task, fit every outer split with a validation split by customer; return the test errors."""
    df = orders()
    outer = list(GroupKFold(n_splits=3).split(df, groups=df["customer_id"]))  # (train, test) row positions
    with tempfile.TemporaryDirectory() as scratch:
        task = Task.from_frame(
            df,
            target="returned",
            metric="roc_auc",
            splits=outer,
            group="customer_id",
            name="order_returns",
            path=Path(folder or scratch) / "order_returns",
        )
        info = task.info
        print(f"{task.name}: {info.problem_type}, classes {info.classes}, {info.outer.kind} outer splits")
        print(f"features: {info.features}; group column: {info.column_roles.group}")

        errors = []
        for facts in task.spec.split_facts:
            split = task.split(facts.repeat, facts.fold)
            train, test = split.train(), split.test()

            # An inner validation split that follows the outer one: every fifth customer is held out whole.
            customers = train.groups.drop_duplicates().to_numpy()
            held_out = np.flatnonzero(train.groups.isin(customers[::5]).to_numpy())  # positions into the train rows
            fit, validation = train.without(held_out), train.take(held_out)

            model = HistGradientBoostingClassifier(categorical_features="from_dtype", random_state=task.seed % 2**31)
            model.fit(fit.X, fit.y)  # classes_ is sorted, the order of info.classes
            val_error = validation.scorer(
                Predictions(model.predict_proba(validation.X), kind="proba", index=validation.X.index)
            )
            scores = split.score(Predictions(model.predict_proba(test.X), kind="proba", index=test.X.index))
            errors.append(scores.test_error)
            print(
                f"  r{facts.repeat}/f{facts.fold}: validation error {val_error:.4f}, test error "
                f"{scores.test_error:.4f} on {scores.n_test_units} rows"
            )
        return errors


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
