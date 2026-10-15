"""
The core time the runners report to rfox_api's metrics, read for the overviews (lamac_prehled.py, lamac_dashboard.py,
`lamac_api.py metrics`). Every METRIC_EVERY seconds a runner raises `voynich_core_10min` (tag `host`) and
`voynich_core_10min_total` (no tag) by the jobs it runs at that moment; the values are running totals, so the busy
cores of a tick are the increase over the host's previous point and core-hours are a value / 6.

The day's increase is the running total now minus the last point before `since` (local midnight). A host whose
window has no earlier point costs one more request (its first point ever): when that is the window's first point,
the host started inside the window and its total counts whole; else it was silent across the window's start and
the first tick of the window serves only as the baseline.
"""

from __future__ import annotations

import time
import datetime
from dataclasses import dataclass
from lamac_api import METRIC_CORES
from lamac_api import METRIC_EVERY
from collections import defaultdict
from lamac_api import TICKS_TODAY_LIMIT
from lamac_api import METRIC_CORES_TOTAL

TICKS_PER_HOUR = 3600 / METRIC_EVERY
BASELINE_MARGIN = 1.5 * METRIC_EVERY
CHART_HOURS = 24


def midnight(now: float | None = None) -> float:
    """Local midnight of the day `now` falls in (today without an argument)."""
    day = datetime.date.fromtimestamp(time.time() if now is None else now)
    return datetime.datetime.combine(day, datetime.time()).timestamp()


def core_hours(core_ten_minutes: float) -> float:
    return core_ten_minutes / TICKS_PER_HOUR


def read_core_time(api: object, hosts: list[str], since: float, start: float) -> dict[str, CoreTime]:
    """
    Every host's core time: one request for all hosts' ticks from `start` on (the hosts with no tick there
    are added to `hosts`'s silent ones), one `metric_latest` per silent host (its total, nothing today), one
    first-point request per host whose window has no earlier point.

    Args:
        api: lamac_api.Api (or a fake with metric_values and metric_latest).
        hosts: Machines known from the beats and the host list; a host seen only in the points joins them.
        since: Start of the day's increase (local midnight).
        start: Start of the ticks (the chart's window); not later than `since`.

    Returns:
        Host -> its core time, in the order of `hosts` then the hosts seen only in the points; a host
        with no point at all is left out.
    """
    by_host = defaultdict(list)
    for point in api.metric_values(METRIC_CORES, since=start - BASELINE_MARGIN, limit=TICKS_TODAY_LIMIT):
        by_host[(point.get("tags") or {}).get("host")].append(point)
    by_host.pop(None, None)

    out = {}
    for host in dict.fromkeys([*hosts, *by_host]):
        points = by_host.get(host)
        if points:
            out[host] = core_time_of(points, since, start, before_window(api, METRIC_CORES, {"host": host}, points, start))
            continue

        latest = api.metric_latest(METRIC_CORES, {"host": host})
        if latest is not None:
            out[host] = CoreTime(total=latest["value"], today=0.0, ticks=[])
    return out


def read_pool_core_time(api: object, since: float) -> CoreTime | None:
    """The pool metric's total and its increase since `since`: one request, two when no point precedes `since`."""
    points = api.metric_values(METRIC_CORES_TOTAL, since=since - BASELINE_MARGIN, limit=TICKS_TODAY_LIMIT)
    if not points:
        latest = api.metric_latest(METRIC_CORES_TOTAL)
        return None if latest is None else CoreTime(total=latest["value"], today=0.0, ticks=[])
    return core_time_of(points, since, since, before_window(api, METRIC_CORES_TOTAL, None, points, since))


def before_window(api: object, name: str, tags: dict[str, str] | None, points: list[dict], start: float) -> float | None:
    """
    The running total just before `points[0]`: not needed (None) when a point precedes `start`, 0 when
    `points[0]` is the series' first point ever, None when the series was silent across `start`.
    """
    if points[0]["timestamp"] < start:
        return None

    first = api.metric_values(name, since=0, tags=tags, limit=1)
    return 0.0 if first and first[0]["timestamp"] == points[0]["timestamp"] else None


def core_time_of(points: list[dict], since: float, start: float, before_first: float | None) -> CoreTime:
    """
    One series' core time from its points, oldest first: the total is the last value, the day's increase the
    total minus the last value before `since`, a tick's busy cores the increase over the previous point.

    Args:
        points: [{"timestamp", "value"}] of one host (or the pool), oldest first.
        since: Start of the day's increase.
        start: Ticks before it only serve as the previous point.
        before_first: Running total before `points[0]` when it is known (0 for the first point ever).
    """
    values = [p["value"] for p in points]
    previous = [before_first, *values[:-1]]
    ticks = [(p["timestamp"], p["value"] - prev) for p, prev in zip(points, previous) if prev is not None and p["timestamp"] >= start]

    earlier = [p["value"] for p in points if p["timestamp"] < since]
    if earlier:
        baseline = earlier[-1]
    else:
        baseline = values[0] if before_first is None else before_first
    return CoreTime(total=values[-1], today=values[-1] - baseline, ticks=ticks)


def hourly_cores(ticks: list[tuple[float, float]], hour_starts: list[float]) -> list[float]:
    """Mean busy cores in each hour (core-hours of its ticks), the hours given by their starts, each one long."""
    sums = [0.0] * len(hour_starts)
    for timestamp, cores in ticks:
        index = int((timestamp - hour_starts[0]) // 3600)
        if 0 <= index < len(sums):
            sums[index] += cores
    return [core_hours(s) for s in sums]


def chart_hours(now: float) -> list[float]:
    """Starts of the last CHART_HOURS local hours, the running one last."""
    hour = datetime.datetime.fromtimestamp(now).replace(minute=0, second=0, microsecond=0).timestamp()
    return [hour - 3600 * back for back in range(CHART_HOURS - 1, -1, -1)]


@dataclass
class CoreTime:
    """
    A host's (or the pool's) core-ten-minutes: the running total now, its increase since the day's start and
    the ticks of the window as (timestamp, busy cores).
    """

    total: float
    today: float
    ticks: list[tuple[float, float]]
