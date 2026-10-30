"""
The core time the runners report to rfox_api's metrics, read for the overviews (lamac_dashboard.py,
`lamac_api.py metrics`). Every METRIC_EVERY seconds a runner raises `voynich_core_10min` (tag `host`) and
`voynich_core_10min_total` (no tag) by the jobs it runs at that moment; the values are running totals, so the busy
cores of a tick are the increase over the host's previous point and core-hours are a value / 6.

The day's increase is the running total now minus the last point before `since` (local midnight). A host whose
window has no earlier point costs one more request (its first point ever): when that is the window's first point,
the host started inside the window and its total counts whole; else it was silent across the window's start and
the first tick of the window serves only as the baseline.

The queue in time: the page generator (lamac_dashboard.py) writes `voynich_queue` at most once per QUEUE_EVERY
seconds, one set_values request with a point per topic (tag `topic`, the waiting messages), `in_flight` (the
messages runners hold) and `results` (the results not yet collected), all with one timestamp (a snapshot). A topic
without messages is absent from the queue's stats and so from its snapshot: there it counts as 0.

The queue by family: the page generator also writes `voynich_queue_family`, one set_values request per
QUEUE_BUCKET at most (the first run in a bucket), a point per family with jobs left (tag `family`: running plus
waiting, parked ones left out) and FAMILY_TOTAL (their sum, so an empty snapshot still marks its bucket). A family
without jobs left is absent: there it counts as 0. One snapshot per bucket, not per minute: 20-odd families a minute
would make the chart's read of 24 hours some 30 000 points.
"""

from __future__ import annotations

import time
import datetime
from pathlib import Path
from dataclasses import dataclass
from collections import defaultdict
from pool.lamac_api import METRIC_CORES
from pool.lamac_api import METRIC_EVERY
from pool.lamac_api import TICKS_TODAY_LIMIT
from pool.lamac_api import METRIC_CORES_TOTAL

TICKS_PER_HOUR = 3600 / METRIC_EVERY
BASELINE_MARGIN = 1.5 * METRIC_EVERY
CHART_HOURS = 24
METRIC_QUEUE = "voynich_queue"
QUEUE_EVERY = 60
QUEUE_BUCKET = 600
QUEUE_LIMIT = 20_000
IN_FLIGHT = "in_flight"
RESULTS = "results"
METRIC_QUEUE_FAMILY = "voynich_queue_family"
FAMILY_LIMIT = 20_000
FAMILY_TOTAL = "_total"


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


def record_queue(api: object, counts: dict, stamp: Path, now: float) -> bool:
    """
    One snapshot of the queue as one set_values request, unless the last one (its time in `stamp`) is younger
    than QUEUE_EVERY: the timer runs every 30 s, a point a minute is enough and halves the chart's read.

    Returns:
        Whether a snapshot was written. A failing request raises (OSError, HTTPError) and leaves `stamp` as it was.
    """
    try:
        last = float(stamp.read_text())
    except FileNotFoundError:
        last = 0.0
    if now - last < QUEUE_EVERY:
        return False

    api.call("POST", f"/metrics/{METRIC_QUEUE}/set_values", queue_points(counts, now))
    stamp.write_text(f"{now}\n")
    return True


def queue_points(counts: dict, now: float) -> list[dict]:
    """The snapshot's points: the waiting messages per topic, then the in-flight ones and the results."""
    waiting = [(topic, c["visible"]) for topic, c in counts.get("topics", {}).items()]
    return [{"timestamp": now, "value": value, "tags": {"topic": topic}} for topic, value in [*waiting, (IN_FLIGHT, counts["bezi"]), (RESULTS, counts["vysledky"])]]


def read_queue(api: object, start: float) -> list[dict]:
    """Every queue point from `start` on, oldest first: one request."""
    return api.metric_values(METRIC_QUEUE, since=start, limit=QUEUE_LIMIT)


def record_queue_families(api: object, left: dict[str, int], stamp: Path, now: float) -> bool:
    """
    One snapshot of the jobs left per family as one set_values request, unless the last one (its time in
    `stamp`) fell in the same QUEUE_BUCKET as `now`.

    Args:
        left: Family -> its jobs left (lamac_dashboard.remaining); families with none are left out of the snapshot.

    Returns:
        Whether a snapshot was written. A failing request raises (OSError, HTTPError) and leaves `stamp` as it was.
    """
    try:
        last = float(stamp.read_text())
    except FileNotFoundError:
        last = None
    if last is not None and last // QUEUE_BUCKET == now // QUEUE_BUCKET:
        return False

    api.call("POST", f"/metrics/{METRIC_QUEUE_FAMILY}/set_values", family_points(left, now))
    stamp.write_text(f"{now}\n")
    return True


def family_points(left: dict[str, int], now: float) -> list[dict]:
    """The snapshot's points: one per family with jobs left, then FAMILY_TOTAL."""
    kept = [(family, n) for family, n in left.items() if n > 0]
    return [{"timestamp": now, "value": n, "tags": {"family": family}} for family, n in [*kept, (FAMILY_TOTAL, sum(n for _, n in kept))]]


def read_queue_families(api: object, start: float) -> list[dict]:
    """Every point of the queue by family from `start` on, oldest first, at most FAMILY_LIMIT: one request."""
    return api.metric_values(METRIC_QUEUE_FAMILY, since=start, limit=FAMILY_LIMIT)


def queue_buckets(points: list[dict], starts: list[float]) -> tuple[dict[str, list[float]], list[float | None]]:
    """
    Mean waiting messages per topic and mean in-flight messages in each QUEUE_BUCKET-long bucket, over the
    snapshots that fall in it (a topic missing in a snapshot counts 0 there).

    Returns:
        (topic -> mean waiting per bucket, in the order the topics first appear; in flight per bucket, None
        where no snapshot fell).
    """
    names, per_bucket = bucketed(points, starts, "topic")
    waiting = {topic: bucket_means(per_bucket, topic) for topic in names if topic not in (IN_FLIGHT, RESULTS)}
    in_flight = [sum(s.get(IN_FLIGHT, 0) for s in b) / len(b) if b else None for b in per_bucket]
    return waiting, in_flight


def family_buckets(points: list[dict], starts: list[float]) -> tuple[dict[str, list[float]], list[bool]]:
    """
    Mean jobs left per family in each QUEUE_BUCKET-long bucket, over the snapshots that fall in it (a family
    missing in a snapshot counts 0 there).

    Returns:
        (family -> mean jobs left per bucket, in the order the families first appear; per bucket whether a
        snapshot fell in it).
    """
    names, per_bucket = bucketed(points, starts, "family")
    return {family: bucket_means(per_bucket, family) for family in names if family != FAMILY_TOTAL}, [bool(b) for b in per_bucket]


def bucketed(points: list[dict], starts: list[float], tag: str) -> tuple[list[str], list[list[dict]]]:
    """
    The tag's values in the order they first appear, and per QUEUE_BUCKET-long bucket from starts[0] its snapshots
    ({tag value: value} of the points sharing a timestamp).
    """
    snapshots = defaultdict(dict)
    for point in points:
        snapshots[point["timestamp"]][(point.get("tags") or {}).get(tag)] = point["value"]

    per_bucket = [[] for _ in starts]
    for timestamp, snapshot in sorted(snapshots.items()):
        index = int((timestamp - starts[0]) // QUEUE_BUCKET)
        if 0 <= index < len(starts):
            per_bucket[index].append(snapshot)

    names = [name for name in dict.fromkeys(name for s in snapshots.values() for name in s) if name is not None]
    return names, per_bucket


def bucket_means(per_bucket: list[list[dict]], name: str) -> list[float]:
    return [sum(s.get(name, 0) for s in b) / len(b) if b else 0.0 for b in per_bucket]


def queue_bucket_starts(now: float) -> list[float]:
    """Starts of the QUEUE_BUCKET-long buckets of the last CHART_HOURS, the running one last."""
    last = now // QUEUE_BUCKET * QUEUE_BUCKET
    count = CHART_HOURS * 3600 // QUEUE_BUCKET
    return [last - QUEUE_BUCKET * back for back in range(count - 1, -1, -1)]


@dataclass
class CoreTime:
    """
    A host's (or the pool's) core-ten-minutes: the running total now, its increase since the day's start and
    the ticks of the window as (timestamp, busy cores).
    """

    total: float
    today: float
    ticks: list[tuple[float, float]]
