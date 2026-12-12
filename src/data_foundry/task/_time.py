"""Moving a time value along a task's time column: the arithmetic of gaps and horizons.

The outer splits leave a gap between a train side and its test window (``ColumnRoles.gap``). An inner split that
repeats the gap, on either side of a validation block, calls :func:`shift_time` and compares strictly against the
value it returns.
"""

from __future__ import annotations

from typing import Any

import pandas as pd

from data_foundry.sampling import STEPS_PER_YEAR

_SPANS = {"minutes": "min", "hours": "h", "days": "D", "weeks": "W"}
"""The calendar units of a fixed length, as pandas abbreviates them; months, quarters and years move by the calendar."""


def shift_time(times: pd.Series, at: Any, by: float, unit: str, *, time_unit: str | None = None) -> Any:
    """The time value ``at`` moved by ``by`` units along the column ``times``; a negative ``by`` moves back.

    A gap of ``g`` before a block that starts at ``start`` keeps the rows with ``times < shift_time(times, start, -g,
    unit)``; after a block that ends at ``end`` it keeps the rows with ``times > shift_time(times, end, g, unit)``.

    Args:
        times: The time column the value moves along (a datetime or a numeric column); missing values are skipped.
        at: The time value to move.
        by: How far, in ``unit``.
        unit: ``steps`` counts distinct values of ``times`` (a whole number of them) and stops at the oldest or the
            newest one, so a strict comparison against the result keeps no row once the move leaves the column. A
            calendar unit (``minutes``, ``hours``, ``days``, ``weeks``, ``months``, ``quarters``, ``years``) moves a
            datetime by that span (whole months and years by the calendar), and a number by the steps of
            ``time_unit`` the span holds.
        time_unit: The calendar of a numeric time column: what one step of it counts (``ColumnRoles.time_unit``).

    Raises:
        ValueError: A calendar unit on a numeric column without ``time_unit``, or a unit that is not a calendar unit.
    """
    if not by:
        return at
    if unit == "steps":
        return _shift_steps(times, at, int(by))
    if pd.api.types.is_datetime64_any_dtype(times):
        return _shift_date(pd.Timestamp(at), by, unit)
    if time_unit is None or unit not in STEPS_PER_YEAR:
        raise ValueError(
            f"moving a numeric time column by {by} {unit} needs its calendar: what one step of the column counts "
            f"(time_unit, one of {sorted(STEPS_PER_YEAR)}), and a calendar unit to move by."
        )
    return at + by * STEPS_PER_YEAR[time_unit] / STEPS_PER_YEAR[unit]


def _shift_steps(times: pd.Series, at: Any, steps: int) -> Any:
    """``at`` moved by ``steps`` distinct values of ``times``, stopping at the oldest and the newest one."""
    distinct = pd.Index(times.dropna().unique()).sort_values()
    if len(distinct) == 0:
        return at
    if steps < 0:
        position = int(distinct.searchsorted(at, side="left")) + steps
    else:
        position = int(distinct.searchsorted(at, side="right")) - 1 + steps
    return distinct[min(max(position, 0), len(distinct) - 1)]


def _shift_date(stamp: pd.Timestamp, by: float, unit: str) -> pd.Timestamp:
    """``stamp`` moved by a calendar span: whole months by the calendar, any other span by its length."""
    if unit in ("months", "quarters", "years"):
        months = by * {"months": 1, "quarters": 3, "years": 12}[unit]
        if float(months).is_integer():
            return stamp + pd.DateOffset(months=int(months))
        return stamp + pd.Timedelta(months * 365.25 / 12, unit="D")
    if unit not in _SPANS:
        raise ValueError(f"{unit!r} is no calendar unit to move a date by: one of {sorted(STEPS_PER_YEAR)}.")
    return stamp + pd.Timedelta(by, unit=_SPANS[unit])
